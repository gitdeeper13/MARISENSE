"""Unit tests for MARISENSE subsystems."""

import pytest
import sys
sys.path.insert(0, '.')

from marisense.subsystems.vts import VesselTrafficSystem
from marisense.subsystems.pos import PortOperationsSystem
from marisense.subsystems.oes import OceanEnvironmentalSystem
from marisense.subsystems.mss import MaritimeSafetySystem
from marisense.subsystems.cis import CoastalInfrastructureSystem


class TestVTS:
    """Tests for Vessel Traffic System."""
    
    def test_light_traffic(self):
        vts = VesselTrafficSystem(capacity=100)
        score = vts.compute(demand=30)
        assert score > 0.6
    
    def test_heavy_traffic(self):
        vts = VesselTrafficSystem(capacity=100)
        score = vts.compute(demand=95)
        assert score < 0.1


class TestPOS:
    """Tests for Port Operations System."""
    
    def test_efficient_port(self):
        pos = PortOperationsSystem()
        score = pos.compute(throughput=900, wait_time=10)
        assert score > 0.7
    
    def test_congested_port(self):
        pos = PortOperationsSystem()
        score = pos.compute(throughput=500, wait_time=40)
        assert score < 0.4


class TestOES:
    """Tests for Ocean Environmental System."""
    
    def test_calm_seas(self):
        oes = OceanEnvironmentalSystem()
        score = oes.compute(wave_height=0.5, current_speed=0.3, wind_speed=5)
        assert score > 0.8
    
    def test_extreme_conditions(self):
        oes = OceanEnvironmentalSystem()
        score = oes.compute(wave_height=3.5, current_speed=2.5, wind_speed=30)
        assert score < 0.3


class TestMSS:
    """Tests for Maritime Safety System."""
    
    def test_low_risk(self):
        mss = MaritimeSafetySystem()
        score = mss.compute(risk_estimate=0.1)
        assert score > 0.8
    
    def test_high_risk(self):
        mss = MaritimeSafetySystem()
        score = mss.compute(risk_estimate=0.65)
        assert score < 0.2


class TestCIS:
    """Tests for Coastal Infrastructure System."""
    
    def test_excellent_condition(self):
        cis = CoastalInfrastructureSystem()
        score = cis.compute(condition_rating=1.0)
        assert score > 0.9
    
    def test_critical_condition(self):
        cis = CoastalInfrastructureSystem()
        score = cis.compute(condition_rating=4.5)
        assert score < 0.2


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
