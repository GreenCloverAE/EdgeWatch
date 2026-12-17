from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# class Telemery manages device_id, temperature, and humidity. Will keep track of the variables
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
    return data
