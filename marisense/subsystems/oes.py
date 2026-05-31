"""Ocean Environmental System (OES) - Independent maritime subsystem.

OES_score = min(1 - H_s/H_limit, 1 - u/u_limit, 1 - w/w_limit)
"""

import numpy as np
from typing import Optional


class OceanEnvironmentalSystem:
    """
    Ocean Environmental System (OES).
    
    Measures ocean conditions affecting maritime operations.
    Higher score indicates more favorable conditions.
    """
    
    def __init__(
        self,
        wave_height_limit: float = 3.0,
        current_speed_limit: float = 2.0,
        wind_speed_limit: float = 25.0
    ):
        self.wave_height_limit = wave_height_limit
        self.current_speed_limit = current_speed_limit
        self.wind_speed_limit = wind_speed_limit
    
    def compute(
        self,
        wave_height: Optional[float] = None,
        current_speed: Optional[float] = None,
        wind_speed: Optional[float] = None,
        use_ai: bool = True
    ) -> float:
        """Compute OES subsystem score."""
        if wave_height is None:
            wave_height = np.random.uniform(0.5, 4.0)
        if current_speed is None:
            current_speed = np.random.uniform(0.2, 2.5)
        if wind_speed is None:
            wind_speed = np.random.uniform(5, 30)
        
        # Wave score
        if wave_height >= self.wave_height_limit:
            wave_score = 0.0
        else:
            wave_score = 1.0 - (wave_height / self.wave_height_limit)
        
        # Current score
        if current_speed >= self.current_speed_limit:
            current_score = 0.0
        else:
            current_score = 1.0 - (current_speed / self.current_speed_limit)
        
        # Wind score
        if wind_speed >= self.wind_speed_limit:
            wind_score = 0.0
        else:
            wind_score = 1.0 - (wind_speed / self.wind_speed_limit)
        
        # Conservative minimum formulation
        score = min(wave_score, current_score, wind_score)
        
        # Apply AI correction if enabled
        if use_ai:
            ai_correction = self._ai_correction(wave_height, current_speed, wind_speed)
            score = max(0.0, min(score + ai_correction, 1.0))
        
        return max(0.0, min(score, 1.0))
    
    def _ai_correction(self, wave_height: float, current_speed: float, wind_speed: float) -> float:
        """AI-assisted correction for environmental scoring."""
        # Simple correction based on conditions
        correction = 0.02 * (1.0 - wave_height / self.wave_height_limit)
        return max(-0.03, min(correction, 0.03))
    
    def get_environmental_status(self, wave_height: float) -> str:
        """Get environmental status description."""
        ratio = wave_height / self.wave_height_limit
        if ratio < 0.3:
            return "CALM_SEAS"
        elif ratio < 0.6:
            return "MODERATE_SEAS"
        elif ratio < 0.9:
            return "ROUGH_SEAS"
        else:
            return "EXTREME_CONDITIONS"
