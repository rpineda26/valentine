"""Line chart for the “our story” progression (1–4 points, optional 4th dotted/solid)."""
import plotly.graph_objects as go

from config import (
    CHART_LABELS,
    CHART_VALUES,
    CHART_X_AXIS_LABEL,
    CHART_Y_AXIS_LABEL,
    PROJECTION_LABELS,
    PROJECTION_VALUES,
    VALENTINE_1_COMBINED_LABELS,
    VALENTINE_1_COMBINED_VALUES,
    VALENTINE_1_EXCITEMENT_LABEL,
    VALENTINE_1_EXCITEMENT_VALUE,
    VALENTINE_1_WORRIES_LABELS,
    VALENTINE_1_WORRIES_VALUES,
)


def build_chart(
    num_points: int,
    show_fourth_dotted: bool = False,
    fourth_solid: bool = False,
    larger: bool = False,
    projection_reveal: int | None = None,
) -> go.Figure:
    """Build line chart with 1–4 points, or full projection (way beyond 2026) when dotted/solid."""
    n = num_points
    # Softer styling: line color and fill
    line_color = "rgb(220, 160, 180)"
    fill_color = "rgba(220, 160, 180, 0.2)"
    line_opts = dict(color=line_color, width=3, shape="spline")

    if show_fourth_dotted and n == 4:
        # Solid: 2023–2025. Dotted: 2025 → 2026, 2028, 2030, 2035 (exponential, way beyond 2026)
        x_solid = CHART_LABELS[:3]
        y_solid = CHART_VALUES[:3]
        fig = go.Figure()
        fig.add_trace(
            go.Scatter(
                x=x_solid,
                y=y_solid,
                mode="lines+markers",
                line=line_opts,
                marker=dict(size=12),
                fill="tozeroy",
                fillcolor=fill_color,
                name="Our Valentines",
            )
        )
        # Partial or full dotted line: projection_reveal 0 = none, 1–4 = up to that many points
        if projection_reveal is None:
            x_dotted = [CHART_LABELS[2]] + list(PROJECTION_LABELS)
            y_dotted = [CHART_VALUES[2]] + list(PROJECTION_VALUES)
        elif projection_reveal >= 1:
            x_dotted = [CHART_LABELS[2]] + list(PROJECTION_LABELS[:projection_reveal])
            y_dotted = [CHART_VALUES[2]] + list(PROJECTION_VALUES[:projection_reveal])
        else:
            x_dotted = []
            y_dotted = []
        if x_dotted and y_dotted:
            fig.add_trace(
                go.Scatter(
                    x=x_dotted,
                    y=y_dotted,
                    mode="lines+markers",
                    line=dict(
                        color="rgba(220, 160, 180, 0.6)",
                        width=2,
                        dash="dot",
                        shape="spline",
                    ),
                    marker=dict(size=12, symbol="diamond-open"),
                    fill="tozeroy",
                    fillcolor="rgba(220, 160, 180, 0.08)",
                    name="Future",
                )
            )
    elif fourth_solid and n == 4:
        # Full line: 2023–2025 then 2026, 2028, 2030, 2035 (exponential)
        x_full = CHART_LABELS[:3] + list(PROJECTION_LABELS)
        y_full = CHART_VALUES[:3] + list(PROJECTION_VALUES)
        fig = go.Figure()
        fig.add_trace(
            go.Scatter(
                x=x_full,
                y=y_full,
                mode="lines+markers",
                line=line_opts,
                marker=dict(size=12),
                fill="tozeroy",
                fillcolor=fill_color,
            )
        )
    else:
        x = CHART_LABELS[:n]
        y = CHART_VALUES[:n]
        fig = go.Figure()
        fig.add_trace(
            go.Scatter(
                x=x,
                y=y,
                mode="lines+markers",
                line=line_opts,
                marker=dict(size=12),
                fill="tozeroy",
                fillcolor=fill_color,
            )
        )

    fig.update_layout(
        showlegend=False,
        margin=dict(l=56, r=40, t=30, b=56),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(
            title=CHART_X_AXIS_LABEL,
            showgrid=False,
            zeroline=False,
            showticklabels=True,
            tickfont=dict(size=11),
        ),
        yaxis=dict(
            title=CHART_Y_AXIS_LABEL,
            showgrid=True,
            zeroline=False,
            gridcolor="rgba(200,200,200,0.3)",
            showticklabels=True,
            tickfont=dict(size=11),
        ),
        height=280 if larger else 220,
    )
    return fig


# Valentine #1 page: worries, excitement, combined charts (bar charts)
def build_valentine1_worries_chart() -> go.Figure:
    """Bar chart for worries back then (we were just beginning)."""
    fig = go.Figure(
        data=[
            go.Bar(
                x=VALENTINE_1_WORRIES_LABELS,
                y=VALENTINE_1_WORRIES_VALUES,
                marker_color="rgba(220, 160, 180, 0.7)",
                marker_line_color="rgb(194, 24, 91)",
                marker_line_width=1,
            )
        ]
    )
    fig.update_layout(
        showlegend=False,
        margin=dict(l=56, r=40, t=30, b=80),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(showgrid=False, zeroline=False, tickfont=dict(size=11)),
        yaxis=dict(showgrid=True, zeroline=False, gridcolor="rgba(200,200,200,0.3)", tickfont=dict(size=11)),
        height=220,
    )
    return fig


def build_valentine1_excitement_chart() -> go.Figure:
    """Bar chart for maximum excitement (first Valentine)."""
    fig = go.Figure(
        data=[
            go.Bar(
                x=[VALENTINE_1_EXCITEMENT_LABEL],
                y=[VALENTINE_1_EXCITEMENT_VALUE],
                marker_color="rgb(220, 160, 180)",
                marker_line_color="rgb(194, 24, 91)",
                marker_line_width=1.5,
            )
        ]
    )
    fig.update_layout(
        showlegend=False,
        margin=dict(l=56, r=40, t=30, b=56),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(showgrid=False, zeroline=False, tickfont=dict(size=11)),
        yaxis=dict(showgrid=True, zeroline=False, gridcolor="rgba(200,200,200,0.3)", tickfont=dict(size=11), range=[0, 11]),
        height=220,
    )
    return fig


def build_valentine1_combined_chart() -> go.Figure:
    """Bar chart combining worries, excitement, and us (the full picture)."""
    fig = go.Figure(
        data=[
            go.Bar(
                x=VALENTINE_1_COMBINED_LABELS,
                y=VALENTINE_1_COMBINED_VALUES,
                marker_color=["rgba(220, 160, 180, 0.5)", "rgb(220, 160, 180)", "rgba(194, 24, 91, 0.8)"],
                marker_line_color="rgb(194, 24, 91)",
                marker_line_width=1,
            )
        ]
    )
    fig.update_layout(
        showlegend=False,
        margin=dict(l=56, r=40, t=30, b=80),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(showgrid=False, zeroline=False, tickfont=dict(size=11)),
        yaxis=dict(showgrid=True, zeroline=False, gridcolor="rgba(200,200,200,0.3)", tickfont=dict(size=11)),
        height=220,
    )
    return fig
