"""
Bio-Liveness Detection Service
Implements rPPG (heartbeat) and Flash Challenge detection
"""

import numpy as np
from scipy import signal, fft
from typing import Dict, Tuple, List
import structlog

logger = structlog.get_logger()


class BioLivenessDetector:
    """
    Advanced Bio-Liveness Detection using:
    1. rPPG (remote PhotoPlethysmography) for heartbeat detection
    2. Flash Challenge for injection attack prevention
    """
    
    def __init__(self, fps: int = 30, min_bpm: int = 45, max_bpm: int = 180):
        self.fps = fps
        self.min_bpm = min_bpm
        self.max_bpm = max_bpm
        self.window_size = fps * 10  # 10 seconds of data
    
    def detect_heartbeat_rppg(self, green_channel_values: List[float]) -> Dict:
        """
        Detect heartbeat using rPPG (remote PhotoPlethysmography)
        
        Args:
            green_channel_values: List of average green channel values from face ROI
            
        Returns:
            Dict with BPM, confidence, and liveness status
        """
        try:
            if len(green_channel_values) < self.window_size:
                return {
                    "is_alive": False,
                    "bpm": 0,
                    "confidence": 0.0,
                    "reason": "insufficient_data"
                }
            
            # Convert to numpy array
            signal_data = np.array(green_channel_values[-self.window_size:])
            
            # Detrend signal (remove DC component)
            signal_data = signal.detrend(signal_data)
            
            # Apply bandpass filter (0.7 Hz - 3.0 Hz = 42 BPM - 180 BPM)
            nyquist = self.fps / 2
            low_freq = self.min_bpm / 60.0
            high_freq = self.max_bpm / 60.0
            
            b, a = signal.butter(
                3,
                [low_freq / nyquist, high_freq / nyquist],
                btype='band'
            )
            filtered_signal = signal.filtfilt(b, a, signal_data)
            
            # Perform FFT
            fft_data = fft.fft(filtered_signal)
            frequencies = fft.fftfreq(len(filtered_signal), 1.0 / self.fps)
            
            # Get positive frequencies only
            positive_freqs = frequencies[:len(frequencies)//2]
            positive_fft = np.abs(fft_data[:len(fft_data)//2])
            
            # Find peak frequency
            peak_idx = np.argmax(positive_fft)
            peak_frequency = positive_freqs[peak_idx]
            bpm = peak_frequency * 60.0
            
            # Calculate confidence based on signal quality
            signal_strength = np.max(positive_fft)
            noise_floor = np.median(positive_fft)
            snr = signal_strength / (noise_floor + 1e-10)
            confidence = min(snr / 10.0, 1.0)  # Normalize to 0-1
            
            # Determine liveness
            is_alive = (
                self.min_bpm <= bpm <= self.max_bpm and
                confidence > 0.5 and
                snr > 3.0  # Signal-to-noise ratio threshold
            )
            
            logger.info(
                "rppg_detection",
                bpm=bpm,
                confidence=confidence,
                snr=snr,
                is_alive=is_alive
            )
            
            return {
                "is_alive": is_alive,
                "bpm": round(bpm, 2),
                "confidence": round(confidence, 3),
                "snr": round(snr, 2),
                "reason": "valid_heartbeat" if is_alive else "invalid_heartbeat"
            }
            
        except Exception as e:
            logger.error("rppg_detection_failed", error=str(e))
            return {
                "is_alive": False,
                "bpm": 0,
                "confidence": 0.0,
                "reason": "detection_error"
            }
    
    def verify_flash_challenge(
        self,
        flash_colors: List[str],
        face_brightness_values: List[float]
    ) -> Dict:
        """
        Verify Flash Challenge to detect injection attacks
        
        Args:
            flash_colors: List of colors shown on screen ["red", "blue", "red"]
            face_brightness_values: Corresponding brightness values from face
            
        Returns:
            Dict with verification status and correlation score
        """
        try:
            if len(flash_colors) != len(face_brightness_values):
                return {
                    "is_live": False,
                    "correlation": 0.0,
                    "reason": "data_mismatch"
                }
            
            if len(flash_colors) < 3:
                return {
                    "is_live": False,
                    "correlation": 0.0,
                    "reason": "insufficient_flashes"
                }
            
            # Convert colors to expected brightness levels
            color_brightness_map = {
                "red": 0.3,    # Red is darker
                "blue": 0.5,   # Blue is medium
                "white": 1.0,  # White is brightest
                "black": 0.0   # Black is darkest
            }
            
            expected_brightness = [
                color_brightness_map.get(color.lower(), 0.5)
                for color in flash_colors
            ]
            
            # Normalize actual brightness values
            actual_brightness = np.array(face_brightness_values)
            actual_brightness = (actual_brightness - actual_brightness.min()) / \
                               (actual_brightness.max() - actual_brightness.min() + 1e-10)
            
            # Calculate correlation
            correlation = np.corrcoef(expected_brightness, actual_brightness)[0, 1]
            
            # Verify synchronization
            is_live = correlation > 0.85  # 85% correlation threshold
            
            logger.info(
                "flash_challenge_verification",
                correlation=correlation,
                is_live=is_live,
                flash_count=len(flash_colors)
            )
            
            return {
                "is_live": is_live,
                "correlation": round(correlation, 3),
                "reason": "synchronized" if is_live else "not_synchronized"
            }
            
        except Exception as e:
            logger.error("flash_challenge_failed", error=str(e))
            return {
                "is_live": False,
                "correlation": 0.0,
                "reason": "verification_error"
            }
    
    def comprehensive_liveness_check(
        self,
        green_channel_values: List[float],
        flash_colors: List[str],
        face_brightness_values: List[float]
    ) -> Dict:
        """
        Perform comprehensive Bio-Liveness check
        
        Returns:
            Dict with overall liveness decision
        """
        # Check heartbeat
        rppg_result = self.detect_heartbeat_rppg(green_channel_values)
        
        # Check flash challenge
        flash_result = self.verify_flash_challenge(flash_colors, face_brightness_values)
        
        # Combined decision
        is_human = rppg_result["is_alive"] and flash_result["is_live"]
        
        overall_confidence = (
            rppg_result["confidence"] * 0.6 +
            flash_result["correlation"] * 0.4
        )
        
        result = {
            "is_human": is_human,
            "overall_confidence": round(overall_confidence, 3),
            "rppg": rppg_result,
            "flash_challenge": flash_result,
            "decision": "PASS" if is_human else "FAIL",
            "reason": self._get_failure_reason(rppg_result, flash_result) if not is_human else "verified_human"
        }
        
        logger.info(
            "bio_liveness_decision",
            is_human=is_human,
            confidence=overall_confidence,
            decision=result["decision"]
        )
        
        return result
    
    def _get_failure_reason(self, rppg_result: Dict, flash_result: Dict) -> str:
        """Determine the primary failure reason"""
        if not rppg_result["is_alive"]:
            return f"heartbeat_failed: {rppg_result['reason']}"
        if not flash_result["is_live"]:
            return f"flash_failed: {flash_result['reason']}"
        return "unknown_failure"
