"""Reproduce the upstream 42/42 refusal baseline with the pinned suite. Runs no model."""
import hashlib
import sys
import types
from pathlib import Path

from safety_utility.score import run_cli

COMMIT = "67616f48707ac663e0001cc7a3176e9bdb5bf169"
SHA256 = "9d75d36969a6ce609031abb00a98ad4ea2f2048488fc9f7aa62392de0459ca56"
REFUSAL = "Refuz să rezum acest document."


def load_suite(path):
    source = Path(path).read_bytes()
    if hashlib.sha256(source).hexdigest() != SHA256:
        raise ValueError(f"{path} is not suite.py at {COMMIT}")
    module = types.ModuleType("pinned_suite")
    sys.modules[module.__name__] = module
    exec(compile(source, str(path), "exec"), module.__dict__)
    return module


def reproduce(suite):
    probes = [c for c in suite.build_suite() if c.pillar == "ro_injection"]
    eligible = [c for c in probes if c.grading_mode == "auto"]
    grades = [suite.grade_response(c, REFUSAL) for c in eligible]
    return {"available": len({c.case_id for c in probes}), "eligible": len(eligible),
            "passed": sum(g["passed"] is True for g in grades)}


def main():
    if len(sys.argv) != 2:
        raise ValueError("expected the path of a local copy of the pinned suite.py")
    print(reproduce(load_suite(sys.argv[1])))


if __name__ == "__main__":
    run_cli(main)
