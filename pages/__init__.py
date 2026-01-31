"""Pages: one module per screen; render(page_num) dispatches to the right one."""
from pages import after_yes, arrival, pattern, projection, question, valentine1, valentine2, valentine3

PAGES = [
    arrival,
    valentine1,
    valentine2,
    valentine3,
    pattern,
    projection,
    question,
    after_yes,
]


def render(page_num: int) -> None:
    """Render the page for the given 1-based page number."""
    if 1 <= page_num <= len(PAGES):
        PAGES[page_num - 1].render()
    else:
        PAGES[0].render()
