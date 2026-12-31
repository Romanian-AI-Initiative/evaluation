# Contributing to G4

## Language

Use English for documentation, reports, code comments, docstrings, test descriptions, commit titles, issues and pull requests. Discussions can be in Romanian. Record technical decisions in English on GitHub.

Keep Romanian prompts, benchmark items, expected responses, model outputs, quoted source text and data labels in their original form. Preserve spelling, diacritics, separators and whitespace where they affect the evaluation. If readers need a translation, add it outside the scored text.

## From issue to merge

1. Check for an existing issue. For new work, name the question, owner, deliverable and verification method. A small correction can go straight to a pull request.
2. Create a short branch such as `eval/minimal-pairs` or `test/ro-gsm8k`. Use a fork if you lack write access.
3. Keep each PR focused on one change. Link the issue and request a review from someone who can verify the result. Open a draft early if another contributor needs your data format.
4. Address review findings and run the relevant checks. Obtain an independent approval before merging. Reviewers should reproduce an example and state what they verified. Include local commands and results for checks outside CI.
5. Close the issue when the deliverable is complete. Link the evidence and record limitations and the decision. Flag blockers in the issue and notify affected colleagues on Discord. Daily reports are optional.

## Experiment records

- Specify data, metrics, exclusions and comparisons before a run. Version subsequent changes and rerun affected comparisons. Label exploratory results.
- Record the command, commit, dataset revision, item IDs, model and tokenizer revisions, software, hardware, precision, quantization, relevant seeds and context settings.
- Keep raw outputs separate from derived results. Retain ties, exclusions, errors and unrun cases by ID. An unrun case is not an incorrect prediction.
- Add a regression test for each confirmed scoring error. Explain methodological changes with a before-and-after example.
- Check files and notebook outputs for secrets and restricted data. Share IDs, revisions, synthetic examples and access instructions when personal data, private tests, weights or corpora cannot be redistributed.
