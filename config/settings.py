"""App paths and chart data."""
from pathlib import Path

# Project root (parent of config/)
PROJECT_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = PROJECT_ROOT / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

# Chart: labels and y-values for the growing “our story” line
CHART_LABELS = ["2023", "2024", "2025", "2026"]
CHART_VALUES = [1, 2, 3, 4]
# Projection extends way beyond 2026 (exponential)
PROJECTION_LABELS = ["2026", "2028", "2030", "2035"]
PROJECTION_VALUES = [8, 20, 45, 100]

# Chart axis labels (what each axis represents)
CHART_X_AXIS_LABEL = "Year"
CHART_Y_AXIS_LABEL = "Memories"

# Image filenames (must live in ASSETS_DIR)
VALENTINE_IMAGE_NAMES = ["valentine1.jpg", "valentine2.jpg", "valentine3.jpg"]
POSTER_IMAGE_NAME = "yes_ill_be_your_valentine.jpg"
