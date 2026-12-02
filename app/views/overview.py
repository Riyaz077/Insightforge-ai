import streamlit as st
from app.core import state
from app.core.analytics import discover_insights, kpis
from app.core.data_loader import load_uploaded_file, prepare_dataset
from app.core.profiler import profile_dataset
from app.ui.components import hero, empty_state

def render():
    hero("Unified Business Intelligence Workspace", "Upload data, ask questions, discover insights, forecast outcomes, and generate decision briefings.")
    upload = st.file_uploader(
        "Upload business dataset",
        type=["csv", "tsv", "txt", "xlsx", "xls", "json", "parquet"],
    )
    if upload and st.button("Load and profile dataset", type="primary"):
        with st.spinner("Ingesting and profiling data..."):
            try:
                raw, name = load_uploaded_file(upload)
                df = prepare_dataset(raw)
                st.session_state.dataset = df
                st.session_state.dataset_name = name
                st.session_state.profile = profile_dataset(df)
                st.success(f"Loaded {name}: {len(df):,} rows and {len(df.columns)} columns.")
            except Exception as exc:
                st.error(str(exc))
    if not state.has_dataset():
        empty_state("Upload a CSV, Excel, JSON, TSV, or Parquet file to activate analytics.", "A sample dataset is included in the data folder.")
        return
    df, profile = state.dataset(), state.profile
    numeric = profile["numeric"]
    metric = numeric[0] if numeric else None
    stats = kpis(df, metric) if metric else {}
    column1, column2, column3 = st.columns(3)
    column1.metric("Rows", f"{profile['rows']:,}")
    column2.metric("Columns", profile["columns"])
    column3.metric("Quality score", f"{profile['quality_score']}/100")
    if stats:
        column4, column5 = st.columns(2)
        column4.metric(f"Total {metric}", f"{stats['total']:,.2f}")
        column5.metric(f"Average {metric}", f"{stats['average']:,.2f}")
    st.subheader("Automatically discovered insights")
    for insight in discover_insights(df, profile):
        with st.container(border=True):
            st.markdown(f"**{insight['title']}**\n\n{insight['detail']}\n\n`{insight['type']} · {insight['confidence']}`")
