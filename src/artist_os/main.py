"""
Artist-OS Server Entry Point

This is the main FastAPI application that serves as the "brain" for
e-ink devices in the thin-client architecture.

Run with:
    uvicorn artist_os.main:app --reload --host 0.0.0.0 --port 8080
"""

import logging
from contextlib import asynccontextmanager
from pathlib import Path
from typing import AsyncGenerator

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from artist_os.config import settings
from artist_os.routers import documents, kanban, render, sync

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Application lifespan manager for startup/shutdown."""
    logger.info("Starting Artist-OS server...")
    logger.info(f"Library path: {settings.library_path}")
    logger.info(f"Cache path: {settings.cache_path}")

    # Ensure directories exist
    settings.library_path.mkdir(parents=True, exist_ok=True)
    settings.cache_path.mkdir(parents=True, exist_ok=True)

    yield

    logger.info("Shutting down Artist-OS server...")


app = FastAPI(
    title="Artist-OS",
    description="Lo-fi e-ink device server for distraction-free computing",
    version="0.1.0",
    lifespan=lifespan,
)

# CORS for local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount routers
app.include_router(render.router, prefix="/render", tags=["rendering"])
app.include_router(documents.router, prefix="/api/documents", tags=["documents"])
app.include_router(kanban.router, prefix="/api/kanban", tags=["kanban"])
app.include_router(sync.router, prefix="/sync", tags=["sync"])


@app.get("/")
async def root() -> dict[str, str]:
    """Health check and API info."""
    return {
        "service": "Artist-OS",
        "version": "0.1.0",
        "status": "running",
        "docs": "/docs",
    }


@app.get("/health")
async def health() -> dict[str, str]:
    """Health check endpoint for monitoring."""
    return {"status": "healthy"}


def main() -> None:
    """Entry point for the CLI."""
    import uvicorn

    uvicorn.run(
        "artist_os.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
    )


if __name__ == "__main__":
    main()
