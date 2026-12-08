# Project Progress — Persian Sentiment Analysis

Last reviewed: 2026-12-08
Previous full source review: `086dffd1861843e0b407b3ad3d7ea0d626f62bea`; notebook planning update based on `45066c203a9019ee7024712110666b3ba470253f`.

This tracker separates implementation status from learning status. Existing AI-assisted code is not evidence of independent understanding. Status below is based on static source inspection; raw data, execution results, tests and metrics have not been verified.

## Current learning focus

Understand the existing data pipeline before adding more functionality.

**Next exact action (20–30 min):** Open `notebooks/01_data_exploration.ipynb`, select the project kernel, run the setup cell and complete the dataset overview and class distribution sections. Reuse existing `explore_data.py` checks. Record observed results; do not redo verified work. Continue PSA-01 in TASKS.md.

Do not advance to TextCNN until the data-to-tensor pipeline is understood.

## Implementation backlog

| ID | Stage | Code status / missing evidence |
| --- | --- | --- |
| P00 | Project setup | README, package layout and environment file exist. Align API contract and evaluation criteria before release. |
| P01 | Data audit | Partial: overlap and word-length checks exist; observed counts, label balance, conflicting labels, source/version/license and deduplication decisions not recorded. |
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
- `dataset.py`: batches contain text strings and labels, not token-ID tensors; verify label mapping.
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
