import streamlit as st
import pandas as pd
from app.core import state
from app.ui.components import hero, empty_state

def render():
    hero("Interactive Analytical Notebook", "Build reusable analysis steps and export transformed results.")
    if not state.has_dataset():
        empty_state("Load a dataset to open the notebook.")
        return
    df = state.dataset()
    steps = st.session_state.notebook_steps
    column1, column2, column3 = st.columns(3)
    operation = column1.selectbox("Operation", ["Filter rows", "Group and aggregate", "Sort records", "Select columns", "Add calculated field"])
    column = column2.selectbox("Column", df.columns)
    value = column3.text_input("Value / expression")
    if st.button("Add analysis step", type="primary"):
        steps.append({"operation": operation, "column": column, "value": value})
        st.session_state.notebook_steps = steps
    if steps:
        result = df.copy()
        try:
            for step in steps:
                if step["operation"] == "Filter rows" and step["value"]:
                    result = result[result[step["column"]].astype(str).str.contains(str(step["value"]), case=False, na=False)]
                elif step["operation"] == "Group and aggregate" and step["value"] in result.columns:
                    result = result.groupby(step["column"], dropna=False)[step["value"]].sum().reset_index()
                elif step["operation"] == "Sort records" and step["value"]:
                    result = result.sort_values(step["column"], ascending=step["value"].lower() != "desc")
                elif step["operation"] == "Select columns":
                    result = result[[step["column"]]]
                elif step["operation"] == "Add calculated field" and step["value"]:
                    result[step["value"]] = pd.to_numeric(result[step["column"]], errors="coerce") * 1.1
            st.subheader("Result preview")
            st.dataframe(result.head(100), use_container_width=True, hide_index=True)
            st.download_button("Download analysis result", result.to_csv(index=False).encode(), "analysis_result.csv", "text/csv")
        except Exception as exc:
            st.error(f"Analysis step could not be applied: {exc}")
