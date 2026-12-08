"""Optional domain-specific SVG motifs for chalk-diagram.

These shapes are intentionally separated from core universal primitives so
diagrams only import specialized motifs (ML tensors, speech bubbles, panel
letter badges, numbered stage pills) when the subject genuinely calls for them.
"""
from __future__ import annotations

from typing import Sequence

from .primitives import (
    PALETTE,
    block_arrow,
    callout_box,
    darken_hex,
    dashed_panel,
    escape_xml,
    lighten_hex,
)


def circle_badge(cx: float, cy: float, letter: str, r: float = 21) -> str:
    """Circled panel letter badge such as (a), (b), (c)."""
    safe = escape_xml(letter)
    return (
        "<g>"
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF" stroke="#111827" stroke-width="1.7"/>'
        f'<text x="{cx}" y="{cy + 7}" text-anchor="middle" class="ui" font-size="22" font-weight="700" fill="#111827">{safe}</text>'
        "</g>"
    )


def stage_pill(
    x: float,
    y: float,
    w: float,
    h: float,
    label: str,
    fill: str = "#FEF3C7",
    stroke: str = "#D97706",
    text_color: str = "#92400E",
    font_size: float = 12.0,
) -> str:
    """Compact horizontal stage header pill (e.g., '1 · Input', '2 · Filter')."""
    rx = h / 2
    return (
        "<g>"
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.0"/>'
        f'<text x="{x + w / 2}" y="{y + h * 0.67}" text-anchor="middle" class="ui" font-size="{font_size}" font-weight="700" fill="{text_color}">{label}</text>'
        "</g>"
    )


def speech_bubble(
    x: float,
    y: float,
    w: float,
    h: float,
    rx: float = 16,
    tail_offset_x: float = 40,
    tail_w: float = 22,
    tail_h: float = 24,
    fill: str = "#FEF5E7",
    stroke: str = "#111827",
    stroke_width: float = 1.6,
    tail_side: str = "bottom-left",
) -> str:
    """Hand-crafted rounded speech bubble with configurable pointer tail.

    Supported `tail_side`: 'bottom-left' (default), 'bottom-right', 'left', 'right'.
    """
    if tail_side == "bottom-left":
        tx0 = x + tail_offset_x
        tx1 = tx0 + tail_w
        tip_x = tx0 - 8
        tip_y = y + h + tail_h
        d = (
            f"M {x + rx},{y} "
            f"H {x + w - rx} Q {x + w},{y} {x + w},{y + rx} "
            f"V {y + h - rx} Q {x + w},{y + h} {x + w - rx},{y + h} "
            f"H {tx1} L {tip_x},{tip_y} L {tx0},{y + h} "
            f"H {x + rx} Q {x},{y + h} {x},{y + h - rx} "
            f"V {y + rx} Q {x},{y} {x + rx},{y} Z"
        )
    elif tail_side == "bottom-right":
        tx1 = x + w - tail_offset_x
        tx0 = tx1 - tail_w
        tip_x = tx1 + 8
        tip_y = y + h + tail_h
        d = (
            f"M {x + rx},{y} "
            f"H {x + w - rx} Q {x + w},{y} {x + w},{y + rx} "
            f"V {y + h - rx} Q {x + w},{y + h} {x + w - rx},{y + h} "
            f"H {tx1} L {tip_x},{tip_y} L {tx0},{y + h} "
            f"H {x + rx} Q {x},{y + h} {x},{y + h - rx} "
            f"V {y + rx} Q {x},{y} {x + rx},{y} Z"
        )
    elif tail_side == "left":
        ty0 = y + min(max(tail_offset_x, rx + 4), h - rx - tail_w - 4)
        ty1 = ty0 + tail_w
        tip_x = x - tail_h
        tip_y = ty0 + tail_w / 2
        d = (
            f"M {x + rx},{y} "
            f"H {x + w - rx} Q {x + w},{y} {x + w},{y + rx} "
            f"V {y + h - rx} Q {x + w},{y + h} {x + w - rx},{y + h} "
            f"H {x + rx} Q {x},{y + h} {x},{y + h - rx} "
            f"V {ty1} L {tip_x},{tip_y} L {x},{ty0} "
            f"V {y + rx} Q {x},{y} {x + rx},{y} Z"
        )
    elif tail_side == "right":
        ty0 = y + min(max(tail_offset_x, rx + 4), h - rx - tail_w - 4)
        ty1 = ty0 + tail_w
        tip_x = x + w + tail_h
        tip_y = ty0 + tail_w / 2
        d = (
            f"M {x + rx},{y} "
            f"H {x + w - rx} Q {x + w},{y} {x + w},{y + rx} "
            f"V {ty0} L {tip_x},{tip_y} L {x + w},{ty1} "
            f"V {y + h - rx} Q {x + w},{y + h} {x + w - rx},{y + h} "
            f"H {x + rx} Q {x},{y + h} {x},{y + h - rx} "
            f"V {y + rx} Q {x},{y} {x + rx},{y} Z"
        )
    else:
        raise ValueError(f"Unsupported tail_side: {tail_side!r}")
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{stroke_width}" stroke-linejoin="round"/>'


def isolation_wall(
    x: float,
    y1: float,
    y2: float,
    label_lines: Sequence[str] = ("Context", "Wall"),
    color: str = "#4C1D95",
    badge_y: float | None = None,
) -> str:
    """Vertical dashed isolation boundary with a framed top label badge."""
    by = y1 if badge_y is None else badge_y
    bh = 16 + 12 * max(1, len(label_lines))
    parts = [
        "<g>",
        f'<line x1="{x}" y1="{by + bh}" x2="{x}" y2="{y2}" stroke="{color}" stroke-width="2" stroke-dasharray="7,5"/>',
        f'<rect x="{x - 25}" y="{by}" width="50" height="{bh}" rx="6" fill="#FFFFFF" stroke="{color}" stroke-width="1.1"/>',
    ]
    for i, line in enumerate(label_lines):
        ly = by + 13 + i * 12
        parts.append(
            f'<text x="{x}" y="{ly}" text-anchor="middle" class="ui" font-size="9.5" font-weight="700" fill="{color}">{line}</text>'
        )
    parts.append("</g>")
    return "\n".join(parts)


def block_arrow_up(
    cx: float,
    y_bot: float,
    length: float = 30,
    shaft_w: float = 12,
    head_w: float = 24,
    head_h: float = 12,
    fill: str = "#64748B",
) -> str:
    """Backward-compatible upward fat block arrow."""
    return block_arrow(
        cx,
        y_bot,
        direction="up",
        length=length,
        shaft_w=shaft_w,
        head_w=head_w,
        head_h=head_h,
        fill=fill,
    )


def pill_badge(
    x: float,
    y: float,
    w: float,
    h: float,
    label: str,
    fill: str = "url(#pillPurple)",
    stroke: str = "#5B21B6",
    text_color: str = "#111827",
) -> str:
    """Highlight pill badge (for flat pastel pills prefer `pill()`)."""
    return (
        "<g>"
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="{stroke}" stroke-width="1.1"/>'
        f'<text x="{x + w / 2}" y="{y + h * 0.66}" text-anchor="middle" class="ui" font-size="15.5" font-weight="700" fill="{text_color}">{label}</text>'
        "</g>"
    )


def cube_row(
    x: float,
    y: float,
    colors: Sequence[str],
    cell_w: float = 22,
    cell_h: float = 20,
    dx: float = 8,
    dy: float = 7,
) -> str:
    """Render a crisp 3D isometric multi-colored token/feature vector row."""
    parts = ["<g>"]
    n = len(colors)
    for i, col in enumerate(colors):
        cx = x + i * cell_w
        top_c = lighten_hex(col, 0.30)
        side_c = darken_hex(col, 0.16)
        parts.append(
            f'<polygon points="{cx},{y} {cx + dx},{y - dy} {cx + cell_w + dx},{y - dy} {cx + cell_w},{y}" '
            f'fill="{top_c}" stroke="#111827" stroke-width="1.2" stroke-linejoin="round"/>'
        )
        parts.append(
            f'<rect x="{cx}" y="{y}" width="{cell_w}" height="{cell_h}" '
            f'fill="{col}" stroke="#111827" stroke-width="1.2" stroke-linejoin="round"/>'
        )
        if i == n - 1:
            parts.append(
                f'<polygon points="{cx + cell_w},{y} {cx + cell_w + dx},{y - dy} {cx + cell_w + dx},{y + cell_h - dy} {cx + cell_w},{y + cell_h}" '
                f'fill="{side_c}" stroke="#111827" stroke-width="1.2" stroke-linejoin="round"/>'
            )
    parts.append("</g>")
    return "\n".join(parts)


def trapezoid(
    cx: float,
    y: float,
    top_w: float,
    bot_w: float,
    h: float,
    fill: str,
    label_svg: str,
    sublabel_svg: str = "",
    font_size: float = 15.0,
    orientation: str = "vertical",
    stroke: str = "#111827",
    stroke_width: float = 1.4,
    bold: bool = False,
) -> str:
    """Trapezoidal projection / encoder / funnel block (accepts raw SVG/tspan labels).

    `orientation`:
      - `'vertical'` (default): centered horizontally at `cx`, top edge at `y` of width `top_w`, bottom at `y+h` of width `bot_w`.
      - `'right'` / `'left'`: horizontal funnel with left edge at `cx - h/2` (Wait: `x=cx`, `cy=y`, width=`h`, left_h=`top_w`, right_h=`bot_w`) —
        specifically for `'horizontal'`: `cx` is box center x, `y` is box center y, `h` is horizontal width, `top_w` is left edge height, `bot_w` is right edge height.
    """
    fw = ' font-weight="700"' if bold else ""
    if orientation == "horizontal":
        x_left, x_right = cx - h / 2, cx + h / 2
        pts = (
            f"{x_left:.1f},{y - top_w / 2:.1f} {x_right:.1f},{y - bot_w / 2:.1f} "
            f"{x_right:.1f},{y + bot_w / 2:.1f} {x_left:.1f},{y + top_w / 2:.1f}"
        )
        if sublabel_svg:
            txt = (
                f'<text x="{cx:.1f}" y="{y - 3:.1f}" text-anchor="middle" class="ui" font-size="{font_size}"{fw} fill="#111827">{label_svg}</text>'
                f'<text x="{cx:.1f}" y="{y + font_size * 0.95:.1f}" text-anchor="middle" class="ui" font-size="{font_size - 2.2}" fill="#374151">{sublabel_svg}</text>'
            )
        else:
            txt = f'<text x="{cx:.1f}" y="{y + font_size * 0.35:.1f}" text-anchor="middle" class="ui" font-size="{font_size}"{fw} fill="#111827">{label_svg}</text>'
    else:
        x1, x2 = cx - top_w / 2, cx + top_w / 2
        x3, x4 = cx + bot_w / 2, cx - bot_w / 2
        pts = f"{x1},{y} {x2},{y} {x3},{y + h} {x4},{y + h}"
        if sublabel_svg:
            txt = (
                f'<text x="{cx}" y="{y + h * 0.44}" text-anchor="middle" class="ui" font-size="{font_size}"{fw} fill="#111827">{label_svg}</text>'
                f'<text x="{cx}" y="{y + h * 0.78}" text-anchor="middle" class="ui" font-size="{font_size - 2.2}" fill="#1F2937">{sublabel_svg}</text>'
            )
        else:
            txt = f'<text x="{cx}" y="{y + h * 0.60}" text-anchor="middle" class="ui" font-size="{font_size}"{fw} fill="#111827">{label_svg}</text>'
    return f'<g><polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{stroke_width}" stroke-linejoin="round"/>{txt}</g>'


def circle_op(
    cx: float,
    cy: float,
    symbol_svg: str,
    r: float = 16,
    fill: str = "#C6DCFA",
    css_class: str = "math",
) -> str:
    """Compact circular mathematical operator node (e.g. '+', 'σ', '⊗')."""
    return (
        "<g>"
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="#111827" stroke-width="1.4"/>'
        f'<text x="{cx}" y="{cy + 6}" text-anchor="middle" class="{css_class}" font-size="16" fill="#111827">{symbol_svg}</text>'
        "</g>"
    )


def ring_node(
    cx: float,
    cy: float,
    outer_r: float = 13,
    inner_r: float = 6,
    fill: str = "#FCE8A6",
) -> str:
    """Concentric ring node marker."""
    return (
        "<g>"
        f'<circle cx="{cx}" cy="{cy}" r="{outer_r}" fill="{fill}" stroke="#111827" stroke-width="1.3"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{inner_r}" fill="#FFFFFF" stroke="#111827" stroke-width="1.1"/>'
        "</g>"
    )


def jet_hex(v: float) -> str:
    v = max(0.0, min(1.0, float(v)))
    stops = [
        (0.00, (24, 52, 98)),
        (0.28, (30, 140, 158)),
        (0.56, (128, 202, 108)),
        (0.80, (248, 192, 54)),
        (1.00, (216, 52, 40)),
    ]
    for i in range(len(stops) - 1):
        t0, c0 = stops[i]
        t1, c1 = stops[i + 1]
        if v <= t1:
            a = (v - t0) / max(t1 - t0, 1e-6)
            r = int(round(c0[0] + a * (c1[0] - c0[0])))
            g = int(round(c0[1] + a * (c1[1] - c0[1])))
            b = int(round(c0[2] + a * (c1[2] - c0[2])))
            return f"#{r:02x}{g:02x}{b:02x}"
    return "#d83428"


def mini_grid(x: float, y: float, cell: float, mat, sw: float = 0.45) -> str:
    """Mini heatmap matrix grid (embed measured values, never synthetic placeholders)."""
    n = len(mat)
    parts = [f'<g transform="translate({x},{y})">']
    for r in range(n):
        for c in range(n):
            parts.append(
                f'<rect x="{c * cell:.2f}" y="{r * cell:.2f}" width="{cell:.2f}" height="{cell:.2f}" '
                f'fill="{jet_hex(mat[r][c])}" stroke="#FFFFFF" stroke-width="{sw}"/>'
            )
    parts.append(
        f'<rect x="0" y="0" width="{n * cell:.2f}" height="{n * cell:.2f}" fill="none" stroke="#111827" stroke-width="1.3"/>'
    )
    parts.append("</g>")
    return "\n".join(parts)


__all__ = [
    "PALETTE",
    "block_arrow_up",
    "callout_box",
    "circle_badge",
    "circle_op",
    "cube_row",
    "dashed_panel",
    "isolation_wall",
    "jet_hex",
    "mini_grid",
    "pill_badge",
    "ring_node",
    "speech_bubble",
    "stage_pill",
    "trapezoid",
]
