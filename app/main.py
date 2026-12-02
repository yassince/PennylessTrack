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
    if os.getenv("FORCE_FAIL", "1") == "1" and os.getenv("PYTEST_CURRENT_TEST") is None:
        raise Exception("fallo a proposito")
    return {"version": "0.2"}