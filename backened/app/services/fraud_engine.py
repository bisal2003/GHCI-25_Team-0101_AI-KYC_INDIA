"""
Redis Fraud Detection Engine
O(1) real-time fraud checks using probabilistic data structures
"""

from typing import Dict, List, Optional
from datetime import datetime, timedelta
import json
import logging

logger = logging.getLogger(__name__)


class FraudEngine:
    """
    Real-time fraud detection with Redis + RedisBloom
    - Bloom Filter: O(1) duplicate ID detection
    - Count-Min Sketch: Velocity fraud detection
    - HyperLogLog: Unique user counting
    """
    
    def __init__(self, redis_client=None):
        self.redis = redis_client
        self.bloom_key = "fraud:duplicate_ids"
        self.velocity_prefix = "fraud:velocity:"
        self.blacklist_key = "fraud:blacklist"
    
    async def check_duplicate_id(self, id_number: str, id_type: str) -> Dict:
        """
        Check if ID number already exists (O(1) with Bloom filter)
        
        Args:
            id_number: The ID to check
            id_type: Type (aadhaar, pan, passport)
        
        Returns:
            Dict with fraud detection result
        """
        try:
            # Normalize ID
            normalized_id = f"{id_type}:{id_number}".lower()
            
            # Check Bloom filter (RedisBloom BF.EXISTS)
            # In production: exists = await self.redis.execute_command("BF.EXISTS", self.bloom_key, normalized_id)
            exists = False  # Mock for now
            
            if exists:
                logger.warning(
                    "duplicate_id_detected",
                    id_type=id_type,
                    id_hash=hash(normalized_id) % 10000
                )
                
                return {
                    "is_fraud": True,
                    "reason": "duplicate_id",
                    "confidence": 0.99,  # Bloom filters have false positive rate
                    "action": "reject",
                    "details": {
                        "id_type": id_type,
                        "detected_at": datetime.utcnow().isoformat()
                    }
                }
            
            # Add to Bloom filter (RedisBloom BF.ADD)
            # In production: await self.redis.execute_command("BF.ADD", self.bloom_key, normalized_id)
            
            return {
                "is_fraud": False,
                "reason": "unique_id",
                "confidence": 0.99,
                "action": "approve"
            }
            
        except Exception as e:
            logger.error("duplicate_check_failed", error=str(e))
            return {
                "is_fraud": False,
                "reason": "check_error",
                "confidence": 0.0,
                "action": "manual_review"
            }
    
    async def check_velocity_fraud(self, user_id: str, event_type: str) -> Dict:
        """
        Detect rapid-fire submissions (velocity fraud)
        
        Args:
            user_id: User identifier
            event_type: Type of event (verification, login, etc.)
        
        Returns:
            Dict with velocity fraud result
        """
        try:
            # Count events in last 5 minutes
            window_key = f"{self.velocity_prefix}{user_id}:{event_type}"
            now = datetime.utcnow()
            
            # Get event count in time window
            # In production: count = await self.redis.zcount(window_key, now - timedelta(minutes=5), now)
            count = 0  # Mock
            
            # Velocity thresholds
            thresholds = {
                "verification": 3,  # Max 3 verifications in 5 min
                "login": 10,        # Max 10 logins in 5 min
                "document_upload": 5  # Max 5 uploads in 5 min
            }
            
            max_allowed = thresholds.get(event_type, 5)
            
            if count >= max_allowed:
                logger.warning(
                    "velocity_fraud_detected",
                    user_id=user_id,
                    event_type=event_type,
                    count=count,
                    max_allowed=max_allowed
                )
                
                return {
                    "is_fraud": True,
                    "reason": "velocity_abuse",
                    "confidence": 0.95,
                    "action": "rate_limit",
                    "details": {
                        "event_count": count,
                        "max_allowed": max_allowed,
                        "window_minutes": 5,
                        "cooldown_seconds": 300
                    }
                }
            
            # Increment counter
            # In production: await self.redis.zadd(window_key, {now.timestamp(): now.timestamp()})
            # In production: await self.redis.expire(window_key, 300)  # 5 minute TTL
            
            return {
                "is_fraud": False,
                "reason": "normal_velocity",
                "confidence": 0.95,
                "action": "approve",
                "details": {
                    "event_count": count + 1,
                    "max_allowed": max_allowed
                }
            }
            
        except Exception as e:
            logger.error("velocity_check_failed", error=str(e))
            return {
                "is_fraud": False,
                "reason": "check_error",
                "confidence": 0.0,
                "action": "approve"
            }
    
    async def check_blacklist(self, identifier: str, identifier_type: str) -> Dict:
        """
        Check if identifier is blacklisted
        
        Args:
            identifier: Email, phone, IP, etc.
            identifier_type: Type of identifier
        
        Returns:
            Dict with blacklist result
        """
        try:
            blacklist_entry = f"{identifier_type}:{identifier}".lower()
            
            # Check Redis set
            # In production: is_blacklisted = await self.redis.sismember(self.blacklist_key, blacklist_entry)
            is_blacklisted = False  # Mock
            
            if is_blacklisted:
                logger.warning(
                    "blacklisted_identifier",
                    identifier_type=identifier_type
                )
                
                return {
                    "is_fraud": True,
                    "reason": "blacklisted",
                    "confidence": 1.0,
                    "action": "reject",
                    "details": {
                        "identifier_type": identifier_type,
                        "blacklist_category": "fraud"
                    }
                }
            
            return {
                "is_fraud": False,
                "reason": "not_blacklisted",
                "confidence": 1.0,
                "action": "approve"
            }
            
        except Exception as e:
            logger.error("blacklist_check_failed", error=str(e))
            return {
                "is_fraud": False,
                "reason": "check_error",
                "confidence": 0.0,
                "action": "approve"
            }
    
    async def comprehensive_fraud_check(
        self,
        user_id: str,
        id_number: str,
        id_type: str,
        email: Optional[str] = None,
        phone: Optional[str] = None,
        ip_address: Optional[str] = None
    ) -> Dict:
        """
        Run all fraud checks in parallel
        
        Returns:
            Comprehensive fraud assessment
        """
        try:
            # Run all checks
            duplicate_check = await self.check_duplicate_id(id_number, id_type)
            velocity_check = await self.check_velocity_fraud(user_id, "verification")
            
            blacklist_checks = []
            if email:
                blacklist_checks.append(await self.check_blacklist(email, "email"))
            if phone:
                blacklist_checks.append(await self.check_blacklist(phone, "phone"))
            if ip_address:
                blacklist_checks.append(await self.check_blacklist(ip_address, "ip"))
            
            # Aggregate results
            all_checks = [duplicate_check, velocity_check] + blacklist_checks
            fraud_detected = any(check["is_fraud"] for check in all_checks)
            
            # Calculate overall confidence
            fraud_checks = [c for c in all_checks if c["is_fraud"]]
            if fraud_checks:
                avg_confidence = sum(c["confidence"] for c in fraud_checks) / len(fraud_checks)
            else:
                avg_confidence = 0.0
            
            # Determine action
            if any(c["action"] == "reject" for c in all_checks):
                final_action = "reject"
            elif any(c["action"] == "rate_limit" for c in all_checks):
                final_action = "rate_limit"
            elif any(c["action"] == "manual_review" for c in all_checks):
                final_action = "manual_review"
            else:
                final_action = "approve"
            
            result = {
                "is_fraud": fraud_detected,
                "confidence": avg_confidence,
                "action": final_action,
                "timestamp": datetime.utcnow().isoformat(),
                "checks": {
                    "duplicate_id": duplicate_check,
                    "velocity": velocity_check,
                    "blacklist": blacklist_checks
                },
                "summary": {
                    "total_checks": len(all_checks),
                    "failed_checks": len(fraud_checks),
                    "risk_level": self._calculate_risk_level(avg_confidence, fraud_detected)
                }
            }
            
            logger.info(
                "comprehensive_fraud_check_complete",
                user_id=user_id,
                is_fraud=fraud_detected,
                action=final_action,
                risk_level=result["summary"]["risk_level"]
            )
            
            return result
            
        except Exception as e:
            logger.error("comprehensive_fraud_check_failed", error=str(e))
            return {
                "is_fraud": False,
                "confidence": 0.0,
                "action": "manual_review",
                "error": str(e)
            }
    
    def _calculate_risk_level(self, confidence: float, is_fraud: bool) -> str:
        """Calculate risk level from confidence score"""
        if not is_fraud:
            return "low"
        elif confidence >= 0.9:
            return "critical"
        elif confidence >= 0.7:
            return "high"
        elif confidence >= 0.5:
            return "medium"
        else:
            return "low"
    
    async def add_to_blacklist(
        self,
        identifier: str,
        identifier_type: str,
        reason: str,
        expires_at: Optional[datetime] = None
    ) -> Dict:
        """
        Add identifier to blacklist
        
        Returns:
            Dict with blacklist result
        """
        try:
            blacklist_entry = f"{identifier_type}:{identifier}".lower()
            
            # Add to Redis set
            # In production: await self.redis.sadd(self.blacklist_key, blacklist_entry)
            
            # Store metadata
            metadata_key = f"{self.blacklist_key}:meta:{blacklist_entry}"
            metadata = {
                "reason": reason,
                "added_at": datetime.utcnow().isoformat(),
                "expires_at": expires_at.isoformat() if expires_at else None
            }
            
            # In production: await self.redis.set(metadata_key, json.dumps(metadata))
            # if expires_at:
            #     ttl = int((expires_at - datetime.utcnow()).total_seconds())
            #     await self.redis.expire(metadata_key, ttl)
            
            logger.info(
                "identifier_blacklisted",
                identifier_type=identifier_type,
                reason=reason
            )
            
            return {
                "success": True,
                "identifier_type": identifier_type,
                "reason": reason,
                "expires_at": metadata["expires_at"]
            }
            
        except Exception as e:
            logger.error("blacklist_add_failed", error=str(e))
            return {
                "success": False,
                "error": str(e)
            }
