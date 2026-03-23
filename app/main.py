from fastapi import FastAPI, UploadFile, File
import pandas as pd
import tempfile
from pydantic import BaseModel

from app.pipeline import process_row, process_csv

app = FastAPI()

class LogData(BaseModel):
    timestamp: float
    speed: float
    ttc: float
    brake_force: float
    steering_angle: float
    lane_position: str
    weather: str
    fcw: float
    fca: float

@app.get("/")
def home():
    return {"message": "Driving Insight AI API is running"}


@app.post("/analyze")
def analyze(data: LogData):
    result = process_row(data.model_dump())
    return result


@app.post("/analyze-batch")
async def analyze_batch(file: UploadFile = File(...)):
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(await file.read())
        tmp_path = tmp.name

    results = process_csv(tmp_path)

    return {"results": results}
