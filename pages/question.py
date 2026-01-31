"""Page 7: The Question — three yes choices; only the surest proceeds; cycle through hints."""
import streamlit as st

from config import (
    QUESTION_BUTTON_1,
    QUESTION_BUTTON_2,
    QUESTION_BUTTON_3,
    QUESTION_PICK_SUREST_HINTS,
    QUESTION_SURE_BUTTON,
    QUESTION_TITLE,
)
from models import say_yes, QUESTION_PICKED_OTHER_KEY


def render() -> None:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        f'<p class="big-question">{QUESTION_TITLE}</p>',
        unsafe_allow_html=True,
    )
    st.markdown("<br>", unsafe_allow_html=True)
    other_clicks = st.session_state.get(QUESTION_PICKED_OTHER_KEY, 0)
    col1, col2, col3 = st.columns(3)
    buttons = [QUESTION_BUTTON_1, QUESTION_BUTTON_2, QUESTION_BUTTON_3]
    for col, label in zip([col1, col2, col3], buttons):
        with col:
            if st.button(label, type="primary", use_container_width=True):
                if label == QUESTION_SURE_BUTTON:
                    say_yes()
                else:
                    st.session_state[QUESTION_PICKED_OTHER_KEY] = other_clicks + 1
                    st.rerun()
    if other_clicks > 0:
        hint = QUESTION_PICK_SUREST_HINTS[(other_clicks - 1) % len(QUESTION_PICK_SUREST_HINTS)]
        st.caption(hint)
