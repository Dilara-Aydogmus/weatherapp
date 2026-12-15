from fastapi import FastAPI

app = FastAPI(title="Weather Recommendation AI Service")

@app.get("/api/health")
def get_health_status():
    return {
        "status": "ok",
        "service": "ai-service",
    }