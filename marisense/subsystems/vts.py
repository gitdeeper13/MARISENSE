"""Vessel Traffic System (VTS) - Independent maritime subsystem.

VTS_score = 1 - (V_demand / C_capacity) + ε_V(t)
Where:
- V_demand: Vessel traffic volume
- C_capacity: Navigation channel capacity
- ε_V(t): AI-assisted prediction correction term
"""

import numpy as np
from typing import Optional


class VesselTrafficSystem:
    """
    Vessel Traffic System (VTS).
    
    Measures vessel traffic density and flow efficiency.
    Higher score indicates better traffic flow.
    """
    
    def __init__(self, capacity: float = 100.0):
        self.capacity = capacity
        self.ai_correction = 0.0
    
    def compute(self, demand: Optional[float] = None, use_ai: bool = True) -> float:
        """Compute VTS subsystem score."""
        if demand is None:
            demand = np.random.uniform(20, 90)
        
        if demand >= self.capacity:
            base_score = 0.0
        else:
            base_score = 1.0 - (demand / self.capacity)
        
        if use_ai:
            self.ai_correction = self._ai_prediction(demand)
        else:
            self.ai_correction = 0.0
        
        score = base_score + self.ai_correction
        return max(0.0, min(score, 1.0))
    
    def _ai_prediction(self, demand: float) -> float:
        """AI-assisted prediction correction term ε_V(t)."""
        correction = -0.02 * (demand / self.capacity - 0.5)
        return max(-0.05, min(correction, 0.05))
    
    def get_congestion_level(self, demand: float) -> str:
        """Get congestion level description."""
        ratio = demand / self.capacity
        if ratio < 0.5:
            return "LIGHT_TRAFFIC"
        elif ratio < 0.75:
            return "MODERATE_CONGESTION"
        elif ratio < 0.90:
            return "HEAVY_CONGESTION"
        else:
            return "GRIDLOCK"
