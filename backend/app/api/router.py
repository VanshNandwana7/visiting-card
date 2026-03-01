# backend/app/api/router.py

from fastapi import APIRouter
from app.api.v1 import (
    auth_routes,
    card_routes,
    admin_routes,
    upload_routes,
    export_routes,
)

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(auth_routes.router, prefix="/auth", tags=["Auth"])
api_router.include_router(card_routes.router, prefix="/cards", tags=["Cards"])
api_router.include_router(upload_routes.router, prefix="/upload", tags=["Upload"])
api_router.include_router(admin_routes.router, prefix="/admin", tags=["Admin"])
api_router.include_router(export_routes.router, prefix="/export", tags=["Export"])
rate_limit(f"upload:{current_user.id}")