# Romanian diacritics and agreement (G4 #4)

We score each sentence independently, once in its original spelling and once without Romanian diacritics. On the [ten reviewed pairs](results/pilot10/README.md), removing diacritics reduced raw correct choices from 7 to 5 for Neurograf and from 9 to 6 for Qwen in BF16. Qwen retained 7 correct choices per byte, but two preferences reversed in opposite directions. These five families are a small methodological pilot.

## Reproduce the pilot

Run from the repository root with Python 3.10+. The tests and report generator work without model downloads. The reporter rebuilds each valid score from the stored token log probabilities, checks text alignment, token and UTF-8 byte counts, sums, margins and preferences, and stops on a mismatch. This catches an edited preference even if the margin has kept its original sign.

```sh
python -m unittest discover -s tests -v
python -m diacritics.pilot diacritics/protocol.jsonl private/plan.json --model qwen --prepare
python -m diacritics.report diacritics/results/neurograf.json diacritics/results/qwen.json -o protocol.md
python -m diacritics.report diacritics/results/tech-neurograf.json diacritics/results/tech-qwen.json -o tech.md
```

For inference, install PyTorch and the [pinned packages](requirements.txt). See the run JSON for the exact versions. Both checkpoints together need about 40 GB of cache. The Windows process used over 23 GB of RAM during loading. Run models sequentially, use fresh output paths and add `--device cuda` for GPU inference. Check one pair before running the full input.

```sh
python -m diacritics.pilot diacritics/protocol.jsonl private/first-qwen.json --model qwen --only aux-01
python -m diacritics.pilot diacritics/protocol.jsonl private/first-neurograf.json --model neurograf --only aux-01
python -m diacritics.pilot diacritics/protocol.jsonl private/qwen.json --model qwen
python -m diacritics.pilot diacritics/protocol.jsonl private/neurograf.json --model neurograf
python -m diacritics.report private/qwen.json private/neurograf.json -o private/report.md
```

Use [tech.jsonl](results/tech.jsonl) for the synthetic check. For the ten-pair run use the [versioned input and FP32 instructions](results/pilot10/README.md). Each full model run produces 20 rows, including failed, unrun and excluded cases. Save private data under the ignored `private/` directory.

## Inputs and scoring

The [protocol examples](protocol.jsonl) use one JSON object per line. Each pair has a unique `id`, a mirror `family`, sentences `a` and `b`, a `correct` label, and separate second-reader decisions in `review.original` and `review.stripped`. Keep the competing forms in the same columns across a family and alternate the correct label. Record the source and justification. Use `valid` only for a unique answer. Include a reason for `pending`, `invalid` or `ambiguous`. Pending rows remain unrun. The label may be null when both conditions are excluded.

The input hash covers the raw file. We apply NFC and map Romanian cedillas to comma-below letters. The second pass maps only ăâîșț to aaist and their uppercase equivalents. Spaces and punctuation remain in place. Identical alternatives are excluded before inference.

We prepend a fixed token without chat formatting, `<|bos|>` for Neurograf and `<|endoftext|>` for Qwen. We check the prefix boundary and exact decoding, reject embedded special tokens and enforce the context limit. The prefix predicts the first token. We discard the final logit, compute log-softmax in FP32 and sum with `math.fsum`.

Both rules subtract the incorrect score from the correct one. For the per-byte rule we divide each score by its own UTF-8 byte count before subtracting. Decisions use unrounded margins. Ties stay in the denominator and transitions through zero are counted separately. The [synthetic scoring fixture](../examples/pair-result.json) gives +0.2 nats and −0.025 nats/byte.

Only changed pairs valid in both conditions enter the diacritics comparison. Cross-model comparisons use their intersection and return N/A for an empty set. Unchanged controls measure repeatability.

## Earlier checks

- [Two agreement pairs](results/acord/README.md). Both models chose the correct auxiliary in both conditions. All four margins fell on each system under both rules.
- [Protocol](results/protocol.md). Both models preferred “Elevul a venit.” and “Elevii au venit.” The same inputs repeated exactly. “fată” and “față” collapse to “fata”. No changed pair is eligible.
- [Synthetic control](results/tech.md). For “Fetita a venit.” versus “Fetita au venit.” Qwen assigns −41.887 and −43.041 nats over 15 and 16 bytes. The raw margin is +1.154 nats and the normalized margin is −0.1024 nats/byte. Neurograf favors “a” under both rules.
- [Token contributions and A/B reversal](results/audit.md). All 142 log probabilities matched after reversing the order.
