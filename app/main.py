# app/main.py
import os

from fastapi import FastAPI

app = FastAPI(title="PennilessTrack")

@app.get("/health")
def health():
    return {"status": "ok"}

import os

@app.get("/version")
def version():
    return {"version": "0.3"}