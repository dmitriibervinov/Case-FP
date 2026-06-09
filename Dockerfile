FROM ubuntu:latest
LABEL authors="bervinov"

WORKDIR /app

COPY . .

RUN pip install --upgrade pip

RUN pip install
fastapi
uvicorn
jinja2
pandas
numpy
scikit-learn
pymorphy3
joblib

EXPOSE 7860

CMD ["uvicorn", "src.api.app", "--host", "0.0.0.0", "--port", "7860"]