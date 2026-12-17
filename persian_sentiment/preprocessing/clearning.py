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

    valid_label = cleaned_df["label_id"] == expected_ids
    valid_label = valid_label.fillna(False)

    cleaned_df = cleaned_df[valid_label]

    return cleaned_df

