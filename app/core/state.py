import streamlit as st

DEFAULTS = {
    "dataset": None,
    "dataset_name": None,
    "profile": None,
    "sql_history": [],
    "chat_history": [],
    "workflows": [],
    "reports": [],
    "investigations": [],
    "notebook_steps": [],
}

def init():
    for key, value in DEFAULTS.items():
        if key not in st.session_state:
            st.session_state[key] = value

def dataset():
    return st.session_state.get("dataset")

def has_dataset():
    return st.session_state.get("dataset") is not None
