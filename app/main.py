from fastapi import FastAPI

from app.api.v1.router import api_router

app = FastAPI(
    title="Data Quality Monitor API",
    description="API for CSV data quality analysis",
    version="1.0.0",
)

app.include_router(api_router)