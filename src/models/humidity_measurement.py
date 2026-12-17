from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class HumidityMeasurement(BaseModel):
    measurementId: UUID
    deviceId: str
    type: str
    location: str
    value: float
    unit: str
    timestamp: datetime