import uvicorn
from fastapi import FastAPI
import json

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/results")
def results():
    with open("output.json") as f:
        return json.load(f)