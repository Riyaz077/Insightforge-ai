import streamlit as st
from app.core import state
from app.core.analytics import detect_date_column
from app.core.root_cause import investigate
from app.ui.components import hero, empty_state

def render():
    hero("Root Cause Analysis", "Trace performance changes to likely business drivers.")
    if not state.has_dataset():
        empty_state("Load a dataset to investigate performance.")
        return
    df, profile = state.dataset(), state.profile
    metric = st.selectbox("Business outcome", profile["numeric"])
    dimension = st.selectbox("Primary dimension", profile["categorical"] or [None], index=0)
    if st.button("Run investigation", type="primary"):
        findings = investigate(df, metric, dimension, detect_date_column(df))
        if not findings:
            st.info("Insufficient variation is available for root-cause analysis.")
        for rank, finding in enumerate(findings, 1):
            with st.container(border=True):
                st.markdown(f"### {rank}. {finding['factor']}\n{finding['evidence']}\n\n**Recommended action:** {finding['action']}")
