"""Page 4: Valentine #3 — Anki-style: photo, card front (prompt), then reveal caption."""
import streamlit as st

from components import asset_path, build_chart, render_photo
from config import (
    VALENTINE_3,
    VALENTINE_3_CARD_PROMPT,
    VALENTINE_3_SHOW_ANSWER,
    VALENTINE_IMAGE_NAMES,
)
from models import nav_next, VALENTINE_3_REVEALED_KEY


def render() -> None:
    st.subheader(VALENTINE_3.title)
    revealed = st.session_state.get(VALENTINE_3_REVEALED_KEY, False)

    if revealed:
        render_photo(VALENTINE_IMAGE_NAMES[2], VALENTINE_3.caption)
    else:
        path = asset_path(VALENTINE_IMAGE_NAMES[2])
        if path.exists():
            st.image(str(path), use_container_width=True)
        else:
            st.markdown(
                f'<p style="text-align: center; color: #888;">[Add your photo: <code>assets/{VALENTINE_IMAGE_NAMES[2]}</code>]</p>',
                unsafe_allow_html=True,
            )
        st.markdown(
            f'<div class="valentine3-card-front">{VALENTINE_3_CARD_PROMPT}</div>',
            unsafe_allow_html=True,
        )
        if st.button(VALENTINE_3_SHOW_ANSWER, use_container_width=True):
            st.session_state[VALENTINE_3_REVEALED_KEY] = True
            st.rerun()
        return

    st.markdown('<div class="caption-chart-spacer"></div>', unsafe_allow_html=True)
    st.plotly_chart(build_chart(3), use_container_width=True, key="chart_p4")
    if st.button(VALENTINE_3.button_primary, use_container_width=True):
        nav_next()
