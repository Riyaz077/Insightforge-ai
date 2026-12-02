import streamlit as st
from app.core import state
from app.core.reports import executive_briefing, format_report
from app.ui.components import hero, empty_state

def render():
    hero("Reports & Executive Decision Briefings", "Generate concise, evidence-grounded business narratives.")
    if not state.has_dataset():
        empty_state("Load a dataset to generate a briefing.")
        return
    df, profile = state.dataset(), state.profile
    metric = st.selectbox("Executive KPI", profile["numeric"] or [None])
    if st.button("Generate executive briefing", type="primary"):
        report = executive_briefing(df, profile, metric)
        st.session_state.reports.insert(0, report)
    for report in st.session_state.reports[:3]:
        with st.container(border=True):
            st.markdown(f"### Executive Decision Briefing\n*Generated {report['generated_at']}*")
            for line in report["summary"]:
                st.markdown(f"- {line}")
            st.markdown("**Strategic recommendations**")
            for recommendation in report["recommendations"]:
                st.markdown(f"- {recommendation}")
            st.download_button("Download briefing", format_report(report).encode(), "executive_briefing.md", "text/markdown", key=report["generated_at"])
