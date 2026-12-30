# G4 · Pilot protocol v0.2 for review

We are testing whether spelling or scoring changes which sentence a model prefers. Record criteria before the full run. This exploratory pilot checks the method and examples. Ten pairs cannot establish a general model ranking.

## 1. Control for a fixed form preference

Where possible, include mirrored contexts among the ten pairs. In this auxiliary agreement example, the correct answer changes columns.

| ID | A | B | Correct |
|---|---|---|---|
| aux-01 | Elevul a venit. | Elevul au venit. | A |
| aux-02 | Elevii a venit. | Elevii au venit. | B |

A model that always selects “a” scores 1/2 without tracking grammatical number. Keep a family ID and count families with both contexts correct and those where the same form wins twice. Neither sentence changes when diacritics are removed. Use these examples for stability checks only.

## 2. Prepare the pairs

- Retain the source text. Normalize to NFC and explicitly map ş/ţ to ș/ț, including uppercase forms. For the stripped condition, apply only the documented mappings for ă, â, î, ș and ț and their uppercase forms.
- A second reader verifies that the two sentences remain distinct and exactly one is acceptable in each condition. The deliberate collision “fată” and “față” → “fata” tests the filter.
- Before scoring, flag collisions, ambiguity, unchanged conditions and invalid cases. Retain the reason. Unchanged pairs measure stability and do not enter the diacritics estimate.
- Alternate the correct column. Score each sentence independently under identical settings. Preserve pair IDs through every transformation.

## 3. Scoring

The pilot uses Neurograf-6B-Instruct and Qwen2.5-7B-Instruct. Pin model and tokenizer revisions, framework and precision before running. Text likelihood on these instruction-tuned models measures neither instruction following nor performance of a future RAI base checkpoint.

Use teacher forcing with a valid fixed context for each model, such as a supported BOS token or a documented prefix. Check tokenization at the prefix boundary. Mask context, padding and special tokens. Predict the first text token from the context. Exclude EOS and chat formatting. Use evaluation mode without sampling. Record truncation and failures.

For text `x`, let `L(x)` be the sum of natural log probabilities of scored tokens and `B(x)` the UTF-8 byte length of exactly that text, excluding the prefix. Mean loss cannot substitute for the sum.

- Primary margin in nats — `m = L(correct) − L(incorrect)`.
- Secondary margin in nats/byte — `m_byte = L(correct)/B(correct) − L(incorrect)/B(incorrect)`. Normalize each sentence separately.
- Store individual token and byte counts and their differences, correct minus incorrect.
- Use unrounded values. Positive means correct, zero means tie and negative means incorrect. Review near-zero margins and record numerical precision.
- For each model, condition and rule, report wins divided by valid pairs, ties, mean margin, individual values and counts of excluded, failed and unrun cases. Ties remain in the denominator without counting as wins. Report N/A if no valid pairs remain.

## 4. Comparisons

| Question | Hold fixed | Vary | Report |
|---|---|---|---|
| Does scoring matter? | Model, pair, text and log probabilities | Sum vs per byte | IDs with preference flips or transitions involving ties |
| Do diacritics matter? | Model, ID and scoring rule | Text condition | Correct → incorrect, incorrect → correct, ties and margin changes |
| Is the implementation stable? | Text, model and settings | A/B order | Identity of the preferred sentence after reordering |

Ten pairs × two models × two conditions yield 40 planned records with repeated observations of ten pairs. Both rules reuse the same log probabilities. Estimate the diacritics effect only on IDs valid in both conditions where the text changed. Use the same eligible IDs for direct model comparisons. Report denominators and excluded IDs separately. A flip after normalization cannot establish that tokenization caused it.

## 5. Numeric scoring and G2

Keep one [shared record](ro-gsm8k.md) per ID with version, question, solution, reference, raw output, extracted value, numeric convention and verdict. Reference restricted material by access instructions. A period may have different meanings across numeric conventions.

Follow the [integrity protocol](data-integrity-protocol.md). Compare questions and solutions separately. A shared final answer alone is insufficient evidence of contamination. For each check record the method (exact, normalized or approximate), transformations, thresholds, fields, coverage and status. Distinguish an unrun check from zero matches. Verify implemented checks with synthetic controls. Real data require a separate audit.
