"""Oceanographic buoy sensor data processor."""

import numpy as np
from typing import Dict


class BuoySensor:
    """Oceanographic buoy data processor."""
    
    def __init__(self):
        pass
    
    def process(self, wave_height: float, period: float, direction: float) -> Dict:
        """Process buoy wave data."""
        return {
            "significant_wave_height": wave_height,
            "peak_period": period,
            "mean_direction": direction,
            "sea_state": self._classify_sea_state(wave_height)
        }
    
    def _classify_sea_state(self, wave_height: float) -> str:
        """Classify sea state based on wave height."""
        if wave_height < 0.5:
            return "CALM"
        elif wave_height < 1.25:
            return "SLIGHT"
        elif wave_height < 2.5:
            return "MODERATE"
        elif wave_height < 4.0:
            return "ROUGH"
        else:
            return "VERY_ROUGH"
