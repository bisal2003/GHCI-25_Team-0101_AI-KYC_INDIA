"""
Document Forensics Service
Detects Moiré patterns and geometric tampering
"""

import cv2
import numpy as np
from typing import Dict, Tuple
import structlog

logger = structlog.get_logger()


class DocumentForensicsService:
    """
    Advanced document authentication using:
    1. Moiré Pattern Detection (screen replay attacks)
    2. Geometric Tilt Analysis (2D vs 3D verification)
    """
    
    def __init__(self):
        self.moire_threshold = 0.15  # Moiré pattern confidence threshold
        self.tilt_variance_threshold = 5.0  # Perspective variance threshold
    
    def detect_moire_pattern(self, image: np.ndarray) -> Dict:
        """
        Detect Moiré patterns caused by photographing a digital screen
        
        Args:
            image: Input image as numpy array (BGR)
            
        Returns:
            Dict with detection result
        """
        try:
            # Convert to grayscale
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            
            # Apply FFT (Fast Fourier Transform)
            fft = np.fft.fft2(gray)
            fft_shift = np.fft.fftshift(fft)
            magnitude_spectrum = 20 * np.log(np.abs(fft_shift) + 1)
            
            # Moiré patterns create distinctive frequency peaks
            # Calculate high-frequency energy
            h, w = magnitude_spectrum.shape
            center_h, center_w = h // 2, w // 2
            
            # Create ring mask for high frequencies
            y, x = np.ogrid[:h, :w]
            mask = ((x - center_w)**2 + (y - center_h)**2) > (min(h, w) // 4)**2
            
            high_freq_energy = np.mean(magnitude_spectrum[mask])
            total_energy = np.mean(magnitude_spectrum)
            
            # Moiré confidence score
            moire_score = high_freq_energy / (total_energy + 1e-10)
            is_screen_photo = moire_score > self.moire_threshold
            
            logger.info(
                "moire_detection",
                moire_score=moire_score,
                is_screen_photo=is_screen_photo
            )
            
            return {
                "is_screen_photo": is_screen_photo,
                "moire_score": round(moire_score, 4),
                "confidence": round(min(moire_score * 2, 1.0), 3),
                "decision": "REJECT" if is_screen_photo else "PASS",
                "reason": "screen_replay_detected" if is_screen_photo else "authentic_photo"
            }
            
        except Exception as e:
            logger.error("moire_detection_failed", error=str(e))
            return {
                "is_screen_photo": False,
                "moire_score": 0.0,
                "confidence": 0.0,
                "decision": "ERROR",
                "reason": "detection_error"
            }
    
    def analyze_geometric_tilt(self, images: list) -> Dict:
        """
        Analyze perspective distortion across multiple frames
        Verifies document is a 3D physical object, not a 2D image
        
        Args:
            images: List of 3+ images showing document at different angles
            
        Returns:
            Dict with geometric analysis result
        """
        try:
            if len(images) < 3:
                return {
                    "is_physical_object": False,
                    "reason": "insufficient_frames",
                    "confidence": 0.0
                }
            
            # Detect corners/features in each frame
            perspective_changes = []
            
            for i in range(len(images) - 1):
                img1 = cv2.cvtColor(images[i], cv2.COLOR_BGR2GRAY)
                img2 = cv2.cvtColor(images[i + 1], cv2.COLOR_BGR2GRAY)
                
                # Detect ORB features
                orb = cv2.ORB_create()
                kp1, des1 = orb.detectAndCompute(img1, None)
                kp2, des2 = orb.detectAndCompute(img2, None)
                
                if des1 is None or des2 is None:
                    continue
                
                # Match features
                bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
                matches = bf.match(des1, des2)
                
                if len(matches) < 10:
                    continue
                
                # Calculate perspective variance
                distances = [m.distance for m in matches]
                variance = np.var(distances)
                perspective_changes.append(variance)
            
            if not perspective_changes:
                return {
                    "is_physical_object": False,
                    "reason": "feature_matching_failed",
                    "confidence": 0.0
                }
            
            # Physical objects show perspective variance when tilted
            avg_variance = np.mean(perspective_changes)
            is_physical = avg_variance > self.tilt_variance_threshold
            
            logger.info(
                "geometric_tilt_analysis",
                avg_variance=avg_variance,
                is_physical=is_physical
            )
            
            return {
                "is_physical_object": is_physical,
                "perspective_variance": round(avg_variance, 2),
                "confidence": round(min(avg_variance / 20.0, 1.0), 3),
                "decision": "PASS" if is_physical else "REJECT",
                "reason": "3d_object_verified" if is_physical else "flat_2d_image_detected"
            }
            
        except Exception as e:
            logger.error("geometric_analysis_failed", error=str(e))
            return {
                "is_physical_object": False,
                "reason": "analysis_error",
                "confidence": 0.0
            }
    
    def comprehensive_document_check(
        self,
        single_image: np.ndarray,
        multi_angle_images: list = None
    ) -> Dict:
        """
        Perform comprehensive document authenticity verification
        
        Returns:
            Dict with overall forensics decision
        """
        # Check Moiré patterns
        moire_result = self.detect_moire_pattern(single_image)
        
        # Initialize geometric result
        geometric_result = {
            "is_physical_object": True,
            "confidence": 0.5,
            "decision": "SKIP"
        }
        
        # Check geometric tilt if multi-angle images provided
        if multi_angle_images and len(multi_angle_images) >= 3:
            geometric_result = self.analyze_geometric_tilt(multi_angle_images)
        
        # Combined decision
        is_authentic = (
            not moire_result["is_screen_photo"] and
            (geometric_result["decision"] in ["PASS", "SKIP"])
        )
        
        overall_confidence = (
            (1 - moire_result["confidence"]) * 0.6 +
            geometric_result["confidence"] * 0.4
        )
        
        result = {
            "is_authentic": is_authentic,
            "overall_confidence": round(overall_confidence, 3),
            "moire_check": moire_result,
            "geometric_check": geometric_result,
            "decision": "PASS" if is_authentic else "FAIL",
            "reason": self._get_failure_reason(moire_result, geometric_result) if not is_authentic else "document_authentic"
        }
        
        logger.info(
            "document_forensics_decision",
            is_authentic=is_authentic,
            confidence=overall_confidence,
            decision=result["decision"]
        )
        
        return result
    
    def _get_failure_reason(self, moire_result: Dict, geometric_result: Dict) -> str:
        """Determine primary failure reason"""
        if moire_result["is_screen_photo"]:
            return "screen_replay_attack_detected"
        if not geometric_result["is_physical_object"]:
            return "flat_image_not_physical_document"
        return "forensics_check_failed"
