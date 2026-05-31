"""Quick start example for MARISENSE."""

from marisense import MarisenseAssessor


def main():
    # Initialize assessor
    assessor = MarisenseAssessor()
    
    # Run assessment
    result = assessor.evaluate()
    
    # Print results
    print("=" * 50)
    print("MARISENSE Maritime Health Assessment")
    print("=" * 50)
    print(f"Maritime System Health Index (MSHI): {result.mshi_result.mshi:.3f}")
    print(f"Maritime Signal: {result.mshi_result.signal.value}")
    print()
    print("Subsystem Scores:")
    print(f"  🚢 VTS (Vessel Traffic): {result.mshi_result.vts_score:.3f}")
    print(f"  ⚓ POS (Port Operations): {result.mshi_result.pos_score:.3f}")
    print(f"  🌊 OES (Ocean Environment): {result.mshi_result.oes_score:.3f}")
    print(f"  🛡️ MSS (Maritime Safety): {result.mshi_result.mss_score:.3f}")
    print(f"  🏗️ CIS (Infrastructure): {result.mshi_result.cis_score:.3f}")
    print()
    print(f"AI Enhancement: {'Enabled' if assessor.ai_enhancement else 'Disabled'}")
    print(f"Anomaly Detected: {result.anomaly_detected}")
    
    if result.forecast_mshi:
        print(f"48h Forecast: {result.forecast_mshi:.3f}")


if __name__ == "__main__":
    main()
