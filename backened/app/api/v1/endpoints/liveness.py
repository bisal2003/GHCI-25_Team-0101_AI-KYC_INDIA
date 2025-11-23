"""
Bio-Liveness API Endpoints
Real-time heartbeat + flash challenge verification
"""

from fastapi import APIRouter, HTTPException, UploadFile, File
from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from datetime import datetime
import numpy as np

from app.services.bio_liveness import BioLivenessService

router = APIRouter()
bio_liveness_service = BioLivenessService()


class HeartbeatRequest(BaseModel):
    """Request for rPPG heartbeat detection"""
    green_channel_values: List[float] = Field(
        ...,
        description="Time-series of green channel intensities (30-60 frames)",
        min_items=30
    )
    fps: float = Field(
        default=30.0,
        description="Frames per second of video capture",
        ge=20.0,
        le=60.0
    )
    user_id: str = Field(..., description="User identifier")


class FlashChallengeRequest(BaseModel):
    """Request for flash challenge verification"""
    brightness_values: List[float] = Field(
        ...,
        description="Brightness values during flash sequence",
        min_items=3
    )
    flash_sequence: List[str] = Field(
        ...,
        description="Expected flash colors: ['red', 'blue', 'white']",
        min_items=3
    )
    user_id: str = Field(..., description="User identifier")


class ComprehensiveLivenessRequest(BaseModel):
    """Request for full liveness check"""
    green_channel_values: List[float]
    brightness_values: List[float]
    flash_sequence: List[str]
    fps: float = 30.0
    user_id: str


class LivenessResponse(BaseModel):
    """Response for liveness check"""
    is_live: bool
    confidence: float
    method: str
    details: Dict
    timestamp: str
    decision: str


@router.post("/heartbeat", response_model=LivenessResponse)
async def detect_heartbeat(request: HeartbeatRequest):
    """
    Detect heartbeat using rPPG (remote photoplethysmography)
    
    Returns:
        Liveness result with BPM and confidence
    """
    try:
        # Convert to numpy array
        green_channel = np.array(request.green_channel_values)
        
        # Run rPPG detection
        result = bio_liveness_service.detect_heartbeat_rppg(
            green_channel=green_channel,
            fps=request.fps
        )
        
        # Determine decision
        if result["is_live"]:
            decision = "approve"
        elif result["details"]["bpm"] == 0:
            decision = "reject_deepfake"
        else:
            decision = "manual_review"
        
        return LivenessResponse(
            is_live=result["is_live"],
            confidence=result["confidence"],
            method="rppg_heartbeat",
            details=result["details"],
            timestamp=datetime.utcnow().isoformat(),
            decision=decision
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Heartbeat detection failed: {str(e)}")


@router.post("/flash-challenge", response_model=LivenessResponse)
async def verify_flash_challenge(request: FlashChallengeRequest):
    """
    Verify flash challenge response
    
    Returns:
        Liveness result with correlation score
    """
    try:
        # Run flash challenge verification
        result = bio_liveness_service.verify_flash_challenge(
            brightness_values=request.brightness_values,
            flash_sequence=request.flash_sequence
        )
        
        # Determine decision
        if result["is_live"]:
            decision = "approve"
        elif result["details"]["avg_correlation"] < 0.4:
            decision = "reject_replay"
        else:
            decision = "manual_review"
        
        return LivenessResponse(
            is_live=result["is_live"],
            confidence=result["confidence"],
            method="flash_challenge",
            details=result["details"],
            timestamp=datetime.utcnow().isoformat(),
            decision=decision
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Flash challenge failed: {str(e)}")


@router.post("/comprehensive", response_model=LivenessResponse)
async def comprehensive_liveness_check(request: ComprehensiveLivenessRequest):
    """
    Run both rPPG + Flash Challenge for maximum accuracy
    
    Returns:
        Combined liveness result
    """
    try:
        # Convert to numpy
        green_channel = np.array(request.green_channel_values)
        
        # Run comprehensive check
        result = bio_liveness_service.comprehensive_liveness_check(
            green_channel=green_channel,
            brightness_values=request.brightness_values,
            flash_sequence=request.flash_sequence,
            fps=request.fps
        )
        
        # Determine decision
        if result["is_live"]:
            decision = "approve"
        elif result["confidence"] < 0.3:
            decision = "reject_spoof"
        else:
            decision = "manual_review"
        
        return LivenessResponse(
            is_live=result["is_live"],
            confidence=result["confidence"],
            method="comprehensive",
            details=result["details"],
            timestamp=datetime.utcnow().isoformat(),
            decision=decision
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Comprehensive check failed: {str(e)}")


@router.get("/health")
async def health_check():
    """Health check for liveness service"""
    return {
        "status": "healthy",
        "service": "bio_liveness",
        "methods": ["rppg_heartbeat", "flash_challenge", "comprehensive"],
        "thresholds": {
            "bpm_min": 45,
            "bpm_max": 180,
            "flash_correlation_min": 0.85,
            "snr_min": 3.0
        }
    }
