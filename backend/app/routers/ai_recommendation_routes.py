import httpx
from fastapi import APIRouter, HTTPException
from app.routers.weather_routes import get_weather
from app.schemas.recommendation_request import OutfitRecommendationRequest

ai_recommendation_router = APIRouter()
AI_SERVICE_URL = "http://127.0.0.1:8001/api/recommendations"

@ai_recommendation_router.post("/api/recommendations")
def create_outfit_recommendation(outfit_recommendation_request: OutfitRecommendationRequest):
    weather = get_weather(latitude=outfit_recommendation_request.latitude, longitude=outfit_recommendation_request.longitude,)
    ai_service_request_data = {
        "user_id": outfit_recommendation_request.user_id,
        "temperature_c": weather["temperature_c"],
        "apparent_temperature_c": weather["apparent_temperature_c"],
        "humidity_percent": weather["humidity_percent"],
        "precipitation_probability_percent": weather["precipitation_probability_today_percent"],
        "wind_speed_kmh": weather["wind_speed_kmh"],
    }

    try:
        ai_service_response = httpx.post(AI_SERVICE_URL, json=ai_service_request_data, timeout=10.0,)
        ai_service_response.raise_for_status()

    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="AI öneri servisi zamanında yanıt vermedi",)

    except httpx.HTTPError:
        raise HTTPException(status_code=502, detail="AI öneri servisine ulaşılamadı",)

    return ai_service_response.json()