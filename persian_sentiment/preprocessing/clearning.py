import pandas as pd


def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    cleaned_df = df.copy()

    cleaned_df = cleaned_df.dropna(subset=["comment"])

    condition = cleaned_df["comment"].str.strip() != ""

    cleaned_df = cleaned_df[condition]

    return cleaned_df