# servidor/main.py --- Microservicio de IA (servidor) ---
from fastapi import FastAPI
from pydantic import BaseModel
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression

app = FastAPI(title="API de IA - Unidad 2")  # 1) el servidor
iris = load_iris()  # 2) entrena una sola vez
MODELO = LogisticRegression(max_iter=200).fit(iris.data, iris.target)
CLASES = iris.target_names  # setosa, versicolor, virginica


class Flor(BaseModel):  # 3) contrato de entrada
    largo_sepalo: float
    ancho_sepalo: float
    largo_petalo: float
    ancho_petalo: float


@app.get("/health")  # 4) saber si esta vivo
def health():
    return {"estado": "ok"}


@app.post("/predict")  # 5) predecir
def predict(flor: Flor):
    entrada = [[
        flor.largo_sepalo,
        flor.ancho_sepalo,
        flor.largo_petalo,
        flor.ancho_petalo,
    ]]

    i = int(MODELO.predict(entrada)[0])
    conf = float(MODELO.predict_proba(entrada).max())
    return {"clase": str(CLASES[i]), "confianza": round(conf, 3)}