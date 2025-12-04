import asyncio
import uvicorn
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.settings import settings
from app.api.v1.router import api_router
from app.services.bootstrap_service import bootstrap_local_stack

# Configure logging
logging.basicConfig(
    level=logging.INFO if not settings.debug else logging.DEBUG,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Whale Species API",
    description="API for whale species and image management",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

if settings.environment == "development":
    # Be permissive in development to avoid preflight issues across hosts
    app.add_middleware(
        CORSMiddleware,
        allow_origin_regex=".*",
        allow_credentials=False,
        allow_methods=["*"],
        allow_headers=["*"],
    )
else:
    # Production: use ALLOWED_ORIGINS from environment variable
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.allowed_origins,
        allow_credentials=True,
        allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
        allow_headers=["*"],
    )

app.include_router(api_router, prefix="/api/v1")


@app.on_event("startup")
async def initialize_local_dependencies() -> None:
    await asyncio.to_thread(bootstrap_local_stack)


@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "Whale Species API is running"}


@app.get("/")
async def root():
    return {
        "message": "Welcome to Whale Species API",
        "docs": "/docs",
        "version": "1.0.0",
    }


if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
