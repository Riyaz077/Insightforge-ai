import streamlit as st
from app.core.workflow import DEFAULT_WORKFLOWS, save_workflow, export_workflows
from app.ui.components import hero

def render():
    hero("Reusable Analytical Workflows", "Standardize recurring analytical processes.")
    if not st.session_state.workflows:
        st.session_state.workflows = DEFAULT_WORKFLOWS.copy()
    name = st.text_input("Workflow name")
    steps = st.text_area("Analysis steps", value="Profile data quality\nCalculate KPI summary\nDetect anomalies\nGenerate briefing")
    if st.button("Save workflow", type="primary") and name:
        st.session_state.workflows = save_workflow(
            name,
            [step.strip() for step in steps.splitlines() if step.strip()],
            st.session_state.workflows,
        )
        st.success("Workflow saved.")
    for workflow in st.session_state.workflows:
        with st.expander(workflow["name"]):
            for index, step in enumerate(workflow["steps"], 1):
                st.markdown(f"{index}. {step}")
    st.download_button("Export workflows JSON", export_workflows(st.session_state.workflows).encode(), "workflows.json", "application/json")
