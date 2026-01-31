"""Page 8: After Yes — moment and shareable poster image from assets."""
import streamlit as st

from components import asset_path
from config import (
    AFTER_YES_BUTTON,
    AFTER_YES_DOWNLOAD_LABEL,
    AFTER_YES_MOMENT,
    AFTER_YES_POSTER_HINT,
    POSTER_IMAGE_NAME,
)
from models import reset


def render() -> None:
    st.markdown(f"**{AFTER_YES_MOMENT}**")

    path = asset_path(POSTER_IMAGE_NAME)
    if path.exists():
        poster_bytes = path.read_bytes()
        st.image(poster_bytes, use_container_width=True)
        st.caption(AFTER_YES_POSTER_HINT)
        st.download_button(
            label=AFTER_YES_DOWNLOAD_LABEL,
            data=poster_bytes,
            file_name=POSTER_IMAGE_NAME,
            mime="image/jpeg",
            use_container_width=True,
        )
    else:
        st.markdown(
            f'<p style="text-align: center; color: #888;">[Add your poster: <code>assets/{POSTER_IMAGE_NAME}</code>]</p>',
            unsafe_allow_html=True,
        )

    if st.button(AFTER_YES_BUTTON, use_container_width=True):
        reset()
        st.rerun()
