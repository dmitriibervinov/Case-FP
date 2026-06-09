from pydantic import (
    BaseModel,
)


class PredictionRequest(
    BaseModel
):

    title: str

    description: str = ""


class PredictionResponse(
    BaseModel
):

    category_id: int

    category_name: str