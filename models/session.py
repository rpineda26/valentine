"""Session state: page index and navigation."""
import streamlit as st

PAGE_KEY = "page"
SAID_YES_KEY = "said_yes"
PROJECTION_REVEAL_KEY = "projection_reveal"
VALENTINE_1_CHART_STEP_KEY = "valentine1_chart_step"
VALENTINE_2_REVEALED_KEY = "valentine2_revealed"
VALENTINE_3_REVEALED_KEY = "valentine3_revealed"
QUESTION_PICKED_OTHER_KEY = "question_picked_other"
TOTAL_PAGES = 8


def init_session_state() -> None:
    """Ensure page and said_yes exist in session state."""
    if PAGE_KEY not in st.session_state:
        st.session_state[PAGE_KEY] = 1
    if SAID_YES_KEY not in st.session_state:
        st.session_state[SAID_YES_KEY] = False
    if PROJECTION_REVEAL_KEY not in st.session_state:
        st.session_state[PROJECTION_REVEAL_KEY] = 0
    if VALENTINE_1_CHART_STEP_KEY not in st.session_state:
        st.session_state[VALENTINE_1_CHART_STEP_KEY] = 0
    if VALENTINE_2_REVEALED_KEY not in st.session_state:
        st.session_state[VALENTINE_2_REVEALED_KEY] = [False, False, False]
    if VALENTINE_3_REVEALED_KEY not in st.session_state:
        st.session_state[VALENTINE_3_REVEALED_KEY] = False
    if QUESTION_PICKED_OTHER_KEY not in st.session_state:
        st.session_state[QUESTION_PICKED_OTHER_KEY] = 0


def get_page() -> int:
    return st.session_state[PAGE_KEY]


def nav_next() -> None:
    st.session_state[PAGE_KEY] = min(TOTAL_PAGES, st.session_state[PAGE_KEY] + 1)
    st.rerun()


def nav_to(page: int) -> None:
    st.session_state[PAGE_KEY] = page


def say_yes() -> None:
    st.session_state[SAID_YES_KEY] = True
    st.session_state[PAGE_KEY] = 8
    st.rerun()


def reset() -> None:
    st.session_state[PAGE_KEY] = 1
    st.session_state[SAID_YES_KEY] = False
    st.session_state[PROJECTION_REVEAL_KEY] = 0
    st.session_state[VALENTINE_1_CHART_STEP_KEY] = 0
    st.session_state[VALENTINE_2_REVEALED_KEY] = [False, False, False]
    st.session_state[VALENTINE_3_REVEALED_KEY] = False
    st.session_state[QUESTION_PICKED_OTHER_KEY] = 0
