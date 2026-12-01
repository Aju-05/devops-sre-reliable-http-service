"""HTTP endpoints for the local SRE take-home service."""

from fastapi import FastAPI

app = FastAPI(
    title="SRE Take-Home Service",
    description="A small HTTP service running locally with Docker Compose.",
    version="1.0.0",
)


@app.get("/health")
def health() -> dict[str, str]:
    """Report that the process can serve HTTP requests."""
    return {"status": "ok"}


@app.get("/")
def service_info() -> dict[str, str]:
    """Return basic information about this service."""
    return {
        "service": "sre-takehome",
        "description": "Local FastAPI service for a DevOps and SRE take-home assignment.",
        "docs": "/docs",
    }
