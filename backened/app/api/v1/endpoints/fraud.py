"""
Fraud Detection API Endpoints
Real-time fraud checks
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, Dict
from datetime import datetime

from app.services.fraud_engine import FraudEngine

router = APIRouter()
fraud_engine = FraudEngine()


class FraudCheckRequest(BaseModel):
    """Request for fraud check"""
    user_id: str
    id_number: str
    id_type: str = Field(..., description="Type: aadhaar, pan, passport")
    email: Optional[str] = None
    phone: Optional[str] = None
    ip_address: Optional[str] = None


class BlacklistRequest(BaseModel):
    """Request to add to blacklist"""
    identifier: str
    identifier_type: str = Field(..., description="Type: email, phone, ip")
    reason: str
    admin_id: str


@router.post("/check")
async def comprehensive_fraud_check(request: FraudCheckRequest):
    """
    Run comprehensive fraud check
    
    Returns:
        Fraud detection result
    """
    try:
        result = await fraud_engine.comprehensive_fraud_check(
            user_id=request.user_id,
            id_number=request.id_number,
            id_type=request.id_type,
            email=request.email,
            phone=request.phone,
            ip_address=request.ip_address
        )
        
        return {
            "user_id": request.user_id,
            "check_time": datetime.utcnow().isoformat(),
            "fraud_result": result,
            "is_fraud": result["is_fraud"],
            "action": result["action"],
            "risk_level": result["summary"]["risk_level"]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Fraud check failed: {str(e)}")


@router.post("/check/duplicate")
async def check_duplicate_id(id_number: str, id_type: str):
    """
    Check for duplicate ID (O(1) with Bloom filter)
    
    Returns:
        Duplicate detection result
    """
    try:
        result = await fraud_engine.check_duplicate_id(id_number, id_type)
        
        return {
            "check_time": datetime.utcnow().isoformat(),
            "duplicate_result": result,
            "is_duplicate": result["is_fraud"]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Duplicate check failed: {str(e)}")


@router.post("/check/velocity")
async def check_velocity(user_id: str, event_type: str = "verification"):
    """
    Check for velocity fraud
    
    Returns:
        Velocity fraud result
    """
    try:
        result = await fraud_engine.check_velocity_fraud(user_id, event_type)
        
        return {
            "user_id": user_id,
            "check_time": datetime.utcnow().isoformat(),
            "velocity_result": result,
            "is_abuse": result["is_fraud"]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Velocity check failed: {str(e)}")


@router.post("/blacklist/add")
async def add_to_blacklist(request: BlacklistRequest):
    """
    Add identifier to blacklist
    
    Returns:
        Blacklist result
    """
    try:
        result = await fraud_engine.add_to_blacklist(
            identifier=request.identifier,
            identifier_type=request.identifier_type,
            reason=request.reason
        )
        
        return {
            "admin_id": request.admin_id,
            "action_time": datetime.utcnow().isoformat(),
            "blacklist_result": result,
            "success": result["success"]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Blacklist add failed: {str(e)}")


@router.get("/health")
async def health_check():
    """Health check for fraud service"""
    return {
        "status": "healthy",
        "service": "fraud_detection",
        "methods": ["duplicate_id", "velocity", "blacklist"],
        "data_structures": {
            "bloom_filter": "O(1) duplicate detection",
            "count_min_sketch": "velocity tracking",
            "redis_set": "blacklist"
        }
    }
