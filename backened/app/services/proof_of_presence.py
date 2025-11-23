"""
Proof of Presence (PoP) Service
Verifies user's physical location against ID address
Solves the "migrant worker" problem and defeats synthetic identities
"""

import googlemaps
from typing import Dict, List, Optional, Tuple
import structlog
from geopy.distance import geodesic

logger = structlog.get_logger()


class ProofOfPresenceService:
    """
    Proof of Presence Protocol:
    1. GPS Match: Verify current location matches ID pincode
    2. Landmark Challenge: User selects correct nearby landmark
    """
    
    def __init__(self, api_key: str):
        self.gmaps = googlemaps.Client(key=api_key) if api_key else None
        self.max_distance_km = 50  # Maximum distance for "nearby" match
    
    def verify_location_match(
        self,
        current_lat: float,
        current_lng: float,
        id_pincode: str,
        id_state: str
    ) -> Dict:
        """
        Verify if current GPS location matches ID address
        
        Returns:
            Dict with match status and distance
        """
        try:
            if not self.gmaps:
                return {
                    "matched": False,
                    "reason": "gmaps_not_configured",
                    "challenge_required": False
                }
            
            # Geocode the ID pincode
            geocode_result = self.gmaps.geocode(f"{id_pincode}, {id_state}, India")
            
            if not geocode_result:
                return {
                    "matched": False,
                    "reason": "invalid_pincode",
                    "challenge_required": False
                }
            
            id_location = geocode_result[0]["geometry"]["location"]
            id_coords = (id_location["lat"], id_location["lng"])
            current_coords = (current_lat, current_lng)
            
            # Calculate distance
            distance_km = geodesic(current_coords, id_coords).kilometers
            
            logger.info(
                "location_match_check",
                distance_km=distance_km,
                pincode=id_pincode
            )
            
            # Golden Check: Within 50km = auto-approve
            if distance_km <= self.max_distance_km:
                return {
                    "matched": True,
                    "distance_km": round(distance_km, 2),
                    "reason": "location_match",
                    "challenge_required": False
                }
            
            # Mismatch: Requires landmark challenge
            return {
                "matched": False,
                "distance_km": round(distance_km, 2),
                "reason": "location_mismatch",
                "challenge_required": True,
                "id_location": id_coords,
                "current_location": current_coords
            }
            
        except Exception as e:
            logger.error("location_verification_failed", error=str(e))
            return {
                "matched": False,
                "reason": "verification_error",
                "challenge_required": True
            }
    
    def generate_landmark_challenge(
        self,
        lat: float,
        lng: float,
        radius_meters: int = 1000
    ) -> Dict:
        """
        Generate landmark challenge with nearby places
        
        Args:
            lat, lng: Current GPS coordinates
            radius_meters: Search radius (default 1km)
            
        Returns:
            Dict with challenge data
        """
        try:
            if not self.gmaps:
                return {
                    "success": False,
                    "reason": "gmaps_not_configured"
                }
            
            # Get nearby notable places
            nearby_places = self.gmaps.places_nearby(
                location=(lat, lng),
                radius=radius_meters,
                type=["store", "restaurant", "bank", "atm", "pharmacy"]
            )
            
            if not nearby_places.get("results"):
                return {
                    "success": False,
                    "reason": "no_nearby_places"
                }
            
            # Extract place names and create challenge
            places = nearby_places["results"][:10]  # Top 10 places
            
            # Create challenge options (3 real + 2 fake)
            real_places = [
                {
                    "name": place["name"],
                    "address": place.get("vicinity", ""),
                    "distance_meters": self._calculate_distance(
                        lat, lng,
                        place["geometry"]["location"]["lat"],
                        place["geometry"]["location"]["lng"]
                    ),
                    "is_correct": True
                }
                for place in places[:3]
            ]
            
            # Add fake options from different locations
            fake_places = [
                {
                    "name": "Fake Store A",
                    "address": "Non-existent Address",
                    "distance_meters": 0,
                    "is_correct": False
                },
                {
                    "name": "Fake Store B",
                    "address": "Invalid Location",
                    "distance_meters": 0,
                    "is_correct": False
                }
            ]
            
            # Combine and shuffle
            import random
            all_options = real_places + fake_places
            random.shuffle(all_options)
            
            # Select correct answer (one of the real places)
            correct_answer = random.choice(real_places)["name"]
            
            logger.info(
                "landmark_challenge_generated",
                location=(lat, lng),
                options_count=len(all_options)
            )
            
            return {
                "success": True,
                "challenge_id": f"pop_{lat}_{lng}_{len(places)}",
                "question": "Select the landmark near your current location:",
                "options": [
                    {
                        "id": idx,
                        "name": opt["name"],
                        "address": opt["address"]
                    }
                    for idx, opt in enumerate(all_options)
                ],
                "correct_answer": correct_answer,
                "expires_in_seconds": 60
            }
            
        except Exception as e:
            logger.error("landmark_challenge_failed", error=str(e))
            return {
                "success": False,
                "reason": "challenge_generation_error"
            }
    
    def verify_landmark_answer(
        self,
        challenge_id: str,
        user_answer: str,
        correct_answer: str
    ) -> Dict:
        """
        Verify user's landmark challenge answer
        
        Returns:
            Dict with verification result
        """
        is_correct = user_answer.strip().lower() == correct_answer.strip().lower()
        
        logger.info(
            "landmark_answer_verified",
            challenge_id=challenge_id,
            is_correct=is_correct
        )
        
        return {
            "verified": is_correct,
            "challenge_id": challenge_id,
            "reason": "correct_landmark" if is_correct else "incorrect_landmark"
        }
    
    def _calculate_distance(
        self,
        lat1: float,
        lng1: float,
        lat2: float,
        lng2: float
    ) -> int:
        """Calculate distance between two coordinates in meters"""
        distance = geodesic((lat1, lng1), (lat2, lng2)).meters
        return round(distance)
    
    def comprehensive_pop_verification(
        self,
        current_lat: float,
        current_lng: float,
        id_pincode: str,
        id_state: str,
        landmark_answer: Optional[str] = None,
        challenge_data: Optional[Dict] = None
    ) -> Dict:
        """
        Complete Proof of Presence verification workflow
        
        Returns:
            Dict with final verification decision
        """
        # Step 1: Check location match
        location_result = self.verify_location_match(
            current_lat,
            current_lng,
            id_pincode,
            id_state
        )
        
        # If matched, no challenge needed
        if location_result["matched"]:
            return {
                "verified": True,
                "method": "gps_match",
                "confidence": 1.0,
                "location_result": location_result
            }
        
        # Step 2: If not matched, require landmark challenge
        if not location_result["challenge_required"]:
            return {
                "verified": False,
                "method": "location_check",
                "confidence": 0.0,
                "location_result": location_result
            }
        
        # Step 3: Verify landmark answer if provided
        if landmark_answer and challenge_data:
            answer_result = self.verify_landmark_answer(
                challenge_data["challenge_id"],
                landmark_answer,
                challenge_data["correct_answer"]
            )
            
            return {
                "verified": answer_result["verified"],
                "method": "landmark_challenge",
                "confidence": 0.9 if answer_result["verified"] else 0.0,
                "location_result": location_result,
                "landmark_result": answer_result
            }
        
        # Step 4: Generate new challenge
        challenge = self.generate_landmark_challenge(current_lat, current_lng)
        
        return {
            "verified": False,
            "method": "challenge_pending",
            "confidence": 0.0,
            "challenge": challenge,
            "location_result": location_result
        }
