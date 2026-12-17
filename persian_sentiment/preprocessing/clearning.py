import pandas as pd


def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    cleaned_df = df.copy()

    cleaned_df = cleaned_df.dropna(subset=["comment"])

    condition = cleaned_df["comment"].str.strip() != ""

    cleaned_df = cleaned_df[condition]

    expected_mapping = ({
        "HAPPY" : 0,
        "SAD" : 1
    })

    expected_ids = cleaned_df["label"].map(expected_mapping)

    cleaned_df["expcted_ids"] = expected_ids

    return cleaned_df

