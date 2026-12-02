import streamlit as st
import plotly.express as px
from app.core import state
from app.core.analytics import discover_insights, top_categories, correlations, trend_analysis, detect_date_column
from app.ui.components import hero, empty_state

def render():
    hero("Automated Insight Discovery", "Surface trends, segment concentration, relationships, and opportunities.")
    if not state.has_dataset():
        empty_state("Load a dataset to discover insights.")
        return
    df, profile = state.dataset(), state.profile
    if not profile["numeric"]:
        st.warning("No numeric measures are available.")
        return
    metric = st.selectbox("Primary measure", profile["numeric"])
    dimension = st.selectbox("Business dimension", profile["categorical"] + profile["dates"] or ["None"])
    for insight in discover_insights(df, profile):
        with st.container(border=True):
            st.markdown(f"### {insight['title']}\n{insight['detail']}\n\n`{insight['type']} · {insight['confidence']}`")
    if dimension != "None":
        ranked = top_categories(df, dimension, metric)
        if not ranked.empty:
            st.plotly_chart(px.bar(ranked, x=dimension, y=metric, color=metric, color_continuous_scale="Blues"), use_container_width=True)
            st.dataframe(ranked, use_container_width=True, hide_index=True)
    date_column = detect_date_column(df)
    trend = trend_analysis(df, date_column, metric) if date_column else None
    if trend:
        st.plotly_chart(px.line(trend["series"], x=trend["series"].index, y=metric), use_container_width=True)
    correlation = correlations(df, metric, 0.2)
    if not correlation.empty:
        st.dataframe(correlation, use_container_width=True, hide_index=True)
