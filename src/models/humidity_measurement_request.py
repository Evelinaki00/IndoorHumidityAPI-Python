
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field, field_validator


class HumidityMeasurementRequest(BaseModel):
    deviceId: str                   #kontrollerar att de ej är tomt
    type: Literal["humidity"]       #måste vara humidity
    location: Literal["inside"]     #måste vara inside
    value: float = Field(ge=0, le=100, allow_inf_nan=False) #måste vara mellan 0 och 100
    unit: Literal["%"]              #måste vara %
    timestamp: datetime             #mpste inneh¨lla tidszon

    @field_validator("deviceId")
    @classmethod
    def validate_device_id(cls, value):
        if not value.strip():
            raise ValueError("deviceId cannot be empty")
        return value

    @field_validator("timestamp")
    @classmethod
    def validate_timestamp(cls, value):
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("timestamp must include timezone")
        return value
