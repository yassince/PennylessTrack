# app/main.py
from fastapi import FastAPI

app = FastAPI(title="PennilessTrack")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/version")
def version():
    raise Exception("fallo a proposito")