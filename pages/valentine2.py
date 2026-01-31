"""Page 3: Valentine #2 — blurred image, 3 horizontal segments (top/middle/bottom), click to reveal caption + unblur."""
import streamlit as st

from components import build_chart, render_photo, render_valentine2_photo
from config import (
    VALENTINE_2,
    VALENTINE_2_PART_1,
    VALENTINE_2_PART_2,
    VALENTINE_2_PART_3,
    VALENTINE_2_REVEAL_BUTTON_1,
    VALENTINE_2_REVEAL_BUTTON_2,
    VALENTINE_2_REVEAL_BUTTON_3,
    VALENTINE_IMAGE_NAMES,
)
from models import nav_next, VALENTINE_2_REVEALED_KEY


def render() -> None:
    st.subheader(VALENTINE_2.title)
    revealed = st.session_state.get(VALENTINE_2_REVEALED_KEY, [False, False, False])
    composite_bytes = render_valentine2_photo(VALENTINE_IMAGE_NAMES[1], revealed)
    if composite_bytes is not None:
        st.image(composite_bytes, use_container_width=True)
    else:
        render_photo(VALENTINE_IMAGE_NAMES[1], VALENTINE_2.caption)
        st.markdown('<div class="caption-chart-spacer"></div>', unsafe_allow_html=True)
        st.plotly_chart(build_chart(2), use_container_width=True, key="chart_p3")
        if st.button(VALENTINE_2.button_primary, use_container_width=True):
            nav_next()
        return

    # Button 1 → middle segment (PART_1). Button 2 → top segment (PART_2). Button 3 → bottom segment (PART_3).
    col1, col2, col3 = st.columns(3)
    with col1:
        if not revealed[1] and st.button(VALENTINE_2_REVEAL_BUTTON_1, use_container_width=True):
            revealed = list(revealed)
            revealed[1] = True
            st.session_state[VALENTINE_2_REVEALED_KEY] = revealed
            st.rerun()
    with col2:
        if not revealed[0] and st.button(VALENTINE_2_REVEAL_BUTTON_2, use_container_width=True):
            revealed = list(revealed)
            revealed[0] = True
            st.session_state[VALENTINE_2_REVEALED_KEY] = revealed
            st.rerun()
    with col3:
        if not revealed[2] and st.button(VALENTINE_2_REVEAL_BUTTON_3, use_container_width=True):
            revealed = list(revealed)
            revealed[2] = True
            st.session_state[VALENTINE_2_REVEALED_KEY] = revealed
            st.rerun()

    # Caption: segment 0 (top) → PART_2, segment 1 (middle) → PART_1, segment 2 (bottom) → PART_3; display in story order
    caption_parts = [
        VALENTINE_2_PART_1 if revealed[1] else None,
        VALENTINE_2_PART_2 if revealed[0] else None,
        VALENTINE_2_PART_3 if revealed[2] else None,
    ]
    caption_parts = [p for p in caption_parts if p is not None]
    caption_text = " ".join(caption_parts) if caption_parts else ""
    if all(revealed):
        caption_text = VALENTINE_2.caption
    if caption_text:
        st.markdown(f'<p class="caption-text">{caption_text}</p>', unsafe_allow_html=True)

    st.markdown('<div class="caption-chart-spacer"></div>', unsafe_allow_html=True)
    st.plotly_chart(build_chart(2), use_container_width=True, key="chart_p3")
    if st.button(
        VALENTINE_2.button_primary,
        use_container_width=True,
        disabled=not all(revealed),
    ):
        nav_next()
