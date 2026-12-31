# Romanian agreement on ten minimal pairs

Both models chose the same alternatives on Windows CPU and Colab Tesla T4 for all 40 BF16 comparisons under both rules. Removing diacritics changed more choices for Neurograf in this sample. Ten pairs across five families cannot establish a model ranking.

## BF16 results

| Model | Score | Original | Stripped | Correct → incorrect | Incorrect → correct |
|---|---|---:|---:|---|---|
| Neurograf | Raw sum | 7/10 | 5/10 | fi-01, adj-02, pers-02 | pers-01 |
| Neurograf | Per byte | 8/10 | 5/10 | fi-01, adj-02, pers-02, dem-02 | pers-01 |
| Qwen | Raw sum | 9/10 | 6/10 | adj-01, pers-01, dem-02 | none |
| Qwen | Per byte | 7/10 | 7/10 | pers-01 | dem-01 |

Both sentences changed in every pair. Each environment produced 40 valid results with no ties, exclusions, failures or missing scores. Qwen's per-byte total hides two opposite changes.

The raw margin is the difference in summed log probabilities, correct minus incorrect, in nats. For the per-byte margin, divide each sum by its own UTF-8 byte length before subtracting. A positive margin favors the correct form. We use unrounded values.

## CPU and T4 differences

The [CPU](cpu.md) and [T4](colab.md) runs used the same model and tokenizer revisions. All token IDs matched across environments. Qwen kept its input embedding on CPU on the T4. PyTorch versions differed.

| Model | Max absolute raw difference | Max absolute per-byte difference |
|---|---|---|
| Neurograf | 0.740063 (fi-02, original) | 0.022633 (pos-02, stripped) |
| Qwen | 1.093913 (fi-01, stripped) | 0.037721 (fi-01, stripped) |

## Qwen FP32 spot checks

We selected two original-spelling pairs after seeing opposite BF16 per-byte choices on Windows and Apple M3 in [#9](https://github.com/Romanian-AI-Initiative/evaluation/pull/9). On M3, Qwen chose the correct form for `pos-01` and the incorrect one for `pers-01`. The table shows our Windows and T4 runs. FP32 is the numerical reference for this pilot. Only the two selected original pairs have local FP32 results.

| ID | CPU BF16 per byte | T4 BF16 per byte | CPU FP32 per byte | CPU FP32 raw |
|---|---:|---:|---:|---:|
| pos-01 | -0.019393 | -0.021818 | -0.020854 | -2.616101 |
| pers-01 | +0.012271 | +0.003014 | -0.043166 | +2.996223 |

At `pers-01` the raw score favors the correct form in all three runs. Only the per-byte preference flips between BF16 and FP32 on CPU. At `pos-01` both rules favor the wrong form throughout.

### Reproduce the FP32 checks

Use the CPU versions in [config.json](config.json) and six threads. From the repository root, export the exact LF bytes of the [#9 input](https://github.com/Romanian-AI-Initiative/evaluation/pull/9) with Git Bash or another byte-preserving shell. The input SHA-256 is `1ac9f579274f56227d91d1febb1d49fbae8ff9af7b638e742b00707302ea6a4a`.

```sh
git fetch origin 38b1b219a0c71af22c77c3246b84fad24f87e3ef
git show 38b1b219a0c71af22c77c3246b84fad24f87e3ef:minimal_pairs/pairs.jsonl > pairs.jsonl
python -m diacritics.replay_fp32 pairs.jsonl
```

The [replay](../../replay_fp32.py) checks the input hash before loading Qwen. It uses the same prefix, tokenizer, checkpoint revision and eager attention as the CPU run. The checkpoint stays in BF16 storage. Hooks widen the embedding, each decoder layer, final norm and output head to FP32 just before use and restore BF16 storage afterwards. Activations stay in FP32 between stages. The script prints the environment and both margins and requires exact agreement with the saved token log probabilities. Other CPU kernels or versions can differ.

## Verify the saved scores offline

The ten [#2](https://github.com/Romanian-AI-Initiative/evaluation/issues/2) pairs were reviewed by two readers in both conditions. The [earlier controls](../acord/README.md) are separate. [scores.jsonl](scores.jsonl) records the token scores for each run, ID and condition. Run this from this directory with Python 3.10+ to verify the 80 BF16 and two FP32 records.

```python
from pathlib import Path
import json, math

rows = {}
for line in Path("scores.jsonl").read_text(encoding="utf-8").splitlines():
    row = json.loads(line)
    key = (row["run"], row["pair_id"], row["condition"])
    assert key not in rows
    a, b = row["correct"], row["incorrect"]
    for side in (a, b):
        assert len(side["logp"]) == side["tokens"]
        assert math.fsum(side["logp"]) == side["logp_sum"]
    x, y = a["logp_sum"], b["logp_sum"]
    assert x - y == row["margin"]
    assert x / a["bytes_utf8"] - y / b["bytes_utf8"] == row["margin_per_byte"]
    assert row["margin"] != 0 and row["margin_per_byte"] != 0
    rows[key] = (row["margin"] > 0, row["margin_per_byte"] > 0)

cpu = {(name.removeprefix("cpu-"), uid, cond): v for (name, uid, cond), v in rows.items() if name.startswith("cpu-bf16-")}
t4 = {(name.removeprefix("t4-"), uid, cond): v for (name, uid, cond), v in rows.items() if name.startswith("t4-bf16-")}
assert len(rows) == 82 and len(cpu) == 40 and cpu == t4
assert rows["cpu-fp32-qwen", "pos-01", "original"] == (False, False)
assert rows["cpu-fp32-qwen", "pers-01", "original"] == (True, False)
```
