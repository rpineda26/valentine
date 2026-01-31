"""Page 2: Valentine #1 — first photo, timeline-style chart buttons (back/forth), Next for page only."""
import streamlit as st

from components import (
    build_chart,
    build_valentine1_combined_chart,
    build_valentine1_excitement_chart,
    build_valentine1_worries_chart,
    render_photo,
)
from config import (
    VALENTINE_1,
    VALENTINE_1_CHART_COMBINED_TITLE,
    VALENTINE_1_CHART_EXCITEMENT_TITLE,
    VALENTINE_1_CHART_LABEL_COMBINED,
    VALENTINE_1_CHART_LABEL_EXCITEMENT,
    VALENTINE_1_CHART_LABEL_WORRIES,
    VALENTINE_1_CHART_WORRIES_TITLE,
    VALENTINE_IMAGE_NAMES,
)
from models import nav_next, VALENTINE_1_CHART_STEP_KEY


def render() -> None:
    st.subheader(VALENTINE_1.title)
    render_photo(VALENTINE_IMAGE_NAMES[0], VALENTINE_1.caption)
    st.markdown('<div class="caption-chart-spacer-no-line"></div>', unsafe_allow_html=True)

    step = st.session_state.get(VALENTINE_1_CHART_STEP_KEY, 0)

    # Timeline-style buttons: switch between charts (back and forth)
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button(
            VALENTINE_1_CHART_LABEL_WORRIES,
            type="primary" if step == 0 else "secondary",
            use_container_width=True,
        ):
            st.session_state[VALENTINE_1_CHART_STEP_KEY] = 0
            st.rerun()
    with col2:
        if st.button(
            VALENTINE_1_CHART_LABEL_EXCITEMENT,
            type="primary" if step == 1 else "secondary",
            use_container_width=True,
        ):
            st.session_state[VALENTINE_1_CHART_STEP_KEY] = 1
            st.rerun()
    with col3:
        if st.button(
            VALENTINE_1_CHART_LABEL_COMBINED,
            type="primary" if step == 2 else "secondary",
            use_container_width=True,
        ):
            st.session_state[VALENTINE_1_CHART_STEP_KEY] = 2
            st.rerun()

    if step == 0:
        st.caption(VALENTINE_1_CHART_WORRIES_TITLE)
        st.plotly_chart(build_valentine1_worries_chart(), use_container_width=True, key="chart_v1_worries")
    elif step == 1:
        st.caption(VALENTINE_1_CHART_EXCITEMENT_TITLE)
        st.plotly_chart(build_valentine1_excitement_chart(), use_container_width=True, key="chart_v1_excitement")
    else:
        st.caption(VALENTINE_1_CHART_COMBINED_TITLE)
        st.plotly_chart(build_valentine1_combined_chart(), use_container_width=True, key="chart_v1_combined")
        st.markdown('<div class="caption-chart-spacer"></div>', unsafe_allow_html=True)
        st.plotly_chart(build_chart(1), use_container_width=True, key="chart_p2")
        if st.button(VALENTINE_1.button_primary, use_container_width=True):
            nav_next()
