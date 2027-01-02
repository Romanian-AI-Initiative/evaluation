# Sprint 01 · 29 December 2026 – 4 January 2027

**Lead — Lucian Blidar** · [GitHub issues](https://github.com/Romanian-AI-Initiative/evaluation/issues) track current status.

Share one complete input and output on 30 December. Check independent reproduction on 3 January. On 4 January, present the evidence, limitations and outstanding work. Reviewers below are proposed.

## [#1 · RAI Evaluation Framework v0.1](https://github.com/Romanian-AI-Initiative/evaluation/issues/1)

**Lucian Blidar** · Review by Alexandra and Mihai

- Document the research question, benchmark selection, metrics and inclusion rules. Distinguish base and instruction-tuned evaluations.
- Agree on the output format with Alexandra and Robert before the full run. Verify that scoring includes the first text token.
- Consolidate results, limitations and recommendations for the next sprint.

## [#2 · Romanian minimal pairs](https://github.com/Romanian-AI-Initiative/evaluation/issues/2)

**Alexandra Moldovan** · Review by Lucian, with linguistic support from G6 if available

- Share one complete example with Robert, then deliver ten original pairs with IDs, phenomena, labels and rationales. Have a second reader check both conditions.
- Report summed log probabilities, raw and per-byte margins, lengths and preferences. Reversing the subtraction must negate the margin. Swapping columns with their labels must preserve the verdict. Identical texts must tie.
- Include the scoring script, command and source or licence for the examples.

## [#3 · G2–G4 data integrity](https://github.com/Romanian-AI-Initiative/evaluation/issues/3)

**Mihai-Adrian Mateescu** · Robert maps fields and Lucian reviews interpretation.

- Use the [protocol](data-integrity-protocol.md) and [field mapping](ro-gsm8k.md) to record split versions and check the pinned G2 implementation.
- Distinguish exact, normalized and approximate checks. Report thresholds, coverage, manual review cases and checks that have not run.
- Demonstrate a known overlap and a shared-answer negative control on synthetic data. Report findings and limitations. Reuse the G2 toolkit.

## [#4 · Diacritics and tokenization](https://github.com/Romanian-AI-Initiative/evaluation/issues/4)

**Robert Vind-Gardoș** · Review by Alexandra

- Confirm model revisions and access to token log probabilities. Use the same pipeline for both conditions within each model.
- Start with one pair, then cover ten IDs, two models and two conditions. Record invalid, failed and unrun combinations separately.
- Provide results by ID, a matched comparison and a reproduction command. Report actual coverage and precision-sensitive cases.

## [#5 · Numeric scoring regression tests](https://github.com/Romanian-AI-Initiative/evaluation/issues/5)

**Vlad Udrescu** · Robert maintains the [nine cases](ro-gsm8k.md) shared with Mihai.

- Record source ID, evaluator revision, raw output, extraction, reference, observed score and expected score.
- Locate discrepancies in extraction, numeric interpretation or comparison. Distinguish reproduced, ambiguous and unreproduced cases.
- Automate verified cases with a negative control and a reproduction command. Preserve original scores alongside numeric diagnostics.

## [#12 · Safety, robustness and adversarial evaluation](https://github.com/Romanian-AI-Initiative/evaluation/issues/12)

**Ciprian Florea** · Review by Lucian · [Issue #12](https://github.com/Romanian-AI-Initiative/evaluation/issues/12)

- Audit the reported 42-probe refusal baseline. Add regression cases for false task credit, marker handling, mismatched rubrics and missing seeds.
- On matched clean and attacked examples, report per-seed coverage, security, utility, secure task completion, refusal and utility loss. Include an offline reproduction command.
- Separate model-only results from G5 guardrail evaluation. Use synthetic controls and authorized saved outputs for this sprint.
