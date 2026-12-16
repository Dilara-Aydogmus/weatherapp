from pydantic import BaseModel, Field

class WeatherContextRequest(BaseModel):
    user_id: str = Field(min_length =1,)
    temperature_c: float = Field()
    apparent_temperature_c: float = Field()
    humidity_percent: float = Field(ge=0, le=100,)
    precipitation_probability_percent: float = Field(ge=0, le=100,)
    wind_speed_kmh: float = Field(ge=0)
