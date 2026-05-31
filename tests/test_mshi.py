"""Tests for Maritime System Health Index."""

import pytest
import sys
sys.path.insert(0, '.')

from marisense.mshi import MaritimeHealthIndex, MaritimeSignal


class TestMSHI:
    """Tests for Maritime System Health Index."""
    
    def test_optimized_operations(self):
        mshi = MaritimeHealthIndex()
        result = mshi.compute(0.95, 0.95, 0.95, 0.95, 0.95)
        assert result.mshi >= 0.85
        assert result.signal == MaritimeSignal.OPTIMIZED_OPERATIONS
    
    def test_stressed_warning(self):
        mshi = MaritimeHealthIndex()
        result = mshi.compute(0.80, 0.80, 0.80, 0.80, 0.80)
        assert 0.70 <= result.mshi < 0.85
        assert result.signal == MaritimeSignal.STRESSED_WARNING
    
    def test_mitigation_phase(self):
        mshi = MaritimeHealthIndex()
        result = mshi.compute(0.60, 0.60, 0.60, 0.60, 0.60)
        assert 0.55 <= result.mshi < 0.70
        assert result.signal == MaritimeSignal.SYSTEMIC_MITIGATION
    
    def test_critical_breach(self):
        mshi = MaritimeHealthIndex()
        result = mshi.compute(0.40, 0.40, 0.40, 0.40, 0.40)
        assert result.mshi < 0.55
        assert result.signal == MaritimeSignal.CRITICAL_BREACH
    
    def test_weight_sum_constraint(self):
        mshi = MaritimeHealthIndex()
        weights = {"vts": 0.3, "pos": 0.3, "oes": 0.2, "mss": 0.1, "cis": 0.1}
        result = mshi.compute(0.9, 0.8, 0.7, 0.6, 0.5, weights=weights)
        total = sum(result.weights.values())
        assert abs(total - 1.0) < 0.01


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
