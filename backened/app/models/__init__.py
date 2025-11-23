"""
Database Models
PostgreSQL tables with hash-chained audit log
"""

from sqlalchemy import Column, String, Integer, Float, DateTime, JSON, Text, Boolean
from sqlalchemy.sql import func
from datetime import datetime

from app.db.session import Base


class AuditLog(Base):
    """
    Blockchain-style audit log
    Each row is hash-chained to previous row
    """
    __tablename__ = "audit_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    event_type = Column(String(100), nullable=False, index=True)
    user_id = Column(String(255), nullable=False, index=True)
    timestamp = Column(DateTime, nullable=False, default=func.now(), index=True)
    
    # Event data
    data = Column(JSON, nullable=False)
    decision = Column(String(50), nullable=False)
    metadata = Column(JSON, nullable=True)
    
    # Hash chain
    previous_hash = Column(String(64), nullable=False)
    current_hash = Column(String(64), nullable=False, unique=True, index=True)
    
    # Additional fields
    created_at = Column(DateTime, nullable=False, default=func.now())
    

class Verification(Base):
    """
    Verification records
    """
    __tablename__ = "verifications"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String(255), nullable=False, index=True)
    verification_type = Column(String(50), nullable=False)
    
    # Document info
    document_type = Column(String(50), nullable=True)
    document_id = Column(String(255), nullable=True, index=True)
    
    # Results
    status = Column(String(50), nullable=False, index=True)  # approved, rejected, pending
    confidence = Column(Float, nullable=False)
    
    # Bio-Liveness
    liveness_result = Column(JSON, nullable=True)
    heartbeat_bpm = Column(Float, nullable=True)
    flash_correlation = Column(Float, nullable=True)
    
    # Document Forensics
    moire_score = Column(Float, nullable=True)
    tilt_variance = Column(Float, nullable=True)
    is_screen_photo = Column(Boolean, nullable=True)
    is_3d_object = Column(Boolean, nullable=True)
    
    # Proof of Presence
    gps_latitude = Column(Float, nullable=True)
    gps_longitude = Column(Float, nullable=True)
    location_verified = Column(Boolean, nullable=True)
    landmark_challenge_passed = Column(Boolean, nullable=True)
    
    # Fraud Detection
    fraud_check_result = Column(JSON, nullable=True)
    risk_level = Column(String(20), nullable=True)
    
    # Timestamps
    created_at = Column(DateTime, nullable=False, default=func.now())
    completed_at = Column(DateTime, nullable=True)


class FraudBlacklist(Base):
    """
    Fraud blacklist entries
    """
    __tablename__ = "fraud_blacklist"
    
    id = Column(Integer, primary_key=True, index=True)
    identifier_type = Column(String(50), nullable=False)
    identifier = Column(String(255), nullable=False, index=True)
    reason = Column(Text, nullable=False)
    
    added_by = Column(String(255), nullable=False)
    added_at = Column(DateTime, nullable=False, default=func.now())
    expires_at = Column(DateTime, nullable=True)
    
    is_active = Column(Boolean, nullable=False, default=True)


class User(Base):
    """
    User records
    """
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String(255), unique=True, nullable=False, index=True)
    
    # Personal info (encrypted)
    full_name = Column(String(255), nullable=True)
    email = Column(String(255), nullable=True, index=True)
    phone = Column(String(50), nullable=True, index=True)
    
    # KYC Status
    kyc_status = Column(String(50), nullable=False, default="pending")
    kyc_completed_at = Column(DateTime, nullable=True)
    
    # Risk profile
    risk_score = Column(Float, nullable=True)
    risk_level = Column(String(20), nullable=True)
    
    # Timestamps
    created_at = Column(DateTime, nullable=False, default=func.now())
    updated_at = Column(DateTime, nullable=False, default=func.now(), onupdate=func.now())
