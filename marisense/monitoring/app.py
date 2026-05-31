"""Streamlit application entry point for MARISENSE dashboard."""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np

from marisense.pipeline import MarisenseAssessor


def run_dashboard():
    """Launch the MARISENSE monitoring dashboard."""
    st.set_page_config(
        page_title="MARISENSE Dashboard",
        page_icon="🌊",
        layout="wide"
    )
    
    st.title("🌊 MARISENSE - Maritime Systems Intelligence Dashboard")
    st.markdown("*Independent Subsystem Modeling with AI-Enhanced Aggregation*")
    
    assessor = MarisenseAssessor()
    
    with st.sidebar:
        st.header("⚙️ Controls")
        refresh = st.button("🔄 Refresh Data", type="primary")
        ai_enabled = st.checkbox("🤖 AI Enhancement", value=True)
        
        st.markdown("---")
        st.markdown("### 🚢 Maritime Subsystems")
        st.markdown("- 🚢 VTS: Vessel Traffic")
        st.markdown("- ⚓ POS: Port Operations")
        st.markdown("- 🌊 OES: Ocean Environment")
        st.markdown("- 🛡️ MSS: Maritime Safety")
        st.markdown("- 🏗️ CIS: Coastal Infrastructure")
        
        st.markdown("---")
        st.markdown("### 📊 Governance Thresholds")
        st.markdown("🟢 MSHI ≥ 0.85 - Optimized")
        st.markdown("🟠 0.70 ≤ MSHI < 0.85 - Stressed")
        st.markdown("🟠 0.55 ≤ MSHI < 0.70 - Mitigation")
        st.markdown("🔴 MSHI < 0.55 - Critical")
    
    if ai_enabled:
        assessor.ai_enhancement = True
    else:
        assessor.ai_enhancement = False
    
    result = assessor.evaluate()
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=result.mshi_result.mshi,
            title={"text": "Maritime System Health Index (MSHI)"},
            gauge={
                "axis": {"range": [0, 1]},
                "bar": {"color": _get_mshi_color(result.mshi_result.mshi)},
                "steps": [
                    {"range": [0, 0.55], "color": "#C0392B"},
                    {"range": [0.55, 0.70], "color": "#E67E22"},
                    {"range": [0.70, 0.85], "color": "#F39C12"},
                    {"range": [0.85, 1.0], "color": "#27AE60"}
                ]
            }
        ))
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)
        
        signal_color = {
            "🟢 OPTIMIZED_MARITIME_OPERATIONS": "green",
            "🟠 STRESSED_SUBSYSTEM_WARNING": "orange",
            "🟠 SYSTEMIC_MITIGATION_PHASE": "orange",
            "🔴 CRITICAL_MARITIME_BREACH": "red"
        }.get(result.mshi_result.signal.value, "gray")
        
        st.markdown(f"""
        <div style="background-color: {signal_color}20; padding: 15px; border-radius: 10px; text-align: center;">
            <h2>{result.mshi_result.signal.value}</h2>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.metric("🚢 VTS (Vessel Traffic)", f"{result.mshi_result.vts_score:.3f}")
        st.metric("⚓ POS (Port Operations)", f"{result.mshi_result.pos_score:.3f}")
        st.metric("🌊 OES (Ocean Environment)", f"{result.mshi_result.oes_score:.3f}")
    
    with col3:
        st.metric("🛡️ MSS (Maritime Safety)", f"{result.mshi_result.mss_score:.3f}")
        st.metric("🏗️ CIS (Infrastructure)", f"{result.mshi_result.cis_score:.3f}")
        st.metric("🤖 AI Anomaly", "Detected" if result.anomaly_detected else "None")
    
    st.markdown("---")
    st.subheader("📊 Subsystem Performance")
    
    scores_df = pd.DataFrame({
        "Subsystem": ["VTS", "POS", "OES", "MSS", "CIS"],
        "Score": [
            result.mshi_result.vts_score,
            result.mshi_result.pos_score,
            result.mshi_result.oes_score,
            result.mshi_result.mss_score,
            result.mshi_result.cis_score
        ],
        "Weight": [
            result.ai_weights.get("vts", 0.2),
            result.ai_weights.get("pos", 0.2),
            result.ai_weights.get("oes", 0.2),
            result.ai_weights.get("mss", 0.2),
            result.ai_weights.get("cis", 0.2)
        ]
    })
    
    fig = px.bar(scores_df, x="Subsystem", y="Score", color="Score",
                 color_continuous_scale="RdYlGn", range_color=[0, 1],
                 title="Subsystem Health Scores")
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🤖 AI-Optimized Weights")
        weights_df = pd.DataFrame({
            "Subsystem": list(result.ai_weights.keys()),
            "Weight": list(result.ai_weights.values())
        })
        fig = px.pie(weights_df, values="Weight", names="Subsystem", title="Weight Distribution")
        fig.update_layout(height=350)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("📈 MSHI Forecast")
        if result.forecast_mshi:
            st.metric("48h MSHI Forecast", f"{result.forecast_mshi:.3f}")
            trend = result.forecast_mshi - result.mshi_result.mshi
            st.metric("Trend", f"{trend:+.3f}", delta=trend)
        else:
            st.info("AI enhancement disabled. Enable AI for forecasting.")
        
        st.subheader("📋 Recommended Action")
        action = assessor.mshi.get_governance_action(result.mshi_result.signal)
        st.info(action)
    
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: gray; font-size: 12px;">
        MARISENSE v1.0.0 | Maritime Systems Intelligence | 
        Independent Subsystem Modeling with AI-Enhanced Aggregation
    </div>
    """, unsafe_allow_html=True)


def _get_mshi_color(mshi: float) -> str:
    if mshi >= 0.85:
        return "#27AE60"
    elif mshi >= 0.70:
        return "#F39C12"
    elif mshi >= 0.55:
        return "#E67E22"
    else:
        return "#C0392B"


if __name__ == "__main__":
    run_dashboard()
