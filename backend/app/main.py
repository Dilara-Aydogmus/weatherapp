from fastapi import FastAPI
from app.routers.weather import weather_router

app = FastAPI(title="Weather Outfit API")
app.include_router(weather_router)

@app.get("/api/health")
def health():
    return {"status": "ok"}