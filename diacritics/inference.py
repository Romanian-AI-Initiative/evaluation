"""Reference backend for the pilot. Return token-level observations for one text."""

MODELS = {
    "neurograf": ("Neurograf/Neurograf-6B-Instruct", "de34b54ff33fd6d35df400cea128a50abc7698ce",
                  "<|bos|>", 80174),
    "qwen": ("Qwen/Qwen2.5-7B-Instruct", "a09a35458c702b33eeacc393d103063234e8bc28",
             "<|endoftext|>", 151643),
}


def encode(tokenizer, text, prefix, prefix_id):
    ids = tokenizer.encode(text, add_special_tokens=False)
    if not ids or tokenizer.encode(prefix + text, add_special_tokens=False) != [prefix_id, *ids]:
        raise ValueError("Unstable prefix boundary")
    special = set(tokenizer.all_special_ids)
    special.update(i for i, token in tokenizer.added_tokens_decoder.items() if token.special)
    if special.intersection(ids) or tokenizer.decode(ids, clean_up_tokenization_spaces=False) != text:
        raise ValueError("Special token or failed text round trip")
    return ids


def score_tokens(model, prefix_id, ids):
    import torch

    if len(ids) + 1 > model.config.max_position_embeddings:
        raise ValueError("Context limit exceeded")
    inputs = torch.tensor([[prefix_id, *ids]], device=model.device)
    with torch.inference_mode():
        logits = model(input_ids=inputs, use_cache=False).logits[0, :-1].float()
        targets = inputs[0, 1:, None].to(logits.device)
        logp = logits.log_softmax(dim=-1).gather(1, targets).flatten()
    if not torch.isfinite(logp).all():
        raise ValueError("Non-finite log probabilities")
    return logp.tolist()


def enable_fp32(model):
    """Widen each Qwen stage for its forward pass, keeping activations in FP32."""
    import torch

    stages = [model.get_input_embeddings(), *model.model.layers,
              model.model.norm, model.get_output_embeddings()]
    if sum(p.numel() for stage in stages for p in stage.parameters()) != model.num_parameters():
        raise ValueError("Expected separate Qwen stages with untied weights")
    if any(p.dtype != torch.bfloat16 or p.device.type != "cpu" for p in model.parameters()):
        raise ValueError("Expected CPU BF16 storage")
    if any(b.dtype != torch.float32 for b in model.buffers() if b.is_floating_point()):
        raise ValueError("Expected FP32 buffers")

    def promote(module, inputs):
        module.float()

    def restore(module, inputs, output):
        module.bfloat16()
        if output is not None and (output if torch.is_tensor(output) else output[0]).dtype != torch.float32:
            raise RuntimeError("Expected FP32 activations")

    for stage in stages:
        stage.register_forward_pre_hook(promote)
        stage.register_forward_hook(restore, always_call=True)


def load(name, device, *, fp32=False):
    import os

    # The FP32 checkpoint can otherwise queue several large casts at once.
    os.environ.setdefault("HF_DEACTIVATE_ASYNC_LOAD", "1")
    import torch

    if device == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA is unavailable. Use --device cpu or a CUDA-enabled PyTorch runtime.")

    import accelerate
    import transformers
    from transformers import AutoModelForCausalLM, AutoTokenizer

    if fp32 and (name, device) != ("qwen", "cpu"):
        raise ValueError("FP32 replay requires Qwen on CPU")
    model_id, revision, prefix, prefix_id = MODELS[name]
    tokenizer = AutoTokenizer.from_pretrained(model_id, revision=revision)
    if tokenizer.convert_tokens_to_ids(prefix) != prefix_id:
        raise ValueError("Unexpected prefix ID")
    placement = {"": device}
    if device == "cpu":
        torch.set_num_threads(min(6, torch.get_num_threads()))
    elif name == "qwen" and torch.cuda.mem_get_info()[0] < 16 * 1024**3:
        placement = {"model.embed_tokens": "cpu", "model.layers": 0, "model.norm": 0,
                     "model.rotary_emb": 0, "lm_head": 0}

    model = AutoModelForCausalLM.from_pretrained(
        model_id, revision=revision, use_safetensors=True, dtype=torch.bfloat16,
        device_map=placement, attn_implementation="eager",
    ).eval()
    if placement.get("model.embed_tokens") == "cpu":
        from accelerate.hooks import AlignDevicesHook, add_hook_to_module, remove_hook_from_module

        embedding = model.get_input_embeddings()
        remove_hook_from_module(embedding)
        if embedding.weight.device.type != "cpu":
            raise RuntimeError("Expected CPU embedding")
        add_hook_to_module(embedding, AlignDevicesHook(execution_device="cpu", io_same_device=True))
        torch.cuda.empty_cache()

    metadata = dict(model=model_id, model_revision=revision, tokenizer_revision=revision,
                    prefix=prefix, prefix_id=prefix_id, dtype=str(model.dtype),
                    device_map=placement, attention="eager", torch=str(torch.__version__),
                    transformers=transformers.__version__, accelerate=accelerate.__version__,
                    hardware=torch.cuda.get_device_name() if device == "cuda" else "CPU")

    if fp32:
        torch.set_float32_matmul_precision("highest")
        enable_fp32(model)
        metadata.update(dtype=str(torch.float32), storage_dtype=str(torch.bfloat16),
                        threads=torch.get_num_threads(), matmul=torch.get_float32_matmul_precision(),
                        compute="FP32 weights and activations, one module at a time")

    def observe(text):
        ids = encode(tokenizer, text, prefix, prefix_id)
        return dict(text=text, token_ids=ids, logp=score_tokens(model, prefix_id, ids))

    return metadata, observe
