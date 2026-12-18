import pandas as pd
from IPython.display import display


def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    report  = {
        "initial_rows" : len(df)
    }

    cleaned_df = df.copy()

    report["missing_comments"] = int(cleaned_df["comment"].isna().sum())

    cleaned_df = cleaned_df.dropna(subset=["comment"])

    report["empty_comments"] = int(cleaned_df["comment"].str.strip().eq("").sum())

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

   

    duplicate_mask = cleaned_df.duplicated(
        subset=["comment"], keep=False
    )

    duplicates = cleaned_df[duplicate_mask]

    label_count = duplicates.groupby("comment")["label"].nunique()

    conflict_mask = label_count > 1

    conflicting_comments = label_count[conflict_mask].index

    conflicting_rows_mask = cleaned_df["comment"].isin(conflicting_comments)

    cleaned_df = cleaned_df[~conflicting_rows_mask]

    before = len(cleaned_df)
    
    cleaned_df = cleaned_df.drop_duplicates(
        subset=["comment"],
        keep="first"
    )

    report["duplicate_rows_removed"] = before - len(cleaned_df)
    
    display(pd.Series(report))
    
    return cleaned_df

