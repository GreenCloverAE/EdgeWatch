from fastapi import FastAPI
from pydantic import BaseModel
from database import insert_telemetry

app = FastAPI()

# class Telemery defines device_id, temperature, and humidity.similar to structure in C.

class Telemetry(BaseModel): 
    device_id: str
    temperature: float
    humidity: float


@app.get("/")
def root():
    return {"message": "EdgeWatch API is running"}

# connect to FastAPI 
@app.post("/telemetry")
def receive_telemetry(data: Telemetry):
    insert_telemetry(data.device_id, data.temperature, data.humidity)
    return data
