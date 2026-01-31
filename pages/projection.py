"""Page 6: The Projection — chart with 4th point dotted, slider to reveal."""
import streamlit as st

from components import build_chart
from config import (
    PROJECTION,
    PROJECTION_LINE_1,
    PROJECTION_LINE_2,
    PROJECTION_NEXT_HINT,
    PROJECTION_SLIDER_LABEL,
)
from models import nav_next, PROJECTION_REVEAL_KEY


def render() -> None:
    st.subheader(PROJECTION.title)
    reveal = st.session_state.get(PROJECTION_REVEAL_KEY, 0)
    st.plotly_chart(
        build_chart(4, show_fourth_dotted=True, projection_reveal=reveal),
        use_container_width=True,
        key="chart_p6",
    )
    st.slider(
        PROJECTION_SLIDER_LABEL,
        0,
        4,
        value=reveal,
        key=PROJECTION_REVEAL_KEY,
    )
    st.markdown(PROJECTION_LINE_1)
    st.markdown(PROJECTION_LINE_2)
    if reveal < 4:
        st.caption(PROJECTION_NEXT_HINT)
    if st.button(
        PROJECTION.button_primary,
        disabled=(reveal < 4),
        use_container_width=True,
    ):
        nav_next()
