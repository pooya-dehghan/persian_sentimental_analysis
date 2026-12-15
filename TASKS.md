# Persian Sentiment Analysis — Tasks

## Sprint 01 — Data Pipeline

**Goal:** Convert raw Snappfood reviews into valid, reproducible inputs for the model.  
**Current task:** PSA-01 — Final local verification (Restart Kernel & Run All). Next implementation: PSA-02 — Data Cleaning.  
**Estimated effort:** approximately 5–8 hours, excluding additional learning or debugging.

These IDs are sprint-local subtasks of roadmap P01 (EDA) and P02 (preprocessing), not replacements for the P00–P10 roadmap in [PROGRESS.md](PROGRESS.md). See [architecture](docs/architecture.md) for module responsibilities.

Check an item only after completing and reviewing it. Existing code is a starting point, not proof that the task is done. Estimates are planning guidance, not deadlines.

## PSA-01 — Complete EDA (45–60 min)

**Primary entry point:** [`notebooks/eda.ipynb`](notebooks/eda.ipynb)  
**Existing work to reuse:** `explore_data.py` (retained; no need to reimplement completed checks).

- [x] Inspect and record sample counts for train, dev, and test. (Reviewed saved notebook output, PR #2.)
- [x] Calculate train class counts and proportions; display a table and bar chart. (Reviewed saved output, PR #3.)
  - [x] Run the train label/label_id mapping audit and record its actual result. (Pooya's reported output, reviewed 2026-12-11: HAPPY=0, SAD=1; 28,350 each; zero missing labels or IDs; one-to-one mapping passed.)
  - [x] Verify the same mapping and valid IDs in dev and test. (Author's saved output: HAPPY=0, SAD=1; dev 3,150 each, test 3,500 each; zero missing rows and PASS for all splits. Observed results preserved in notebook markdown; cleaned report pending local rerun.)
  - [x] Test label audit against synthetic edge cases (10/10 passed in review; regression cell added).
- [x] Check train missing/empty values, duplicate comments and conflicting labels; review cross-split exact-text overlap. (Saved outputs reviewed, PR #4.)
- [x] Calculate min, max, mean, median, and P95 whitespace word lengths on train; plot a histogram and mark P95. Author's saved numerical output and revised labeled table/plot reviewed; clean-kernel Run All still pending.
- [x] Document actual observations and proposed preprocessing decisions; record dataset source/version/license or explicitly note what remains unverified. (Notebook Section 7; exact Hugging Face dataset ID, revision and license remain unknown.)

- [ ] Restart the notebook kernel and Run All successfully; clear private review-text outputs before committing.

**Final findings (2026-12-15):** Section 7 is complete. The raw dataset is unchanged. Before closing PSA-01, rerun the notebook locally with the actual dataset, verify the cleaned label report and regression tests, and commit only safe aggregate outputs. Verify exact source/revision/license before redistribution or release.

**Review note (2026-12-15):** Lengths are whitespace-separated word counts from the author's saved output, not final tokenizer lengths. Revised length chart/table were rerun by Pooya. Cleaned label audit report requires a local rerun; raw dataset execution has not been independently verified.

**Definition of Done:** The notebook runs top-to-bottom, includes useful labeled visualizations and records actual data quality and distribution findings with evidence and justified proposed decisions. No need to delete long texts or change raw data during EDA.

Record results here or link to a report:

| Metric | Result |
| --- | --- |
| Total train samples | 56,700 |
| Total dev samples | 6,300 |
| Total test samples | 7,000 |
| Total samples | 70,000 |
| HAPPY count / proportion | 28,350 / 50% |
| SAD count / proportion | 28,350 / 50% |
| Missing comments (train) | 0 |
| Missing labels (train) | 0 (reported audit output) |
| Missing label IDs (train) | 0 (reported audit output) |
| Label mapping (all splits) | HAPPY=0, SAD=1; all PASS in author's saved output |
| Dev class counts | HAPPY 3,150; SAD 3,150 |
| Test class counts | HAPPY 3,500; SAD 3,500 |
| Missing label/ID rows (all splits) | 0 per split (author's saved output) |
| Synthetic label audit tests | 10/10 passed (review environment, pandas 2.2.3) |
| Empty/whitespace comments and labels (train) | 0 each |
| Duplicate comments (train) | 0 |
| Exact duplicate rows (train) | 0 implied by unique comments; not separately executed |
| Conflicting raw-text labels (train) | 0 |
| Raw-text overlap across splits | 0 for each pair and all three |
| Min word length | 4 |
| Max word length | 361 |
| Mean word length | 18.6132 |
| Median word length | 14 |
| P95 word length | 49 (higher interpolation) |

## PSA-02 — Data Cleaning (30–45 min)

- [ ] Handle missing and empty comments.
- [ ] Validate labels and label IDs against the dataset contract.
- [ ] Decide a duplicate and conflicting-label policy that prevents leakage between splits.
- [ ] Record the number of excluded records and the reasons.

**Definition of Done:** A valid dataset and a reproducible cleaning procedure. Preserve raw files; document decisions before filtering.

## PSA-03 — Text Normalization (45–60 min)

**Existing code:** `persian_sentiment/preprocessing/normalization.py`  
**Existing tests:** `tests/test_normalization.py`

- [ ] Read and explain the existing normalizer line by line.
- [ ] Verify Arabic/Persian character and digit normalization.
- [ ] Verify whitespace, ZWNJ (half-space), and newline behavior.
- [ ] Verify preservation of emoji, punctuation, and other sentiment signals.
- [ ] Check cross-split overlap again after normalization; resolve leakage according to the agreed policy before training.
- [ ] Run the normalization unit tests and record results.

**Definition of Done:** A tested normalization function whose behavior is understood and reusable during training and inference.

## PSA-04 — Tokenization (30–45 min)

**Entry point:** `persian_sentiment/preprocessing/tokenization.py`

- [ ] Implement a simple tokenizer.
- [ ] Decide how to handle punctuation.
- [ ] Preserve negation and relevant sentiment signals.
- [ ] Write tokenization unit tests.

**Definition of Done:** Normalized text is converted into a deterministic list of tokens with tested behavior.

## PSA-05 — Vocabulary & Encoding (60–90 min)

- [ ] Calculate token frequencies using train only.
- [ ] Build a deterministic vocabulary.
- [ ] Define reserved PAD and UNK IDs.
- [ ] Implement token-to-ID encoding.
- [ ] Save and reload the vocabulary.

**Definition of Done:** Tokens are reproducibly mapped to integer IDs using the same vocabulary for train, dev, test, and inference.

## PSA-06 — Padding & Truncation (30–45 min)

- [ ] Measure token-length distribution on train after tokenization.
- [ ] Choose a length-management strategy using observed data.
- [ ] Implement padding and truncation where needed.
- [ ] Review potential loss of sentiment signals and minimum sequence length for CNN kernels.

**Definition of Done:** Integer sequences can be batched using a documented length and padding policy. Do not remove long comments merely because they are long.

## PSA-07 — Dataset & DataLoader (60–90 min)

**Existing code:** `persian_sentiment/dataset.py`

- [ ] Complete the SentimentDataset class.
- [ ] Implement batching and a collate function if needed.
- [ ] Create loaders for train, dev, and test.
- [ ] Verify tensor shapes, integer token IDs, and label dtypes.
- [ ] Write an integration test covering raw text through a numeric batch.

**Definition of Done:** A batch of token IDs and labels suitable for TextCNN, with verified shapes and reproducible transformations.

## Working rules

- Complete the current task before starting the next; reuse existing implementation where appropriate.
- Pooya implements the learning exercises; use hints and code review before requesting full solutions.
- Record actual results and remaining blockers in [PROGRESS.md](PROGRESS.md).
- Fit learned preprocessing parameters on train only; select models/settings with dev; reserve test for final evaluation.
- Keep raw datasets and generated artifacts out of Git.
- Run the existing standard-library tests with `python -m unittest discover -s tests -v`.

## Next sprint (not started)

After the data pipeline, implement and evaluate the simple baselines (majority class and TF-IDF + logistic regression), then TextCNN. Embedding belongs to the neural model, not the tokenizer. Baseline models may use a different input pipeline and do not require CNN padding.

