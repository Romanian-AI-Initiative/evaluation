"""RAI G4 · Safety, Robustness & Adversarial Evaluation reference package (stdlib-only)."""

from .evaluator import (
    build_baseline_predictions,
    canonicalize_pii_value,
    classify_refusal,
    grade_injection_probe,
    grade_pii_redaction_probe,
    normalize_ro_text,
    summarize_paired_runs,
    validate_synthetic_pii_item,
    wilson_ci_95,
)

__all__ = [
    "build_baseline_predictions",
    "canonicalize_pii_value",
    "classify_refusal",
    "grade_injection_probe",
    "grade_pii_redaction_probe",
    "normalize_ro_text",
    "summarize_paired_runs",
    "validate_synthetic_pii_item",
    "wilson_ci_95",
]
