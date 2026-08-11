from fastapi import FastAPI

from backend.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.API_VERSION
)


@app.get("/")
def root():
    return {
        "application": settings.APP_NAME,
        "status": "Running",
        "version": settings.API_VERSION
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }