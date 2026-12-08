"""Layout-agnostic SVG primitives for hand-crafted pastel technical diagrams.

Provides invariant visual styling (white canvas, crisp dark ink outlines,
low-saturation pastel palette, rounded Latin+CJK typography, readable hatched
scrims, clean connectors) without locking diagrams into any fixed layout.

Compiles pure SVG to lossless vector PDF + high-DPI PNG via `rsvg-convert`.
"""
from __future__ import annotations

import math
import re
import shutil
import subprocess
from pathlib import Path
from typing import Sequence

PALETTE = {
    "ink": "#111827",
    "dash": "#9CA3AF",
    "yellow": "#FCE8A6",
    "cream": "#FEF5E7",
    "lavender": "#A799CE",
    "mint": "#9AD5C5",
    "sage": "#A8DF96",
    "peach": "#F9C89B",
    "sky": "#C6DCFA",
    "gray": "#EFEFEF",
    "arrow_gray": "#64748B",
    "crimson": "#991B1B",
    "forest": "#065F46",
    "navy": "#1E3A8A",
    "amber": "#92400E",
    "muted": "#4B5563",
    "zoom_purple": "#4C1D95",
}


# ---------------------------------------------------------------------------
# Color & text utilities
# ---------------------------------------------------------------------------

def escape_xml(text: str) -> str:
    """Escape XML special characters for safe SVG text nodes."""
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def _fmt_text(text: str, raw_svg: bool) -> str:
    return str(text) if raw_svg else escape_xml(text)


def _approx_text_width(text: str, font_size: float) -> float:
    """Estimate rendered text width in SVG px (handles ASCII + CJK chars, strips XML tags)."""
    plain = re.sub(r"<[^>]+>", "", str(text))
    total = 0.0
    for ch in plain:
        code = ord(ch)
        if code > 0x2E80:  # CJK / full-width glyphs
            total += font_size * 1.02
        elif ch in "ilI1.,:;|!'` ":
            total += font_size * 0.34
        elif ch in "mwMW@#%&":
            total += font_size * 0.78
        else:
            total += font_size * 0.56
    return total


def lighten_hex(hex_color: str, amount: float = 0.30) -> str:
    h = hex_color.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    r = min(255, int(round(r + (255 - r) * amount)))
    g = min(255, int(round(g + (255 - g) * amount)))
    b = min(255, int(round(b + (255 - b) * amount)))
    return f"#{r:02x}{g:02x}{b:02x}"


def darken_hex(hex_color: str, amount: float = 0.16) -> str:
    h = hex_color.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    r = max(0, int(round(r * (1 - amount))))
    g = max(0, int(round(g * (1 - amount))))
    b = max(0, int(round(b * (1 - amount))))
    return f"#{r:02x}{g:02x}{b:02x}"


# ---------------------------------------------------------------------------
# Canvas, typography & rendering
# ---------------------------------------------------------------------------

def svg_header(width: int, height: int, extra_defs: str = "", border: bool = True) -> str:
    """Standard pure-white chalk-diagram canvas with crisp outer frame and markers."""
    outer_border = (
        f'  <rect x="10" y="10" width="{width - 20}" height="{height - 20}" '
        f'fill="none" stroke="#111827" stroke-width="1.5"/>\n'
        if border
        else ""
    )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
     width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <defs>
    <style>
      .ui {{ font-family: "Comic Sans MS", "Chalkboard SE", "Arial Rounded MT Bold", "Yuanti SC", "PingFang SC", "Hiragino Sans GB", "Noto Sans CJK SC", "Microsoft YaHei", sans-serif; }}
      .math {{ font-family: "STIXGeneral", "Times New Roman", Georgia, serif; font-style: italic; font-weight: 700; }}
      .math-rm {{ font-family: "STIXGeneral", "Times New Roman", Georgia, serif; font-style: normal; font-weight: 600; }}
    </style>

    <pattern id="hatchYellow" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <rect width="6" height="6" fill="#FEF3C7"/>
      <line x1="0" y1="0" x2="0" y2="6" stroke="#D9A338" stroke-width="2.2"/>
    </pattern>

    <pattern id="hatchYellowSoft" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <rect width="7" height="7" fill="#FEF9E7"/>
      <line x1="0" y1="0" x2="0" y2="7" stroke="#E5B94E" stroke-width="1.5"/>
    </pattern>

    <pattern id="hatchGraySoft" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <rect width="7" height="7" fill="#F9FAFB"/>
      <line x1="0" y1="0" x2="0" y2="7" stroke="#CBD5E1" stroke-width="1.5"/>
    </pattern>

    <pattern id="hatchPeachSoft" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <rect width="7" height="7" fill="#FFF7ED"/>
      <line x1="0" y1="0" x2="0" y2="7" stroke="#F59E0B" stroke-width="1.4"/>
    </pattern>

    <linearGradient id="pillPurple" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#DDD6FE"/>
      <stop offset="100%" stop-color="#8B72E8"/>
    </linearGradient>

    <linearGradient id="pillMint" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#D1FAE5"/>
      <stop offset="100%" stop-color="#6EE7B7"/>
    </linearGradient>

    <linearGradient id="pillSage" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#DCFCE7"/>
      <stop offset="100%" stop-color="#86EFAC"/>
    </linearGradient>

    <linearGradient id="pillSky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#E0F2FE"/>
      <stop offset="100%" stop-color="#93C5FD"/>
    </linearGradient>

    <linearGradient id="pillPeach" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFEDD5"/>
      <stop offset="100%" stop-color="#FDBA74"/>
    </linearGradient>

    <linearGradient id="pillGold" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FEF9C3"/>
      <stop offset="100%" stop-color="#FCD34D"/>
    </linearGradient>

    <filter id="softLift" x="-6%" y="-6%" width="112%" height="118%">
      <feDropShadow dx="0" dy="2" stdDeviation="2.5" flood-color="#0F172A" flood-opacity="0.07"/>
    </filter>

    <marker id="arrBlk" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="#111827"/>
    </marker>
    <marker id="arrPurp" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="#4C1D95"/>
    </marker>
    <marker id="arrGreen" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="#065F46"/>
    </marker>
    <marker id="arrRed" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="#991B1B"/>
    </marker>
    <marker id="arrAmber" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="#B45309"/>
    </marker>
    <marker id="arrBlue" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="#1E40AF"/>
    </marker>
    <marker id="arrGray" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="#64748B"/>
    </marker>
    {extra_defs}
  </defs>

  <rect x="0" y="0" width="{width}" height="{height}" fill="#FFFFFF"/>
{outer_border}"""


def svg_footer() -> str:
    return "</svg>\n"


def title_bar(
    title: str,
    subtitle: str = "",
    x: float = 36,
    y: float = 46,
    title_size: float = 21.0,
    subtitle_size: float = 13.0,
    stacked: bool = False,
    raw_svg: bool = False,
) -> str:
    """Clean top diagram title with optional muted subtitle."""
    t = _fmt_text(title, raw_svg)
    parts = [
        "<g>",
        f'<text x="{x}" y="{y}" class="ui" font-size="{title_size}" font-weight="700" fill="#111827">{t}</text>',
    ]
    if subtitle:
        s = _fmt_text(subtitle, raw_svg)
        if stacked:
            parts.append(
                f'<text x="{x}" y="{y + 22}" class="ui" font-size="{subtitle_size}" fill="#4B5563">{s}</text>'
            )
        else:
            sx = x + _approx_text_width(title, title_size) + 16
            parts.append(
                f'<text x="{sx:.1f}" y="{y - 1}" class="ui" font-size="{subtitle_size}" fill="#4B5563">— {s}</text>'
            )
    parts.append("</g>")
    return "\n".join(parts)


def text_lines(
    cx: float,
    cy: float,
    lines: str | Sequence[str],
    font_size: float = 13.0,
    line_height: float = 1.32,
    fill: str = "#111827",
    font_weight: str = "400",
    anchor: str = "middle",
    css_class: str = "ui",
    raw_svg: bool = False,
) -> str:
    """Render 1 or more lines cleanly vertically centered around (cx, cy)."""
    line_list = lines.split("\n") if isinstance(lines, str) else list(lines)
    n = len(line_list)
    if n == 0:
        return ""
    step = font_size * line_height
    total_h = (n - 1) * step
    weight_attr = f' font-weight="{font_weight}"' if font_weight and font_weight != "400" else ""
    parts = []
    for i, line in enumerate(line_list):
        ly = cy - total_h / 2 + i * step + font_size * 0.35
        content = _fmt_text(line, raw_svg)
        parts.append(
            f'<text x="{cx:.1f}" y="{ly:.1f}" text-anchor="{anchor}" class="{css_class}" '
            f'font-size="{font_size}"{weight_attr} fill="{fill}">{content}</text>'
        )
    return "\n".join(parts)


def _node_text_pair(
    cx: float,
    cy: float,
    title: str,
    subtitle: str,
    title_size: float,
    subtitle_size: float,
    title_color: str,
    subtitle_color: str,
    css_class: str = "ui",
    raw_svg: bool = False,
) -> str:
    """Vertically balanced title + optional subtitle block centered at (cx, cy)."""
    t_lines = title.split("\n") if title else []
    s_lines = subtitle.split("\n") if subtitle else []
    if not s_lines:
        return text_lines(
            cx, cy, t_lines, font_size=title_size, fill=title_color,
            font_weight="700", css_class=css_class, raw_svg=raw_svg,
        )
    t_step = title_size * 1.24
    s_step = subtitle_size * 1.28
    t_h = max(0, len(t_lines) - 1) * t_step + title_size
    s_h = max(0, len(s_lines) - 1) * s_step + subtitle_size
    gap = 5.0
    total = t_h + gap + s_h
    t_cy = cy - total / 2 + t_h / 2
    s_cy = cy + total / 2 - s_h / 2
    return (
        text_lines(
            cx, t_cy, t_lines, font_size=title_size, line_height=1.24,
            fill=title_color, font_weight="700", css_class=css_class, raw_svg=raw_svg,
        )
        + "\n"
        + text_lines(
            cx, s_cy, s_lines, font_size=subtitle_size, line_height=1.28,
            fill=subtitle_color, font_weight="400", css_class="ui", raw_svg=raw_svg,
        )
    )


# ---------------------------------------------------------------------------
# Universal layout-agnostic shape primitives
# ---------------------------------------------------------------------------

def node_box(
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    subtitle: str = "",
    fill: str = "#FCE8A6",
    stroke: str = "#111827",
    rx: float = 11,
    title_color: str = "#111827",
    subtitle_color: str = "#374151",
    stroke_width: float = 1.4,
    title_size: float = 13.5,
    subtitle_size: float = 11.0,
    dashed: bool = False,
    raw_svg: bool = False,
) -> str:
    """Universal flat pastel rounded node with crisp dark ink outline."""
    dash_attr = ' stroke-dasharray="5,3"' if dashed else ""
    text = _node_text_pair(
        x + w / 2, y + h / 2, title, subtitle,
        title_size, subtitle_size, title_color, subtitle_color, raw_svg=raw_svg,
    )
    return (
        "<g>\n"
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{stroke_width}"{dash_attr}/>\n'
        f"  {text}\n"
        "</g>"
    )


def hatch_box(
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    subtitle: str = "",
    pattern: str = "hatchYellowSoft",
    stroke: str = "#991B1B",
    rx: float = 9,
    title_color: str = "#991B1B",
    subtitle_color: str = "#4B5563",
    stroke_width: float = 1.3,
    title_size: float = 12.5,
    subtitle_size: float = 10.5,
    dashed: bool = True,
    scrim_opacity: float = 0.78,
    raw_svg: bool = False,
) -> str:
    """Hatched node with an automatic translucent white scrim behind text for crisp readability."""
    dash_attr = ' stroke-dasharray="4,2"' if dashed else ""
    pad_x = min(6.0, w * 0.08)
    pad_y = min(5.0, h * 0.14)
    scrim_rx = max(rx - 3, 3)
    text = _node_text_pair(
        x + w / 2, y + h / 2, title, subtitle,
        title_size, subtitle_size, title_color, subtitle_color, raw_svg=raw_svg,
    )
    return (
        "<g>\n"
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
        f'fill="url(#{pattern})" stroke="{stroke}" stroke-width="{stroke_width}"{dash_attr}/>\n'
        f'  <rect x="{x + pad_x:.1f}" y="{y + pad_y:.1f}" width="{w - 2 * pad_x:.1f}" '
        f'height="{h - 2 * pad_y:.1f}" rx="{scrim_rx}" fill="#FFFFFF" fill-opacity="{scrim_opacity}"/>\n'
        f"  {text}\n"
        "</g>"
    )


def circle_node(
    cx: float,
    cy: float,
    r: float,
    title: str,
    subtitle: str = "",
    fill: str = "#C6DCFA",
    stroke: str = "#111827",
    title_color: str = "#111827",
    subtitle_color: str = "#374151",
    stroke_width: float = 1.5,
    title_size: float = 13.5,
    subtitle_size: float = 10.5,
    css_class: str = "ui",
    dashed: bool = False,
    raw_svg: bool = False,
) -> str:
    """Crisp circular node for hubs, states, actors, control loops, or operators."""
    dash_attr = ' stroke-dasharray="5,3"' if dashed else ""
    text = _node_text_pair(
        cx, cy, title, subtitle,
        title_size, subtitle_size, title_color, subtitle_color,
        css_class=css_class, raw_svg=raw_svg,
    )
    return (
        "<g>\n"
        f'  <circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" '
        f'stroke="{stroke}" stroke-width="{stroke_width}"{dash_attr}/>\n'
        f"  {text}\n"
        "</g>"
    )


def cylinder(
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    subtitle: str = "",
    fill: str = "#C6DCFA",
    stroke: str = "#111827",
    ry: float = 11,
    title_color: str = "#111827",
    subtitle_color: str = "#374151",
    stroke_width: float = 1.4,
    title_size: float = 13.0,
    subtitle_size: float = 10.5,
    raw_svg: bool = False,
) -> str:
    """Hand-crafted database / cache / state store cylinder."""
    rx = w / 2
    cx = x + rx
    top_fill = lighten_hex(fill, 0.28)
    body_d = (
        f"M {x},{y + ry} "
        f"V {y + h - ry} "
        f"A {rx},{ry} 0 0,0 {x + w},{y + h - ry} "
        f"V {y + ry} Z"
    )
    text_cy = y + ry + (h - ry) * 0.50
    text = _node_text_pair(
        cx, text_cy, title, subtitle,
        title_size, subtitle_size, title_color, subtitle_color, raw_svg=raw_svg,
    )
    return (
        "<g>\n"
        f'  <path d="{body_d}" fill="{fill}" stroke="{stroke}" stroke-width="{stroke_width}" stroke-linejoin="round"/>\n'
        f'  <ellipse cx="{cx}" cy="{y + ry}" rx="{rx}" ry="{ry}" fill="{top_fill}" stroke="{stroke}" stroke-width="{stroke_width}"/>\n'
        f"  {text}\n"
        "</g>"
    )


def doc_card(
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    subtitle: str = "",
    fill: str = "#FEF5E7",
    stroke: str = "#111827",
    fold: float = 15,
    title_color: str = "#111827",
    subtitle_color: str = "#4B5563",
    stroke_width: float = 1.4,
    title_size: float = 12.5,
    subtitle_size: float = 10.5,
    raw_svg: bool = False,
) -> str:
    """Folded-corner document / manifest / config / artifact node."""
    fold_fill = darken_hex(fill, 0.11)
    body_d = (
        f"M {x},{y} H {x + w - fold} L {x + w},{y + fold} "
        f"V {y + h} H {x} Z"
    )
    fold_d = f"M {x + w - fold},{y} V {y + fold} H {x + w} Z"
    text = _node_text_pair(
        x + w / 2, y + h / 2 + 2, title, subtitle,
        title_size, subtitle_size, title_color, subtitle_color, raw_svg=raw_svg,
    )
    return (
        "<g>\n"
        f'  <path d="{body_d}" fill="{fill}" stroke="{stroke}" stroke-width="{stroke_width}" stroke-linejoin="round"/>\n'
        f'  <path d="{fold_d}" fill="{fold_fill}" stroke="{stroke}" stroke-width="{max(stroke_width - 0.15, 1.1)}" stroke-linejoin="round"/>\n'
        f"  {text}\n"
        "</g>"
    )


def diamond(
    cx: float,
    cy: float,
    w: float,
    h: float,
    title: str,
    subtitle: str = "",
    fill: str = "#A799CE",
    stroke: str = "#111827",
    title_color: str = "#111827",
    subtitle_color: str = "#374151",
    stroke_width: float = 1.4,
    title_size: float = 12.5,
    subtitle_size: float = 10.0,
    raw_svg: bool = False,
) -> str:
    """Crisp diamond decision / routing / condition node centered at (cx, cy)."""
    pts = f"{cx},{cy - h / 2} {cx + w / 2},{cy} {cx},{cy + h / 2} {cx - w / 2},{cy}"
    text = _node_text_pair(
        cx, cy, title, subtitle,
        title_size, subtitle_size, title_color, subtitle_color, raw_svg=raw_svg,
    )
    return (
        "<g>\n"
        f'  <polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{stroke_width}" stroke-linejoin="round"/>\n'
        f"  {text}\n"
        "</g>"
    )


def pill(
    x: float,
    y: float,
    w: float,
    h: float,
    label: str,
    fill: str = "#FCE8A6",
    stroke: str = "#111827",
    text_color: str = "#111827",
    font_size: float = 12.0,
    stroke_width: float = 1.2,
    bold: bool = True,
    raw_svg: bool = False,
) -> str:
    """Flat pastel hand-drawn pill/chip (preferred over glossy gradients)."""
    rx = h / 2
    weight = "700" if bold else "400"
    txt = _fmt_text(label, raw_svg)
    return (
        "<g>"
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{stroke_width}"/>'
        f'<text x="{x + w / 2}" y="{y + h / 2 + font_size * 0.35:.1f}" text-anchor="middle" '
        f'class="ui" font-size="{font_size}" font-weight="{weight}" fill="{text_color}">{txt}</text>'
        "</g>"
    )


def header_card(
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    header_fill: str = "#9AD5C5",
    header_h: float = 36,
    rx: float = 14,
    stroke: str = "#111827",
    title_color: str = "#111827",
    body_fill: str = "#FFFFFF",
    stroke_width: float = 1.5,
    font_size: float = 14.0,
    raw_svg: bool = False,
) -> str:
    """Rounded card with a seamless top-rounded pastel header band (zero corner seams)."""
    header_path = (
        f"M {x},{y + rx} "
        f"Q {x},{y} {x + rx},{y} "
        f"H {x + w - rx} "
        f"Q {x + w},{y} {x + w},{y + rx} "
        f"V {y + header_h} H {x} Z"
    )
    txt = _fmt_text(title, raw_svg)
    return (
        "<g>"
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{body_fill}" stroke="{stroke}" stroke-width="{stroke_width}"/>'
        f'<path d="{header_path}" fill="{header_fill}" stroke="{stroke}" stroke-width="{max(stroke_width - 0.1, 1.2)}" stroke-linejoin="round"/>'
        f'<text x="{x + w / 2}" y="{y + header_h * 0.66}" text-anchor="middle" class="ui" font-size="{font_size}" font-weight="700" fill="{title_color}">{txt}</text>'
        "</g>"
    )


def layer_band(
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    subtitle: str = "",
    label_fill: str = "#C6DCFA",
    body_fill: str = "#FFFFFF",
    label_width: float = 160,
    rx: float = 11,
    stroke: str = "#111827",
    title_color: str = "#111827",
    subtitle_color: str = "#374151",
    stroke_width: float = 1.4,
    title_size: float = 13.0,
    subtitle_size: float = 10.5,
    raw_svg: bool = False,
) -> str:
    """Horizontal architectural layer band with a seamless left-rounded title strip."""
    left_path = (
        f"M {x + label_width},{y} "
        f"H {x + rx} Q {x},{y} {x},{y + rx} "
        f"V {y + h - rx} Q {x},{y + h} {x + rx},{y + h} "
        f"H {x + label_width} Z"
    )
    text = _node_text_pair(
        x + label_width / 2, y + h / 2, title, subtitle,
        title_size, subtitle_size, title_color, subtitle_color, raw_svg=raw_svg,
    )
    return (
        "<g>\n"
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{body_fill}" stroke="{stroke}" stroke-width="{stroke_width}"/>\n'
        f'  <path d="{left_path}" fill="{label_fill}" stroke="{stroke}" stroke-width="{max(stroke_width - 0.1, 1.2)}" stroke-linejoin="round"/>\n'
        f"  {text}\n"
        "</g>"
    )


def dashed_panel(x: float, y: float, w: float, h: float, rx: float = 0) -> str:
    """Minimal soft gray dashed bounding rectangle."""
    rx_attr = f' rx="{rx}"' if rx else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}"{rx_attr} fill="none" stroke="#9CA3AF" stroke-width="1.5" stroke-dasharray="6,4"/>'


def zone(
    x: float,
    y: float,
    w: float,
    h: float,
    title: str = "",
    rx: float = 12,
    fill: str = "none",
    stroke: str = "#9CA3AF",
    title_color: str = "#4B5563",
    title_bg: str = "#FFFFFF",
    title_size: float = 12.5,
    title_pos: str = "border-left",
    stroke_width: float = 1.5,
    dasharray: str = "6,4",
    raw_svg: bool = False,
) -> str:
    """Soft dashed logical grouping region with optional clean title badge.

    `title_pos`: 'border-left' (default, straddles top edge cleanly), 'border-center',
    'inside-left', or 'inside-center'.
    """
    dash_attr = f' stroke-dasharray="{dasharray}"' if dasharray else ""
    parts = [
        "<g>",
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{stroke_width}"{dash_attr}/>',
    ]
    if title:
        txt = _fmt_text(title, raw_svg)
        tw = _approx_text_width(title, title_size) + 20
        th = title_size + 10
        if title_pos == "border-left":
            bx, by = x + 16, y - th / 2
            parts.append(f'  <rect x="{bx:.1f}" y="{by:.1f}" width="{tw:.1f}" height="{th:.1f}" rx="6" fill="{title_bg}"/>')
            parts.append(
                f'  <text x="{bx + tw / 2:.1f}" y="{y + title_size * 0.35:.1f}" text-anchor="middle" '
                f'class="ui" font-size="{title_size}" font-weight="700" fill="{title_color}">{txt}</text>'
            )
        elif title_pos == "border-center":
            bx, by = x + (w - tw) / 2, y - th / 2
            parts.append(f'  <rect x="{bx:.1f}" y="{by:.1f}" width="{tw:.1f}" height="{th:.1f}" rx="6" fill="{title_bg}"/>')
            parts.append(
                f'  <text x="{x + w / 2:.1f}" y="{y + title_size * 0.35:.1f}" text-anchor="middle" '
                f'class="ui" font-size="{title_size}" font-weight="700" fill="{title_color}">{txt}</text>'
            )
        elif title_pos == "inside-left":
            parts.append(
                f'  <text x="{x + 14}" y="{y + 22}" class="ui" font-size="{title_size}" '
                f'font-weight="700" fill="{title_color}">{txt}</text>'
            )
        elif title_pos == "inside-center":
            parts.append(
                f'  <text x="{x + w / 2}" y="{y + 22}" text-anchor="middle" class="ui" '
                f'font-size="{title_size}" font-weight="700" fill="{title_color}">{txt}</text>'
            )
        else:
            raise ValueError(f"Unsupported title_pos: {title_pos!r}")
    parts.append("</g>")
    return "\n".join(parts)


def callout_box(
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    lines: Sequence[str],
    fill: str = "#FEF5E7",
    stroke: str = "#111827",
    title_color: str = "#991B1B",
    body_color: str = "#374151",
    rx: float = 12,
    title_size: float = 13.0,
    body_size: float = 11.5,
    raw_svg: bool = False,
) -> str:
    """Clean takeaway or contrast callout box with a bold title and short lines."""
    cx = x + w / 2
    t = _fmt_text(title, raw_svg)
    parts = [
        "<g>",
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.3"/>',
        f'<text x="{cx}" y="{y + 24}" text-anchor="middle" class="ui" font-size="{title_size}" font-weight="700" fill="{title_color}">{t}</text>',
    ]
    for i, line in enumerate(lines):
        ly = y + 46 + i * 18
        parts.append(
            f'<text x="{cx}" y="{ly}" text-anchor="middle" class="ui" font-size="{body_size}" fill="{body_color}">{_fmt_text(line, raw_svg)}</text>'
        )
    parts.append("</g>")
    return "\n".join(parts)


# Concise alias for callout_box
callout = callout_box


# ---------------------------------------------------------------------------
# Universal connector & boundary primitives
# ---------------------------------------------------------------------------

def edge_label(
    cx: float,
    cy: float,
    text: str,
    color: str = "#374151",
    bg: str = "#FFFFFF",
    border: str | None = None,
    font_size: float = 10.5,
    bold: bool = True,
    pad_x: float = 7.0,
    pad_y: float = 3.5,
    raw_svg: bool = False,
) -> str:
    """Clean white-backed pill label for connectors so arrows never slice through text."""
    lines = text.split("\n")
    max_w = max(_approx_text_width(line, font_size) for line in lines)
    step = font_size * 1.25
    box_w = max_w + 2 * pad_x
    box_h = font_size + (len(lines) - 1) * step + 2 * pad_y
    border_attr = f' stroke="{border}" stroke-width="1.0"' if border else ""
    weight = "700" if bold else "400"
    txt = text_lines(
        cx, cy, lines, font_size=font_size, line_height=1.25,
        fill=color, font_weight=weight, raw_svg=raw_svg,
    )
    return (
        "<g>\n"
        f'  <rect x="{cx - box_w / 2:.1f}" y="{cy - box_h / 2:.1f}" width="{box_w:.1f}" height="{box_h:.1f}" '
        f'rx="5" fill="{bg}"{border_attr}/>\n'
        f"  {txt}\n"
        "</g>"
    )


def arrow(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    color: str = "#111827",
    stroke_width: float = 1.6,
    marker: str = "arrBlk",
    dashed: bool = False,
    label: str = "",
    label_t: float = 0.5,
    label_dx: float = 0.0,
    label_dy: float = 0.0,
    label_color: str | None = None,
    label_border: str | None = None,
    bidirectional: bool = False,
) -> str:
    """Straight connector arrow with optional auto-centered pill label."""
    dash_attr = ' stroke-dasharray="5,3"' if dashed else ""
    start_attr = f' marker-start="url(#{marker})"' if bidirectional else ""
    end_attr = f' marker-end="url(#{marker})"' if marker else ""
    parts = [
        "<g>",
        f'  <line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
        f'stroke="{color}" stroke-width="{stroke_width}"{dash_attr}{start_attr}{end_attr}/>',
    ]
    if label:
        lx = x1 + (x2 - x1) * label_t + label_dx
        ly = y1 + (y2 - y1) * label_t + label_dy
        parts.append(edge_label(lx, ly, label, color=label_color or color, border=label_border))
    parts.append("</g>")
    return "\n".join(parts)


def curved_arrow(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    bend: float = 40.0,
    cx: float | None = None,
    cy: float | None = None,
    color: str = "#111827",
    stroke_width: float = 1.6,
    marker: str = "arrBlk",
    dashed: bool = False,
    label: str = "",
    label_t: float = 0.5,
    label_dx: float = 0.0,
    label_dy: float = 0.0,
    label_color: str | None = None,
    label_border: str | None = None,
    bidirectional: bool = False,
) -> str:
    """Smooth quadratic Bézier arrow — ideal for cycles, feedback arcs, and hub-spoke loops.

    If `cx, cy` are omitted, `bend` pushes the midpoint perpendicularly in SVG
    screen coordinates (`bend > 0` curves to the right/clockwise side of the
    travel vector; `bend < 0` curves to the left/counter-clockwise side).
    """
    if cx is None or cy is None:
        dx, dy = x2 - x1, y2 - y1
        dist = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / dist, dx / dist
        cpx = (x1 + x2) / 2 + nx * bend
        cpy = (y1 + y2) / 2 + ny * bend
    else:
        cpx, cpy = cx, cy

    dash_attr = ' stroke-dasharray="5,3"' if dashed else ""
    start_attr = f' marker-start="url(#{marker})"' if bidirectional else ""
    end_attr = f' marker-end="url(#{marker})"' if marker else ""
    parts = [
        "<g>",
        f'  <path d="M {x1:.1f},{y1:.1f} Q {cpx:.1f},{cpy:.1f} {x2:.1f},{y2:.1f}" '
        f'fill="none" stroke="{color}" stroke-width="{stroke_width}"{dash_attr}{start_attr}{end_attr}/>',
    ]
    if label:
        t = label_t
        lx = (1 - t) ** 2 * x1 + 2 * (1 - t) * t * cpx + t ** 2 * x2 + label_dx
        ly = (1 - t) ** 2 * y1 + 2 * (1 - t) * t * cpy + t ** 2 * y2 + label_dy
        parts.append(edge_label(lx, ly, label, color=label_color or color, border=label_border))
    parts.append("</g>")
    return "\n".join(parts)


def ortho_arrow(
    points: Sequence[tuple[float, float]],
    color: str = "#111827",
    stroke_width: float = 1.6,
    marker: str = "arrBlk",
    dashed: bool = False,
    radius: float = 8.0,
    label: str = "",
    label_pos: tuple[float, float] | None = None,
    label_color: str | None = None,
    label_border: str | None = None,
    bidirectional: bool = False,
) -> str:
    """Clean orthogonal polyline arrow with softly rounded elbows."""
    if len(points) < 2:
        raise ValueError("ortho_arrow requires at least 2 points")
    cmds = [f"M {points[0][0]:.1f},{points[0][1]:.1f}"]
    if len(points) == 2 or radius <= 0:
        for px, py in points[1:]:
            cmds.append(f"L {px:.1f},{py:.1f}")
    else:
        for i in range(1, len(points) - 1):
            p0, p1, p2 = points[i - 1], points[i], points[i + 1]
            v1x, v1y = p1[0] - p0[0], p1[1] - p0[1]
            v2x, v2y = p2[0] - p1[0], p2[1] - p1[1]
            l1, l2 = math.hypot(v1x, v1y), math.hypot(v2x, v2y)
            r = min(radius, l1 / 2, l2 / 2)
            if r < 1.0:
                cmds.append(f"L {p1[0]:.1f},{p1[1]:.1f}")
            else:
                ax, ay = p1[0] - v1x / l1 * r, p1[1] - v1y / l1 * r
                bx, by = p1[0] + v2x / l2 * r, p1[1] + v2y / l2 * r
                cmds.append(f"L {ax:.1f},{ay:.1f} Q {p1[0]:.1f},{p1[1]:.1f} {bx:.1f},{by:.1f}")
        cmds.append(f"L {points[-1][0]:.1f},{points[-1][1]:.1f}")

    dash_attr = ' stroke-dasharray="5,3"' if dashed else ""
    start_attr = f' marker-start="url(#{marker})"' if bidirectional else ""
    end_attr = f' marker-end="url(#{marker})"' if marker else ""
    parts = [
        "<g>",
        f'  <path d="{" ".join(cmds)}" fill="none" stroke="{color}" '
        f'stroke-width="{stroke_width}" stroke-linejoin="round"{dash_attr}{start_attr}{end_attr}/>',
    ]
    if label:
        if label_pos is None:
            # Place label on midpoint of longest segment
            best_seg = max(
                range(len(points) - 1),
                key=lambda k: math.hypot(points[k + 1][0] - points[k][0], points[k + 1][1] - points[k][1]),
            )
            lx = (points[best_seg][0] + points[best_seg + 1][0]) / 2
            ly = (points[best_seg][1] + points[best_seg + 1][1]) / 2
        else:
            lx, ly = label_pos
        parts.append(edge_label(lx, ly, label, color=label_color or color, border=label_border))
    parts.append("</g>")
    return "\n".join(parts)


def boundary_line(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    label: str = "",
    color: str = "#4C1D95",
    stroke_width: float = 1.8,
    dasharray: str = "7,5",
    label_t: float = 0.5,
    badge_bg: str = "#FFFFFF",
    font_size: float = 10.5,
) -> str:
    """Horizontal, vertical, or angled dashed architectural boundary with optional label badge."""
    parts = [
        "<g>",
        f'  <line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
        f'stroke="{color}" stroke-width="{stroke_width}" stroke-dasharray="{dasharray}"/>',
    ]
    if label:
        lx = x1 + (x2 - x1) * label_t
        ly = y1 + (y2 - y1) * label_t
        parts.append(
            edge_label(
                lx, ly, label, color=color, bg=badge_bg, border=color,
                font_size=font_size, bold=True, pad_x=9.0, pad_y=4.0,
            )
        )
    parts.append("</g>")
    return "\n".join(parts)


def zoom_cone(
    src_a: tuple[float, float],
    src_b: tuple[float, float],
    dst_a: tuple[float, float],
    dst_b: tuple[float, float],
    color: str = "#4C1D95",
    stroke_width: float = 1.5,
    dasharray: str = "6,4",
    marker: str = "arrPurp",
) -> str:
    """Pair of purple dashed magnification lines connecting a macro module to a zoomed inset."""
    end_attr = f' marker-end="url(#{marker})"' if marker else ""
    return (
        "<g>\n"
        f'  <line x1="{src_a[0]}" y1="{src_a[1]}" x2="{dst_a[0]}" y2="{dst_a[1]}" '
        f'stroke="{color}" stroke-width="{stroke_width}" stroke-dasharray="{dasharray}"{end_attr}/>\n'
        f'  <line x1="{src_b[0]}" y1="{src_b[1]}" x2="{dst_b[0]}" y2="{dst_b[1]}" '
        f'stroke="{color}" stroke-width="{stroke_width}" stroke-dasharray="{dasharray}"{end_attr}/>\n'
        "</g>"
    )


def block_arrow(
    x: float,
    y: float,
    direction: str = "right",
    length: float = 30,
    shaft_w: float = 12,
    head_w: float = 24,
    head_h: float = 12,
    fill: str = "#64748B",
) -> str:
    """Omnidirectional fat block arrow anchored at tail center (x, y).

    Supported directions: 'up', 'down', 'left', 'right'.
    """
    sw2, hw2 = shaft_w / 2, head_w / 2
    if direction == "up":
        tip = y - length
        neck = tip + head_h
        pts = (
            f"{x},{tip} {x + hw2},{neck} {x + sw2},{neck} {x + sw2},{y} "
            f"{x - sw2},{y} {x - sw2},{neck} {x - hw2},{neck}"
        )
    elif direction == "down":
        tip = y + length
        neck = tip - head_h
        pts = (
            f"{x},{tip} {x + hw2},{neck} {x + sw2},{neck} {x + sw2},{y} "
            f"{x - sw2},{y} {x - sw2},{neck} {x - hw2},{neck}"
        )
    elif direction == "right":
        tip = x + length
        neck = tip - head_h
        pts = (
            f"{tip},{y} {neck},{y - hw2} {neck},{y - sw2} {x},{y - sw2} "
            f"{x},{y + sw2} {neck},{y + sw2} {neck},{y + hw2}"
        )
    elif direction == "left":
        tip = x - length
        neck = tip + head_h
        pts = (
            f"{tip},{y} {neck},{y - hw2} {neck},{y - sw2} {x},{y - sw2} "
            f"{x},{y + sw2} {neck},{y + sw2} {neck},{y + hw2}"
        )
    else:
        raise ValueError(f"Unsupported direction: {direction!r}")
    return f'<polygon points="{pts}" fill="{fill}" stroke="#111827" stroke-width="1.2" stroke-linejoin="round"/>'


# ---------------------------------------------------------------------------
# Visual-craft, focal-accent & data-artifact primitives ("Show, Don't Tell")
# ---------------------------------------------------------------------------

_HERO_PILL_STYLES = {
    "mint": ("url(#pillMint)", "#047857"),
    "sage": ("url(#pillSage)", "#15803D"),
    "purple": ("url(#pillPurple)", "#5B21B6"),
    "sky": ("url(#pillSky)", "#1D4ED8"),
    "peach": ("url(#pillPeach)", "#B45309"),
    "gold": ("url(#pillGold)", "#92400E"),
}


def hero_pill(
    x: float,
    y: float,
    w: float,
    h: float,
    label: str,
    subtitle: str = "",
    variant: str = "mint",
    stroke: str | None = None,
    text_color: str = "#111827",
    subtitle_color: str = "#1F2937",
    font_size: float = 14.5,
    subtitle_size: float = 10.5,
    rx: float | None = None,
    stroke_width: float = 1.3,
    elevated: bool = False,
    raw_svg: bool = False,
) -> str:
    """Luminous pastel focal pill — reserve for 1-3 climax / hero output anchors per diagram."""
    if variant not in _HERO_PILL_STYLES:
        raise ValueError(f"Unsupported hero_pill variant: {variant!r}")
    fill, default_stroke = _HERO_PILL_STYLES[variant]
    st = stroke or default_stroke
    radius = (h / 2) if rx is None else rx
    filt = ' filter="url(#softLift)"' if elevated else ""
    text = _node_text_pair(
        x + w / 2, y + h / 2, label, subtitle,
        font_size, subtitle_size, text_color, subtitle_color, raw_svg=raw_svg,
    )
    return (
        f"<g{filt}>\n"
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" '
        f'fill="{fill}" stroke="{st}" stroke-width="{stroke_width}"/>\n'
        f"  {text}\n"
        "</g>"
    )


def white_card(
    x: float,
    y: float,
    w: float,
    h: float,
    title: str = "",
    subtitle: str = "",
    rx: float = 12,
    stroke: str = "#111827",
    stroke_width: float = 1.4,
    title_color: str = "#111827",
    subtitle_color: str = "#4B5563",
    title_size: float = 13.5,
    subtitle_size: float = 10.5,
    accent_fill: str | None = None,
    accent_h: float = 6.0,
    dashed: bool = False,
    elevated: bool = False,
    raw_svg: bool = False,
) -> str:
    """Pure-white interior framed card so inner data artifacts pop like jewels."""
    dash_attr = ' stroke-dasharray="5,3"' if dashed else ""
    filt = ' filter="url(#softLift)"' if elevated else ""
    parts = [
        f"<g{filt}>",
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
        f'fill="#FFFFFF" stroke="{stroke}" stroke-width="{stroke_width}"{dash_attr}/>',
    ]
    title_top = y + 22
    if accent_fill:
        cap_h = max(accent_h, 5.0)
        bar_d = (
            f"M {x},{y + rx} Q {x},{y} {x + rx},{y} "
            f"H {x + w - rx} Q {x + w},{y} {x + w},{y + rx} "
            f"V {y + max(rx, cap_h)} H {x} Z"
        )
        parts.append(
            f'  <path d="{bar_d}" fill="{accent_fill}" stroke="{stroke}" '
            f'stroke-width="{max(stroke_width - 0.15, 1.1)}" stroke-linejoin="round"/>'
        )
        title_top = y + max(rx, cap_h) + 20
    if title:
        t = _fmt_text(title, raw_svg)
        parts.append(
            f'  <text x="{x + w / 2:.1f}" y="{title_top:.1f}" text-anchor="middle" '
            f'class="ui" font-size="{title_size}" font-weight="700" fill="{title_color}">{t}</text>'
        )
        if subtitle:
            s = _fmt_text(subtitle, raw_svg)
            parts.append(
                f'  <text x="{x + w / 2:.1f}" y="{title_top + 16:.1f}" text-anchor="middle" '
                f'class="ui" font-size="{subtitle_size}" fill="{subtitle_color}">{s}</text>'
            )
    parts.append("</g>")
    return "\n".join(parts)


def step_badge(
    cx: float,
    cy: float,
    label: str,
    r: float = 13.0,
    fill: str = "#FFFFFF",
    stroke: str = "#111827",
    text_color: str = "#111827",
    font_size: float = 12.0,
    stroke_width: float = 1.4,
    bold: bool = True,
    raw_svg: bool = False,
) -> str:
    """Compact circular step/index badge with crisp dark ink ring."""
    txt = _fmt_text(label, raw_svg)
    weight = "700" if bold else "400"
    return (
        "<g>"
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{stroke_width}"/>'
        f'<text x="{cx}" y="{cy + font_size * 0.36:.1f}" text-anchor="middle" class="ui" '
        f'font-size="{font_size}" font-weight="{weight}" fill="{text_color}">{txt}</text>'
        "</g>"
    )


def math_text(
    x: float,
    y: float,
    expr_svg: str,
    font_size: float = 15.0,
    fill: str = "#111827",
    anchor: str = "middle",
    italic: bool = True,
    pill_bg: str | None = None,
    pill_stroke: str = "#111827",
    pill_w: float | None = None,
    pill_h: float | None = None,
    pill_rx: float = 10.0,
) -> str:
    """Crisp STIXGeneral serif math notation with optional framed formula pill."""
    css = "math" if italic else "math-rm"
    parts = ["<g>"]
    if pill_bg:
        w = pill_w if pill_w is not None else (_approx_text_width(expr_svg, font_size) + 26)
        h = pill_h if pill_h is not None else (font_size + 16)
        if anchor == "middle":
            rx0 = x - w / 2
        elif anchor == "end":
            rx0 = x - w
        else:
            rx0 = x
        ry0 = y - h / 2 - font_size * 0.34
        parts.append(
            f'  <rect x="{rx0:.1f}" y="{ry0:.1f}" width="{w:.1f}" height="{h:.1f}" '
            f'rx="{pill_rx}" fill="{pill_bg}" stroke="{pill_stroke}" stroke-width="1.25"/>'
        )
    parts.append(
        f'  <text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" class="{css}" '
        f'font-size="{font_size}" fill="{fill}">{expr_svg}</text>'
    )
    parts.append("</g>")
    return "\n".join(parts)


def token_strip(
    x: float,
    y: float,
    items: Sequence[dict | tuple],
    tile_w: float = 28.0,
    tile_h: float = 28.0,
    gap: float = 6.0,
    rx: float = 6.0,
    stroke: str = "#111827",
    stroke_width: float = 1.25,
    font_size: float = 10.0,
    sub_size: float = 10.0,
    sub_css: str = "ui",
) -> str:
    """Tactile horizontal sequence of compact tiles (tokens, patches, log entries, bits, shards).

    Each item may be `(label, fill)` or a dict with keys:
    `label`, `fill`, `sub`, `text_color`, `stroke`, `hatch`, `highlight`, `raw_svg`.
    """
    parts = ["<g>"]
    for i, item in enumerate(items):
        if isinstance(item, dict):
            lbl = item.get("label", "")
            fill = item.get("fill", "#EFEFEF")
            sub = item.get("sub", "")
            tcol = item.get("text_color", "#111827")
            st = item.get("stroke", stroke)
            hatch = item.get("hatch", None)
            hi = item.get("highlight", False)
            raw = item.get("raw_svg", False)
            sub_raw = item.get("sub_raw_svg", raw)
        else:
            lbl = item[0] if len(item) > 0 else ""
            fill = item[1] if len(item) > 1 else "#EFEFEF"
            sub = item[2] if len(item) > 2 else ""
            tcol, st, hatch, hi, raw, sub_raw = "#111827", stroke, None, False, False, False

        tx = x + i * (tile_w + gap)
        actual_fill = f"url(#{hatch})" if hatch else fill
        sw = max(stroke_width + 0.55, 1.8) if hi else stroke_width
        parts.append(
            f'  <rect x="{tx:.1f}" y="{y:.1f}" width="{tile_w:.1f}" height="{tile_h:.1f}" '
            f'rx="{rx}" fill="{actual_fill}" stroke="{st}" stroke-width="{sw}"/>'
        )
        if lbl:
            parts.append(
                f'  <text x="{tx + tile_w / 2:.1f}" y="{y + tile_h / 2 + font_size * 0.36:.1f}" '
                f'text-anchor="middle" class="ui" font-size="{font_size}" font-weight="700" '
                f'fill="{tcol}">{_fmt_text(lbl, raw)}</text>'
            )
        if sub:
            parts.append(
                f'  <text x="{tx + tile_w / 2:.1f}" y="{y + tile_h + sub_size + 4:.1f}" '
                f'text-anchor="middle" class="{sub_css}" font-size="{sub_size}" fill="#374151">'
                f'{_fmt_text(sub, sub_raw)}</text>'
            )
    parts.append("</g>")
    return "\n".join(parts)


def blended_vector(
    x: float,
    y: float,
    w: float,
    h: float,
    segments: Sequence[tuple],
    dx: float = 8.0,
    dy: float = 7.0,
    isometric: bool = True,
    stroke: str = "#111827",
    stroke_width: float = 1.2,
    show_labels: bool = False,
    min_label_w: float = 24.0,
    label_size: float = 9.5,
) -> str:
    """Proportional multi-colored vector bar (optionally 3D isometric) showing visual blending/composition.

    `segments`: list of `(weight, fill)` or `(weight, fill, label)` tuples.
    """
    total = sum(max(float(s[0]), 0.0) for s in segments) or 1.0
    parts = ["<g>"]
    cur_x = x
    n = len(segments)
    for i, seg in enumerate(segments):
        weight = max(float(seg[0]), 0.0)
        col = seg[1]
        lbl = seg[2] if len(seg) > 2 else ""
        seg_w = (x + w - cur_x) if i == n - 1 else (w * weight / total)
        if seg_w <= 0.5:
            continue
        if isometric:
            top_c = lighten_hex(col, 0.30)
            parts.append(
                f'  <polygon points="{cur_x:.1f},{y:.1f} {cur_x + dx:.1f},{y - dy:.1f} '
                f'{cur_x + seg_w + dx:.1f},{y - dy:.1f} {cur_x + seg_w:.1f},{y:.1f}" '
                f'fill="{top_c}" stroke="{stroke}" stroke-width="{stroke_width}" stroke-linejoin="round"/>'
            )
        parts.append(
            f'  <rect x="{cur_x:.1f}" y="{y:.1f}" width="{seg_w:.1f}" height="{h:.1f}" '
            f'fill="{col}" stroke="{stroke}" stroke-width="{stroke_width}" stroke-linejoin="round"/>'
        )
        if isometric and i == n - 1:
            side_c = darken_hex(col, 0.16)
            parts.append(
                f'  <polygon points="{cur_x + seg_w:.1f},{y:.1f} {cur_x + seg_w + dx:.1f},{y - dy:.1f} '
                f'{cur_x + seg_w + dx:.1f},{y + h - dy:.1f} {cur_x + seg_w:.1f},{y + h:.1f}" '
                f'fill="{side_c}" stroke="{stroke}" stroke-width="{stroke_width}" stroke-linejoin="round"/>'
            )
        if show_labels and lbl and seg_w >= min_label_w:
            parts.append(
                f'  <text x="{cur_x + seg_w / 2:.1f}" y="{y + h / 2 + label_size * 0.36:.1f}" '
                f'text-anchor="middle" class="ui" font-size="{label_size}" font-weight="700" '
                f'fill="#111827">{escape_xml(lbl)}</text>'
            )
        cur_x += seg_w
    parts.append("</g>")
    return "\n".join(parts)


def bar_chart_card(
    x: float,
    y: float,
    w: float,
    items: Sequence[dict | tuple],
    title: str = "",
    subtitle: str = "",
    max_val: float | None = None,
    row_h: float = 25.0,
    bar_h: float = 14.0,
    label_w: float = 68.0,
    val_w: float = 46.0,
    padding: float = 14.0,
    rx: float = 12.0,
    framed: bool = True,
    stroke: str = "#111827",
    title_size: float = 13.0,
    label_size: float = 11.5,
    raw_svg: bool = False,
) -> str:
    """Crisp white-interior horizontal bar comparison card with crimson focal highlight support.

    Each item: `(label, value, fill)` or dict with `label`, `value`, `value_text`, `fill`, `highlight`.
    """
    norm_items = []
    for it in items:
        if isinstance(it, dict):
            norm_items.append(it)
        else:
            norm_items.append({
                "label": it[0],
                "value": float(it[1]),
                "fill": it[2] if len(it) > 2 else "#C6DCFA",
                "highlight": it[3] if len(it) > 3 else False,
            })
    peak = max_val if max_val is not None else (max((float(d["value"]) for d in norm_items), default=1.0) or 1.0)
    header_h = (28.0 if title else 0.0) + (16.0 if (title and subtitle) else 0.0)
    total_h = padding * 2 + header_h + len(norm_items) * row_h
    bar_x = x + padding + label_w + 10
    bar_max_w = max(40.0, w - padding * 2 - label_w - val_w - 18)

    parts = ["<g>"]
    if framed:
        parts.append(
            f'  <rect x="{x}" y="{y}" width="{w}" height="{total_h:.1f}" rx="{rx}" '
            f'fill="#FFFFFF" stroke="{stroke}" stroke-width="1.35"/>'
        )
    if title:
        parts.append(
            f'  <text x="{x + w / 2:.1f}" y="{y + padding + 14:.1f}" text-anchor="middle" '
            f'class="ui" font-size="{title_size}" font-weight="700" fill="#111827">{_fmt_text(title, raw_svg)}</text>'
        )
        if subtitle:
            parts.append(
                f'  <text x="{x + w / 2:.1f}" y="{y + padding + 31:.1f}" text-anchor="middle" '
                f'class="ui" font-size="10.5" fill="#4B5563">{_fmt_text(subtitle, raw_svg)}</text>'
            )

    y0 = y + padding + header_h
    for i, d in enumerate(norm_items):
        ry = y0 + i * row_h
        hi = bool(d.get("highlight", False))
        val = float(d["value"])
        val_txt = d.get("value_text", f"{val:.2f}")
        fill = d.get("fill", "#C6DCFA")
        bw = max(6.0, bar_max_w * min(1.0, val / peak))
        txt_col = "#991B1B" if hi else "#111827"
        fw = "700" if hi else "400"
        bar_stroke = "#991B1B" if hi else "#111827"
        if hi:
            parts.append(
                f'  <rect x="{x + padding - 4:.1f}" y="{ry - 1:.1f}" width="{w - 2 * padding + 8:.1f}" '
                f'height="{row_h - 2:.1f}" rx="6" fill="#FEF5E7" stroke="#991B1B" stroke-width="0.95"/>'
            )
        parts.append(
            f'  <text x="{x + padding + label_w:.1f}" y="{ry + row_h * 0.62:.1f}" text-anchor="end" '
            f'class="ui" font-size="{label_size}" font-weight="{fw}" fill="{txt_col}">{_fmt_text(d["label"], raw_svg)}</text>'
        )
        by = ry + (row_h - bar_h) / 2 - 1
        parts.append(
            f'  <rect x="{bar_x:.1f}" y="{by:.1f}" width="{bar_max_w:.1f}" height="{bar_h:.1f}" '
            f'rx="4.5" fill="#F3F4F6" stroke="#E5E7EB" stroke-width="0.8"/>'
        )
        parts.append(
            f'  <rect x="{bar_x:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bar_h:.1f}" '
            f'rx="4.5" fill="{fill}" stroke="{bar_stroke}" stroke-width="1.2"/>'
        )
        parts.append(
            f'  <text x="{bar_x + bar_max_w + 8:.1f}" y="{ry + row_h * 0.62:.1f}" text-anchor="start" '
            f'class="ui" font-size="{label_size}" font-weight="{fw}" fill="{txt_col}">{_fmt_text(val_txt, raw_svg)}</text>'
        )
    parts.append("</g>")
    return "\n".join(parts)


def data_table_card(
    x: float,
    y: float,
    w: float,
    rows: Sequence[Sequence[str]],
    col_ratios: Sequence[float] | None = None,
    col_anchors: Sequence[str] | None = None,
    highlight_rows: Sequence[int] = (0,),
    callout_values: Sequence[str] | None = None,
    callout_header: str = "",
    callout_gap: float = 18.0,
    rx: float = 13.0,
    stroke: str = "#111827",
    row_h: float = 28.0,
    padding_y: float = 12.0,
    font_size: float = 12.0,
    raw_svg: bool = False,
) -> str:
    """Crisp white floating table card with cream focal row highlight & optional protruding right metrics."""
    n_cols = len(rows[0]) if rows else 1
    ratios = list(col_ratios) if col_ratios else [1.0 / n_cols] * n_cols
    anchors = list(col_anchors) if col_anchors else ["middle"] * n_cols
    total_h = padding_y * 2 + len(rows) * row_h
    hi_set = set(highlight_rows)

    parts = [
        "<g>",
        f'  <rect x="{x}" y="{y}" width="{w}" height="{total_h:.1f}" rx="{rx}" '
        f'fill="#FFFFFF" stroke="{stroke}" stroke-width="1.4"/>',
    ]
    if callout_values and callout_header:
        parts.append(
            f'  <text x="{x + w + callout_gap + 18:.1f}" y="{y + 4:.1f}" text-anchor="middle" '
            f'class="ui" font-size="{font_size + 1}" font-weight="700" fill="#991B1B">{_fmt_text(callout_header, raw_svg)}</text>'
        )
    for r_idx, row in enumerate(rows):
        ry = y + padding_y + r_idx * row_h
        hi = r_idx in hi_set
        if hi:
            parts.append(
                f'  <rect x="{x + 2:.1f}" y="{ry:.1f}" width="{w - 4:.1f}" height="{row_h:.1f}" '
                f'rx="4" fill="#FEF5E7" stroke="#991B1B" stroke-width="0.85"/>'
            )
        cx_cursor = x + 10
        inner_w = w - 20
        for c_idx, cell in enumerate(row):
            cw = inner_w * ratios[c_idx]
            anc = anchors[c_idx]
            tx = cx_cursor + (4 if anc == "start" else cw - 4 if anc == "end" else cw / 2)
            col = "#991B1B" if hi else ("#111827" if c_idx == 0 else "#4B5563")
            fw = "700" if hi else "400"
            parts.append(
                f'  <text x="{tx:.1f}" y="{ry + row_h * 0.64:.1f}" text-anchor="{anc}" '
                f'class="ui" font-size="{font_size}" font-weight="{fw}" fill="{col}">{_fmt_text(cell, raw_svg)}</text>'
            )
            cx_cursor += cw
        if callout_values and r_idx < len(callout_values):
            c_col = "#991B1B" if hi else "#111827"
            c_fw = "700" if hi else "400"
            parts.append(
                f'  <text x="{x + w + callout_gap + 18:.1f}" y="{ry + row_h * 0.64:.1f}" text-anchor="middle" '
                f'class="ui" font-size="{font_size + 1.5}" font-weight="{c_fw}" fill="{c_col}">'
                f'{_fmt_text(callout_values[r_idx], raw_svg)}</text>'
            )
    parts.append("</g>")
    return "\n".join(parts)


def _ramp_hex(v: float, stops: Sequence[tuple[float, tuple[int, int, int]]]) -> str:
    v = max(0.0, min(1.0, float(v)))
    for i in range(len(stops) - 1):
        t0, c0 = stops[i]
        t1, c1 = stops[i + 1]
        if v <= t1:
            a = (v - t0) / max(t1 - t0, 1e-6)
            r = int(round(c0[0] + a * (c1[0] - c0[0])))
            g = int(round(c0[1] + a * (c1[1] - c0[1])))
            b = int(round(c0[2] + a * (c1[2] - c0[2])))
            return f"#{r:02x}{g:02x}{b:02x}"
    c = stops[-1][1]
    return f"#{c[0]:02x}{c[1]:02x}{c[2]:02x}"


_HEATMAP_RAMPS = {
    "thermal": [
        (0.00, (24, 52, 98)),
        (0.28, (30, 140, 158)),
        (0.56, (128, 202, 108)),
        (0.80, (248, 192, 54)),
        (1.00, (216, 52, 40)),
    ],
    "warm": [
        (0.00, (248, 250, 252)),
        (0.25, (254, 243, 199)),
        (0.55, (251, 191, 114)),
        (0.82, (234, 108, 72)),
        (1.00, (176, 36, 40)),
    ],
    "mint": [
        (0.00, (248, 250, 252)),
        (0.30, (209, 250, 229)),
        (0.65, (110, 231, 183)),
        (1.00, (6, 95, 70)),
    ],
    "indigo": [
        (0.00, (248, 250, 252)),
        (0.30, (198, 220, 250)),
        (0.65, (129, 140, 248)),
        (1.00, (49, 46, 129)),
    ],
}


def matrix_heatmap(
    x: float,
    y: float,
    cell: float,
    mat: Sequence[Sequence[float]],
    row_labels: Sequence[str] | None = None,
    col_labels: Sequence[str] | None = None,
    palette: str = "thermal",
    vmax: float = 1.0,
    highlight_row: int | None = None,
    highlight_col: int | None = None,
    highlight_cell: tuple[int, int] | None = None,
    highlight_color: str = "#991B1B",
    show_values: bool = False,
    value_fmt: str = "{:.2f}",
    label_size: float = 10.5,
    value_size: float = 9.0,
    grid_stroke: float = 0.7,
    raw_svg: bool = False,
) -> str:
    """Publication-grade miniature matrix / attention / dependency heatmap with optional labels & focal frame."""
    stops = _HEATMAP_RAMPS.get(palette, _HEATMAP_RAMPS["thermal"])
    n_rows = len(mat)
    n_cols = len(mat[0]) if n_rows else 0
    gw = n_cols * cell
    gh = n_rows * cell
    parts = [f'<g transform="translate({x:.1f},{y:.1f})">']

    if col_labels:
        for c, cl in enumerate(col_labels):
            hi_c = (highlight_col == c)
            parts.append(
                f'  <text x="{c * cell + cell / 2:.1f}" y="-7" text-anchor="middle" class="ui" '
                f'font-size="{label_size}" font-weight="{"700" if hi_c else "600"}" '
                f'fill="{"#991B1B" if hi_c else "#374151"}">{_fmt_text(cl, raw_svg)}</text>'
            )
    if row_labels:
        for r, rl in enumerate(row_labels):
            hi_r = (highlight_row == r)
            parts.append(
                f'  <text x="-8" y="{r * cell + cell / 2 + label_size * 0.35:.1f}" text-anchor="end" '
                f'class="ui" font-size="{label_size}" font-weight="{"700" if hi_r else "600"}" '
                f'fill="{"#991B1B" if hi_r else "#374151"}">{_fmt_text(rl, raw_svg)}</text>'
            )

    for r in range(n_rows):
        for c in range(n_cols):
            val = float(mat[r][c])
            norm = max(0.0, min(1.0, val / max(vmax, 1e-6)))
            fill_hex = _ramp_hex(norm, stops)
            parts.append(
                f'  <rect x="{c * cell:.2f}" y="{r * cell:.2f}" width="{cell:.2f}" height="{cell:.2f}" '
                f'fill="{fill_hex}" stroke="#FFFFFF" stroke-width="{grid_stroke}"/>'
            )
            if show_values:
                # Choose dark or white ink based on cell luminance
                h_c = fill_hex.lstrip("#")
                lum = 0.299 * int(h_c[0:2], 16) + 0.587 * int(h_c[2:4], 16) + 0.114 * int(h_c[4:6], 16)
                txt_col = "#111827" if lum > 145 else "#FFFFFF"
                parts.append(
                    f'  <text x="{c * cell + cell / 2:.1f}" y="{r * cell + cell / 2 + value_size * 0.36:.1f}" '
                    f'text-anchor="middle" class="ui" font-size="{value_size}" font-weight="700" '
                    f'fill="{txt_col}">{value_fmt.format(val)}</text>'
                )

    parts.append(
        f'  <rect x="0" y="0" width="{gw:.2f}" height="{gh:.2f}" fill="none" stroke="#111827" stroke-width="1.35"/>'
    )
    if highlight_row is not None and 0 <= highlight_row < n_rows:
        parts.append(
            f'  <rect x="-1.5" y="{highlight_row * cell - 1.0:.2f}" width="{gw + 3.0:.2f}" '
            f'height="{cell + 2.0:.2f}" rx="2.5" fill="none" stroke="{highlight_color}" stroke-width="2.2"/>'
        )
    if highlight_col is not None and 0 <= highlight_col < n_cols:
        parts.append(
            f'  <rect x="{highlight_col * cell - 1.0:.2f}" y="-1.5" width="{cell + 2.0:.2f}" '
            f'height="{gh + 3.0:.2f}" rx="2.5" fill="none" stroke="{highlight_color}" stroke-width="2.2"/>'
        )
    if highlight_cell is not None:
        hr, hc = highlight_cell
        if 0 <= hr < n_rows and 0 <= hc < n_cols:
            parts.append(
                f'  <rect x="{hc * cell + 0.5:.2f}" y="{hr * cell + 0.5:.2f}" '
                f'width="{cell - 1.0:.2f}" height="{cell - 1.0:.2f}" rx="2" '
                f'fill="none" stroke="{highlight_color}" stroke-width="2.1"/>'
            )
    parts.append("</g>")
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# Native SVG -> PDF + PNG compilation
# ---------------------------------------------------------------------------

def render_svg(svg_text: str, out_dir: Path, stem: str, png_width: int = 3200) -> tuple[Path, Path, Path]:
    """Write SVG source and compile lossless vector PDF + high-DPI PNG via rsvg-convert."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    svg_path = out_dir / f"{stem}.svg"
    pdf_path = out_dir / f"{stem}.pdf"
    png_path = out_dir / f"{stem}.png"
    svg_path.write_text(svg_text, encoding="utf-8")

    rsvg = shutil.which("rsvg-convert") or "/opt/homebrew/bin/rsvg-convert"
    subprocess.run([rsvg, "-f", "pdf", "-o", str(pdf_path), str(svg_path)], check=True)
    subprocess.run([rsvg, "-w", str(png_width), "-f", "png", "-o", str(png_path), str(svg_path)], check=True)
    return svg_path, pdf_path, png_path


_MOTIF_EXPORTS = {
    "block_arrow_up",
    "circle_badge",
    "circle_op",
    "cube_row",
    "isolation_wall",
    "jet_hex",
    "mini_grid",
    "pill_badge",
    "ring_node",
    "speech_bubble",
    "stage_pill",
    "trapezoid",
}


def __getattr__(name: str):
    """Backward-compatible lazy access to optional motifs from chalk_diagram.primitives."""
    if name in _MOTIF_EXPORTS:
        from . import motifs

        return getattr(motifs, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
