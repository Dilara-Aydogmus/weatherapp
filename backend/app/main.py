from fastapi import FastAPI

app = FastAPI(title="Weather Outfit API")
@app.get("/api/health")
def health():
    return {"status": "ok"}