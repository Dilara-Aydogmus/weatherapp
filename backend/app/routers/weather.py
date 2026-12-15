import httpx
from fastapi import APIRouter, HTTPException, Query

OPEN_METEO_FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
weather_router = APIRouter()

@weather_router.get("/api/weather")
def get_weather(latitude: float, longtitude: float):
    if latitude < -90 or latitude > 90:
        raise HTTPException(
            status_code=422,
            detail="Enlem -90 ile 90 arasında olmalıdır.",
        )
    if longtitude < -180 or longtitude > 180:
        raise HTTPException(
            status_code=422,
            detail="Boylam -180 ile 180 arasında olmalıdır.",
        )

    request_parameters = {
        "latitude": latitude,
        "longitude": longitude,
        "current:": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "apparent_temperature,"
            "precipitation,"
            "weather_code,"
            "wind_speed_10m"
        ),
        "daily": "precipitation_probability_max",
        "forecast_days": 1,
        "timezone": "auto",
    }

    try:
        open_meteo_response = httpx.get(
            url=OPEN_METEO_FORECAST_URL,
            params=request_parameters,
            timeout=10.0,
        )
        open_meteo_response.raise_for_status()


    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="Open-Meteo yanıt vermedi.",)

    except httpx.HTTPError:
        raise HTTPException(status_code=502, detail="Open-Meteo hava verisini alamadı",)


    open_meteo_response_data = open_meteo_response.json()

    current_weather_data = open_meteo_response_data.get("current")
    daily_weather_data = open_meteo_response_data.get("daily")

    if current_weather_data is None or daily_weather_data is None:
        raise HTTPException(status_code=502, detail="Open-Meteo yanıtında beklenen hava verileri bulunamadı.",)


    daily_precipitation_probabilities = daily_weather_data.get("precipitation_probability_max",)
    daily_precipitation_probability = daily_precipitation_probabilities[0]

    if not daily_precipitation_probabilities:
        raise HTTPException(status_code=502, detail="Open-Meteo günlük yağış olasılığını göndermedi",)


    weather_response = {
        "location": {
            "latitude": open_meteo_response_data.get("latitude"),
            "longitude": open_meteo_response_data.get("longitude"),
            "timezone": open_meteo_response_data.get("timezone"),
        },
        "observed_at": current_weather_data.get("time"),
        "temperature_c": current_weather_data.get("temperature_2m"),
        "apparent_temperature_c": current_weather_data.get("apparent_temperature"),
        "humidity_percent": current_weather_data.get("relative_humidity_2m"),
        "precipitation_mm": current_weather_data.get("precipitation"),
        "precipitation_probability_today_percent": daily_precipitation_probability,
        "wind_speed_kmh": current_weather_data.get("wind_speed_10m"),
        "weather_code": current_weather_data.get("weather_code"),
    }

    return weather_response