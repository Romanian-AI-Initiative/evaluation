# RAI · G4 · Evaluation & Benchmarking

**Sprint 01 · 4 January 2027 · G4 lead — Lucian Blidar**

How often does a model change its preferred sentence when we remove Romanian diacritics or change the scoring rule? Our first pilot uses ten minimal pairs to check the evaluation method. We also investigate numeric scoring, train–test overlap and whether a model completes a legitimate task under attack.

## Start here

- [Sprint plan](docs/sprint-01.md) lists owners, deliverables and review dates.
- [Pilot protocol](docs/protocol.md) defines the comparisons, metrics and exclusions for the minimal pairs. See the [sample result](examples/pair-result.json) and [controls](examples/controls.jsonl). Files in `examples/` are synthetic.
- [Numeric scoring in ro_gsm8k](docs/ro-gsm8k.md) documents nine regression cases and the fields used for integrity checks.
- [G2–G4 data integrity protocol](docs/data-integrity-protocol.md) describes how to investigate overlap and report coverage.
- [Safety pilot proposal](https://github.com/Romanian-AI-Initiative/evaluation/pull/7) separates security from task utility.
- [Contributing](CONTRIBUTING.md) covers the review process, language convention and evidence required for experiments.

## Run the local checks

From the repository root, run the following command with Python 3.10 or later.

```sh
python -m unittest discover -s tests -v
```

The [numeric audit](docs/ro-gsm8k.md#reproduction) has separate installation and download instructions.

## 4 January review

Bring an independently reproduced example, per-pair results, a numeric regression case, a synthetic G2 demonstration and the safety controls. Report missing work and limitations separately. Lucian will consolidate the decisions in RAI Evaluation Framework v0.1.

## References

- [BLiMP](https://aclanthology.org/2020.tacl-1.25/) — minimal pair evaluation.
- [Ueda et al. (2024)](https://aclanthology.org/2024.lrec-main.1410/) — token length effects.
- [SFT Dataset Quality Toolkit](https://github.com/Romanian-AI-Initiative/sft-quality-toolkit) — G2 implementation. Check the pinned version and supported operations before integration.
