# app/main.py
import os

from fastapi import FastAPI

app = FastAPI(title="PennilessTrack")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/version")
def version():
    if os.getenv("TESTING") != "1":
        raise Exception("fallo a proposito")
    return {"version": "0.2"}