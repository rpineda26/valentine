"""Photo display from assets with placeholder when file is missing."""
from io import BytesIO

import streamlit as st
from PIL import Image, ImageFilter

from config import ASSETS_DIR


def asset_path(name: str):
    return ASSETS_DIR / name


def image_exists(name: str) -> bool:
    return asset_path(name).exists()


def render_photo(image_name: str, caption: str) -> None:
    path = asset_path(image_name)
    if path.exists():
        st.image(str(path), use_container_width=True)
    else:
        st.markdown(
            f'<p style="text-align: center; color: #888;">'
            f"[Add your photo: <code>assets/{image_name}</code>]</p>",
            unsafe_allow_html=True,
        )
    st.markdown(f'<p class="caption-text">{caption}</p>', unsafe_allow_html=True)


def render_valentine2_photo(image_name: str, revealed: list[bool]) -> bytes | None:
    """Composite image: 3 horizontal segments (top 50%, middle 25%, bottom 25%); revealed segments unblurred, rest blurred. Returns PNG bytes or None if missing."""
    path = asset_path(image_name)
    if not path.exists():
        return None
    img = Image.open(path).convert("RGB")
    w, h = img.size
    blurred = img.filter(ImageFilter.GaussianBlur(radius=28))
    out = Image.new("RGB", (w, h))
    # Boundaries from top to bottom: 0%, 50%, 75%, 100%
    boundaries = [0, int(0.5 * h), int(0.75 * h), h]
    for i in range(3):
        top = boundaries[i]
        bottom = boundaries[i + 1]
        strip = img.crop((0, top, w, bottom)) if revealed[i] else blurred.crop((0, top, w, bottom))
        out.paste(strip, (0, top))
    buf = BytesIO()
    out.save(buf, format="PNG")
    buf.seek(0)
    return buf.getvalue()
