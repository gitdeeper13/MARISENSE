"""Port Operations System (POS) - Independent maritime subsystem.

POS_score = (Throughput_actual / Throughput_target) * (1 - T_wait/T_wait_max)
"""

import numpy as np
from typing import Optional


class PortOperationsSystem:
    """
    Port Operations System (POS).
    
    Measures port operational efficiency and throughput.
    Higher score indicates better port performance.
    """
    
    def __init__(self, target_throughput: float = 1000.0, max_wait_time: float = 48.0):
        self.target_throughput = target_throughput
        self.max_wait_time = max_wait_time
    
    def compute(
        self,
        throughput: Optional[float] = None,
        wait_time: Optional[float] = None
    ) -> float:
        """Compute POS subsystem score."""
        if throughput is None:
            throughput = np.random.uniform(500, 1200)
        
        if wait_time is None:
            wait_time = np.random.uniform(2, 36)
        
        # Throughput efficiency
        throughput_score = min(1.0, throughput / self.target_throughput)
        
        # Wait time penalty
        wait_score = max(0.0, 1.0 - (wait_time / self.max_wait_time))
        
        # Combined score
        score = throughput_score * wait_score
        
        return max(0.0, min(score, 1.0))
    
    def get_operational_status(self, throughput: float, wait_time: float) -> str:
        """Get operational status description."""
        berth_utilization = throughput / self.target_throughput
        if berth_utilization > 0.9 and wait_time < 12:
            return "OPTIMAL_OPERATION"
        elif berth_utilization > 0.8:
            return "ELEVATED_UTILIZATION"
        elif wait_time > 36:
            return "SEVERE_CONGESTION"
        else:
            return "NORMAL_OPERATION"
