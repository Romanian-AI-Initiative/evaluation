# Diacritic sensitivity on ten reviewed agreement pairs

Local reproduction for [evaluation issue #4](https://github.com/Romanian-AI-Initiative/evaluation/issues/4) and [PR #8](https://github.com/Romanian-AI-Initiative/evaluation/pull/8), based on `ccf947de46cdfbc50d872d25f0799f29a307ede6`. Removing diacritics changed preferences under both scoring rules. For the archived Qwen 7B run, accuracy per UTF-8 byte stayed at 7/10 even though two preferences reversed in opposite directions.

| Run | Correct by raw sum, original → stripped | Correct per byte, original → stripped | Reversals, raw / per byte |
|---|---:|---:|---:|
| Neurograf 6B BF16, archived Windows CPU and Tesla T4 | 7/10 → 5/10 | 8/10 → 5/10 | 4 / 5 |
| Qwen 7B BF16, archived Windows CPU and Tesla T4 | 9/10 → 6/10 | 7/10 → 7/10 | 3 / 2 |
| Qwen 0.5B BF16, fresh Apple M4 CPU | 7/10 → 4/10 | 6/10 → 5/10 | 3 / 3 |

In the archived Qwen 7B CPU run, the per-byte margin for `pers-01` moved from +0.012271 to −0.365551 nats/byte, while `dem-01` moved from −0.069652 to +0.152994. In the fresh run, the raw margin for `dem-01` remained positive (+9.431649 → +6.931882 nats), while its per-byte margin crossed zero (−0.019677 → +0.015454).

[Pair scores](scores.csv) records the two sentence scores, their byte counts, both margins and both decisions for every observation. [Transitions by run](totals.md) lists the pair IDs behind the aggregate results. The CSV contains 82 archived observations and 20 fresh observations. All 20 fresh observations were valid, with zero ties, exclusions, failures or missing scores.

## Reproduce

From the repository root on Apple Silicon with Bash, `uv`, `curl` and `shasum`:

```sh
bash diacritics/results/reproduction-issue-4/reproduce.sh
```

The script uses Python 3.12 and the pinned [environment](requirements.txt). It can reuse a Hugging Face cache via `DIACRITICS_HUB_CACHE`. Missing files come from the pinned checkpoint, whose model and tokenizer files are verified against [SHA-256 digests](model.sha256). Inference itself runs offline. The script runs the 21 diacritics tests and writes the native scores, recalculated report, CSV and totals to a fresh directory under `private/issue-4-pr-8-reproduction/`.

The input is [minimal_pairs/pairs.jsonl](../../../minimal_pairs/pairs.jsonl), SHA-256 `1ac9f579274f56227d91d1febb1d49fbae8ff9af7b638e742b00707302ea6a4a`. Both conditions were reviewed for all ten pairs. The scorer normalizes the original text to NFC with Romanian comma-below spellings, then strips only Romanian diacritics for the second condition. Both sentences change and remain distinct in every pair.

The raw score sums the token log probabilities of each sentence. The per-byte score divides each sum by its own UTF-8 length. Both margins subtract the incorrect sentence score from the correct sentence score. Preferences use the unrounded sign.

| Checkpoint | Model and tokenizer revision | Evidence |
|---|---|---|
| `Neurograf/Neurograf-6B-Instruct` | `de34b54ff33fd6d35df400cea128a50abc7698ce` | Recomputed from the [pilot archive](../pilot10/) |
| `Qwen/Qwen2.5-7B-Instruct` | `a09a35458c702b33eeacc393d103063234e8bc28` | Recomputed from the [pilot archive](../pilot10/) |
| `Qwen/Qwen2.5-0.5B-Instruct` | `7ae557604adf67be50417f59c2c2f167def9a775` | Fresh BF16 CPU inference with eager attention and the same Qwen prefix (151643) |

The reported fresh run used Apple M4, Python 3.12.12, PyTorch 2.8.0, Transformers 5.5.4 and Accelerate 1.13.0. All 21 diacritics tests passed. The comparison rejected a modified archived per-byte margin and a missing fresh condition in temporary copies.

## Limits

The original 6B and 7B checkpoints were absent from the local cache. Their figures come from recalculating the archived token log probabilities, while the 0.5B figures come from new model inference. The archive stores token log probabilities and lengths. The fresh scorer also checks token IDs and exact text decoding.

The two archived Qwen FP32 observations cover original spelling only and were selected after BF16 differences were observed. On CPU, the `pers-01` per-byte margin changes from +0.012271 in BF16 to −0.043166 in FP32, even though its raw margin stays positive. Hardware and precision can affect near-zero decisions.

Ten pairs across five agreement families support a pilot observation. Stripping diacritics changes tokenization and UTF-8 lengths, so these results cannot establish a model ranking or a general effect size.
