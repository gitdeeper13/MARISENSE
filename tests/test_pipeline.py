"""Integration tests for MARISENSE pipeline."""

import pytest
import sys
sys.path.insert(0, '.')

from marisense.pipeline import MarisenseAssessor


class TestPipeline:
    """Tests for MARISENSE pipeline."""
    
    def test_evaluate_returns_result(self):
        assessor = MarisenseAssessor()
        result = assessor.evaluate()
        
        assert hasattr(result, 'mshi_result')
        assert hasattr(result, 'subsystem_scores')
        assert hasattr(result, 'ai_weights')
        assert hasattr(result, 'anomaly_detected')
    
    def test_mshi_in_bounds(self):
        assessor = MarisenseAssessor()
        result = assessor.evaluate()
        assert 0.0 <= result.mshi_result.mshi <= 1.0
    
    def test_signal_is_valid(self):
        assessor = MarisenseAssessor()
        result = assessor.evaluate()
        valid_signals = [
            "🟢 OPTIMIZED_MARITIME_OPERATIONS",
            "🟠 STRESSED_SUBSYSTEM_WARNING",
            "🟠 SYSTEMIC_MITIGATION_PHASE",
            "🔴 CRITICAL_MARITIME_BREACH"
        ]
        assert result.mshi_result.signal.value in valid_signals
    
    def test_weights_sum_to_one(self):
        assessor = MarisenseAssessor(ai_enhancement=True)
        result = assessor.evaluate()
        total = sum(result.ai_weights.values())
        assert abs(total - 1.0) < 0.01
    
    def test_ai_enhancement_toggle(self):
        assessor_on = MarisenseAssessor(ai_enhancement=True)
        assessor_off = MarisenseAssessor(ai_enhancement=False)
        
        result_on = assessor_on.evaluate()
        result_off = assessor_off.evaluate()
        
        assert result_on.ai_weights != result_off.ai_weights


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
