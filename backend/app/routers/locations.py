import httpx
from fastapi import APIRouter, HTTPException

OPEN_METEO_GEOCODING_URL = ("https://geocoding-api.open-meteo.com/v1/search")
locations_router = APIRouter()

@locations_router.get("/api/locations/search")
def search_locations(city_name: str):
    city_name = city_name.strip()

    if len(city_name) < 2:
        raise HTTPException(status_code=422, detail="Şehir adı en az iki harf olmalı",)

    city_request_parameters = {
        "name": city_name,
        "count": 5,
        "language": "tr",
    }


    try:
        geocoding_response = httpx.get(url=OPEN_METEO_GEOCODING_URL,
                                       params=city_request_parameters,
                                       timeout=10.0,)

        geocoding_response.raise_for_status()

    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="Şehir arama servisi zamanında yanıt vermedi",)

    except httpx.HTTPError:
        raise HTTPException(status_code=502, detail="Şehir arama servisine ulaşılamadı",)

    geocoding_response_data = geocoding_response.json()

    matching_locations = geocoding_response_data.get("results")
    if matching_locations is None:
        matching_locations = []

    location_results_to_use = []
    for location_data in matching_locations:
        location_result_to_use = {
            "name": location_data.get("name"),
            "country": location_data.get("country"),
            "administrative_area": location_data.get("admin1"),
            "latitude": location_data.get("latitude"),
            "longitude": location_data.get("longitude"),
            "timezone": location_data.get("timezone"),
        }

        location_results_to_use.append(location_result_to_use)

    return {
            "search": city_name,
            "results": location_results_to_use
        }