import pandas as pd

from sklearn.metrics import (
    confusion_matrix,
)


def build_confusion_matrix(
    y_true,
    y_pred,
):

    return confusion_matrix(
        y_true,
        y_pred,
    )


def get_top_confusions(
    cm,
    top_n: int = 30,
) -> pd.DataFrame:

    cm = cm.copy()

    for i in range(
        len(cm)
    ):
        cm[i, i] = 0

    pairs = (
        pd.DataFrame(cm)
        .stack()
        .reset_index()
    )

    pairs.columns = [
        "true_class",
        "pred_class",
        "count",
    ]

    pairs = (
        pairs
        .sort_values(
            "count",
            ascending=False,
        )
        .head(top_n)
    )

    return pairs