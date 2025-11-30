from fastapi import APIRouter
from .v1.epm_router import router as epm_router

api_router = APIRouter()
api_router.include_router(epm_router, prefix="/v1")

