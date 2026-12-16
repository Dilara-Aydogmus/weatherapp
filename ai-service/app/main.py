from fastapi import FastAPI
from app.routers.recommendation_feedback_routes import recommendation_router
app = FastAPI(title="Weather Recommendation AI Service",)
app.include_router(recommendation_router)

@app.get("/api/health")
def check_health():
    return{
        "status": "ok", "service": "ai-service"
    }