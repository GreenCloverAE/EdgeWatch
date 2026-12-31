from datetime import datetime
from fastapi import FastAPI
from fastapi import Query
from pydantic import BaseModel, Field
from database import insert_telemetry, get_telemetry


app = FastAPI()

# class Telemery defines device_id, temperature, and humidity.similar to structure in C.


class Telemetry(BaseModel):
    device_id: str = Field(min_length=1, max_length=50)
    temperature: float = Field(allow_inf_nan=False)
    humidity: float = Field(ge=0, le=100)


class TelemetryResponse(Telemetry):
    id: int
    timestamp: datetime


@app.get("/")
def root():
    return {"message": "EdgeWatch API is running"}

# connect to FastAPI


@app.post("/telemetry")
def receive_telemetry(data: Telemetry):
    insert_telemetry(data.device_id, data.temperature, data.humidity)
    return data


@app.get("/telemetry", response_model=list[TelemetryResponse])
def obtain_telemetry(limit: int = Query(default=100, ge=1, le=100),
                     device_id: str |
                     None = Query(default=None, min_length=1, max_length=50)):
    data = get_telemetry(limit, device_id)
    return data
