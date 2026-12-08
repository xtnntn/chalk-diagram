# Primitives API Quick Reference (`chalk_diagram`)

Import directly from `chalk_diagram` (e.g. `from chalk_diagram import PALETTE, svg_header, ...`). Every universal primitive enforces crisp `#111827` dark charcoal ink outlines, rounded Latin+CJK typography, pure-white contrast, and XML escaping.

---

## 1. Palette, Canvas & Typography

- `PALETTE`: dict of standard hex tokens:
  - Ink & neutrals: `"ink"` (`#111827`), `"muted"` (`#4B5563`), `"dash"` (`#9CA3AF`), `"gray"` (`#EFEFEF`), `"arrow_gray"` (`#64748B`)
  - Pastel fills: `"yellow"` (`#FCE8A6`), `"sky"` (`#C6DCFA`), `"mint"` (`#9AD5C5`), `"sage"` (`#A8DF96`), `"lavender"` (`#A799CE`), `"peach"` (`#F9C89B`), `"cream"` (`#FEF5E7`)
  - Accents: `"crimson"` (`#991B1B`), `"forest"` (`#065F46`), `"navy"` (`#1E3A8A`), `"amber"` (`#92400E`), `"zoom_purple"` (`#4C1D95`)
- `svg_header(width, height, extra_defs="", border=True)` — pure `#FFFFFF` canvas + `1.5px #111827` outer frame + hatch patterns (`hatchYellowSoft`, `hatchYellow`, `hatchGraySoft`, `hatchPeachSoft`) + luminous hero gradients (`pillMint`, `pillSage`, `pillPurple`, `pillSky`, `pillPeach`, `pillGold`) + subtle `softLift` filter + arrow markers (`arrBlk`, `arrBlue`, `arrGreen`, `arrRed`, `arrAmber`, `arrPurp`, `arrGray`).
- `svg_footer()` — closing `</svg>`.
- `title_bar(title, subtitle="", x=36, y=46, stacked=False)` — crisp diagram title + optional muted subtitle.
- `text_lines(cx, cy, lines, font_size=13.0, fill="#111827", font_weight="400", anchor="middle", raw_svg=False)` — vertically centered 1–N line text helper.
- `math_text(x, y, expr_svg, font_size=15.0, fill="#111827", anchor="middle", italic=True, pill_bg=None, pill_stroke="#111827")` — authoritative `STIXGeneral` serif math expression with optional framed formula pill (`pill_bg="#FEF5E7"`).
- `render_svg(svg_text, out_dir, stem, png_width=3200)` — writes `.svg` and compiles `.pdf` + `.png` via `rsvg-convert`.

---

## 2. Visual-Craft, Focal-Accent & Data-Artifact Primitives ("Show, Don't Tell")

Use these to break Box Fatigue, maintain 60–70% pure `#FFFFFF` card interiors, and give every diagram 1–2 unmistakable visual hooks:

- `hero_pill(x, y, w, h, label, subtitle="", variant="mint", elevated=False, raw_svg=False)` — luminous pastel gradient focal pill (`variant`: `"mint"`, `"sage"`, `"purple"`, `"sky"`, `"peach"`, `"gold"`). **Reserve strictly for 1–3 hero outputs / climax anchors per diagram.**
- `white_card(x, y, w, h, title="", subtitle="", rx=12, stroke="#111827", accent_fill=None, elevated=False, raw_svg=False)` — pure `#FFFFFF` interior framed card so inner heatmaps, tables, bars, and vectors pop like jewels.
- `matrix_heatmap(x, y, cell, mat, row_labels=None, col_labels=None, palette="thermal", vmax=1.0, highlight_row=None, highlight_col=None, highlight_cell=None, show_values=False)` — publication-grade miniature heatmap grid (`palette`: `"thermal"`, `"warm"`, `"mint"`, `"indigo"`) with crisp row/col labels and optional crimson focal framing.
- `blended_vector(x, y, w, h, segments, dx=8.0, dy=7.0, isometric=True, show_labels=False)` — proportional multi-colored 3D isometric (or flat) vector bar where `segments=[(weight, fill[, label]), ...]` visibly shows semantic blending, weighted sums, shard distribution, or probability mixtures.
- `token_strip(x, y, items, tile_w=28, tile_h=28, gap=6, rx=6)` — tactile horizontal strip of mini tiles (tokens, patches, log entries, bits, shards); each item can specify `label`, `fill`, `sub`, `text_color`, `hatch`, `highlight`.
- `bar_chart_card(x, y, w, items, title="", max_val=None, row_h=25, framed=True)` — crisp `#FFFFFF` horizontal bar comparison card with warm-cream + crimson highlighting for focal rows.
- `data_table_card(x, y, w, rows, col_ratios=None, highlight_rows=(0,), callout_values=None, callout_header="")` — clean floating white table card with warm-cream focal row highlight and optional bold crimson protruding right metric column.
- `step_badge(cx, cy, label, r=13, fill="#FFFFFF", stroke="#111827")` — compact crisp circular step/index anchor.

---

## 3. Universal Layout-Agnostic Shapes

All shape functions support `\n` multiline titles/subtitles and `raw_svg=True` when embedding `<tspan>` math subscripts.

- `node_box(x, y, w, h, title, subtitle="", fill="#FCE8A6", stroke="#111827", rx=11, dashed=False)` — standard flat pastel rounded node.
- `hatch_box(x, y, w, h, title, subtitle="", pattern="hatchYellowSoft", stroke="#991B1B", dashed=True)` — diagonal hatched node with automatic white scrim behind text (masked, external, deprecated, or filtered elements).
- `circle_node(cx, cy, r, title, subtitle="", fill="#C6DCFA", stroke="#111827", dashed=False)` — circular hub, state, actor, or loop node.
- `cylinder(x, y, w, h, title, subtitle="", fill="#C6DCFA", stroke="#111827", ry=11)` — database, state store, cache, or vector index drum.
- `doc_card(x, y, w, h, title, subtitle="", fill="#FEF5E7", stroke="#111827", fold=15)` — folded-corner document, spec, config, or artifact card.
- `diamond(cx, cy, w, h, title, subtitle="", fill="#A799CE", stroke="#111827")` — decision, gate, or routing branch.
- `pill(x, y, w, h, label, fill="#FCE8A6", stroke="#111827", text_color="#111827", font_size=12.0)` — compact flat pastel tag/chip.
- `header_card(x, y, w, h, title, header_fill="#9AD5C5", header_h=36, rx=14, stroke="#111827", body_fill="#FFFFFF")` — rounded card with seamless top pastel header band.
- `layer_band(x, y, w, h, title, subtitle="", label_fill="#C6DCFA", body_fill="#FFFFFF", label_width=160)` — full-width horizontal architectural layer band with seamless left pastel title strip.
- `zone(x, y, w, h, title="", rx=12, fill="none", stroke="#9CA3AF", title_pos="border-left")` — soft gray dashed grouping container (keep `title` to 2–5 words).
- `callout(x, y, w, h, title, lines, fill="#FEF5E7", stroke="#111827", title_color="#991B1B")` — crisp takeaway, invariant, or contrast callout box (alias of `callout_box`).

---

## 4. Universal Connectors & Boundaries

- `block_arrow(x, y, direction="right", length=30, shaft_w=12, head_w=24, head_h=12, fill="#64748B")` — omnidirectional fat slate block arrow for **macro stage transitions** (`"right"`, `"left"`, `"up"`, `"down"`).
- `arrow(x1, y1, x2, y2, color="#111827", marker="arrBlk", dashed=False, label="", label_t=0.5, bidirectional=False)` — straight fine connector with auto-scrimmed `edge_label`.
- `curved_arrow(x1, y1, x2, y2, bend=40.0, cx=None, cy=None, color="#111827", marker="arrBlk", dashed=False, label="", label_t=0.5)` — smooth quadratic Bézier arc for cycles, feedback loops, and weighted attention arcs.
- `ortho_arrow(points, color="#111827", marker="arrBlk", dashed=False, radius=8.0, label="", label_pos=None)` — orthogonal polyline with softly rounded elbows.
- `edge_label(cx, cy, text, color="#374151", bg="#FFFFFF", border=None, font_size=10.5)` — standalone white-backed connector label pill.
- `boundary_line(x1, y1, x2, y2, label="", color="#4C1D95", label_t=0.5)` — horizontal, vertical, or angled dashed boundary (Control/Data plane, Trust boundary, Client/Server seam).
- `zoom_cone(src_a, src_b, dst_a, dst_b, color="#4C1D95", marker="arrPurp")` — pair of purple dashed magnification lines connecting a macro token/module to a magnified mechanism inset.

---

## 5. Specialized Domain Motifs (`chalk_diagram.motifs`)

Also re-exported from `chalk_diagram`:

- `cube_row(x, y, colors, cell_w=22, cell_h=20)` — 3D isometric multi-colored token/feature tensor vector row.
- `trapezoid(cx, y, top_w, bot_w, h, fill, label_svg, sublabel_svg="", orientation="vertical")` — directional encoder/decoder projection or funnel block (supports `orientation="vertical"` or `"horizontal"`).
- `circle_op(cx, cy, symbol_svg, r=16, fill="#C6DCFA", css_class="math")` — compact circular mathematical operator node (`+`, `σ`, `⊗`, `÷`).
- `mini_grid(x, y, cell, mat)` — compact border-only heatmap grid (for labeled/highlighted grids prefer `matrix_heatmap`).
- `speech_bubble(x, y, w, h, ..., tail_side="bottom-left")` — human dialogue / prompt inputs.
- `circle_badge(cx, cy, letter, r=21)` — `(a)/(b)/(c)` panel badges for genuine multi-panel paper figures.
- `stage_pill(...)`, `isolation_wall(...)`, `ring_node(...)`, `pill_badge(...)`, `dashed_panel(...)` — specialized helpers preserved for backward compatibility.
