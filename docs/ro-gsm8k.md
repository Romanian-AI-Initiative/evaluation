# ro_gsm8k · Nine numeric scoring cases

For test ID 249, the evaluator correctly extracts `5600` from `#### 5600`. The Romanian reference reads `5.600`. Exact matching preserves the internal period and rejects the answer. The English source confirms the integer `5,600`. All nine IDs below show the same discrepancy.

## Why the two formats produce 9 and 122 rejections

For each problem we formatted the same value four ways and added one incorrect control. Each prediction starts with `#### `. We constructed these predictions from references. The impact on model scores depends on the outputs a model generates.

| Format | ID 249 | Accepted | Rejected |
|---|---|---:|---:|
| Original RO reference | `5.600` | 1,319 | 0 |
| Ungrouped digits | `5600` | 1,310 | **9** |
| Comma grouping | `5,600` | 1,310 | 9 |
| Period grouping | `5.600` | 1,197 | **122** |
| Value plus one | `5601` | 0 | 1,319 |

Of the 122 references that failed with period grouping, 117 use ungrouped digits and five use commas. For example, ID 2 has reference `70000` and the evaluator rejects `#### 70.000`. It accepts period grouping for all nine IDs below.

## Scoring and regression controls

Each ID identifies a test record. RO shows the end of `answer` and EN shows the corresponding final answer at the same zero-based position in the original file. Observed scores use `strict-match`. Expected numeric scores use the integer convention verified for each case. Both methods must score the final column zero.

| Test ID | RO | Constructed output | Extracted | EN | Observed | Expected numeric | Incorrect control |
|---:|---|---|---|---|---:|---:|---|
| 230 | `276.000` | `#### 276000` | `276000` | `276,000` | 0 | 1 | `#### 276001` |
| 249 | `5.600` | `#### 5600` | `5600` | `5,600` | 0 | 1 | `#### 5601` |
| 505 | `1.600` | `#### 1600` | `1600` | `1,600` | 0 | 1 | `#### 1601` |
| 610 | `65.960` | `#### 65960` | `65960` | `65,960` | 0 | 1 | `#### 65961` |
| 611 | `1.450.000` | `#### 1450000` | `1450000` | `1,450,000` | 0 | 1 | `#### 1450001` |
| 640 | `43.500` | `#### 43500` | `43500` | `43,500` | 0 | 1 | `#### 43501` |
| 829 | `14.000` | `#### 14000` | `14000` | `14,000` | 0 | 1 | `#### 14001` |
| 997 | `6.600` | `#### 6600` | `6600` | `6,600` | 0 | 1 | `#### 6601` |
| 1206 | `40.000` | `#### 40000` | `40000` | `40,000` | 0 | 1 | `#### 40001` |

In [configuration 1.0](https://github.com/OpenLLM-Ro/lm-evaluation-harness/blob/6bc56cfac6d8dcbdd7ab8b14a28d7175284cb1f1/lm_eval/tasks/romanian_bench/ro_gsm8k/_ro_gsm8k.yaml), the [regex filter](https://github.com/OpenLLM-Ro/lm-evaluation-harness/blob/6bc56cfac6d8dcbdd7ab8b14a28d7175284cb1f1/lm_eval/filters/extraction.py) extracts the number and [take_first](https://github.com/OpenLLM-Ro/lm-evaluation-harness/blob/6bc56cfac6d8dcbdd7ab8b14a28d7175284cb1f1/lm_eval/filters/selection.py) selects the first response. The [exact_match metric](https://github.com/OpenLLM-Ro/lm-evaluation-harness/blob/6bc56cfac6d8dcbdd7ab8b14a28d7175284cb1f1/lm_eval/api/metrics.py) removes commas and a trailing period but keeps internal periods. All nine discrepancies arise during comparison.

Keep the original score. For these nine cases, compare integers separately after checking thousands grouping and the English source value. Accept ungrouped digits as well. Refer ambiguous periods for manual review. See the [integer, decimal and unknown-convention controls](../examples/controls.jsonl).

## Numeric diagnostic rules

`numeric_verdict` in the [script](../scripts/ro_gsm8k.py) compares the extracted value with the reference and returns `equal`, `different` or `review`. It runs beside the strict score and never changes it.

| Rule | Reading of `5.600` | Use |
|---|---|---|
| `integer_dot_groups_thousands` | 5600 | The integer is confirmed by the EN source, as for the nine IDs |
| `dot_is_decimal` | 5.6 | The source uses a decimal period |
| `unspecified` | Either | Returns a verdict only if both readings agree, otherwise `review` |

- Accept ungrouped digits, or a first group of one to three digits without a leading zero followed by groups of exactly three.
- Use one thousands separator per number. Reject wrong grouping such as `12.34.567` and mixed separators such as `1.234,567.890`.
- Commas group thousands under every rule, as in the evaluator, which removes them. Decimal commas such as `5,6` are not supported and count as malformed.
- Ignore periods and commas after the last digit. A malformed prediction is `different`. A malformed reference is `review`.

The [regression tests](../tests/test_ro_gsm8k_scoring.py) cover the nine IDs, their incorrect controls and these rules offline, without PyYAML or dataset downloads.

```sh
python -m unittest discover -s tests -p "test_ro_gsm8k*.py" -v
```

## Train and test fields for G2

We checked the structure of all 7,473 [train](https://huggingface.co/datasets/OpenLLM-Ro/ro_gsm8k/blob/0e764eeab70a865dac5fc0aefeb84dbaf27de7df/train-00000-of-00001_ro.json) records and 1,319 [test](https://huggingface.co/datasets/OpenLLM-Ro/ro_gsm8k/blob/0e764eeab70a865dac5fc0aefeb84dbaf27de7df/test-00000-of-00001_ro.json) records at the same revision. The evaluator also uses `train` for few-shot examples. Retrieve the question and solution for each case by its `id` in the test file.

| Field | Use |
|---|---|
| `id` (integer) | Combine with revision and split to form the key. IDs restart at 0 in each split. |
| `question` (text) | Compare full questions separately before prompt formatting. |
| `answer` (text) | Preserve the original. Compare the solution preceding the final marker separately and retain the final value for diagnosis. |

In `train`, **2,627** answers use `### ` on the last line and **4,846** use `#### `. In `test`, all **1,319** use `#### `. Split at the last line starting with exactly three or four `#` characters followed by a space. Preserve the marker. Keep the configured prediction filter unchanged.

This check covers field structure only. Exact, normalized and approximate comparisons between train and test remain pending. Different questions can share a numeric answer. Retain both IDs and the matching fields for manual review.

## Reproduction

Run the [verification script](../scripts/ro_gsm8k.py) from the repository root with Python 3.10+ and internet access. It downloads the pinned evaluator configuration, Romanian train and test files and English test file. It checks each SHA-256 digest before calculation.

```sh
python -m pip install PyYAML==6.0.3
python scripts/ro_gsm8k.py
```

**The `reference` variant preserves the exact text after the final Romanian marker.** The English integer cannot tell us whether the translation used periods, commas or ungrouped digits. Align each RO test `id` to the zero-based position in the [English original](https://github.com/openai/grade-school-math/blob/3101c7d5072418e28b9008a6636bde82a006892c/grade_school_math/data/test.jsonl). Verify the integer and use it to construct only the other four variants.

The script applies the pinned rules to one constructed prediction per case and variant. Before scoring, it counts markers on the last line of `answer` in both Romanian files. It also lists the nine IDs rejected without separators.

```text
train: ###=2627, ####=4846, total=7473
test: ###=0, ####=1319, total=1319
```

Expected totals after the ID table

```text
reference: 1319/1319
digits: 1310/1319
commas: 1310/1319
dots: 1197/1319
wrong_by_one: 0/1319
```

For ID 249, compare `#### 5600`, `#### 5,600`, `#### 5.600` and `#### 5601` against the full Romanian answer. Expected strict scores are `0, 0, 1, 0`. The separate numeric diagnostic gives `1, 1, 1, 0` under the confirmed integer convention.
