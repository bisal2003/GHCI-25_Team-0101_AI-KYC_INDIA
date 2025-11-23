"""
API v1 Router
"""

from fastapi import APIRouter
from app.api.v1.endpoints import verification, liveness, fraud

api_router = APIRouter()

api_router.include_router(verification.router, prefix="/verify", tags=["verification"])
api_router.include_router(liveness.router, prefix="/liveness", tags=["liveness"])
api_router.include_router(fraud.router, prefix="/fraud", tags=["fraud"])
