import pandas as pd
from torch.utils.data import DataLoader, Dataset

from .data import read_split
from .preprocessing.normalization import normalize_persian
from .preprocessing.cleaning import clean_dataset

def prepare_train_data() -> pd.DataFrame:
    train = read_split("train")
    dev = read_split("dev")
    test = read_split("test")

    # Normalize training comments
    train["comment"] = (
        train["comment"]
        .fillna("")
        .map(normalize_persian)
    )

    # Clean normalized data
    train = clean_dataset(train)

    # Normalize held-out comments
    held_out = pd.concat([
        dev["comment"],
        test["comment"]
    ])

    held_out = set(
        held_out.dropna().map(normalize_persian)
    )

    # Remove cross-split overlap
    train = train[
        ~train["comment"].isin(held_out)
    ]

    return train.reset_index(drop=True)

class SentimentDataset(Dataset):
    """Normalize labeled comments once so each epoch can reuse them."""

    def __init__(
    self,
    frame: pd.DataFrame,
    *,
    normalized: bool = False
    ):
        rows = frame[["comment", "label_id"]].dropna()

        self.samples: list[tuple[str, int]] = []

        for comment, label_id in rows.itertuples(
            index=False, name=None
        ):
            text = comment if normalized else normalize_persian(comment)

            if text:
                self.samples.append((text, int(label_id)))

    def __len__(self) -> int:
        return len(self.samples)

    def __getitem__(self, index: int) -> tuple[str, int]:
        return self.samples[index]

def make_train_loader(batch_size: int = 32) -> DataLoader:
    train = prepare_train_data()

    dataset = SentimentDataset(
        train,
        normalized=True
    )

    return DataLoader(
        dataset,
        batch_size=batch_size,
        shuffle=True
    )
