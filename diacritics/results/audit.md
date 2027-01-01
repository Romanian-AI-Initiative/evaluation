# Token contributions and A/B order

## Token scores for tech-01

In the [synthetic control](tech.jsonl), Qwen favors “a” when predicting the auxiliary in both spellings. The raw margin drops from +5.587 to +1.154 nats when diacritics are removed. The continuation “venit.” accounts for about 93% of that drop. The period alone accounts for 2.961 of the 4.433 lost nats.

Each cell gives the token log probability in the correct context minus the corresponding value in the incorrect context. The shared subject contributes zero before normalization. We keep the final period and round only after summing.

| Model | Subject | a / au | venit | Period | Total (nats) | Total per byte |
|---|---|---:|---:|---:|---:|---:|
| [Qwen](tech-qwen.json) | Fetița | +3.969 | −1.230 | +2.848 | +5.587 | +0.1721 |
| Qwen | Fetita | +3.641 | −2.373 | −0.113 | +1.154 | −0.1024 |
| [Neurograf](tech-neurograf.json) | Fetița | +15.328 | −0.243 | −2.429 | +12.656 | +0.4406 |
| Neurograf | Fetita | +12.797 | +1.999 | −2.857 | +11.939 | +0.4140 |

Qwen splits “ venit” into `␠ven` and `it`. Neurograf uses one token. The symbol ␠ marks a space. Each score uses its own context. Even when “it” follows the same fragment, the model has seen different auxiliaries.

| Qwen token | Original (nats) | Stripped (nats) | Change |
|---|---:|---:|---:|
| ␠a / ␠au | +3.96875 | +3.64062 | −0.32813 |
| ␠ven | −1.23022 | −1.89846 | −0.66823 |
| it | +0.00003 | −0.47477 | −0.47480 |
| . | +2.84812 | −0.11328 | −2.96140 |

### Why byte normalization reverses the preference

Qwen assigns seven tokens to each stripped sentence. “Fetita a venit.” has 15 bytes and “Fetita au venit.” has 16. Divide each log probability by the byte length of its full sentence before subtracting the corresponding scores.

| Segment | Margin contribution (nats/byte) |
|---|---:|
| Fetita | −0.09824 |
| a / au | +0.21096 |
| venit | −0.18325 |
| . | −0.03186 |
| **Total** | **−0.10240** |

The common prefix “Fetita” scores about −23.5782 in both alternatives. After normalization it contributes −23.5782 × (1/15 − 1/16). Together with the continuation, this outweighs the advantage of the correct auxiliary. This example was constructed to check the method. See the [ten-pair results](pilot10/README.md) for observed flips.

### Auxiliary choice and the final period

We compared the log probabilities of `␠a` and `␠au` after the same subject and checked that the prefix had identical token IDs and scores. We also rescored through the last token of “venit”. Each period is a separate token. Removing it subtracts its score and one byte from each alternative.

| Model | Subject | “a” minus “au” alone (nats) | Sentence without period (nats) | Without period (nats/byte) |
|---|---|---:|---:|---:|
| Qwen | Fetița | +3.969 | +2.739 | +0.0236 |
| Qwen | Fetita | +3.641 | +1.267 | −0.0866 |
| Neurograf | Fetița | +15.328 | +15.085 | +0.6610 |
| Neurograf | Fetita | +12.797 | +14.796 | +0.6798 |

Both models prefer “a” directly after the subject. For Qwen with “Fetita”, the normalized score favors “au” even before the period. Including it moves the margin from −0.0866 to −0.1024 nats/byte. All calculations use the archived scores.

## Reverse-order run

We exchanged A and B, moved the label with the correct sentence and repeated inference with the same configuration and source file. We matched results by ID, condition and text at the saved precision.

| Model | [Protocol](protocol.md) | [Synthetic control](tech.md) | Reproduced exclusions | Preference changes after reversal |
|---|---:|---:|---:|---:|
| Qwen | [4/4](swapped/qwen.json) | [2/2](swapped/tech-qwen.json) | 2/2 | 0/6 under each rule |
| Neurograf | [4/4](swapped/neurograf.json) | [2/2](swapped/tech-neurograf.json) | 2/2 | 0/6 under each rule |

Across 12 valid comparisons (3 pairs × 2 models × 2 conditions), all 142 token log probabilities matched exactly. Token IDs, margins and preferences were also identical. Each model excluded the same lexical pair in both conditions. Two unchanged controls ran twice each. Qwen still preferred the stripped “au” only after normalization when it moved from B to A.

Each sentence is scored independently. This tests call order, labels and score alignment. Measuring position effects when both alternatives share a prompt requires a different experiment.

## Reproduce

From the repository root with the [pilot dependencies](../requirements.txt), run the audit to check archived runs and print individual scores including the subject tokens. It loads only the pinned tokenizers. With both cached, set `HF_HUB_OFFLINE=1`.

```sh
python -m diacritics.audit diacritics/results
```

To rerun inference in reverse order, use a fresh output directory. The `input_sha256` field identifies the input before reversal and `swap` records the transformation.

```sh
python -m diacritics.pilot diacritics/protocol.jsonl private/swapped/qwen.json --model qwen --swap
python -m diacritics.pilot diacritics/results/tech.jsonl private/swapped/tech-qwen.json --model qwen --swap
python -m diacritics.pilot diacritics/protocol.jsonl private/swapped/neurograf.json --model neurograf --swap
python -m diacritics.pilot diacritics/results/tech.jsonl private/swapped/tech-neurograf.json --model neurograf --swap
python -m diacritics.audit diacritics/results --swapped private/swapped
```

For exact comparison use the same BF16 CPU configuration and revisions. On another system, generate a fresh baseline in the original order first.
