from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.models.common import HealthResponse
from app.routers import copilot, planning, scenarios


APP_VERSION = "0.1.0"

app = FastAPI(
    title="Workforce Intelligence Platform",
    version=APP_VERSION,
    description="A public-safe workforce planning portfolio app powered by synthetic data.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(planning.router, prefix="/api/v1")
app.include_router(scenarios.router, prefix="/api/v1")
app.include_router(copilot.router, prefix="/api/v1")


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok", version=APP_VERSION, data_mode="synthetic")


@app.get("/api/v1")
def api_index() -> dict:
    return {
        "name": "Workforce Intelligence Platform",
        "version": APP_VERSION,
        "data_mode": "synthetic",
        "routes": [
            "/api/v1/planning/overview",
            "/api/v1/planning/workforce-planning",
            "/api/v1/scenarios",
            "/api/v1/copilot/ask",
        ],
    }
