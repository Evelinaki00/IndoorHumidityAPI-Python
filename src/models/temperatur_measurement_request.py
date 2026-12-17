from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel


class TemperaturMeasurementRequest(BaseModel):
    sensorId: str
    measuredAt: datetime
    location: str
    temperature: Decimal
    temperatureUnit: str

