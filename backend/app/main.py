from fastapi import FastAPI
from app.routers.weather_routes import weather_router
from app.routers.location_search_routes import locations_router

app = FastAPI(title="Weather Outfit API")
app.include_router(weather_router)
app.include_router(locations_router)

@app.get("/api/health")
def health():
    return {"status": "ok"}