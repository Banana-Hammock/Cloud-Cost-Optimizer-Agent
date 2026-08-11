from fastapi import FastAPI

from backend.core.config import settings
from backend.api.routes import router


app = FastAPI(

    title=settings.APP_NAME,

    version=settings.API_VERSION,

    description="AI-powered cloud cost optimization service."

)

app.include_router(router)


@app.get("/")
def root():

    return {

        "application": settings.APP_NAME,

        "status": "Running",

        "version": settings.API_VERSION,

    }