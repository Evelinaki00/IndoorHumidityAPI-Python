
from uuid import UUID, uuid4

from fastapi import FastAPI, HTTPException, status

from src.models.temperature_measurement import TemperaturMeasurement
from src.models.temperature_measurement_request import TemperaturMeasurementRequest

app = FastAPI()

measurements = []


@app.get("/api/measurements/temperature", response_model=list[TemperaturMeasurement])
def get_all_measurements():
    return sorted(
        measurements,
        key=lambda measurement: measurement.measuredAt,
        reverse=True
    )


@app.get("/api/measurements/temperature/{measurementId}")
def get_measurement_by_id(measurementId: UUID):
    measurement = next(
        (
            measurement
            for measurement in measurements
            if measurement.measurementId == measurementId
        ),
        None
    )

    if measurement is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Measurement not found"
        )

    return measurement


@app.post(
    "/api/measurements/temperature",
    response_model=TemperaturMeasurement,
    status_code=status.HTTP_200_OK
)
def save_measurement(request: TemperaturMeasurementRequest):
    measurement = TemperaturMeasurement(
        measurementId=uuid4(),
        sensorId=request.sensorId,
        measuredAt=request.measuredAt,
        location=request.location,
        temperature=request.temperature,
        temperatureUnit=request.temperatureUnit
    )

    measurements.append(measurement)

    return measurement
