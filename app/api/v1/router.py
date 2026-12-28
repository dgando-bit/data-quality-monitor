from fastapi import APIRouter

from app.api.v1.endpoints.health import router as health_router
from app.modules.datasets.router import router as datasets_router
from app.modules.profiling.router import router as profiling_router
from app.modules.quality.router import router as quality_router
from app.modules.dashboard.router import router as dashboard_router
from app.modules.exports.router import router as exports_router

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(health_router)
api_router.include_router(datasets_router)
api_router.include_router(profiling_router)
api_router.include_router(quality_router)
api_router.include_router(dashboard_router)
api_router.include_router(exports_router)