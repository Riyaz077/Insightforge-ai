import streamlit as st
import plotly.express as px
from app.core import state
from app.core.analytics import detect_date_column
from app.core.anomaly import detect_anomalies, category_anomalies
from app.ui.components import hero, empty_state

def render():
    hero("Automated Anomaly Detection", "Identify unusual patterns and operational risks.")
    if not state.has_dataset():
        empty_state("Load a dataset to detect anomalies.")
        return
    df, profile = state.dataset(), state.profile
    metric = st.selectbox("Metric", profile["numeric"])
    date_column = detect_date_column(df)
    sensitivity = st.slider("Sensitivity", 1.5, 4.0, 3.0, 0.1)
    if st.button("Run anomaly detection", type="primary"):
        result = detect_anomalies(df, metric, date_column, sensitivity)
        if result.empty:
            st.success("No material anomalies were detected.")
        else:
            st.error(f"{len(result)} potential anomalies were detected.")
            st.dataframe(result, use_container_width=True, hide_index=True)
            if date_column:
                st.plotly_chart(px.scatter(result, x=date_column, y=metric, color="severity"), use_container_width=True)
    dimension = st.selectbox("Segment-level risk scan", profile["categorical"] or [None], index=0)
    if dimension:
        risks = category_anomalies(df, dimension, metric)
        st.subheader("Segment deviations")
        if risks.empty:
            st.success("No material segment-level deviation was detected.")
        else:
            st.dataframe(risks, use_container_width=True, hide_index=True)
