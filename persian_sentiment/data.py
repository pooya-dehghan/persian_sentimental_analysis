from pathlib import Path
from typing import Literal

import pandas as pd


RAW_DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"


def read_split(split: Literal["train", "dev", "test"]) -> pd.DataFrame:
    """Read one tab-separated Snappfood split, preserving its original row index."""
    return pd.read_csv(RAW_DATA_DIR / f"{split}.csv", sep="\t", index_col=0)
