# OverView : 
this project is intended to give a api backed persian sentimental analysis model with accuracy of 90% .

project will be completed in few steps and for first part we train on labeled data already on hugging face , method we use will be supervised learning and we go through every data collected and kept in HF.

# Name : 
this project goes by name persian textCNN analysis.

# Api Contract : 
this project will recive a text with this body input : {text : string} , and will output something enum like output : {sentiment: positive|negative}

# limitations : 
this model is using snappfood free access sentimental data on hugging face and could have note achive a high rate of accuracy.

# input and output : 
 input : {text : چقدر این غذا بد بود} output : {sentiment : negative}
 input : {text : هوا عالیه خیلی خوبه و تمیز هست} output : {sentiment : positive}
 input : {text : یکی از چرت ترین چیزایی که دیدم} output : {sentiment : negative}

## Project layout

```text
data/
  raw/                   Original train.csv, dev.csv, and test.csv
  processed/             Cleaned or tokenized splits saved for reuse
persian_sentiment/
  data.py                Shared reader for the tab-separated CSV files
  preprocessing/
    normalization.py     Shared Persian text normalization
    tokenization.py      Tokenizer scaffold (not implemented yet)
  tokenizer.py           Compatibility imports
  dataset.py             Normalized reviews and the PyTorch training loader
  models/
    textcnn.py           PyTorch TextCNN scaffold
notebooks/               Primary EDA notebook and findings
explore_data.py          Existing EDA script (retained for reuse)
tests/                   Normalization regression tests
docs/architecture.md      Architecture and module responsibilities
artifacts/               Vocabulary, model checkpoints, and evaluation results
environment.yml          Conda environment and project dependencies
```

Git tracks the directory layout. Dataset files and generated artifacts stay local.

## Conda environment

For a fresh setup, run `conda env create -f environment.yml` from the project
root. If you already have the environment, activate it with
`conda activate persian_sentiment`. When project dependencies change, edit
`environment.yml` and apply the update with
`conda env update -n persian_sentiment -f environment.yml`.

## Run data exploration

Place the three Snappfood split files in `data/raw/`. EDA now lives in
[`notebooks/01_data_exploration.ipynb`](notebooks/01_data_exploration.ipynb).
Reuse the existing script rather than redoing completed checks.

From the project root, activate the environment and install notebook tools:

```bash
conda activate persian_sentiment
python -m pip install jupyterlab ipykernel matplotlib
jupyter lab
```

Open the notebook and select the project Python kernel. Complete the TODOs,
then restart the kernel and Run All. Keep raw files and review-text outputs
out of Git. The original `python explore_data.py` command still works as before
if its dependencies and data are available. See [TASKS.md](TASKS.md) for the active checklist.

## Model development

Read normalized comments and label IDs from `data/raw/train.csv` in batches.

```python
from persian_sentiment.dataset import make_train_loader

train_loader = make_train_loader(batch_size=32)
comments, label_ids = next(iter(train_loader))
print(comments[0], label_ids[0].item())
```

The dataset normalizes each review once and skips rows with missing labels or
empty or missing text. `normalize_persian` in `persian_sentiment/preprocessing/normalization.py`
uses Persian letters and digits, preserves half-spaces inside words, and trims
and collapses whitespace. Batches contain text strings and integer label tensors.

Apply the same text normalization to every split and to incoming reviews. Build
the vocabulary from the training split, use the dev split to select the model,
and use the test split for final evaluation. Save the vocabulary alongside the
checkpoint in `artifacts/` so predictions use the same token IDs as training.

## Architecture and tests

See [the architecture guide](docs/architecture.md) for responsibility boundaries and the planned training/inference pipelines. The old tokenizer import path remains compatible.

```bash
python -m unittest discover -s tests -v
```
