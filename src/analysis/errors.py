import pandas as pd


def get_errors(
    df: pd.DataFrame,
    y_true,
    y_pred,
) -> pd.DataFrame:

    errors = df.copy()

    errors["y_true"] = y_true

    errors["y_pred"] = y_pred

    errors = errors[
        errors["y_true"]
        !=
        errors["y_pred"]
    ]

    return errors