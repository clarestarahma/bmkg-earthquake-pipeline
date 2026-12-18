
from fastapi import FastAPI
from api.routes import earthquakes

app = FastAPI(
    title="BMKG Earthquake API",
    description="REST API for BMKG earthquake data",
    version="1.0.0"
)


@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy",
        "message": "BMKG Earthquake API is running"
    }

app.include_router(earthquakes.router)