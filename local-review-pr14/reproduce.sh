#!/bin/bash
set -euo pipefail

repo=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
out="$repo/local-review-pr14"
rev=d061b1aefb50751504dc56a40e3f209eac56e315
python=${PYTHON:-python3.12}
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
mkdir "$temp/baseline" "$temp/mutant"
git -C "$repo" archive "$rev" | tar -xf - -C "$temp/baseline"
cp -R "$temp/baseline/." "$temp/mutant/"
{
  printf 'revision=%s\n' "$rev"
  "$python" --version
  uname -sm
  printf "Command: %s -m unittest discover -s tests -p 'test_*.py' -v\n" "$python"
} > "$out/environment.txt"

"$python" - "$temp/mutant/scripts/ro_gsm8k.py" <<'PY'
from pathlib import Path
import sys

path = Path(sys.argv[1])
source = path.read_text()
original = '        return text.lower() if metric["ignore_case"] else text\n'
assert source.count(original) == 1
path.write_text(source.replace(original, '        text = text.replace(".", "")\n' + original, 1))
PY
diff_status=0
(cd "$temp"; diff -u baseline/scripts/ro_gsm8k.py mutant/scripts/ro_gsm8k.py) > "$out/mutation.diff" || diff_status=$?
test "$diff_status" -eq 1

for variant in baseline mutant; do
  status=0
  (cd "$temp/$variant"; "$python" -m unittest discover -s tests -p 'test_*.py' -v) \
    > "$out/$variant.log" 2>&1 || status=$?
  printf '%s\n' "$status" > "$out/$variant.exit"

  (cd "$temp/$variant"; PYTHONPATH=tests "$python" - <<'PY'
from test_ro_gsm8k_scoring import CASES, CONFIG, make_scorer
score = make_scorer(CONFIG)
for uid, reference, value in CASES:
    print(f"{uid}\t{reference}\t{value}\t{int(score(f'#### {value}', f'calcul\n#### {reference}'))}")
PY
  ) > "$out/$variant-nine.tsv"
done
test "$(cat "$out/baseline.exit")" -eq 0
test "$(cat "$out/mutant.exit")" -eq 1
"$python" - "$out" <<'PY'
from pathlib import Path
import sys

out = Path(sys.argv[1])
baseline = (out / "baseline.log").read_text()
mutant = (out / "mutant.log").read_text()
assert "Ran 26 tests" in baseline and baseline.rstrip().endswith("OK")
assert "Ran 26 tests" in mutant and mutant.rstrip().endswith("FAILED (failures=23)")
for variant, expected in (("baseline", "0"), ("mutant", "1")):
    rows = (out / f"{variant}-nine.tsv").read_text().splitlines()
    assert len(rows) == 9
    assert all(row.split("\t")[-1] == expected for row in rows)
print("Baseline: 26 passed. Mutant: 23 failures across 26 tests. Verified strict scores for all nine IDs.")
PY
