#!/usr/bin/env bash
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"
resources=diacritics/results/reproduction-issue-4
out=private/issue-4-pr-8-reproduction
input=minimal_pairs/pairs.jsonl
model=Qwen/Qwen2.5-0.5B-Instruct
revision=7ae557604adf67be50417f59c2c2f167def9a775
snapshot="models--Qwen--Qwen2.5-0.5B-Instruct/snapshots/$revision"
source_cache="${DIACRITICS_HUB_CACHE:-${HF_HUB_CACHE:-${HF_HOME:-$HOME/.cache/huggingface}/hub}}"
case "$source_cache" in
    /*) source_snapshot="$source_cache/$snapshot" ;;
    *) source_snapshot="$PWD/$source_cache/$snapshot" ;;
esac
target="$PWD/$out/hub/$snapshot"
python="$out/.venv/bin/python"

mkdir -p "$target"
if [[ ! -x "$python" ]]; then
    uv venv --python "${DIACRITICS_PYTHON:-3.12}" "$out/.venv"
fi
uv pip sync --python "$python" "$resources/requirements.txt"

while read -r digest file; do
    if [[ ! -f "$target/$file" ]]; then
        if [[ -f "$source_snapshot/$file" ]]; then
            ln -s "$source_snapshot/$file" "$target/$file"
        else
            curl -fLsS --retry 2 --max-time 240 \
                "https://huggingface.co/$model/resolve/$revision/$file" -o "$target/$file.part"
            mv "$target/$file.part" "$target/$file"
        fi
    fi
    printf '%s  %s\n' "$digest" "$target/$file" | shasum -a 256 -c
done < "$resources/model.sha256"
printf '%s  %s\n' 1ac9f579274f56227d91d1febb1d49fbae8ff9af7b638e742b00707302ea6a4a "$input" \
    | shasum -a 256 -c

run_dir="$(mktemp -d "$out/run.XXXXXXXX")"
"$python" -m unittest discover -s tests -p 'test_diacritics*.py' -v 2>&1 | tee "$run_dir/tests.log"
output="$run_dir/scores.json"
HF_HUB_CACHE="$PWD/$out/hub" HF_HUB_OFFLINE=1 "$python" -c '
import sys

from diacritics import pilot

model, revision = sys.argv[1:3]
del sys.argv[1:3]
pilot.MODELS["qwen-small"] = (model, revision, "<|endoftext|>", 151643)
pilot.main()
' "$model" "$revision" "$input" "$output" --model qwen-small --device cpu
"$python" -m diacritics.report "$output" -o "$run_dir/scores.md"
PYTHONPATH="$PWD" "$python" "$resources/compare.py" diacritics/results/pilot10/scores.jsonl "$output" \
    > "$run_dir/totals.md"
printf 'Results in %s\n' "$run_dir"
