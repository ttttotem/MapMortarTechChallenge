from pydantic import BaseModel, validator
from datetime import datetime
from enum import Enum


class WeatherCondition(Enum):
    SUNNY = "sunny"
    CLOUDY = "cloudy"
    RAINY = "rainy"


class WeatherReport(BaseModel):
    city_name: str
    temperature: int
    condition: WeatherCondition
    timestamp: datetime


class CreateWeatherReportRequest(BaseModel):
    city_name: str
    temperature: int
    condition: WeatherCondition

    @validator("temperature")
    def check_temperature(cls, v):
        if v < -273:
            raise ValueError("temperature cannot be below absolute zero")
        return v
