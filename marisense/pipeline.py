"""MARISENSE main assessment pipeline."""

from dataclasses import dataclass
from typing import Dict, Optional

import numpy as np

from marisense.mshi import MaritimeHealthIndex, MSHIResult, MaritimeSignal
from marisense.subsystems.vts import VesselTrafficSystem
from marisense.subsystems.pos import PortOperationsSystem
from marisense.subsystems.oes import OceanEnvironmentalSystem
from marisense.subsystems.mss import MaritimeSafetySystem
from marisense.subsystems.cis import CoastalInfrastructureSystem
from marisense.ai_enhancement.weight_optimizer import AIWeightOptimizer


@dataclass
class PipelineResult:
    """Complete pipeline assessment result."""
    mshi_result: MSHIResult
    subsystem_scores: Dict[str, float]
    ai_weights: Dict[str, float]
    anomaly_detected: bool
    forecast_mshi: Optional[float]


class MarisenseAssessor:
    """
    MARISENSE main assessment pipeline.
    
    Integrates five independent maritime subsystems with AI enhancement
    strictly bounded to optimization and anomaly detection.
    """
    
    def __init__(
        self,
        config: Optional[Dict] = None,
        ai_enhancement: bool = True
    ):
        self.config = config or {}
        self.ai_enhancement = ai_enhancement
        
        # Initialize five independent subsystems
        self.vts = VesselTrafficSystem()
        self.pos = PortOperationsSystem()
        self.oes = OceanEnvironmentalSystem()
        self.mss = MaritimeSafetySystem()
        self.cis = CoastalInfrastructureSystem()
        
        self.ai_weight_optimizer = AIWeightOptimizer() if ai_enhancement else None
        self.mshi = MaritimeHealthIndex(ai_weight_optimization=ai_enhancement)
    
    def evaluate(self) -> PipelineResult:
        """Run full MARISENSE assessment pipeline."""
        vts_score = self.vts.compute()
        pos_score = self.pos.compute()
        oes_score = self.oes.compute()
        mss_score = self.mss.compute()
        cis_score = self.cis.compute()
        
        subsystem_scores = {
            "vts": vts_score,
            "pos": pos_score,
            "oes": oes_score,
            "mss": mss_score,
            "cis": cis_score
        }
        
        if self.ai_enhancement and self.ai_weight_optimizer:
            weights = self.ai_weight_optimizer.optimize_weights(subsystem_scores)
            anomaly_detected = self.ai_weight_optimizer.detect_anomaly(subsystem_scores)
            forecast_mshi = self.ai_weight_optimizer.forecast_mshi(subsystem_scores)
        else:
            weights = None
            anomaly_detected = False
            forecast_mshi = None
        
        mshi_result = self.mshi.compute(
            vts_score=vts_score,
            pos_score=pos_score,
            oes_score=oes_score,
            mss_score=mss_score,
            cis_score=cis_score,
            weights=weights
        )
        
        return PipelineResult(
            mshi_result=mshi_result,
            subsystem_scores=subsystem_scores,
            ai_weights=weights or self.mshi.DEFAULT_WEIGHTS,
            anomaly_detected=anomaly_detected,
            forecast_mshi=forecast_mshi
        )
    
    def get_maritime_signal(self) -> MaritimeSignal:
        """Get current maritime governance signal."""
        result = self.evaluate()
        return result.mshi_result.signal
