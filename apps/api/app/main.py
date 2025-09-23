from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routers import health, metrics, ingestion


@asynccontextmanager
async def lifespan(app: FastAPI):
    print(f"Starting API server on {settings.API_HOST}:{settings.API_PORT}")
    yield
    print("Shutting down API server")


app = FastAPI(
    title="Crypto Media Intelligence API",
    description="Competitive intelligence API for crypto media outlets",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, tags=["health"])
app.include_router(metrics.router, prefix="/api/metrics", tags=["metrics"])
app.include_router(ingestion.router, prefix="/api/ingestion", tags=["ingestion"])


@app.get("/")
async def root():
    return {
        "name": "Crypto Media Intelligence API",
        "version": "0.1.0",
        "status": "operational",
    }