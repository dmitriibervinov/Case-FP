from pathlib import Path

from fastapi import (
    FastAPI,
    Request,
)

from fastapi.responses import (
    HTMLResponse,
)

from fastapi.templating import (
    Jinja2Templates,
)

from src.api.predictor import (
    predictor,
)

from src.api.schemas import (
    PredictionRequest,
    PredictionResponse,
)


app = FastAPI(
    title="Marketplace Category Classifier",
)


ROOT_DIR = (
    Path(__file__)
    .resolve()
    .parents[2]
)

templates = Jinja2Templates(
    directory=str(
        ROOT_DIR
        / "templates"
    )
)


@app.get(
    "/",
    response_class=HTMLResponse,
)
def home(
    request: Request,
):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={},
    )


@app.post(
    "/predict",
    response_model=PredictionResponse,
)
def predict(
    data: PredictionRequest,
):

    result = predictor.predict(
        title=data.title,
        description=data.description,
    )

    return PredictionResponse(
        **result
    )