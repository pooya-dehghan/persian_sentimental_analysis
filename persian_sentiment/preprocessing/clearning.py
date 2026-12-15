import pandas as pd


def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    cleaned_df = df.copy()

    # Step 1: Remove null comments
    cleaned_df = cleaned_df["comment"].dropna()

    cleaned_df = cleaned_df["comment"].str.split() == ""
    # Step 2: Remove empty and whitespace-only comments

       

    return cleaned_df