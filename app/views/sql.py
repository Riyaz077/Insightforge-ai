import streamlit as st
from app.core import state
from app.core.sql_engine import dataframe_to_sql, execute_sql, generate_sql, explain_sql
from app.ui.components import hero, empty_state

def render():
    hero("AI-Assisted SQL Workspace", "Generate, execute, and explain read-only SQL from natural language.")
    if not state.has_dataset():
        empty_state("Load a dataset to use the SQL assistant.")
        return
    df = state.dataset()
    question = st.text_input("Natural-language request", placeholder="Show top regions by revenue")
    if st.button("Generate SQL", type="primary"):
        st.session_state.sql_draft = generate_sql(question or "Show sample records", df.columns.tolist())
    sql = st.text_area("SQL query", value=st.session_state.get("sql_draft", "SELECT * FROM business_data LIMIT 20;"), height=170)
    if st.button("Execute query", type="primary"):
        with st.spinner("Executing secure local query..."):
            result, message = execute_sql(dataframe_to_sql(df), sql)
            st.session_state.sql_history.insert(0, {"sql": sql, "message": message})
            if result is not None:
                st.success(message)
                st.dataframe(result, use_container_width=True, hide_index=True)
                st.download_button("Download result CSV", result.to_csv(index=False).encode(), "sql_result.csv", "text/csv")
            else:
                st.error(message)
    st.info(explain_sql(sql))
