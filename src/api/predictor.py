from pathlib import Path

import joblib

from src.features.preprocessing import (
    lemmatize_text,
)


ROOT_DIR = (
    Path(__file__)
    .resolve()
    .parents[2]
)

ARTIFACTS_DIR = (
    ROOT_DIR
    / "artifacts"
)


MODEL_PATH = (
    ARTIFACTS_DIR
    / "final_model.joblib"
)

CATEGORIES_PATH = (
    ARTIFACTS_DIR
    / "categories.joblib"
)


class Predictor:

    def __init__(self):

        self.model = joblib.load(
            MODEL_PATH
        )

        self.categories = joblib.load(
            CATEGORIES_PATH
        )

        self.category_mapping = (
            self.categories
            .set_index(
                "category_id"
            )["name"]
            .to_dict()
        )

    def predict(
        self,
        title: str,
        description: str,
    ) -> dict:

        text = (
            f"{title} {description}"
        )

        text = lemmatize_text(
            text
        )

        category_id = int(
            self.model.predict(
                [text]
            )[0]
        )

        category_name = (
            self.category_mapping[
                category_id
            ]
        )

        return {
            "category_id": category_id,
            "category_name": category_name,
        }


predictor = Predictor()