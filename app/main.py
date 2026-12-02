import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st
from app.core import state
from app.ui.components import apply_styles, footer
from app.views import (
    overview,
    data,
    insights,
    sql,
    forecasting,
    anomalies,
    root_cause,
    agents,
    notebook,
    reports,
    workflows,
)

st.set_page_config(
    page_title="InsightForge AI",
    page_icon="📊",
    layout="wide",
)
state.init()
apply_styles()

with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-brand">
            <div class="brand-icon">◆</div>
            <div>
                <div class="brand-name">InsightForge AI</div>
                <div class="brand-sub">Enterprise BI & Predictive Analytics</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    page = st.radio(
        "Workspace",
        [
            "Overview",
            "Data & Profiling",
            "Insight Discovery",
            "SQL Assistant",
            "Forecasting",
            "Anomaly Detection",
            "Root Cause Analysis",
            "AI Agents",
            "Analytical Notebook",
            "Reports & Briefings",
            "Workflows",
        ],
        label_visibility="collapsed",
    )

    st.divider()

    if state.has_dataset():
        st.success(f"Active dataset: {st.session_state.dataset_name}")
        st.caption(
            f"{len(st.session_state.dataset):,} rows · "
            f"{len(st.session_state.dataset.columns)} columns"
        )
    else:
        st.warning("No dataset loaded")

    st.divider()

    st.markdown(
        """
        <div class="sidebar-footer">
            Designed and Developed by<br>
            <strong>Mohamed Riyaz S</strong>
        </div>
        """,
        unsafe_allow_html=True,
    )

pages = {
    "Overview": overview.render,
    "Data & Profiling": data.render,
    "Insight Discovery": insights.render,
    "SQL Assistant": sql.render,
    "Forecasting": forecasting.render,
    "Anomaly Detection": anomalies.render,
    "Root Cause Analysis": root_cause.render,
    "AI Agents": agents.render,
    "Analytical Notebook": notebook.render,
    "Reports & Briefings": reports.render,
    "Workflows": workflows.render,
}

try:
    pages[page]()
except Exception as exc:
    st.error("An unexpected application error occurred.")
    st.exception(exc)

footer()
