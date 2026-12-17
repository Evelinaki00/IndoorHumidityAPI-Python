from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel


class TemperaturMeasurement(BaseModel):
    measurementId: UUID
    sensorId: str
    measuredAt: datetime
    location: str
    temperature: Decimal
    temperatureUnit: str


