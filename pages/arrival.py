"""Page 1: Arrival — intro and Start button."""
import streamlit as st

from config import ARRIVAL
from models import nav_next


def render() -> None:
    st.markdown(
        f'<p class="intro-text">{ARRIVAL.body}</p>',
        unsafe_allow_html=True,
    )
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button(ARRIVAL.button_primary, type="primary", use_container_width=True):
        nav_next()
