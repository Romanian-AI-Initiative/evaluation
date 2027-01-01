# Independent review of evaluation PR #14

[PR #14](https://github.com/Romanian-AI-Initiative/evaluation/pull/14) · [Issue #5](https://github.com/Romanian-AI-Initiative/evaluation/issues/5)

Reviewed head `d061b1aefb50751504dc56a40e3f209eac56e315`, verified against GitHub and the local checkout. Python 3.12.12 on Darwin arm64. Both runs used the repository's offline CI discovery command with Python 3.12.

| Run | Tests | Result | Exit |
| --- | ---: | --- | ---: |
| Baseline | 26 | All passed | 0 |
| Strict-parser mutation | 26 | 23 assertion failures across four test methods, zero errors | 1 |

The isolated mutation adds `text.replace(".", "")` after the configured substitutions in the strict scorer. It leaves extraction and the separate numeric diagnostic intact. The clean and mutated runs both use temporary exports of the same commit, with the single changed line in the mutated copy.

The baseline strict scorer rejected ungrouped predictions for all nine reported IDs. The mutant accepted all nine. For ID 249, for example, the mutant scores `#### 5600` against `5.600` as a match. The regression tests caught both ungrouped and comma-grouped predictions on all nine IDs, producing 18 of the 23 failures. The other failures came from the reverse grouping case, malformed grouping and three shared numeric controls. The baseline also passed the unit tests for ambiguity, malformed grouping and mixed conventions.

**Finding.** The current PR head catches the internal-period regression described in issue #5. No test patch is needed for this specific mutation. The review covers the offline suite and its pinned fixtures. It does not rerun the full benchmark dataset or the upstream evaluation harness.

## Reproduce

From the repository root, fetch the PR revision if it is missing, then run the review script.

```sh
git fetch origin d061b1aefb50751504dc56a40e3f209eac56e315
bash local-review-pr14/reproduce.sh
```

The [script](reproduce.sh) checks the expected exit statuses, test counts and strict scores. It writes the raw logs, exit codes, mutation diff and two score TSVs alongside this report. Each TSV contains the item ID, reference, ungrouped prediction and strict score. The temporary source copies are removed when the script exits.
