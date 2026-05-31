"""AIS (Automatic Identification System) data processor."""

import numpy as np
from typing import Dict, List, Optional


class AISProcessor:
    """AIS vessel tracking data processor."""
    
    def __init__(self, sampling_rate: float = 0.1):  # 10 seconds
        self.sampling_rate = sampling_rate
    
    def process(self, raw_data: np.ndarray) -> Dict:
        """Process raw AIS data."""
        return {
            "vessel_count": len(raw_data),
            "mean_speed": float(np.mean(raw_data)) if len(raw_data) > 0 else 0,
            "density": len(raw_data) / 10.0,  # vessels per nautical mile
            "timestamp": None
        }
    
    def detect_vessel_density(self, count: int, capacity: int = 100) -> float:
        """Detect vessel density ratio."""
        return min(1.0, count / capacity)
