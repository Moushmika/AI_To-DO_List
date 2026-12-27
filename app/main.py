from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.config import settings

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield

app = FastAPI(
    title=settings.APP_NAME,
    description="An AI-Powered personal productivity platform that tracks time and work to do.",
    version="1.0.0",
    lifespan=lifespan,
)

@app.get("/")
def home():
    return{
        "message": "Welcome to AI-To-Do-Calendar",
        "status": "Running",
        "environment": settings.APP_ENV}

@app.get("/health")
def health_check():
    return{
        "status": "Healthy",
        "application": settings.APP_NAME
    }