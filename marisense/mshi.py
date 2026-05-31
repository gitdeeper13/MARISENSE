"""Maritime System Health Index (MSHI) composite metric."""

from dataclasses import dataclass
from enum import Enum
from typing import Dict, Optional


class MaritimeSignal(Enum):
    """Four-level governance signals for maritime systems."""
    OPTIMIZED_OPERATIONS = "🟢 OPTIMIZED_MARITIME_OPERATIONS"
    STRESSED_WARNING = "🟠 STRESSED_SUBSYSTEM_WARNING"
    SYSTEMIC_MITIGATION = "🟠 SYSTEMIC_MITIGATION_PHASE"
    CRITICAL_BREACH = "🔴 CRITICAL_MARITIME_BREACH"


@dataclass
class MSHIResult:
    """MSHI assessment result container."""
    mshi: float
    signal: MaritimeSignal
    vts_score: float   # Vessel Traffic System
    pos_score: float   # Port Operations System
    oes_score: float   # Ocean Environmental System
    mss_score: float   # Maritime Safety System
    cis_score: float   # Coastal Infrastructure System
    weights: Dict[str, float]


class MaritimeHealthIndex:
    """
    Maritime System Health Index (MSHI).
    
    MSHI(t) = w_V·VTS + w_P·POS + w_O·OES + w_M·MSS + w_C·CIS
    Constraint: Σ w_i = 1.0 (AI-enhanced weight optimization)
    
    Governance thresholds:
    - MSHI ≥ 0.85: 🟢 Optimized Maritime Operations
    - 0.70 ≤ MSHI < 0.85: 🟠 Stressed Subsystem Warning
    - 0.55 ≤ MSHI < 0.70: 🟠 Systemic Mitigation Phase
    - MSHI < 0.55: 🔴 Critical Maritime Breach
    """
    
    OPTIMIZED_THRESHOLD = 0.85
    STRESSED_THRESHOLD = 0.70
    MITIGATION_THRESHOLD = 0.55
    
    DEFAULT_WEIGHTS = {
        "vts": 0.20,
        "pos": 0.20,
        "oes": 0.20,
        "mss": 0.20,
        "cis": 0.20
    }
    
    def __init__(self, ai_weight_optimization: bool = True):
        self.ai_weight_optimization = ai_weight_optimization
    
    def compute(
        self,
        vts_score: float,
        pos_score: float,
        oes_score: float,
        mss_score: float,
        cis_score: float,
        weights: Optional[Dict[str, float]] = None
    ) -> MSHIResult:
        """Compute Maritime System Health Index."""
        if weights is None:
            weights = self.DEFAULT_WEIGHTS.copy()
        
        total = sum(weights.values())
        if total > 0:
            weights = {k: v / total for k, v in weights.items()}
        
        mshi = (
            weights.get("vts", 0.20) * vts_score +
            weights.get("pos", 0.20) * pos_score +
            weights.get("oes", 0.20) * oes_score +
            weights.get("mss", 0.20) * mss_score +
            weights.get("cis", 0.20) * cis_score
        )
        
        mshi = max(0.0, min(mshi, 1.0))
        
        if mshi >= self.OPTIMIZED_THRESHOLD:
            signal = MaritimeSignal.OPTIMIZED_OPERATIONS
        elif mshi >= self.STRESSED_THRESHOLD:
            signal = MaritimeSignal.STRESSED_WARNING
        elif mshi >= self.MITIGATION_THRESHOLD:
            signal = MaritimeSignal.SYSTEMIC_MITIGATION
        else:
            signal = MaritimeSignal.CRITICAL_BREACH
        
        return MSHIResult(
            mshi=mshi,
            signal=signal,
            vts_score=vts_score,
            pos_score=pos_score,
            oes_score=oes_score,
            mss_score=mss_score,
            cis_score=cis_score,
            weights=weights
        )
    
    def get_governance_action(self, signal: MaritimeSignal) -> str:
        """Get governance action based on MSHI signal."""
        actions = {
            MaritimeSignal.OPTIMIZED_OPERATIONS: "Continue standard monitoring; update predictive calibration",
            MaritimeSignal.STRESSED_WARNING: "Activate targeted anomaly detection; alert responsible authority",
            MaritimeSignal.SYSTEMIC_MITIGATION: "Implement maritime traffic management; port loading restrictions",
            MaritimeSignal.CRITICAL_BREACH: "Declare maritime operational emergency; deploy emergency resources"
        }
        return actions.get(signal, "Unknown signal")
