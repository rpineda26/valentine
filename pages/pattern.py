"""Page 5: The Pattern — full chart focus and copy."""
import streamlit as st

from components import build_chart
from config import PATTERN
from models import nav_next


def render() -> None:
    st.subheader(PATTERN.title)
    st.markdown(PATTERN.body)
    st.markdown(PATTERN.caption)
    st.plotly_chart(
        build_chart(3, larger=True),
        use_container_width=True,
        key="chart_p5",
    )
    if st.button(PATTERN.button_primary, use_container_width=True):
        nav_next()
