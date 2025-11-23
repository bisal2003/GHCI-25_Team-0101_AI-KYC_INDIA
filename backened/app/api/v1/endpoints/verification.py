"""
Verification API Endpoints
Document verification with forensics
"""

from fastapi import APIRouter, HTTPException, UploadFile, File
from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from datetime import datetime
import numpy as np

from app.services.document_forensics import DocumentForensicsService
from app.services.proof_of_presence import ProofOfPresenceService

router = APIRouter()
forensics_service = DocumentForensicsService()
pop_service = ProofOfPresenceService()


class DocumentVerificationRequest(BaseModel):
    """Request for document verification"""
    document_type: str = Field(..., description="Type: aadhaar, pan, passport, etc.")
    user_id: str


class LocationVerificationRequest(BaseModel):
    """Request for location verification"""
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)
    claimed_address: str
    user_id: str


class LandmarkChallengeResponse(BaseModel):
    """Response for landmark challenge"""
    challenge_id: str
    question: str
    options: List[str]
    expires_at: str


class LandmarkAnswerRequest(BaseModel):
    """Request to answer landmark challenge"""
    challenge_id: str
    selected_answer: str
    user_id: str


@router.post("/document/upload")
async def upload_document(
    file: UploadFile = File(...),
    document_type: str = "aadhaar",
    user_id: str = ""
):
    """
    Upload and verify document
    
    Returns:
        Verification result with forensics analysis
    """
    try:
        # Read file
        file_bytes = await file.read()
        
        # Convert to numpy array (mock - would use cv2.imdecode)
        # image = np.frombuffer(file_bytes, dtype=np.uint8)
        
        # For demo, create mock image
        image = np.random.randint(0, 255, (480, 640, 3), dtype=np.uint8)
        
        # Run Moiré pattern detection
        moire_result = forensics_service.detect_moire_pattern(image)
        
        return {
            "document_id": f"doc_{datetime.utcnow().timestamp()}",
            "document_type": document_type,
            "user_id": user_id,
            "upload_time": datetime.utcnow().isoformat(),
            "forensics": {
                "moire_detection": moire_result,
                "is_screen_photo": moire_result["is_screen_photo"]
            },
            "status": "reject" if moire_result["is_screen_photo"] else "pending_tilt_check"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Document upload failed: {str(e)}")


@router.post("/document/tilt-check")
async def verify_tilt(
    file1: UploadFile = File(...),
    file2: UploadFile = File(...),
    file3: UploadFile = File(...),
    user_id: str = ""
):
    """
    Verify 3D document using tilt analysis
    
    Returns:
        Geometric verification result
    """
    try:
        # Read files
        files = [file1, file2, file3]
        images = []
        
        for f in files:
            file_bytes = await f.read()
            # Mock image
            image = np.random.randint(0, 255, (480, 640, 3), dtype=np.uint8)
            images.append(image)
        
        # Run geometric tilt analysis
        tilt_result = forensics_service.analyze_geometric_tilt(images)
        
        return {
            "user_id": user_id,
            "verification_time": datetime.utcnow().isoformat(),
            "geometric_analysis": tilt_result,
            "is_3d_object": tilt_result["is_3d_object"],
            "status": "approve" if tilt_result["is_3d_object"] else "reject_flat_image",
            "decision": {
                "approved": tilt_result["is_3d_object"],
                "reason": "3D document verified" if tilt_result["is_3d_object"] else "Flat image detected"
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Tilt verification failed: {str(e)}")


@router.post("/location/verify", response_model=Dict)
async def verify_location(request: LocationVerificationRequest):
    """
    Verify user location matches claimed address
    
    Returns:
        Location verification result
    """
    try:
        # Run location verification
        result = pop_service.verify_location_match(
            gps_lat=request.latitude,
            gps_lon=request.longitude,
            claimed_address=request.claimed_address
        )
        
        return {
            "user_id": request.user_id,
            "verification_time": datetime.utcnow().isoformat(),
            "location_check": result,
            "distance_km": result["details"]["distance_km"],
            "status": "approve" if result["is_match"] else "requires_landmark_challenge",
            "next_step": "complete" if result["is_match"] else "landmark_challenge"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Location verification failed: {str(e)}")


@router.post("/location/landmark-challenge", response_model=LandmarkChallengeResponse)
async def generate_landmark_challenge(request: LocationVerificationRequest):
    """
    Generate landmark challenge for remote verification
    
    Returns:
        Challenge with multiple choice options
    """
    try:
        # Generate challenge
        challenge = pop_service.generate_landmark_challenge(
            latitude=request.latitude,
            longitude=request.longitude,
            radius_km=10
        )
        
        return LandmarkChallengeResponse(
            challenge_id=challenge["challenge_id"],
            question=challenge["question"],
            options=challenge["options"],
            expires_at=challenge["expires_at"]
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Challenge generation failed: {str(e)}")


@router.post("/location/landmark-answer")
async def verify_landmark_answer(request: LandmarkAnswerRequest):
    """
    Verify answer to landmark challenge
    
    Returns:
        Challenge verification result
    """
    try:
        # Mock challenge data (would be stored in Redis)
        challenge_data = {
            "correct_answers": ["option_1"],  # Mock
            "expires_at": datetime.utcnow().isoformat()
        }
        
        result = pop_service.verify_challenge_answer(
            challenge_id=request.challenge_id,
            selected_answer=request.selected_answer,
            challenge_data=challenge_data
        )
        
        return {
            "user_id": request.user_id,
            "challenge_id": request.challenge_id,
            "verification_time": datetime.utcnow().isoformat(),
            "answer_check": result,
            "is_correct": result["is_correct"],
            "status": "approve" if result["is_correct"] else "reject",
            "decision": {
                "approved": result["is_correct"],
                "reason": result["reason"]
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Answer verification failed: {str(e)}")


@router.get("/health")
async def health_check():
    """Health check for verification service"""
    return {
        "status": "healthy",
        "service": "verification",
        "endpoints": [
            "/document/upload",
            "/document/tilt-check",
            "/location/verify",
            "/location/landmark-challenge",
            "/location/landmark-answer"
        ]
    }
