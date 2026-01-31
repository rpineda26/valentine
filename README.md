# Valentine proposal

A simple 8-page Streamlit site for a Valentine’s proposal: arrival, three Valentine memories with photos and a growing line chart, “the pattern,” “the projection,” the big question, and an “after yes” page.

## Project structure

```
valentine/
├── app.py              # Entrypoint: streamlit run app.py
├── config/             # Paths, chart data, and copy
│   ├── settings.py
│   └── copy.py
├── pages/              # One module per screen (arrival, valentine1–3, pattern, projection, question, after_yes)
├── components/         # Reusable UI: chart, photo
├── models/             # Session state and navigation
├── assets/             # Image directory (valentine1.jpg, valentine2.jpg, valentine3.jpg)
└── requirements.txt
```

## Setup

```bash
pip install -r requirements.txt
```

## Add your photos

Put three images in `assets/` (see `assets/README.md`):

- `valentine1.jpg` — first Valentine
- `valentine2.jpg` — second Valentine  
- `valentine3.jpg` — third Valentine

If a file is missing, the app shows a placeholder and the caption so you can still run through the flow.

## Run

```bash
streamlit run app.py
```

Open the URL in the browser (e.g. http://localhost:8501). Use “Share” in the Streamlit UI or deploy to [Streamlit Community Cloud](https://share.streamlit.io/) to send a link.

## Pages

1. **Arrival** — Intro and “Start 💕”
2. **Valentine #1** — First photo, caption, chart (1 point)
3. **Valentine #2** — Second photo, caption, chart (2 points)
4. **Valentine #3** — Third photo, caption, chart (3 points)
5. **The Pattern** — “I noticed a pattern…” and full chart
6. **The Projection** — Chart with 4th point (dotted), “If you’ll be my Valentine this year”
7. **The Question** — “Will you be my Valentine?” with two yes buttons
8. **After Yes** — Final message and chart with 4th point solid; “Start over” to replay
