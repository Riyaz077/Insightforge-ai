import streamlit as st
from app.core.config import APP_NAME, AUTHOR, ASSETS_DIR

def apply_styles():
    stylesheet = ASSETS_DIR / "styles.css"
    if stylesheet.exists():
        st.markdown(stylesheet.read_text(encoding="utf-8"), unsafe_allow_html=True)

def hero(title, subtitle):
    st.markdown(
        f'<div class="hero"><h1>{title}</h1><p>{subtitle}</p></div>',
        unsafe_allow_html=True,
    )

def empty_state(message, action=None):
    st.markdown(
        f'<div class="empty"><h3>No active dataset</h3><p>{message}</p></div>',
        unsafe_allow_html=True,
    )
    if action:
        st.info(action)

def footer():
    st.markdown(
        f'<div class="app-footer">© {APP_NAME} · Designed and Developed by <strong>{AUTHOR}</strong></div>',
        unsafe_allow_html=True,
    )
