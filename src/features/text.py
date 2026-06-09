import pandas as pd


def build_text_features(
    df: pd.DataFrame,
) -> pd.DataFrame:

    df = df.copy()

    df["title_length"] = (
        df["title"]
        .str
        .len()
    )

    df["description_length"] = (
        df["description"]
        .str
        .len()
    )

    df["title_word_count"] = (
        df["title"]
        .str
        .split()
        .str
        .len()
    )

    df["description_word_count"] = (
        df["description"]
        .str
        .split()
        .str
        .len()
    )

    df["text"] = (
        df["title"]
        + " "
        + df["description"]
    )

    return df