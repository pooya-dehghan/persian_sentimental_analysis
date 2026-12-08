# Project architecture

The project uses a small Python package rather than a full hexagonal architecture.
Keep the existing data reader, Dataset, model scaffold and EDA entry point. Add
modules only when an actual responsibility appears.

## Current structure

- `data/raw/`: immutable source splits, local only.
- `data/processed/`: optional derived data, local only.
- `notebooks/01_data_exploration.ipynb`: primary EDA workspace, aggregate tables, charts and findings; imports the shared data reader.
- `explore_data.py`: original exploratory script retained for reference and reuse, not a production dependency.
- `persian_sentiment/data.py`: read raw TSV splits.
- `persian_sentiment/dataset.py`: dataset construction and batching (currently text and labels).
- `persian_sentiment/preprocessing/normalization.py`: existing deterministic Persian text normalization.
- `persian_sentiment/preprocessing/tokenization.py`: tokenization scaffold, intentionally unfinished.
- `persian_sentiment/tokenizer.py`: compatibility imports for existing code.
- `persian_sentiment/models/`: model definitions; TextCNN is still a scaffold.
- `tests/`: regression tests, starting with normalization.
- `artifacts/`: local generated vocabulary, checkpoints and metrics.
- `environment.yml`: existing Conda dependency definition.

## Responsibility boundaries

Training: raw train split -> data reader -> preprocessing -> Dataset/DataLoader
-> model/training -> evaluation and saved artifacts.

Inference (future): input text -> same normalization and tokenization ->
saved vocabulary/encoding -> trained model -> prediction -> API.

Fit vocabularies and other learned transforms using train only; choose
hyperparameters on dev. Reserve test for final evaluation. Check for overlap
after normalization before training. Avoid importing EDA scripts or notebooks into runtime
modules. EDA guides preprocessing design; it does not modify raw splits.

## Add when needed, not now

1. Vocabulary, encoding, and padding modules after tokenization is understood.
2. Simple majority and TF-IDF/logistic regression baselines before TextCNN.
3. Training and evaluation modules when runnable models exist.
4. Inference and API modules once artifacts can be saved and loaded.

No training loop, baseline, tokenizer algorithm, model implementation,
new dependencies or raw dataset is introduced by this structural refactor.
See PROGRESS.md for implementation and learning checkpoints.

## Test command

From the repository root:

```bash
python -m unittest discover -s tests -v
```

The initial normalization tests use only the Python standard library and
synthetic text; they do not require pandas, torch or the Snappfood dataset.
