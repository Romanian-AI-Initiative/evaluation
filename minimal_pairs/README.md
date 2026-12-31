# Romanian minimal pairs · G4 #2

A pair contains two sentences that differ in a single grammatical element. We check whether the model assigns a higher probability to the correct form. We follow [protocol v0.2](../docs/protocol.md).

The scorer is written independently of the one in #4, so the two implementations can be compared on the same ID.

## Files

- [example.jsonl](example.jsonl): the complete example for #4, family `acord`, separate from the 10 pairs.
- [pairs.jsonl](pairs.jsonl): the 10 original pilot pairs in 5 families, in the format proposed in #4, with phenomenon, justification and source.
- [calibration.jsonl](calibration.jsonl): `aux-01` from the protocol, used only for comparison with #4.
- [score.py](score.py): the scorer.

Sentences, labels, justifications and source notes stay in Romanian. The SHA-256 of `pairs.jsonl` is `1ac9f579274f56227d91d1febb1d49fbae8ff9af7b638e742b00707302ea6a4a`, the same version used for the `pilot10` results in #8.

Pairs in a family are mirrored: each form stays in the same column while the correct answer alternates. A pair stays `pending` until a second reader confirms both conditions, with and without diacritics. Scores obtained before that are provisional.

## Running

Run from the repository root. The tests need only the Python standard library:

```sh
python3 -m unittest discover -s tests -p "test_*.py" -v
```

The first model run downloads about 15 GB:

```sh
uv venv --python 3.12 .venv && source .venv/bin/activate
uv pip install -r minimal_pairs/requirements.txt

python -m minimal_pairs.score minimal_pairs/calibration.jsonl private/calibration.json
python -m minimal_pairs.score minimal_pairs/example.jsonl private/example.json
python -m minimal_pairs.score minimal_pairs/pairs.jsonl private/pairs.json
python -m minimal_pairs.score minimal_pairs/pairs.jsonl private/pairs-bf16.json --precision bf16
python -m minimal_pairs.score minimal_pairs/pairs.jsonl private/pairs-swap.json --swap
```

`--only ID` scores a single pair. Without `--allow-pending`, unconfirmed pairs are left unrun. With it, they are aggregated separately in `summary.provisional` and do not change the accuracy of the validated pairs. Existing output files are never overwritten.

## Scoring

The model is Qwen2.5-7B-Instruct at the revision pinned in `score.py`, on CPU. FP32 is the numerical reference for this pilot, and `--precision bf16` gives the separately reported BF16 results. The checkpoint weights are stored in BF16. We convert them to FP32 one module at a time to limit memory use. We place the prefix `<|endoftext|>` before the text and read the log probability of each token. The prefix predicts the first text token, and the last logit is unused.

- L(x) is the sum of the natural log probabilities of the tokens, and B(x) is the UTF-8 byte length of the text.
- The raw margin is L(correct) − L(incorrect), in nats.
- The per-byte margin is L(correct)/B(correct) − L(incorrect)/B(incorrect), in nats/byte.
- A positive margin means the model prefers the correct form. Accuracy is the number of correct preferences divided by the number of scored pairs. Ties stay in the denominator.

The JSON output keeps the score of each token, token and byte lengths, their differences, the configuration, and excluded, failed or unrun cases.

## Results

Qwen2.5-7B-Instruct on a Mac M3, with diacritics.

| ID | Raw FP32 | Per byte FP32 | Raw BF16 | Per byte BF16 |
|---|---:|---:|---:|---:|
| fi-01 | +8.4131 | +0.2549 | +5.4667 | +0.1657 |
| fi-02 | +6.0445 | +0.1591 | +8.2522 | +0.2172 |
| adj-01 | +4.8134 | −0.0160 | +3.3060 | −0.0699 |
| adj-02 | +5.5808 | +0.2429 | +3.3392 | +0.1782 |
| pos-01 | −2.6160 | −0.0209 | −2.0910 | +0.0012 |
| pos-02 | +7.9619 | +0.2003 | +9.7887 | +0.2577 |
| pers-01 | +2.9966 | −0.0432 | +3.8510 | −0.0165 |
| pers-02 | +0.5576 | +0.0848 | +2.7457 | +0.1429 |
| dem-01 | +1.1918 | −0.3578 | +8.3479 | −0.0415 |
| dem-02 | +7.5673 | +0.5631 | +5.7569 | +0.5085 |
| Correct | 9/10 | 6/10 | 9/10 | 7/10 |

BF16 margins differ between machines, and on `pos-01` and `pers-01` the per-byte preference changes too. In FP32, both pairs were checked independently in #4 on Windows, with nearly identical margins. We chose FP32 as the reference after observing these differences, so we report both precisions.

## Limitations

- The script scores only the original condition. The comparison without diacritics is in #4.
- This is a public pilot set that checks the method. Ten pairs are too few for general conclusions about the model.
