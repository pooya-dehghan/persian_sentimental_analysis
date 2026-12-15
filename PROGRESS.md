# Project Progress — Persian Sentiment Analysis

Last reviewed: 2026-12-15
Previous full source review: `086dffd1861843e0b407b3ad3d7ea0d626f62bea`; notebook planning update based on `45066c203a9019ee7024712110666b3ba470253f`.

This tracker separates implementation status from learning status. Existing AI-assisted code is not evidence of independent understanding. Status below is based on static source inspection and saved notebook output where explicitly noted; independent raw-data execution has not been verified; synthetic test results are recorded explicitly where performed.

## Current learning focus

Understand the existing data pipeline before adding more functionality.

**Next exact action:** Restart the notebook kernel and Run All locally on the actual raw dataset, including the cleaned label audit and its regression checks. Verify outputs and commit only safe aggregates; then close P01 and begin PSA-02 Data Cleaning.

Do not advance to TextCNN until the data-to-tensor pipeline is understood.

## Implementation backlog

| ID | Stage | Code status / missing evidence |
| --- | --- | --- |
| P00 | Project setup | README, package layout and environment file exist. Align API contract and evaluation criteria before release. |
| P01 | Data audit | Partial: overlap and word-length checks exist; sample counts recorded from saved notebook output (train 56,700; dev 6,300; test 7,000); raw train class balance recorded (SAD 28,350 and HAPPY 28,350, each 50%); all three split label-ID mappings passed in Pooya's saved output (HAPPY=0, SAD=1, no missing labels/IDs; dev 3,150 and test 3,500 per class); cleaned audit passed 10 synthetic checks; raw train data quality and exact cross-split text overlap reviewed (all zero issues in saved outputs); train whitespace word-length statistics recorded from saved output (min 4, max 361, mean 18.6132, median 14, P95 49); final findings and preprocessing decisions documented in notebook Section 7; exact dataset ID/revision/license remain unverified and explicitly recorded; clean-kernel verification remains the EDA completion gate. |
| P02 | Preprocessing | Partial: normalizer, Dataset and train loader exist; tokenizer is a stub, vocabulary, integer encoding, padding and clean split policy are missing; initial normalization regression tests added, runtime results not yet recorded. |
| P03 | Baselines | Pending: majority class and TF-IDF + logistic regression. |
| P04 | TextCNN | Scaffold only: missing module initialization, valid embedding arguments, convolutions, pooling and forward. |
| P05 | Training and checkpoint | Pending. |
| P06 | Evaluation and model card | Pending. |
| P07 | Python inference API | Pending. |
| P08 | Go gateway | Pending. |
| P09 | End-to-end tests | Pending. |
| P10 | Demo and release | Pending. |

## Learning checkpoints

Mark a checkpoint complete only after independently explaining the concept and completing a small exercise. Initially all checkpoints are unverified, not necessarily unknown.

- [ ] Read a split into a pandas DataFrame; explain its columns and dtypes.
- [ ] Understand class distribution, duplicate comments, split overlap and leakage.
- [ ] Explain and test the existing Persian normalizer, including Unicode variants and ZWNJ.
- [ ] Implement simple tokenization and explain punctuation/negation choices.
- [ ] Build a train-only vocabulary with PAD and UNK, then encode text.
- [ ] Explain Dataset vs DataLoader and implement numeric batching/padding.
- [ ] Implement and evaluate baseline classifiers.
- [ ] Implement TextCNN and explain every tensor shape.
- [ ] Train, evaluate, save and reload the model.
- [ ] Serve predictions through Python and Go.

## Known review findings

- `explore_data.py`: the overlap comment says same label, but the join only uses comment text; word counts are calculated twice. Check overlap after normalization, and decide a leakage-safe policy before training.
- `preprocessing/normalization.py`: existing normalization moved without behavior changes; `preprocessing/tokenization.py` remains a stub. Legacy imports are retained.
- `dataset.py`: batches contain text strings and labels, not token-ID tensors; preserve the verified label contract during preprocessing.
- `models/textcnn.py`: constructor lacks `super().__init__()` and required embedding arguments; no forward implementation.
- Environment dependency versions and local execution have not been verified.

## Session log

### 2026-12-06 — repository review
- Reviewed AI-assisted implementation and separated code progress from learning verification.
- Next: explain and run the existing data reader and exploration checks.
- No application code changed.

### Template for the next session
- Date:
- Code changes / observed results:
- Concepts explained independently:
- Unresolved questions:
- Next exact action:

### 2026-12-08 — structure refactor
- Extracted existing normalization and unfinished tokenization into a shared preprocessing package; preserved legacy imports.
- Added synthetic normalization regression tests and an architecture guide.
- No EDA, model, or training implementation was completed by this refactor. P01 and P02 remain partial; independent learning checkpoints remain unchanged.

### 2026-12-08 — EDA notebook decision
- Pooya chose Jupyter Notebook as the primary EDA workspace, with structured sections, useful charts and written observations.
- Added a notebook scaffold reusing the existing split-overlap and word-count code; kept the original script untouched. Remaining exercises are TODOs.
- No new dataset metrics or runtime results verified. P01 remains partial. Notebook dependencies can be installed using the README instructions.

### 2026-12-08 — sample counts reviewed and merged
- PR #2 merged TECH-record-sample-count; author's sample-count code and saved stdout preserved in notebooks/eda.ipynb.
- Saved output: train 56,700 (81%), dev 6,300 (9%), test 7,000 (10%), total 70,000. Independently rerunning the dataset remains pending.
- Marked only the sample-count subtask complete. Consolidated the previous EDA scaffold into the author's notebook; next: train class distribution.

### 2026-12-08 — class distribution reviewed and merged
- PR #3 merged TECH-class-distribution. Pooya implemented train schema, class-count and percentage table and bar chart. Saved results: 56,700 rows, 3 columns; SAD and HAPPY each 28,350 (50%).
- Review follow-up removed redundant comment counts/import, avoided shadowing pyplot (`ax`), added explicit `plt.show()`, recorded observations and preserved original table/chart outputs. Setup now reports a missing kernel working directory clearly; the stale error output was cleared, not treated as proof of repair.
- Added label/ID audit code at Pooya's request; it is unexecuted and the observed mapping remains unknown. No independent dataset execution or clean-kernel verification. P01 remains partial. Next: verify label mapping and move to data quality; no need to redo completed checks.

### 2026-12-11 — train label mapping audit reviewed
- Pooya ran the train audit and shared its output: HAPPY=0 and SAD=1, each 28,350 samples; one unique ID per label, one unique label per ID, zero rows with missing label or ID, one-to-one binary mapping=True.
- Reviewed the reported output; IDs 0 and 1 are suitable class indices for a two-output CrossEntropyLoss classifier. Marked the train mapping subtask complete, not the whole EDA or independent learning checkpoint.
- Notebook output has not been independently rerun or verified on GitHub in this session; dev/test consistency and clean-kernel verification remain pending.
- Next: section 4 Data Quality, beginning with missing values and empty comments. Documentation only; no application or notebook code changed.

### 2026-12-12 — data quality and split overlap reviewed
- PR #4 squash-merged `TECH/data_quality` into main (`c153058aab2db4c0e7be652b0235c6677f148a42`). Saved notebook output confirms train missing values, whitespace-only text, exact duplicate comments and conflicting label groups all zero; 56,700 unique comments each have one label. All three pairwise raw-text overlaps and three-way overlap are zero.
- Removed raw review preview from the final notebook and documented findings; preserved author's aggregate outputs. No raw-data execution or clean-kernel rerun was performed during review; no combined CI statuses reported. Raw preview may still exist in historical source-branch commits. Exact duplicate rows are logically zero given zero duplicate comments, not a separately saved count.
- Next: text length distribution; dev/test label checks, final findings and clean-kernel verification remain pending. Normalized and near-duplicate leakage remain unverified. EDA is not yet complete.

### 2026-12-15 — text length analysis reviewed
- Reviewed `TECH/text-length-analysis`: author's saved output reports min 4, max 361, mean 18.61320987654321, median 14, P95 49 (higher interpolation). Histogram output was present. Counts use whitespace splitting on train only, not the final tokenizer.
- Improved named summary table, explicit axes and P95 legend, figure layout, and documented implications. Cleared the modified cell's previous outputs to avoid presenting them as execution of revised code. Original results retained in observations and TASKS.md.
- P01 remains partial. No independent dataset execution, test run or clean-kernel verification; no training or tokenizer changes. Next: dev/test mapping and final EDA findings, then rerun the notebook.

### 2026-12-15 — cross-split label audit reviewed
- Pooya implemented reusable mapping validation using dictionary iteration, zip, dict comparison and dynamic PASS/FAIL. Saved outputs show HAPPY=0 and SAD=1 in train/dev/test, zero missing label/ID rows and balanced counts (28,350 / 3,150 / 3,500 per class, respectively).
- Refactored audit into named validation checks and two compact tables; removed repeated print/display calls from the validator. Kept observed pair counts, including missing pairs, and used non-missing pairs for dictionary conversion. Added 10 synthetic regression cases; all passed in an independent review environment (pandas 2.2.3). ID checks validate values, not strict dtype.
- Original aggregate audit results preserved in notebook markdown; revised audit outputs cleared pending local execution. Pooya's saved rerun of the revised length table/plot matches earlier statistics. No independent execution of raw data or clean-kernel Run All.
- P01 remains partial: next finish Section 7 observations and provenance, then run all cells from a clean kernel. Learning checkpoints are not marked independently verified by this review.

### 2026-12-15 — final EDA findings documented
- Completed notebook Section 7 with evidence, implications, proposed preprocessing decisions and open questions; documented dataset provenance fields and explicitly identified the exact Hugging Face dataset ID, revision and license as unknown.
- Recorded train-only vocabulary fitting, dev-based model selection, test reservation, post-normalization leakage checks, preservation of long reviews and evaluation metrics. These are proposed decisions, not implemented preprocessing or measured model scores.
- Documentation is complete; P01 remains pending only its local execution/output verification gate. Raw data and executable notebook cells were not changed or independently run. Next implementation task is PSA-02 Data Cleaning after the clean-kernel Run All.
