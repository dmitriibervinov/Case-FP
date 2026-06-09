import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    f1_score,
    precision_score,
    recall_score,
)


def calculate_metrics(
    y_true,
    y_pred,
) -> dict:

    return {
        "accuracy": accuracy_score(
            y_true,
            y_pred,
        ),
        "f1_macro": f1_score(
            y_true,
            y_pred,
            average="macro",
        ),
        "f1_weighted": f1_score(
            y_true,
            y_pred,
            average="weighted",
        ),
        "precision_macro": precision_score(
            y_true,
            y_pred,
            average="macro",
        ),
        "recall_macro": recall_score(
            y_true,
            y_pred,
            average="macro",
        ),
        "precision_score" : precision_score(
            y_true,
            y_pred,
            average="macro",
            zero_division=0,
        ),
        "recall_score" : recall_score(
            y_true,
            y_pred,
            average="macro",
            zero_division=0,
        )
    }


def build_classification_report(
    y_true,
    y_pred,
) -> pd.DataFrame:

    return pd.DataFrame(
        classification_report(
            y_true,
            y_pred,
            output_dict=True,
        )
    ).T