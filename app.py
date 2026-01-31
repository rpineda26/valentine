"""
Valentine proposal website — 8-page linear story.
Run: streamlit run app.py
"""
import streamlit as st

from models import get_page, init_session_state
from pages import render


st.set_page_config(
    page_title="Will you be my Valentine?",
    page_icon="💕",
    initial_sidebar_state="collapsed",
    layout="centered",
)

init_session_state()

st.markdown(
    """
    <style>
    /* Hide sidebar completely — navigation is only via buttons */
    [data-testid="stSidebar"] { display: none !important; }
    [data-testid="stSidebar"] + div { margin-left: 0 !important; }
    .big-question { font-size: 2rem; font-weight: 300; text-align: center; color: #333; margin: 1.5rem 0; }
    .intro-text { font-size: 1.1rem; color: #444; line-height: 1.6; text-align: center; margin: 2rem 0; }
    .caption-text { font-size: 1rem; color: #555; text-align: justify; font-style: italic; margin: 0.5rem 0 1rem 0; line-height: 1.5; max-width: 100%; }
    .caption-chart-spacer { height: 1.75rem; margin: 0; border: none; border-bottom: 1px solid rgba(220, 160, 180, 0.25); }
    .caption-chart-spacer-no-line { height: 1.75rem; margin: 0; border: none; }
    .valentine3-card-front { background: linear-gradient(135deg, #fff8f9 0%, #fff0f2 100%); border: 2px solid rgba(233, 30, 99, 0.25); border-radius: 12px; padding: 1.25rem 1.5rem; margin: 1rem 0; text-align: center; font-size: 1rem; color: #555; line-height: 1.5; }
    </style>
    """,
    unsafe_allow_html=True,
)

render(get_page())
