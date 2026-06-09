import time

from src.models.evaluate import (
    calculate_metrics,
)


def evaluate_model(
    model,
    model_name,
    X_train,
    y_train,
    X_valid,
    y_valid,
):

    start_fit = time.time()

    model.fit(
        X_train,
        y_train,
    )

    fit_time = (
        time.time()
        - start_fit
    )

    start_predict = time.time()

    y_pred = model.predict(
        X_valid,
    )

    predict_time = (
        time.time()
        - start_predict
    )

    metrics = calculate_metrics(
        y_valid,
        y_pred,
    )

    results = {
        "model": model_name,
        **metrics,
        "fit_time_sec": fit_time,
        "predict_time_sec": predict_time,
    }

    return (
        results,
        y_pred,
        model,
    )