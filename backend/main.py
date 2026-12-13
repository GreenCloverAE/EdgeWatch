from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Telemetry(BaseModel):
    device_id: str
    temperature: float
    humidity: float


@app.get("/")
def root():
    return {"message": "EdgeWatch API is running"}


@app.post("/telemetry")
def receive_telemetry(data: Telemetry):
    return data
