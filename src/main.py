
from uuid import uuid4

from fastapi import FastAPI, HTTPException, status

from src.models.humidity_measurement import HumidityMeasurement
from src.models.humidity_measurement_request import HumidityMeasurementRequest

app = FastAPI()

# Här sparas våra godkända mätningar
measurements = []


# Ta emot en ny luftfuktighetsmätning
@app.post(
    "/api/measurements/inside/humidity",
    response_model=HumidityMeasurement,
    status_code=status.HTTP_201_CREATED
)
def save_measurement(request: HumidityMeasurementRequest):

    measurement = HumidityMeasurement(
        measurementId=uuid4(),
        deviceId=request.deviceId,
        type=request.type,
        location=request.location,
        value=request.value,
        unit=request.unit,
        timestamp=request.timestamp
    )

    measurements.append(measurement)

    return measurement


# Hämta den senaste luftfuktighetsmätningen
@app.get("/api/measurements/inside/humidity")
def get_latest_measurement():

    if not measurements:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No humidity measurements have been received"
        )

    return measurements[-1]
