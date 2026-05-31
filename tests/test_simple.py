"""Simple tests for MARISENSE."""

import sys
sys.path.insert(0, '.')


def test_mshi_formula():
    """Test Maritime System Health Index formula."""
    print("\n=== Testing MSHI Formula ===")
    
    def compute_mshi(v, p, o, m, c, w_v=0.2, w_p=0.2, w_o=0.2, w_m=0.2, w_c=0.2):
        return w_v*v + w_p*p + w_o*o + w_m*m + w_c*c
    
    # Perfect maritime conditions
    mshi = compute_mshi(1.0, 1.0, 1.0, 1.0, 1.0)
    print(f"  Perfect MSHI: {mshi:.3f}")
    assert mshi == 1.0
    
    # Stressed conditions
    mshi = compute_mshi(0.5, 0.6, 0.7, 0.8, 0.6)
    print(f"  Stressed MSHI: {mshi:.3f}")
    assert 0.60 <= mshi <= 0.70
    
    print("✓ MSHI test passed!")


def test_vts_subsystem():
    """Test Vessel Traffic System."""
    print("\n=== Testing VTS Subsystem ===")
    
    from marisense.subsystems.vts import VesselTrafficSystem
    
    vts = VesselTrafficSystem(capacity=100)
    
    score = vts.compute(demand=30)
    print(f"  Light traffic score: {score:.3f}")
    assert score > 0.6
    
    score = vts.compute(demand=95)
    print(f"  Heavy traffic score: {score:.3f}")
    assert score < 0.1
    
    print("✓ VTS test passed!")


def test_pos_subsystem():
    """Test Port Operations System."""
    print("\n=== Testing POS Subsystem ===")
    
    from marisense.subsystems.pos import PortOperationsSystem
    
    pos = PortOperationsSystem()
    
    score = pos.compute(throughput=900, wait_time=10)
    print(f"  Efficient port score: {score:.3f}")
    assert score > 0.7
    
    score = pos.compute(throughput=500, wait_time=40)
    print(f"  Congested port score: {score:.3f}")
    assert score < 0.4
    
    print("✓ POS test passed!")


def test_oes_subsystem():
    """Test Ocean Environmental System."""
    print("\n=== Testing OES Subsystem ===")
    
    from marisense.subsystems.oes import OceanEnvironmentalSystem
    
    oes = OceanEnvironmentalSystem()
    
    score = oes.compute(wave_height=0.5, current_speed=0.3, wind_speed=5)
    print(f"  Calm seas score: {score:.3f}")
    assert score > 0.8
    
    score = oes.compute(wave_height=3.5, current_speed=2.5, wind_speed=30)
    print(f"  Extreme conditions score: {score:.3f}")
    assert score < 0.3
    
    print("✓ OES test passed!")


def test_mss_subsystem():
    """Test Maritime Safety System."""
    print("\n=== Testing MSS Subsystem ===")
    
    from marisense.subsystems.mss import MaritimeSafetySystem
    
    mss = MaritimeSafetySystem()
    
    score = mss.compute(risk_estimate=0.1)
    print(f"  Low risk score: {score:.3f}")
    assert score > 0.8
    
    score = mss.compute(risk_estimate=0.65)
    print(f"  High risk score: {score:.3f}")
    assert score < 0.2
    
    print("✓ MSS test passed!")


def test_cis_subsystem():
    """Test Coastal Infrastructure System."""
    print("\n=== Testing CIS Subsystem ===")
    
    from marisense.subsystems.cis import CoastalInfrastructureSystem
    
    cis = CoastalInfrastructureSystem()
    
    score = cis.compute(condition_rating=1.0)
    print(f"  Excellent condition score: {score:.3f}")
    assert score > 0.9
    
    score = cis.compute(condition_rating=4.5)
    print(f"  Critical condition score: {score:.3f}")
    assert score < 0.2
    
    print("✓ CIS test passed!")


def test_pipeline():
    """Test full MARISENSE pipeline."""
    print("\n=== Testing MARISENSE Pipeline ===")
    
    from marisense.pipeline import MarisenseAssessor
    
    assessor = MarisenseAssessor()
    result = assessor.evaluate()
    
    print(f"  MSHI: {result.mshi_result.mshi:.3f}")
    print(f"  Signal: {result.mshi_result.signal.value}")
    print(f"  Anomaly detected: {result.anomaly_detected}")
    
    assert 0.0 <= result.mshi_result.mshi <= 1.0
    print("✓ Pipeline test passed!")


def test_governance_signals():
    """Test governance signal classification."""
    print("\n=== Testing Governance Signals ===")
    
    from marisense.mshi import MaritimeHealthIndex, MaritimeSignal
    
    mshi = MaritimeHealthIndex()
    
    signals = [
        (0.95, MaritimeSignal.OPTIMIZED_OPERATIONS),
        (0.80, MaritimeSignal.STRESSED_WARNING),
        (0.60, MaritimeSignal.SYSTEMIC_MITIGATION),
        (0.40, MaritimeSignal.CRITICAL_BREACH),
    ]
    
    for value, expected in signals:
        result = mshi.compute(value, value, value, value, value)
        print(f"  MSHI={value:.2f}: {result.signal.value}")
        assert result.signal == expected
    
    print("✓ Governance signals test passed!")


def test_ai_weight_optimization():
    """Test AI weight optimization."""
    print("\n=== Testing AI Weight Optimization ===")
    
    from marisense.ai_enhancement.weight_optimizer import AIWeightOptimizer
    
    optimizer = AIWeightOptimizer()
    
    scores = {
        "vts": 0.9,
        "pos": 0.8,
        "oes": 0.7,
        "mss": 0.6,
        "cis": 0.5
    }
    
    weights = optimizer.optimize_weights(scores)
    total = sum(weights.values())
    
    print(f"  Optimized weights: {weights}")
    print(f"  Sum of weights: {total:.3f}")
    
    assert abs(total - 1.0) < 0.01
    print("✓ AI weight optimization test passed!")


def run_all():
    print("=" * 50)
    print("MARISENSE TEST SUITE")
    print("=" * 50)
    
    tests = [
        test_mshi_formula,
        test_vts_subsystem,
        test_pos_subsystem,
        test_oes_subsystem,
        test_mss_subsystem,
        test_cis_subsystem,
        test_pipeline,
        test_governance_signals,
        test_ai_weight_optimization,
    ]
    
    passed = 0
    for test in tests:
        try:
            test()
            passed += 1
        except Exception as e:
            print(f"✗ {test.__name__} failed: {e}")
    
    print("\n" + "=" * 50)
    print(f"RESULTS: {passed}/{len(tests)} passed")
    print("=" * 50)


if __name__ == "__main__":
    run_all()
