"""AI-enhanced weight optimization for Maritime System Health Index."""

import numpy as np
from typing import Dict, Optional


class AIWeightOptimizer:
    """
    AI weight optimizer for MSHI aggregation.
    
    Adjusts weights based on historical performance and anomaly detection.
    Maintains constraint: Σ w_i = 1.0
    """
    
    def __init__(self, learning_rate: float = 0.01):
        self.learning_rate = learning_rate
        self.historical_scores = []
        self.current_weights = {
            "vts": 0.20,
            "pos": 0.20,
            "oes": 0.20,
            "mss": 0.20,
            "cis": 0.20
        }
    
    def optimize_weights(self, scores: Dict[str, float]) -> Dict[str, float]:
        """Optimize subsystem weights based on recent performance."""
        self.historical_scores.append(scores)
        
        total_performance = sum(scores.values())
        if total_performance > 0:
            raw_weights = {k: v / total_performance for k, v in scores.items()}
        else:
            raw_weights = self.current_weights.copy()
        
        for k in self.current_weights:
            self.current_weights[k] = (1 - self.learning_rate) * self.current_weights[k] + \
                                       self.learning_rate * raw_weights[k]
        
        total = sum(self.current_weights.values())
        if total > 0:
            self.current_weights = {k: v / total for k, v in self.current_weights.items()}
        
        return self.current_weights.copy()
    
    def detect_anomaly(self, scores: Dict[str, float], threshold: float = 2.0) -> bool:
        """Detect anomalies in subsystem scores."""
        if len(self.historical_scores) < 5:
            return False
        
        recent_scores = self.historical_scores[-5:]
        mean_scores = {}
        std_scores = {}
        
        for subsystem in scores.keys():
            values = [s[subsystem] for s in recent_scores]
            mean_scores[subsystem] = np.mean(values)
            std_scores[subsystem] = np.std(values)
        
        for subsystem in scores.keys():
            deviation = abs(scores[subsystem] - mean_scores[subsystem])
            if std_scores[subsystem] > 0 and deviation / std_scores[subsystem] > threshold:
                return True
        
        return False
    
    def forecast_mshi(self, scores: Dict[str, float], horizon_hours: int = 48) -> float:
        """Forecast future MSHI using simple trend extrapolation."""
        if len(self.historical_scores) < 10:
            return sum(scores.values()) / len(scores)
        
        recent_mshi = [sum(s.values()) / len(s) for s in self.historical_scores[-10:]]
        trend = (recent_mshi[-1] - recent_mshi[0]) / len(recent_mshi)
        
        forecast = recent_mshi[-1] + trend * (horizon_hours / 24)
        
        return max(0.0, min(forecast, 1.0))
