# Subject and auxiliary agreement

Both models preferred “Băiatul a plecat.” and “Băieții au plecat.” with and without diacritics. On each system all four margins fell under both scoring rules. Both examples test the same construction.

## Original → stripped

Each margin subtracts the incorrect score from the correct one. For normalized margins, divide each score by its own UTF-8 byte length first. Positive values favor the correct form.

| Environment | Model | ID | Margin (nats) | Margin (nats/byte) |
|---|---|---|---:|---:|
| Local CPU | neurograf | acord-01 | 17.6244 → 14.5058 | 0.7275 → 0.6043 |
| Local CPU | neurograf | acord-02 | 5.8122 → 1.1421 | 0.5186 → 0.3285 |
| Local CPU | qwen | acord-01 | 5.3733 → 4.4241 | 0.1749 → 0.0773 |
| Local CPU | qwen | acord-02 | 7.4884 → 2.8239 | 0.4865 → 0.3023 |
| Colab T4 | neurograf | acord-01 | 17.9160 → 14.9157 | 0.7418 → 0.6264 |
| Colab T4 | neurograf | acord-02 | 5.6614 → 1.3888 | 0.5112 → 0.3440 |
| Colab T4 | qwen | acord-01 | 5.0813 → 4.2468 | 0.1593 → 0.0665 |
| Colab T4 | qwen | acord-02 | 8.2692 → 2.8121 | 0.5269 → 0.3007 |

## Reproduce

The two [pairs](input.jsonl) come from [PR #9](https://github.com/Romanian-AI-Initiative/evaluation/pull/9). We checked sentences and labels against `e55b5f7`. The file records provenance and links to the second reading.

The [CPU](cpu/report.md) and [Colab T4](t4/report.md) reports have companion JSON files with settings and token log probabilities. Input bytes, revisions and token IDs matched across environments. Qwen kept its embedding on CPU on T4. Compare margins within each run.

From the repository root, choose new output filenames.

```sh
python -m diacritics.report diacritics/results/acord/cpu/neurograf.json diacritics/results/acord/cpu/qwen.json -o acord-cpu.md
python -m diacritics.report diacritics/results/acord/t4/neurograf.json diacritics/results/acord/t4/qwen.json -o acord-t4.md
```
