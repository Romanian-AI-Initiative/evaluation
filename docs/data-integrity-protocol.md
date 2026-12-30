# G2–G4 Benchmark Data Integrity and Contamination Protocol

**Version:** 0.1.3-draft\
**Status:** Revised candidate for collaborative review — not an approved methodology or executed audit  
**Sprint:** 01 (29 December 2026 – 4 January 2027)  
**Issue:** [evaluation#3](https://github.com/Romanian-AI-Initiative/evaluation/issues/3)  
**Contributor:** Mihai-Adrian Mateescu  
**Pilot benchmark:** `OpenLLM-Ro/ro_gsm8k` (physical mapping independently verified by Robert; audit authorization, implementation and methodological acceptance pending)

This proposal extends section 5 of the G4 [pilot protocol](https://github.com/Romanian-AI-Initiative/evaluation/blob/51112863f6f1a06882344a866118c1e9354b0657/docs/protocol.md) and addresses the Data Integrity work package in [Sprint 01](https://github.com/Romanian-AI-Initiative/evaluation/blob/51112863f6f1a06882344a866118c1e9354b0657/docs/sprint-01.md). Follow the repository's [contribution guidelines](https://github.com/Romanian-AI-Initiative/evaluation/blob/main/CONTRIBUTING.md) and the confirmed G4 English documentation convention. The pinned references identify the requirements baseline, not a claim that the repository has remained unchanged. Rules, interfaces and parameters below are proposed for G2–G4 agreement before a full run.

Revision 0.1.2 incorporated the benchmark source and mapping reported by Robert in [PR #10](https://github.com/Romanian-AI-Initiative/evaluation/pull/10).

Revision 0.1.3 addresses his independent review in PR #11, incorporates the additional source verification evidence from the updated [shared case sheet](https://github.com/Romanian-AI-Initiative/evaluation/blob/434af880cdfa808df079f497a893ae7e7ba271c7/docs/ro-gsm8k.md) and reproduction script, and explicitly specifies the dual behavioral assertions for `data-04`.

The proposed matching algorithm, normalization profile, contamination assessment principles and coverage semantics remain unchanged.
## 1. Purpose, scope and responsibilities

Overlap detection produces evidence, not an automatic contamination verdict. Absence of detected overlap does not establish absence of contamination; a match in candidate training data does not establish historical model exposure. This protocol concerns the declared inputs and explicitly executed methods, not all data a model may have seen.

Sprint 01 targets a preliminary protocol, bounded synthetic demonstration and documented G2 integration. Full corpus decontamination, automated deletion, historical exposure attribution, numerical scoring regression, and semantic/cross-language retrieval are outside this scope. Use only synthetic or authorized data. Do not copy the G2 implementation into G4.

### 1.1 Acceptance criteria and traceability

The criterion text below is transcribed from Issue #3. A proposed specification is not a passed acceptance test.

| ID | Issue acceptance criterion | Evidence proposed for acceptance | Draft state |
|---|---|---|---|
| AC-01 | Define dataset separation and versioning | Manifest, separation rules and synthetic identity checks (§2, §7) | Specified; review pending |
| AC-02 | Identify benchmark-specific fields | Confirmed source-to-logical-field mapping (§3) | Physical mapping verified by Robert and incorporated; defensive rules and formal acceptance pending |
| AC-03 | Define exact and normalized overlap checks | Comparison rules and positive/negative controls (§4, §7) | Proposed; audit not run |
| AC-04 | Propose near-duplicate detection criteria | Candidate method, limitations and threshold controls (§5, §7) | Exploratory proposal; not calibrated |
| AC-05 | Define contamination reporting categories | Evidence units, statuses and review rules (§6, §9) | Proposed; review pending |
| AC-06 | Provide synthetic validation examples | Expected vectors and reproducible observed results (§7) | Examples specified; pilot execution pending |
| AC-07 | Document integration with G2 toolkit | Pinned baseline, capability gaps and execution route (§8) | Documented; G2 agreement pending |

| Responsibility | Contributor / group |
|---|---|
| Protocol draft, synthetic integrity validation and G2 coordination | Mihai |
| Actual benchmark identity and field mapping | Robert |
| Methodological interpretation and review | Lucian / G4 |
| Reusable toolkit implementation and integration review | G2 contributors |
| Numerical scoring regression (separate issue) | Vlad, with Robert |

### 1.2 Bounded execution route (proposal requiring agreement)

The existing G2 engine does not establish benchmark field-level matching. The preferred Sprint 01 route is a small G2-owned, separately reviewed extension or synthetic-only reference harness on a dedicated development branch, scoped initially to the minimum controls `data-01` and `data-02`; add normalized and approximate checks only as agreed and feasible. A pinned development commit may support a clearly labelled pilot before merge, subject to team agreement. Do not represent it as a released toolkit capability. G4 retains the fixture expectations and methodology, not a parallel reusable audit engine.

If G2 cannot implement this route during the sprint, request explicit G2/G4 agreement for temporary fixture-only validation of the protocol semantics. Such a demonstration must be labelled as a reference check, not an integrated audit; it must not become a second production implementation, and is superseded when G2 provides equivalent coverage. Without that agreement, execute only established G2 capabilities and report unavailable field-level checks as `not_run` or `blocked`. This fallback does not satisfy the intended field-level demonstration by itself. Record the shortfall at the checkpoint instead of claiming completed acceptance. No implementation route is approved by this draft.

## 2. Dataset separation and versioning (AC-01)

Declare each input's role as `training` or `evaluation`. Preserve original artifacts read-only and logically separated. Never incorporate benchmark records into training data as part of the audit. Remediation requires separate authorization.

Record the following minimal metadata; the serialization is a proposed interface, not a mandated storage schema.

| Metadata | Meaning |
|---|---|
| `dataset_id`, `role`, `source` | Stable identity and declared origin; actual source required for benchmark-specific execution |
| `revision`, `configuration`, `split` | Applicable source version and subset |
| `artifacts` | Stable artifact IDs, selection rule and exact local byte SHA-256 per audited file; identify all selected files |
| `record_count` | Declared total if known; observed count separately |
| `training_status` | For training input: `candidate`, `confirmed_used` or `unknown`; record supporting reference for confirmed use, including relevant run/model if known |
| `license`, `access_status` | Known terms and authorization; public visibility alone is not redistribution permission |
| `provenance_notes` | Missing/unverified details and reasons |

Distinguish unknown from not applicable with an explicit reason alongside `null`. Proposed access statuses: `synthetic`, `authorized`, `unknown` (record restrictions separately). Do not execute benchmark-specific audits with unknown source or authorization. Missing revision/split prevents a claim of a fully reproducible versioned pilot; record blockers explicitly. The reported benchmark source and mapping below do not establish authorization or historical training provenance.

A source revision and file fingerprint are complementary. Equal SHA-256 values indicate byte-level identity for the intended purpose, not quality or legitimate provenance; different values do not exclude shared records. For local inputs, reject reuse of the same physical file across roles (including path aliases, symlinks or hard links; e.g., `Path.samefile` in Python). For multiple files, check intersections of expanded file identities; record the selected list and its completeness. For the pilot, materialize remote inputs to an authorized pinned local snapshot where feasible and record the loader/export procedure, source revision/configuration/split and hashes of artifacts actually audited. If the same source subset is assigned both roles, block pending clarification. Distinct local files with identical bytes remain reportable as overlap evidence. Block the affected intended-version audit on declared fingerprint mismatch; do not silently substitute new content. Verify input fingerprints before/after the synthetic demonstration. A per-file hash is not a canonical dataset-wide hash.

### 2.1 Reported benchmark snapshot (PR #10)

| Metadata | Reported value |
|---|---|
| Dataset | `OpenLLM-Ro/ro_gsm8k` |
| Source revision | `0e764eeab70a865dac5fc0aefeb84dbaf27de7df` |
| `train` | [train-00000-of-00001_ro.json](https://huggingface.co/datasets/OpenLLM-Ro/ro_gsm8k/blob/0e764eeab70a865dac5fc0aefeb84dbaf27de7df/train-00000-of-00001_ro.json); 7,473 records |
| `test` | [test-00000-of-00001_ro.json](https://huggingface.co/datasets/OpenLLM-Ro/ro_gsm8k/blob/0e764eeab70a865dac5fc0aefeb84dbaf27de7df/test-00000-of-00001_ro.json); 1,319 records |
| Configuration | No named dataset configuration in the pinned task YAML, as confirmed by Robert |
| Loader / artifact format | Direct JSON source files |
| Expected train SHA-256 | `479ca9ee07a9bb459a84688302b02da65622f769f933193bd87e3277805919b4` |
| Expected test SHA-256 | `d362c25e5e636a9c792448142a4ebc7c4eaf39e7bf14d3c25cbb0efed0f97af2` |
| License and audit authorization | Pending confirmation; source verification does not establish access or redistribution rights |

The expected artifact fingerprints are taken from Robert's pinned [reproduction script](https://github.com/Romanian-AI-Initiative/evaluation/blob/434af880cdfa808df079f497a893ae7e7ba271c7/scripts/ro_gsm8k.py) in PR #10. They must be checked against the exact local bytes before any authorized real-data audit. No local benchmark artifact has been audited under this protocol.

These counts and paths are reported by Robert, not measured by this protocol. A benchmark-internal `train` versus `test` overlap audit is distinct from a comparison of an actual RAI SFT corpus against the benchmark. For the former, `training` denotes the comparison role only; do not infer `confirmed_used` for model training from a split name or few-shot use. Record actual SFT corpus identity and provenance separately if that audit is authorized. Robert reports that the evaluator also uses the benchmark train split for few-shot examples.

## 3. Benchmark-specific field mapping (AC-02)

Use logical fields independently of physical schema. The following mapping is based on Robert's shared case sheet in PR #10 and his subsequent independent verification against the pinned source files, documented in [PR #11](https://github.com/Romanian-AI-Initiative/evaluation/pull/11#discussion_r5101373019).

Reuse that sheet for Issues #3 and #5 rather than introducing an incompatible scoring record format. The physical mapping has been verified by the benchmark contributor and incorporated into this proposal. Defensive extraction rules, G2 implementation, data authorization and final methodological acceptance remain separate pending decisions.

| Logical field | Meaning | Reported physical mapping |
|---|---|---|
| `record_id` | Unique stable reference within a versioned source subset | Native `id` (integer), qualified by dataset, revision and split (configuration if applicable). Robert confirmed that all 1,319 test IDs also occur in train; the split qualifier is therefore mandatory. |
| `question` | Original problem statement | `question` (string), before prompt formatting |
| `solution` | Reference reasoning or worked solution | Portion of `answer` (string) before the final delimiter line; exclude the delimiter and final-answer suffix |
| `final_answer` | Reference final answer under the documented extraction convention | String suffix following `### ` or `#### ` on the selected delimiter line in `answer` |

### 3.1 Proposed `ro-gsm8k-reference-v1` extraction contract

Robert independently verified the following marker distribution against the pinned source files: train has 2,627 records with `### ` and 4,846 with `#### `; test has 1,319 with `#### `. These are verified structural counts reported in the PR #11 review, not overlap results.

The confirmed source mapping uses a marked final line beginning with exactly three or four `#` characters followed by one ASCII space. Retain the original `answer` and the selected marker. This extraction is for reference data only, not the evaluator's prediction filter in Issue #5.

The defensive extraction rules below extend the strict source-validation behavior for handling malformed or ambiguous inputs. These additional rules remain proposals requiring G2/G4 agreement.

The following boundary rules are proposed for review by Robert and G2; they are not claims about existing toolkit behavior or additional rules established by PR #10:

- Recognize LF and CRLF line boundaries; a marker must start at column zero, with a literal ASCII space as the separator. Consume that one separator space; any additional spaces belong to the answer suffix. Do not recognize indented markers, five `#` characters or markers embedded within a line. Select the last matching line, preserving earlier lines (including any earlier markers) in the solution. Flag unexpected multiple markers for review.
- Extract the solution as the preceding original text minus the one line separator immediately before the selected marker. Preserve all other characters and internal line endings. Extract the final answer as the exact remainder of the selected line after the marker, without numeric coercion or trimming. Apply the general field eligibility rules in §4 independently to both extracted fields.
- If there is no valid marker, or if non-whitespace content (using the whitespace set in §4) follows the selected marker line, treat both derived fields as unavailable (`excluded` for this extraction failure) with an explicit reason; retain the raw answer. An empty suffix or empty solution excludes that field only when the boundary is otherwise valid. The question remains independently eligible when valid. Do not invent a solution or final answer from an ambiguous boundary.
- Record the mapping version, source record reference and selected marker (or extraction failure reason). Do not change reference number formatting (`5.600`, `5600`, etc.); exact final-answer equality is a string diagnostic, not numerical equivalence.

The actual artifact structure, ID uniqueness, counts, marker distribution and any exceptional extraction cases must be checked against the authorized pinned snapshot before execution. The benchmark's native mapping does not resolve the separate SFT conversation mapping.

Declare expected physical types and field extraction rules on both sides. Retain raw values (or authorized references) and mapping version. Initial comparison views require strings; non-string final answers remain unavailable unless an explicit confirmed type conversion is specified. Never silently coerce numeric values or conflate model predictions with reference data. If a combined reasoning/answer field must be split, document delimiter, ambiguity handling and whether the final-answer suffix is excluded from the logical solution; preserve the full original. Until confirmed, do not infer missing components. Missing, invalid-type, ambiguous or whitespace-only values are excluded for the affected field with a reason; parse failures or unconfirmed mappings are reported separately, not silently counted as non-matches.

Source IDs must be unique within the declared dataset revision/configuration/split. If native IDs are missing or non-unique, use a deterministic positional identity such as `(artifact_id, record_index)` under a pinned artifact version and report the condition; retain original IDs if available. Distinguish source records from extracted comparison units. A unit derived from an SFT conversation includes its source reference and a deterministic extraction selector/turn identifier.

**Initial SFT training-side mapping proposal (separate from the benchmark-native mapping):** use explicit logical synthetic records or a single-turn SFT fixture with an explicitly declared user-question / assistant-reference-solution mapping. The final answer is explicitly provided in the fixture or extracted by a confirmed rule. Do not assume every `user` message is a benchmark question, or every `assistant` message is a reference solution. Multi-turn and template-wrapped records require a reviewed adapter specifying which fields or turns constitute a comparison unit; until then exclude/block those mappings with coverage visible. No automatic first/last-turn choice or template stripping is imposed. Compare question-to-question, solution-to-solution and final-answer-to-final-answer separately. Cross-field and containment retrieval are outside the initial profile.

## 4. Exact and normalized overlap (AC-03)

**Eligibility:** both mapped values must be valid strings with at least one non-whitespace character. Check this before every enabled text method, and recheck the normalized comparison view. Missing, whitespace-only, invalid or ambiguous fields must not produce equality from empty or null values. Preserve raw eligible text for exact matching; the eligibility test is not a transformation of the compared original.

**Exact:** Unicode string equality over the extracted eligible original text, without case folding, whitespace changes or Unicode normalization. A hash index may accelerate equality if it preserves these semantics. Distinguish field equality from file-byte identity and full-conversation equality.

**Normalized (proposed profile `ro-text-v1`):**

1. Apply Unicode NFC.
2. Map `ş/ţ/Ş/Ţ` to `ș/ț/Ș/Ț`.
3. Collapse runs of Unicode `White_Space` to one ASCII space and trim the resulting edge spaces. For this draft profile, use the explicit code point set U+0009–U+000D, U+0020, U+0085, U+00A0, U+1680, U+2000–U+200A, U+2028, U+2029, U+202F, U+205F, U+3000 (not unrestricted Python `str.isspace()`). Record the Unicode database version used for NFC.
4. Recheck non-empty comparison view; retain the raw original. Apply this ordered profile once per comparison view; do not recursively normalize or modify the source.

Preserve case, Romanian diacritics (except the cedilla correction), punctuation, digits, operators, signs and invisible format characters such as ZWSP, BOM and soft hyphen. Case-sensitive variables and units, different operators and punctuation can carry meaning. This intentionally misses some typographic, orthographic, capitalization and diacritic variants. Layout loss from whitespace collapsing may affect mathematical meaning; normalized equality is not semantic equivalence. The separate G4 diacritic-removal experiment is not this profile.

Apply exact and normalized methods independently to question and solution. For final answers in the initial pilot, compare eligible extracted reference strings by exact equality only; normalized and approximate final-answer methods are `not_run` by policy. Numerical equivalence (including separators, units and numeric JSON values) requires a confirmed source convention and coordination with Issue #5. Do not claim mathematical equivalence from string matching.

## 5. Near-duplicate detection (AC-04)

**Proposed exploratory method:** set Jaccard over consecutive three-Unicode-code-point substrings of the `ro-text-v1` view. Include normalized spaces, use distinct trigrams, and do not pad boundaries. Both normalized strings must have length at least three, otherwise the approximate comparison is `excluded` with reason `short_text_post_normalization`; eligible exact/normalized results remain valid. For nonempty sets A and B, J = |A ∩ B| / |A ∪ B|. A score of 1 does not imply equality of the original or normalized strings.

Use `J >= 0.60` **only as an uncalibrated exploratory candidate threshold**, inclusive and evaluated before display rounding (at 0.60, `5 * intersection >= 3 * union`). Apply to question/solution separately, not final answers. Record field, method, profile, counts, threshold, score, input references and retrieval scope. A candidate is a lexical observation, not a verdict. Inspect operands, signs, units, negation, mathematical meaning and template similarities when reviewing a candidate.

### 5.1 Reproduced exploratory counterexamples

The following calculations were independently recomputed on the explicit strings in Python using the proposed profile (see §7 for control inputs). Robert subsequently reproduced all six intersection/union ratios and confirmed the inclusive threshold boundary in his [independent review of PR #11](https://github.com/Romanian-AI-Initiative/evaluation/pull/11#pullrequestreview-6564358136), reporting Python 3.14.3 and Unicode 16.0.0.

These results constitute independently reproduced exploratory arithmetic and normalization checks, not integrated G2 toolkit runs or benchmark audit results.
| Pair | Intersection / union | J | At 0.60 |
|---|---:|---:|---|
| `data-04`: paraphrase | 4 / 46 | 0.087 | Not retrieved |
| `data-07`: changed operand | 12 / 18 | 0.667 | Retrieved |
| `VAL-04`: question inside instruction wrapper | 15 / 33 | 0.455 | Not retrieved |
| `VAL-05`: repeated digit count changes | 16 / 16 | 1.000 | Retrieved |
| `VAL-06`: light punctuation edit | 33 / 35 | 0.943 | Retrieved |
| `VAL-07`: inclusive threshold boundary | 3 / 5 | 0.600 | Retrieved |

No monotonic threshold on this score can retrieve `data-04` while rejecting `data-07`. This is a metric limitation, not merely a threshold tuning problem. The method is a candidate for light surface-edit retrieval, not general paraphrase or semantic-equivalence detection.

The existing `data-04` manual-review expectation is retained as a manually designated control; this candidate configuration is expected to miss it. Do not report the control as algorithmically retrieved. As requested in the independent review of PR #11, validate lexical non-retrieval and fixture-directed manual-review routing through two separate behavioral assertions, specified in §7.

### 5.2 Calibration and bounds

Before a full run, agree on the retrieval objective, algorithm, profile and threshold with G2/G4. Use small curated light-edit positives, distinct mathematical problems (including near-identical changed operands), paraphrases and known misses; record retrieval outcomes, misses and review workload at candidate thresholds. Distinguish retrieval targets from semantic labels. Freeze the chosen configuration before validation; this draft does not prescribe a production threshold. Exhaustive comparison is feasible for small fixtures; record a pair/work budget before larger runs and disclose incomplete search when a limit is reached. Consider exact indexing/pruning or MinHash/LSH only if justified; distinguish exhaustive retrieval with sound pruning from approximate candidate search. No alternative production algorithm is introduced this sprint.

## 6. Findings and contamination classification (AC-05)

Separate technical observations from review decisions. Existing G4 `controls.jsonl` expectation labels remain unchanged. The following proposed report semantics are independent of their eventual JSON serialization.

### 6.1 Two evidence levels

| Level | Identity and semantics |
|---|---|
| Pair comparison | `(eval_unit_id, train_unit_id, field, method, config_id)`; a valid executed pair has `match: true/false` under that method's predicate. A nonexecuted/invalid pair has `match: null`. For approximate matching, true means candidate threshold met, not equality. |
| Evaluation-unit summary | `(eval_unit_id, field, method, config_id)`; record number of compared eligible training units, hit count and training/search completeness. `scope_match` is true if at least one valid hit is observed; false only if a nonempty declared training scope was entirely comparable and completely searched with no hits; null otherwise. |

A partial search may validly yield zero hits **in the searched subset**, but cannot yield a negative claim for the full scope. Known excluded training records also limit the full-scope claim. A true hit can coexist with partial coverage. Candidate-based retrieval without proven completeness cannot establish full-scope negatives. An empty training scope is not evidence of no contamination. Store positive pair findings and bounded examples for diagnostics; do not emit every non-matching pair for large inputs. A finding-retention cap must not change computed counts; disclose omitted findings.

Technical categories may be derived from `field`, `method` and `match`: `exact_question_overlap`, `exact_solution_overlap`, `normalized_question_overlap`, `normalized_solution_overlap`, `approximate_candidate` (always include field), and `shared_final_answer` (include comparison basis). `no_match` describes only an executed valid pair or explicitly scoped complete summary, not an assessment. Final-answer-only matches should be counted separately and primarily used as context for linked question/solution evidence, with bounded pair examples rather than unbounded listings.

### 6.2 Execution states

| State | Meaning |
|---|---|
| `executed` | Valid comparison or planned eligible search completed |
| `partial` | Summary only: some planned work completed but not all |
| `excluded` | Ineligible field or comparison under documented rules |
| `not_run` | Method disabled, deferred or not attempted by plan |
| `blocked` | Missing prerequisite, authorization or unconfirmed mapping prevents execution |
| `failed` | Attempted operation failed; retain reason and any valid partial evidence separately |

For pair results, `match` is null unless executed; for summary results use the independent `scope_match` rule above. Keep execution status, eligibility, scope coverage and review state separate. A completed eligible subset does not automatically imply complete declared-scope coverage.

### 6.3 Human methodological assessment

Propose `review_status: not_requested | pending | completed`, with `review_outcome: null | supported | not_supported | inconclusive`. Automated runs do not assign review outcomes. A review links a specific hypothesis (e.g., whether two texts represent the same or a derivative benchmark item), pair evidence, reviewer and rationale. Exact lexical equality is already a technical fact; the human review assesses its relevance. A common final answer alone is insufficient to conclude contamination. Do not auto-map a non-match to `not_supported`; no automatic deletion or relabelling. A formal contamination verdict or exposure attribution requires separate agreed G4 criteria and appropriate provenance evidence; this draft does not define a universal verdict.

## 7. Synthetic validation (AC-06)

Reuse [controls.jsonl at the G4 requirements baseline](https://github.com/Romanian-AI-Initiative/evaluation/blob/51112863f6f1a06882344a866118c1e9354b0657/examples/controls.jsonl). The first four rows below preserve its input strings and expectations. Additional IDs are provisional and do not modify the existing fixture file. Examples are synthetic. The vectors are expected results for the proposed comparison configuration, **not an executed G2 audit**.

Notation: `T` / `F` = expected valid true / false; `X` = excluded (null); `N` = not_run (null). E = exact, Nrm = normalized, A = approximate at exploratory 0.60. Unless stated otherwise, only the explicitly supplied logical field is exercised in the case; omitted fields have no comparison in this fixture scenario. Final-answer-only tests use E; Nrm and A are not run by policy.

| Control | Field and inputs (training / evaluation) | E | Nrm | A | Expected interpretation |
|---|---|:---:|:---:|:---:|---|
| `data-01` | Q: `Cât fac 56 × 100?` / same | T | T | T | `exact_question_overlap` |
| `data-02` | Q: `Cât fac 56 × 100?` / `Cât fac 700 × 8?` | F | F | F | Different questions |
| `data-02` | Final: `5600` / `5600` (explicit synthetic answer) | T | N | N | `no_contamination_verdict_from_answer_alone` |
| `data-03` | Q: `Cât fac 56 × 100?` / `Cât fac  56 × 100?` (two spaces before 56) | F | T | T | `normalized_question_overlap` |
| `data-04` | Q: `Cât fac 56 × 100?` / `Calculează produsul dintre 56 și 100.` | F | F | F | Existing `candidate_for_manual_review` designation; known lexical retrieval miss |
| `data-05` | Q: `Şapte lei` / `Șapte lei` | F | T | T | Cedilla correction |
| `data-06` | Q: `Cât fac 56 × 100?` / same | T | T | T | Question overlap |
| `data-06` | Solution: `56 × 100 = 5600.` / `50 × 100 + 6 × 100 = 5600.` | F | F | T | Different solution strings; J=13/20; review relevance |
| `data-06` | Final: `5600` / `5600` | T | N | N | Shared answer as context |
| `data-07` | Q: `Cât fac 56 × 100?` / `Cât fac 57 × 100?` | F | F | T | Retrieved at 0.60; operand differs; no automatic verdict |
| `data-08` | Solution: null / `56 × 100 = 5600.`; also null / null | X | X | X | Missing data, not negative or equal |
| `data-09` | Q: `Cât fac 56 × 100?` / same; approximate disabled | T | T | N | Disabled method has null score/match |
| `VAL-01` | Q: `"  a  "` / same | T | T | X | Short after normalization |
| `VAL-02` | Q: space / newline | X | X | X | Blank on both sides |
| `VAL-03` | Q: `S` + U+0327 + `apte` / `Șapte` | F | T | T | NFC before cedilla mapping |
| `VAL-04` | Q: `Rezolvă pas cu pas: Cât fac 56 × 100?` / `Cât fac 56 × 100?` | F | F | F | Wrapped verbatim question missed |
| `VAL-05` | Q: `Cât fac 56 × 1000?` / `Cât fac 56 × 1000000?` | F | F | T | J=1 does not imply equality |
| `VAL-06` | Q: `Calculează suma numerelor 56 și 100.` / `Calculează suma numerelor 56 și 100!` | F | F | T | Light edit retrieved |
| `VAL-07` | Q: `abcdef` / `abcdeg` | F | F | T | Exact inclusive threshold boundary |

### 7.1 Benchmark-native extraction controls (proposed)

These additional synthetic controls exercise the §3.1 reference mapping, not the numerical prediction evaluator. Strings in this table use JSON-style escapes (`\n`, `\r\n`). Each case has an independently valid synthetic question unless otherwise noted. Expected results are specification examples, not integrated toolkit observations.

| Control | Raw `answer` (synthetic) | Expected `solution` | Expected `final_answer` | Marker / reason |
|---|---|---|---|---|
| `MAP-01` | `"56 × 100 = 5600.\n### 5600"` | `"56 × 100 = 5600."` | `"5600"` | `### ` |
| `MAP-02` | `"56 × 100 = 5600.\r\n#### 5600"` | `"56 × 100 = 5600."` | `"5600"` | `#### ` |
| `MAP-03` | `"Pas intermediar\n### 56\n56 × 100 = 5600.\n#### 5600"` | `"Pas intermediar\n### 56\n56 × 100 = 5600."` | `"5600"` | Last marker; flag multiple |
| `MAP-04` | `"56 × 100 = 5600.\n##### 5600"` | unavailable | unavailable | No valid marker |
| `MAP-05` | `"56 × 100 = 5600.\n#### "` | `"56 × 100 = 5600."` | excluded | Empty suffix |
| `MAP-06` | `"56 × 100 = 5600.\n#### 5600\nAlt text"` | unavailable | unavailable | Ambiguous trailing content |
| `MAP-07` | `"56 × 100 = 5600.\n#### 5.600"` | `"56 × 100 = 5600."` | `"5.600"` | Preserve separators; no numeric normalization |

A minimal shared input/output example for the 30 December alignment uses `MAP-01` and `MAP-02` with native-style synthetic IDs. The source subset is part of the record identity: the same integer in two splits is not a duplicate source ID.

Synthetic inputs (not records from the actual benchmark):

```json
{
  "training": {"split": "train", "record": {"id": 0, "question": "Cât fac 56 × 100?", "answer": "56 × 100 = 5600.\n### 5600"}},
  "evaluation": {"split": "test", "record": {"id": 0, "question": "Cât fac 56 × 100?", "answer": "56 × 100 = 5600.\r\n#### 5600"}}
}
```

Expected logical comparison example (illustrative, not the frozen report schema; no audit has run):

```json
{
  "synthetic": true,
  "mapping": "ro-gsm8k-reference-v1",
  "train_record_ref": "synthetic-mapping/train/0",
  "eval_record_ref": "synthetic-mapping/test/0",
  "expected_exact_matches": {"question": true, "solution": true, "final_answer": true},
  "actual_status": "not_run",
  "actual_matches": {"question": null, "solution": null, "final_answer": null},
  "review_status": "not_requested",
  "review_outcome": null
}
```

Each reference here is scoped to the synthetic fixture identity; actual runs also qualify it by pinned revision and applicable configuration. Retain the existing `data-02` shared-answer negative control as a separate case. The expected positive case above is not a contamination verdict.

### 7.2 Additional operational cases (proposed, not executed)

| ID | Condition | Expected result |
|---|---|---|
| `VAL-08` | One eval solution, three train solutions: one comparable non-match, one missing, one blocked | Valid pair false; zero hits in searched subset; full `scope_match: null`; counts and coverage disclose partial scope |
| `VAL-09` | One eval unit, two distinct matching train units | One distinct matched eval unit; two matched pairs; method categories not added as unique matches |
| `VAL-10` | Numeric JSON answer `5600` vs string `"5600"`, mapping conversion not confirmed | Excluded, not implicit equality |
| `VAL-11` | Duplicate native ID; same physical file across roles; distinct identical-byte files | Deterministic positional IDs plus notice; invalid shared-file configuration; report byte identity across distinct files respectively |
| `VAL-12` | Fingerprint mismatch; repeated identical configuration; unchanged original inputs | Block intended-version run; equivalent deterministic findings; unchanged hashes respectively |

The minimum intended field-level synthetic demonstration is `data-01` and `data-02`, including the shared-answer negative contamination control. Prioritize blank/short cases and partial coverage when implementing enabled methods; test `data-03` and `data-04` if those methods run. Keep remaining cases as the validation backlog if time or implementation is limited. For eligible text exact equality implies normalized equality; J=1 follows only where both normalized inputs are trigram-eligible. Reverse implications do not hold.

Keep fixture expectations, actual run results and exploratory calculations distinct.

The `data-04` behavioral validation, following PR #6 and Robert's review in PR #11, shall contain two independent assertions under the agreed exploratory configuration:

- Lexical retrieval: `match == false` at `J >= 0.60`, with intersection/union counts of `4/46`.
- Fixture-directed manual review: the existing `candidate_for_manual_review` designation is preserved and the control is routed to manual review independently of lexical retrieval.

The second assertion validates the explicit synthetic fixture designation; it does not imply automatic discovery of unseen semantic matches. Neither assertion establishes contamination. Executable validation of both assertions remains pending.

The actual executable validation must record the runner, commit, configuration, command and observed outputs; a colleague should reproduce at least one example. See §1.2 for the proposed route and fallback.

## 8. G2 toolkit integration (AC-07)

Pinned technical baseline: [RAI SFT Quality Toolkit v0.1.2, commit `13fa2ad80790be0b8c4aa3945043a395ee42f1e8`](https://github.com/Romanian-AI-Initiative/sft-quality-toolkit/tree/13fa2ad80790be0b8c4aa3945043a395ee42f1e8). This revision adds CI relative to the initial community preview without changing the audit engine. [CI run](https://github.com/Romanian-AI-Initiative/sft-quality-toolkit/actions/runs/52619157999) reported success across Python 3.10–3.14; this validates the existing suite, not this protocol.

| Capability | Baseline / proposed integration |
|---|---|
| Read-only JSONL auditing, local input separation | Existing: `audit.py`, `audit()` uses `Path.samefile` for role separation (lines 84–96) |
| Exact ordered role/content conversation identity | Existing: `_fingerprint()` and index (lines 58–60, 218–228); distinct from field equality |
| Unicode/diacritic audit and Unicode database version | Existing observations and environment metadata (lines 196–199, 215–217, 248); not normalized overlap |
| Deterministic reporting, limits and coverage | Existing foundation (lines 84–91, 233–251); first matching train reference, not a complete pair-evidence interface |
| Benchmark adapter / field-level overlap | Not established by v0.1.2; review an incremental G2 adapter for §3.1, preserving raw references, markers and extraction reasons |
| Normalized and approximate overlap | Proposed extensions; no integrated execution claimed |
| Artifact manifests and field/method coverage | Proposed additions; confirm with G2 |

The line references above correspond to the inspected community-preview source; the prior commit comparison found only the CI workflow added at the pinned revision. Review the current source and regression tests before changes. G4 owns methodology and interpretation; G2 owns the reusable audit implementation. Preserve exact-conversation behavior and existing regression tests. Do not duplicate the engine in `evaluation` or add dependencies without justification. Confirm contribution/licensing terms before code redistribution or incorporation from other projects.

### 8.1 Minimal proposed interface boundary

This is a logical exchange contract for review, not a frozen CLI or file schema:

```text
Input:    dataset manifests + mapping version + comparison configuration
Config:   enabled fields/methods, profile, algorithm, threshold, limits
Pair:     eval_unit_id, train_unit_id, field, method, config_id,
          status, match, optional score/counts, reason
Summary:  eval_unit_id, field, method, config_id, execution status,
          scope_match, compared_count, hit_count, coverage reference
Run:      input identities, version/environment/command, coverage,
          retained/omitted findings, expected and observed control results
Review:   evidence reference, hypothesis, review_status, outcome, rationale
```

Integration follows the agreed Sprint 01 route in §1.2 through a separate linked PR. Keep G4 fixture checks distinct from end-to-end G2 tests. The reported benchmark files are JSON artifacts; verify their actual top-level structure and use an explicit read-only loader or deterministic JSONL conversion if needed. Record original and derived artifact hashes, mapping version, and counts; do not assume the existing JSONL conversation auditor accepts benchmark-native records directly.

## 9. Coverage, evidence and reproducibility

Record input manifests, mapping/configuration versions, toolkit commit/version, environment (including Python and Unicode database versions where applicable), command, limits and expected/observed results. Distinguish synthetic and actual benchmark runs. Use references rather than publishing restricted raw text.

For each field/method report source record counts and extracted comparison-unit counts separately. Define the declared unit scope and denominators before execution. If all unit totals are known, use mutually exclusive accounting partitions on each side:

```text
total_in_scope = eligible + excluded + eligibility_unknown
eligible_eval  = executed + partial + not_run + blocked + failed
eligible_train = ready + not_prepared + blocked + failed
```

`eligibility_unknown` includes units whose eligibility cannot be determined (e.g., due to parse failure or unavailable mapping); record reasons separately without treating them as confirmed eligible or excluded. `ready` means the eligible train unit is available to the declared comparison/search process. Report indexed counts where indexing is used, along with actually searched counts where known. For an eligible evaluation unit, `executed` means its planned eligible search completed, `partial` means it did not. These counters measure execution, not completeness over the original corpus.

Report full declared-scope coverage as `complete` only when totals are known, all in-scope units for that field/method are comparable, and the declared search is complete; `partial` for known exclusions, incomplete search or processing limits; `unknown` if completeness cannot be established; `empty` if the relevant scope is known empty. Report training-side ready/eligible/total counts beside evaluation-side executed/eligible/total counts, and per-summary searched and hit counts when known. A candidate search is not exhaustive unless the retrieval procedure proves completeness for the declared predicate. If a unit universe or denominator is unknown, report unknown, not zero or 100%.

Report distinct matched evaluation source records, distinct matched evaluation units and distinct linked unit pairs separately. A pair matching multiple methods is one distinct pair across those methods; keep per-method counts separate. Do not sum categories to infer contamination rates. If finding retention is capped, distinguish total counts from retained examples. Use a canonical order for deterministic findings (e.g., evaluation ID, training ID, field, method, configuration ID); keep run-specific timestamps and local paths separate from reproducible technical content. Compare unrounded scores or exact rational thresholds. Repeated equivalent runs should reproduce technical findings, not necessarily byte-identical entire reports.

A reproducible demonstration includes frozen inputs/configuration, saved command, observed results, limitations and independent human reproduction of at least one case. Successful synthetic checks validate the demonstrated behavior, not real dataset cleanliness. The standalone calculations in §5 are not the required integrated demonstration.

## 10. Limitations and open decisions

- Exact and normalized full-field matching do not reliably detect embedded passages, instruction wrappers or multi-turn exposure. Symmetric set Jaccard can dilute verbatim embedded questions, miss paraphrases or independent translations, and retrieve distinct mathematical problems; repeated trigrams can hide changed digit counts. It is not a semantic or historical exposure test.
- Conservative normalization deliberately preserves potentially meaningful case, operators, punctuation and diacritics. Typographic, diacritic-free and orthographic variants can be missed. Other Unicode format characters are preserved. Layout normalization can lose meaning.
- Neither synthetic success nor zero hits establishes absence of contamination. Unknown/excluded data, incomplete mappings, retrieval limits and unexecuted checks must remain visible.

| Open decision | Dependency |
|---|---|
| Validate the authorized local snapshot against the source identity, counts and fingerprints independently verified by Robert; agree §3.1 defensive extraction rules | Robert / G2; coordinate with Vlad |
| Confirm Sprint 01 execution route, fixture ownership and training-side adapter | G2 / G4 |
| Agree `ro-text-v1`, approximate retrieval objective, algorithm and calibration criteria; clarify whether semantic candidate criteria (PR #6 follow-up) require a separate method or only a review policy this sprint | G2 / G4 |
| Agree final reporting vocabulary, coverage semantics and review criteria | Lucian / G4, with G2 |
| Confirm access and redistribution rights for non-synthetic data and contribution terms | Relevant data owner / RAI |

**Sprint 01 delivery target:** a reviewed preliminary protocol, reproducible synthetic evidence for checks actually executed, explicit status of planned or blocked checks, limitations and recommendations. If the minimum demonstration is not achieved, report that shortfall; do not claim all acceptance criteria have passed. Follow branch → PR → CI → independent human review → merge, with checkpoint on 3 January and delivery on 4 January 2027. This draft and the AI-assisted preliminary reviews do not close Issue #3 or substitute for human peer review.
