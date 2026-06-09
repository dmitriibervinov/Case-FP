import pandas as pd


def build_category_hierarchy(
    category_df: pd.DataFrame,
) -> pd.DataFrame:

    category_df = category_df.copy()

    category_df["depth"] = (
        category_df["name"]
        .str
        .count(r"\|")
    )

    levels = (
        category_df["name"]
        .str
        .split(
            "|",
            expand=True,
        )
    )

    levels.columns = [
        "level_1",
        "level_2",
        "level_3",
        "level_4",
    ]

    category_df = pd.concat(
        [
            category_df,
            levels,
        ],
        axis=1,
    )

    return category_df