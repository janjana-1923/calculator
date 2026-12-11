"""Route registry for API version 1."""

from fastapi import APIRouter

from app.api.v1.endpoints.addition import router as addition_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(addition_router, tags=["addition"])
