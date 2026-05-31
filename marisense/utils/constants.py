"""Maritime constants and thresholds for MARISENSE."""

# Maritime subsystem constants
MARITIME_CONSTANTS = {
    "vts": {
        "default_capacity": 100,
        "ai_correction_max": 0.05,
        "congestion_threshold": 0.75
    },
    "pos": {
        "target_throughput": 1000,
        "max_wait_time": 48,
        "critical_wait_time": 36
    },
    "oes": {
        "wave_height_limit": 3.0,
        "current_speed_limit": 2.0,
        "wind_speed_limit": 25.0
    },
    "mss": {
        "critical_risk": 0.70,
        "acceptable_risk": 0.40,
        "base_incident_probability": 0.001
    },
    "cis": {
        "critical_rating": 4.0,
        "optimal_rating": 1.0,
        "inspection_interval_days": 90
    }
}

# Governance thresholds (MSHI)
MSHI_THRESHOLDS = {
    "optimized": 0.85,
    "stressed": 0.70,
    "mitigation": 0.55,
    "critical": 0.55
}

# AI enhancement bounds
AI_BOUNDS = {
    "weight_sum": 1.0,
    "max_correction": 0.05,
    "forecast_horizon_hours": 48,
    "anomaly_threshold": 2.0
}

# Port region profiles
PORT_REGIONS = {
    "northern_european": {
        "vts_capacity": 120,
        "pos_throughput_target": 1500,
        "wave_height_limit": 2.5
    },
    "middle_eastern": {
        "vts_capacity": 200,
        "pos_throughput_target": 2000,
        "wave_height_limit": 2.0
    },
    "island_port": {
        "vts_capacity": 60,
        "pos_throughput_target": 500,
        "wave_height_limit": 3.5
    }
}
