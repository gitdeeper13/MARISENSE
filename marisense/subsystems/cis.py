"""Coastal Infrastructure System (CIS) - Independent maritime subsystem.

CIS_score = 1 - (Condition_rating / Critical_rating)
Where condition rating: 1 (excellent) to 5 (critical)
"""

import numpy as np
from typing import Optional


class CoastalInfrastructureSystem:
    """
    Coastal Infrastructure System (CIS).
    
    Measures physical condition of port infrastructure.
    Higher score indicates better infrastructure condition.
    """
    
    def __init__(self, critical_rating: float = 4.0, optimal_rating: float = 1.0):
        self.critical_rating = critical_rating
        self.optimal_rating = optimal_rating
    
    def compute(self, condition_rating: Optional[float] = None) -> float:
        """Compute CIS subsystem score."""
        if condition_rating is None:
            condition_rating = np.random.uniform(1.0, 4.5)
        
        if condition_rating >= self.critical_rating:
            score = 0.0
        else:
            score = 1.0 - (condition_rating - self.optimal_rating) / (self.critical_rating - self.optimal_rating)
        
        return max(0.0, min(score, 1.0))
    
    def get_infrastructure_status(self, condition_rating: float) -> str:
        """Get infrastructure status description."""
        if condition_rating < 1.5:
            return "EXCELLENT_CONDITION"
        elif condition_rating < 2.5:
            return "GOOD_CONDITION"
        elif condition_rating < 3.5:
            return "FAIR_CONDITION"
        elif condition_rating < 4.0:
            return "POOR_CONDITION"
        else:
            return "CRITICAL_CONDITION"
