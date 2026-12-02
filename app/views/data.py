import streamlit as st
import pandas as pd
import plotly.express as px
from app.core import state
from app.ui.components import hero, empty_state

def render():
    hero("Data & Automated Profiling", "Understand schema, quality, distributions, missing values, and statistical characteristics.")
    if not state.has_dataset():
        empty_state("Load a dataset from the Overview page.")
        return
    df, profile = state.dataset(), state.profile
    column1, column2, column3, column4 = st.columns(4)
    column1.metric("Rows", f"{profile['rows']:,}")
    column2.metric("Columns", profile["columns"])
    column3.metric("Missing cells", f"{int(profile['missing'].sum()):,}")
    column4.metric("Duplicates", f"{profile['duplicates']:,}")
    st.subheader("Column profile")
    summary = pd.DataFrame({
        "Column": df.columns,
        "Type": [str(df[column].dtype) for column in df.columns],
        "Missing": [int(df[column].isna().sum()) for column in df.columns],
        "Unique": [int(df[column].nunique()) for column in df.columns],
    })
    st.dataframe(summary, use_container_width=True, hide_index=True)
    st.subheader("Numeric statistics")
    if profile["numeric_stats"]:
        st.dataframe(pd.DataFrame(profile["numeric_stats"]).T, use_container_width=True)
    st.subheader("Data-quality findings")
    if profile["issues"]:
        for issue in profile["issues"]:
            st.markdown(f"**{issue['severity']} — {issue['issue']}**\n\n{issue['detail']}")
    else:
        st.success("No material data-quality issues were detected.")
    if len(profile["numeric"]) > 1:
        st.subheader("Correlation matrix")
        st.plotly_chart(px.imshow(profile["correlations"], text_auto=True, color_continuous_scale="Blues", aspect="auto"), use_container_width=True)
