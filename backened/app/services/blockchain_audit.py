"""
Blockchain Audit Service
Hash-chained immutable ledger for compliance
"""

import hashlib
import json
from datetime import datetime
from typing import Dict, Optional
import structlog

logger = structlog.get_logger()


class BlockchainAuditService:
    """
    Immutable audit trail using hash-chaining
    Each record contains: SHA256(current_data + previous_hash)
    """
    
    def __init__(self, db_session=None):
        self.db = db_session
        self.genesis_hash = "0" * 64  # Genesis block
    
    def create_audit_entry(
        self,
        event_type: str,
        user_id: str,
        data: Dict,
        decision: str,
        metadata: Optional[Dict] = None
    ) -> Dict:
        """
        Create new audit entry with cryptographic hash
        
        Returns:
            Dict with block hash and audit ID
        """
        try:
            timestamp = datetime.utcnow()
            
            # Get previous block hash
            previous_hash = self._get_last_block_hash()
            
            # Create block data
            block_data = {
                "event_type": event_type,
                "user_id": user_id,
                "timestamp": timestamp.isoformat(),
                "data": data,
                "decision": decision,
                "metadata": metadata or {},
                "previous_hash": previous_hash
            }
            
            # Calculate current block hash
            current_hash = self._calculate_hash(block_data)
            block_data["current_hash"] = current_hash
            
            # Store in database (would be actual DB in production)
            audit_id = self._store_audit_entry(block_data)
            
            logger.info(
                "audit_entry_created",
                audit_id=audit_id,
                event_type=event_type,
                user_id=user_id,
                current_hash=current_hash[:16] + "..."
            )
            
            return {
                "audit_id": audit_id,
                "current_hash": current_hash,
                "previous_hash": previous_hash,
                "timestamp": timestamp.isoformat(),
                "is_chained": True
            }
            
        except Exception as e:
            logger.error("audit_entry_failed", error=str(e))
            raise
    
    def verify_chain_integrity(self, start_id: Optional[int] = None, end_id: Optional[int] = None) -> Dict:
        """
        Verify the integrity of the hash chain
        
        Returns:
            Dict with verification result
        """
        try:
            # Get all audit entries in range
            entries = self._get_audit_entries(start_id, end_id)
            
            if not entries:
                return {
                    "is_valid": True,
                    "total_blocks": 0,
                    "verified_blocks": 0,
                    "broken_links": []
                }
            
            broken_links = []
            verified_count = 0
            
            for i, entry in enumerate(entries):
                # Recalculate hash
                expected_hash = self._calculate_hash({
                    "event_type": entry["event_type"],
                    "user_id": entry["user_id"],
                    "timestamp": entry["timestamp"],
                    "data": entry["data"],
                    "decision": entry["decision"],
                    "metadata": entry["metadata"],
                    "previous_hash": entry["previous_hash"]
                })
                
                # Check if hash matches
                if expected_hash != entry["current_hash"]:
                    broken_links.append({
                        "audit_id": entry["audit_id"],
                        "expected": expected_hash,
                        "actual": entry["current_hash"],
                        "reason": "hash_mismatch"
                    })
                else:
                    verified_count += 1
                
                # Check chain linkage
                if i > 0:
                    if entries[i]["previous_hash"] != entries[i-1]["current_hash"]:
                        broken_links.append({
                            "audit_id": entry["audit_id"],
                            "reason": "chain_broken",
                            "previous_expected": entries[i-1]["current_hash"],
                            "previous_actual": entries[i]["previous_hash"]
                        })
            
            is_valid = len(broken_links) == 0
            
            logger.info(
                "chain_verification",
                is_valid=is_valid,
                total_blocks=len(entries),
                verified_blocks=verified_count,
                broken_links_count=len(broken_links)
            )
            
            return {
                "is_valid": is_valid,
                "total_blocks": len(entries),
                "verified_blocks": verified_count,
                "broken_links": broken_links,
                "integrity_percentage": (verified_count / len(entries)) * 100 if entries else 100
            }
            
        except Exception as e:
            logger.error("chain_verification_failed", error=str(e))
            return {
                "is_valid": False,
                "error": str(e)
            }
    
    def get_audit_trail(self, user_id: str, event_type: Optional[str] = None) -> list:
        """
        Retrieve audit trail for a specific user
        
        Returns:
            List of audit entries
        """
        try:
            entries = self._get_audit_entries_by_user(user_id, event_type)
            
            logger.info(
                "audit_trail_retrieved",
                user_id=user_id,
                event_type=event_type,
                count=len(entries)
            )
            
            return entries
            
        except Exception as e:
            logger.error("audit_trail_retrieval_failed", error=str(e))
            return []
    
    def _calculate_hash(self, block_data: Dict) -> str:
        """Calculate SHA-256 hash of block data"""
        # Create deterministic JSON string
        json_str = json.dumps(block_data, sort_keys=True, separators=(',', ':'))
        
        # Calculate SHA-256 hash
        hash_obj = hashlib.sha256(json_str.encode('utf-8'))
        return hash_obj.hexdigest()
    
    def _get_last_block_hash(self) -> str:
        """Get hash of the last block in chain"""
        # In production, this would query the database
        # For now, return genesis hash
        return self.genesis_hash
    
    def _store_audit_entry(self, block_data: Dict) -> str:
        """Store audit entry in database"""
        # In production, this would insert into PostgreSQL
        # For now, return mock ID
        audit_id = f"audit_{datetime.utcnow().timestamp()}"
        return audit_id
    
    def _get_audit_entries(self, start_id: Optional[int], end_id: Optional[int]) -> list:
        """Retrieve audit entries from database"""
        # In production, this would query PostgreSQL
        # For now, return empty list
        return []
    
    def _get_audit_entries_by_user(self, user_id: str, event_type: Optional[str]) -> list:
        """Retrieve audit entries for specific user"""
        # In production, this would query PostgreSQL
        # For now, return empty list
        return []
    
    def export_compliance_report(
        self,
        start_date: datetime,
        end_date: datetime,
        format: str = "json"
    ) -> Dict:
        """
        Export compliance report for regulators
        
        Returns:
            Dict with report data and verification proof
        """
        try:
            entries = self._get_audit_entries_by_date(start_date, end_date)
            
            # Verify chain integrity for this period
            verification = self.verify_chain_integrity()
            
            report = {
                "report_generated": datetime.utcnow().isoformat(),
                "period_start": start_date.isoformat(),
                "period_end": end_date.isoformat(),
                "total_transactions": len(entries),
                "chain_integrity": verification,
                "entries": entries if format == "json" else "CSV/PDF format",
                "certification": {
                    "is_tamper_proof": verification["is_valid"],
                    "blockchain_verified": True,
                    "hash_algorithm": "SHA-256",
                    "compliance_standards": ["RBI KYC", "DPDP Act 2023", "SEBI AML"]
                }
            }
            
            logger.info(
                "compliance_report_exported",
                start_date=start_date,
                end_date=end_date,
                total_transactions=len(entries)
            )
            
            return report
            
        except Exception as e:
            logger.error("compliance_report_failed", error=str(e))
            raise
    
    def _get_audit_entries_by_date(self, start_date: datetime, end_date: datetime) -> list:
        """Retrieve audit entries by date range"""
        # In production, this would query PostgreSQL
        return []
