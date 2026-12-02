import streamlit as st
from app.core import state
from app.core.agent import answer_question, investigate_issue
from app.ui.components import hero, empty_state

def render():
    hero("Conversational & Investigation Agents", "Ask business questions, investigate issues, and receive evidence-backed actions.")
    if not state.has_dataset():
        empty_state("Load a dataset to activate the AI agents.")
        return
    df, profile = state.dataset(), state.profile
    tab1, tab2 = st.tabs(["Conversational BI Agent", "Investigation Agent"])
    with tab1:
        question = st.text_input("Ask a business question", placeholder="What is driving revenue?")
        if st.button("Analyze question", type="primary"):
            result = answer_question(question or "Summarize the dataset", df, profile)
            st.session_state.chat_history.append({"question": question, "result": result})
        for exchange in reversed(st.session_state.chat_history[-5:]):
            with st.container(border=True):
                st.markdown(f"**Question:** {exchange['question']}\n\n**Answer:** {exchange['result']['answer']}")
                for item in exchange["result"]["evidence"]:
                    st.caption(str(item))
    with tab2:
        metric = st.selectbox("Issue metric", profile["numeric"])
        dimension = st.selectbox("Affected segment", profile["categorical"] or [None], index=0)
        if st.button("Investigate emerging issue", type="primary"):
            investigation = investigate_issue(df, profile, metric, dimension)
            st.session_state.investigations.append(investigation)
        for investigation in reversed(st.session_state.investigations[-3:]):
            with st.container(border=True):
                st.error(investigation["summary"])
                for finding in investigation["findings"]:
                    st.markdown(f"- **{finding['factor']}**: {finding['evidence']}\n  - Action: {finding['action']}")
                st.markdown("**Corrective actions**")
                for action in investigation["actions"]:
                    st.markdown(f"- {action}")
