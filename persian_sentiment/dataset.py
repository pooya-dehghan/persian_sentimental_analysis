import pandas as pd
from torch.utils.data import DataLoader, Dataset

from .data import read_split
from .preprocessing.normalization import normalize_persian


class SentimentDataset(Dataset):
    """Normalize labeled comments once so each epoch can reuse them."""

    def __init__(self, frame: pd.DataFrame):
        rows = frame[["comment", "label_id"]].dropna()
        self.samples: list[tuple[str, int]] = []
        for comment, label_id in rows.itertuples(index=False, name=None):
            text = normalize_persian(comment)
            if text:
                self.samples.append((text, int(label_id)))

    def __len__(self) -> int:
        return len(self.samples)

    def __getitem__(self, index: int) -> tuple[str, int]:
        return self.samples[index]


def make_train_loader(batch_size: int = 32) -> DataLoader:
    """Read data/raw/train.csv and return shuffled batches of text and label IDs."""
    dataset = SentimentDataset(read_split("train"))
    return DataLoader(dataset, batch_size=batch_size, shuffle=True)
