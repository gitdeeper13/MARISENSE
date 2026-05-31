"""Maritime Safety System (MSS) - Independent maritime subsystem.

MSS_score = 1 - (R_estimated / R_critical)
R = Σ P(I_k) · C(I_k)
"""

import numpy as np
from typing import Optional


class MaritimeSafetySystem:
    """
    Maritime Safety System (MSS).
    
    Measures maritime safety risk levels.
    Higher score indicates lower risk.
    """
    
    def __init__(self, critical_risk: float = 0.70, acceptable_risk: float = 0.40):
        self.critical_risk = critical_risk
        self.acceptable_risk = acceptable_risk
    
    def compute(self, risk_estimate: Optional[float] = None) -> float:
        """Compute MSS subsystem score."""
        if risk_estimate is None:
            risk_estimate = np.random.uniform(0.1, 0.8)
        
        if risk_estimate >= self.critical_risk:
            score = 0.0
        else:
            score = 1.0 - (risk_estimate / self.critical_risk)
        
        return max(0.0, min(score, 1.0))
    
    def get_risk_level(self, risk_estimate: float) -> str:
        """Get risk level description."""
        if risk_estimate < self.acceptable_risk:
            return "LOW_RISK"
        elif risk_estimate < self.critical_risk:
            return "ELEVATED_RISK"
        else:
            return "CRITICAL_RISK"
    
    def calculate_incident_probability(self, traffic_density: float, wave_height: float) -> float:
        """Calculate incident probability based on conditions."""
        base_prob = 0.001  # Base incident probability
        traffic_factor = 1.0 + traffic_density / 100
        wave_factor = 1.0 + wave_height / 5
        
        return min(base_prob * traffic_factor * wave_factor, 0.5)
