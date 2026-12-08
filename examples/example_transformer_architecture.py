#!/usr/bin/env python3
"""Transformer Architecture rendered strictly with chalk-diagram v3.0 editorial visual craft."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from chalk_diagram import (
    PALETTE,
    arrow,
    blended_vector,
    block_arrow,
    circle_op,
    cube_row,
    data_table_card,
    hatch_box,
    hero_pill,
    math_text,
    matrix_heatmap,
    node_box,
    ortho_arrow,
    render_svg,
    step_badge,
    svg_footer,
    svg_header,
    title_bar,
    token_strip,
    trapezoid,
    white_card,
    zoom_cone,
)


def build() -> None:
    W, H = 1240, 824

    # Illustrative lower-triangular causal attention weights (each row sums to 1.00)
    causal_mat = [
        [1.00, 0.00, 0.00, 0.00],
        [0.34, 0.66, 0.00, 0.00],
        [0.12, 0.36, 0.52, 0.00],
        [0.08, 0.14, 0.56, 0.22],
    ]

    enc_cx = 194
    dec_cx = 556

    body = f"""
  <!-- ================= HEADER + SCHOLARLY FORMULA PILL ================= -->
  {title_bar(
      "Transformer Encoder–Decoder Architecture",
      "Parallel bidirectional source encoding + causal autoregressive decoding (Vaswani et al., 2017)",
      x=34, y=42, stacked=True, title_size=21, subtitle_size=12.5
  )}

  {math_text(
      996, 46,
      'Attn(Q, K, V) = softmax(QK<tspan baseline-shift="super" font-size="10">⊤</tspan> / √d<tspan baseline-shift="sub" font-size="10" class="math-rm">k</tspan> + M) V',
      font_size=14.5, fill="#111827", anchor="middle",
      pill_bg=PALETTE["cream"], pill_stroke="#111827", pill_w=420, pill_h=40, pill_rx=11
  )}


  <!-- ================= LEFT TOWER: ENCODER × N (cx = 194) ================= -->
  {cube_row(enc_cx - 50, 212, ["#A8DF96", "#C6DCFA", "#FCE8A6", "#A799CE", "#F9C89B"], cell_w=20, cell_h=17, dx=6, dy=5)}
  {math_text(enc_cx, 194, 'H<tspan baseline-shift="sub" font-size="10" class="math-rm">enc</tspan>', font_size=14.5, fill="#065F46")}
  <text x="{enc_cx}" y="246" text-anchor="middle" class="ui" font-size="11" font-weight="700" fill="#065F46">Source Memory</text>
  {block_arrow(enc_cx, 282, direction="up", length=24, shaft_w=10, head_w=20, head_h=10)}

  <!-- Pure White Encoder Card -->
  {white_card(34, 286, 300, 342, rx=14, stroke="#111827", stroke_width=1.5)}
  {step_badge(62, 312, "E", r=13, fill=PALETTE["lavender"], stroke="#111827", text_color="#111827", font_size=12)}
  <text x="86" y="317" class="ui" font-size="14.5" font-weight="700" fill="#111827">Encoder Stack</text>
  <text x="316" y="317" text-anchor="end" class="ui" font-size="12" font-weight="700" fill="#4B5563">× N</text>

  <!-- Encoder internals (centered on enc_cx = 194) -->
  {node_box(82, 340, 224, 34, "Add & LayerNorm", fill=PALETTE["gray"], stroke="#111827", rx=8, title_size=12.5)}
  {arrow(enc_cx, 396, enc_cx, 377, color="#111827", stroke_width=1.35)}
  {node_box(82, 398, 224, 46, "Position-wise FFN", "d → 4d → d (ReLU / GELU)", fill=PALETTE["sky"], stroke="#111827", rx=9, title_size=13, subtitle_size=10)}
  {arrow(enc_cx, 474, enc_cx, 447, color="#111827", stroke_width=1.35)}

  <!-- Residual skip 1 (Encoder FFN) -->
  {ortho_arrow([(enc_cx, 464), (58, 464), (58, 357), (79, 357)], color="#6B7280", stroke_width=1.25, dashed=True, marker="arrGray", radius=6)}

  {node_box(82, 476, 224, 34, "Add & LayerNorm", fill=PALETTE["gray"], stroke="#111827", rx=8, title_size=12.5)}
  {arrow(enc_cx, 536, enc_cx, 513, color="#111827", stroke_width=1.35)}
  {node_box(82, 538, 224, 54, "Multi-Head Self-Attn", "Bidirectional (full source view)", fill=PALETTE["peach"], stroke="#111827", rx=10, title_size=13.5, subtitle_size=10)}

  <!-- Residual skip 2 (Encoder MHA) -->
  {ortho_arrow([(enc_cx, 610), (58, 610), (58, 493), (79, 493)], color="#6B7280", stroke_width=1.25, dashed=True, marker="arrGray", radius=6)}

  <!-- Encoder Bottom Inputs (aligned to enc_cx = 194) -->
  {arrow(enc_cx, 650, enc_cx, 595, color="#111827", stroke_width=1.4)}
  {circle_op(enc_cx, 666, "+", r=14, fill=PALETTE["sky"], css_class="ui")}
  <text x="118" y="670" text-anchor="middle" class="ui" font-size="11.5" font-weight="700" fill="#4B5563">Pos. Enc.</text>
  {arrow(154, 666, enc_cx - 17, 666, color="#111827", stroke_width=1.2)}

  {arrow(enc_cx, 698, enc_cx, 683, color="#111827", stroke_width=1.3)}
  {trapezoid(enc_cx, 700, 148, 184, 34, PALETTE["yellow"], "Input Embedding", font_size=12.5, bold=True)}

  {token_strip(
      enc_cx - 107, 750,
      [
          {"label": "The", "fill": PALETTE["sage"]},
          {"label": "cat", "fill": PALETTE["yellow"]},
          {"label": "sat", "fill": PALETTE["sky"]},
          {"label": "eos", "fill": PALETTE["gray"]},
      ],
      tile_w=46, tile_h=26, gap=10, rx=7, font_size=11
  )}
  <text x="{enc_cx}" y="796" text-anchor="middle" class="ui" font-size="11.5" fill="#4B5563">Source Sequence (EN)</text>


  <!-- ================= CENTER TOWER: DECODER × N + HERO PROBS (cx = 556) ================= -->
  <!-- Hero Climax Pill (ONLY 1 hero_pill in the whole diagram!) -->
  {hero_pill(dec_cx - 102, 92, 204, 38, 'Next Token: "chat"', variant="mint", font_size=14, elevated=False)}
  {arrow(dec_cx, 144, dec_cx, 133, color="#065F46", marker="arrGreen", stroke_width=1.6)}

  <!-- Floating White Probs Table Card with Crimson Readouts -->
  {data_table_card(
      404, 146, 248,
      rows=[
          ["chat", "Top-1"],
          ["félin", "rank-2"],
          ["animal", "rank-3"],
      ],
      col_ratios=(0.60, 0.40),
      col_anchors=("middle", "middle"),
      highlight_rows=(0,),
      callout_values=["0.89", "0.07", "0.03"],
      callout_header="Probs",
      callout_gap=18,
      row_h=26,
      padding_y=9,
      font_size=12.5,
  )}

  {block_arrow(dec_cx, 266, direction="up", length=22, shaft_w=10, head_w=20, head_h=9)}
  {trapezoid(dec_cx, 268, 138, 178, 36, PALETTE["lavender"], "Linear + Softmax", font_size=12.5, bold=True)}
  {block_arrow(dec_cx, 330, direction="up", length=22, shaft_w=10, head_w=20, head_h=9)}

  <!-- Pure White Decoder Card -->
  {white_card(396, 334, 340, 294, rx=14, stroke="#111827", stroke_width=1.5)}
  {step_badge(424, 360, "D", r=13, fill=PALETTE["mint"], stroke="#111827", text_color="#064E3B", font_size=12)}
  <text x="448" y="365" class="ui" font-size="14.5" font-weight="700" fill="#111827">Decoder Stack  <tspan font-size="12" fill="#4B5563">× N</tspan></text>

  <!-- Decoder internals (centered on dec_cx = 556) -->
  {node_box(434, 382, 244, 32, "Add & LayerNorm", fill=PALETTE["gray"], stroke="#111827", rx=8, title_size=12)}
  {arrow(dec_cx, 424, dec_cx, 417, color="#111827", stroke_width=1.3)}
  {node_box(434, 426, 244, 38, "Position-wise FFN", fill=PALETTE["sky"], stroke="#111827", rx=8, title_size=12.5)}
  {arrow(dec_cx, 474, dec_cx, 467, color="#111827", stroke_width=1.3)}

  {node_box(434, 476, 244, 46, "Cross-Attention", "Q from Decoder · K, V from Encoder", fill=PALETTE["mint"], stroke="#111827", rx=9, title_size=13, subtitle_size=9.5)}
  {arrow(dec_cx, 534, dec_cx, 525, color="#111827", stroke_width=1.3)}
  {node_box(434, 536, 244, 28, "Add & LayerNorm", fill=PALETTE["gray"], stroke="#111827", rx=7, title_size=11.5)}
  {arrow(dec_cx, 574, dec_cx, 567, color="#111827", stroke_width=1.3)}

  {hatch_box(434, 576, 244, 38, "Masked Self-Attention", "Causal lower-triangular mask", pattern="hatchYellowSoft", stroke=PALETTE["crimson"], rx=9, title_size=12.5, subtitle_size=9.5)}

  <!-- Residual skip indicators on right gutter inside Decoder -->
  {ortho_arrow([(678, 595), (702, 595), (702, 550), (681, 550)], color="#6B7280", stroke_width=1.15, dashed=True, marker="arrGray", radius=5)}
  {ortho_arrow([(678, 499), (702, 499), (702, 398), (681, 398)], color="#6B7280", stroke_width=1.15, dashed=True, marker="arrGray", radius=5)}

  <!-- Cross-Attention K, V Bridge (drawn AFTER white_card so it visibly lands on Cross-Attention!) -->
  {ortho_arrow(
      [(252, 218), (364, 218), (364, 499), (431, 499)],
      color="#065F46", stroke_width=2.0, marker="arrGreen", radius=10,
      label="K, V", label_pos=(364, 352), label_color="#065F46", label_border="#065F46"
  )}

  <!-- Decoder Bottom Inputs (aligned to dec_cx = 556) -->
  {arrow(dec_cx, 650, dec_cx, 617, color="#111827", stroke_width=1.4)}
  {circle_op(dec_cx, 666, "+", r=14, fill=PALETTE["sky"], css_class="ui")}
  <text x="634" y="670" text-anchor="middle" class="ui" font-size="11.5" font-weight="700" fill="#4B5563">Pos. Enc.</text>
  {arrow(596, 666, dec_cx + 17, 666, color="#111827", stroke_width=1.2)}

  {arrow(dec_cx, 698, dec_cx, 683, color="#111827", stroke_width=1.3)}
  {trapezoid(dec_cx, 700, 152, 188, 34, PALETTE["yellow"], "Output Embedding", font_size=12.5, bold=True)}

  {token_strip(
      dec_cx - 107, 750,
      [
          {"label": "bos", "fill": PALETTE["gray"]},
          {"label": "Le", "fill": PALETTE["sky"]},
          {"label": "?", "fill": PALETTE["cream"], "hatch": True, "highlight": True, "text_color": PALETTE["crimson"]},
          {"label": "pad", "fill": "#F3F4F6", "text_color": "#9CA3AF"},
      ],
      tile_w=46, tile_h=26, gap=10, rx=7, font_size=11
  )}
  <text x="{dec_cx}" y="796" text-anchor="middle" class="ui" font-size="11.5" fill="#4B5563">Shifted Target Prefix (FR)</text>


  <!-- ================= ZOOM CONE: DECODER RIGHT BORDER -> MICRO-ANATOMY ================= -->
  {zoom_cone((736, 476), (736, 614), (784, 100), (784, 792), color=PALETTE["zoom_purple"], stroke_width=1.5)}


  <!-- ================= RIGHT PANEL: ATTENTION & CAUSAL MASK ANATOMY ================= -->
  {white_card(788, 92, 418, 704, rx=14, stroke="#111827", stroke_width=1.5)}
  {step_badge(816, 120, "★", r=13, fill=PALETTE["peach"], stroke="#111827", text_color="#7C2D12", font_size=12)}
  <text x="840" y="125" class="ui" font-size="15" font-weight="700" fill="#111827">Multi-Head &amp; Causal Mask Anatomy</text>

  <!-- Sub-block 1: Multi-Head Parallel Subspaces -> Blended Vector -->
  <text x="997" y="154" text-anchor="middle" class="ui" font-size="12" font-weight="700" fill="#4B5563">Parallel Representation Subspaces (h = 8 heads)</text>

  {blended_vector(
      857, 174, 272, 22,
      segments=[
          (0.35, PALETTE["mint"], "Syntax"),
          (0.38, PALETTE["peach"], "Coref"),
          (0.27, PALETTE["sky"], "Context"),
      ],
      dx=7, dy=6, isometric=True, show_labels=True, label_size=10
  )}
  {arrow(997, 224, 997, 201, color="#111827", stroke_width=1.35)}

  {trapezoid(997, 226, 122, 168, 34, PALETTE["yellow"], 'Output Proj  W<tspan baseline-shift="super" font-size="9">O</tspan>', font_size=12.5, bold=True)}
  {arrow(997, 278, 997, 263, color="#111827", stroke_width=1.3)}

  {node_box(911, 280, 172, 28, 'Concat (head<tspan baseline-shift="sub" font-size="8.5">1</tspan> … head<tspan baseline-shift="sub" font-size="8.5">h</tspan>)', fill=PALETTE["gray"], stroke="#111827", rx=7, title_size=11.5, raw_svg=True)}

  {arrow(865, 326, 945, 310, color="#111827", stroke_width=1.2)}
  {arrow(997, 326, 997, 310, color="#111827", stroke_width=1.2)}
  {arrow(1129, 326, 1049, 310, color="#111827", stroke_width=1.2)}

  {node_box(817, 328, 96, 34, "Head 1", "Local syntax", fill=PALETTE["mint"], stroke="#111827", rx=8, title_size=11.5, subtitle_size=9)}
  {node_box(949, 328, 96, 34, "Head 2", "Coreference", fill=PALETTE["peach"], stroke="#111827", rx=8, title_size=11.5, subtitle_size=9)}
  {node_box(1081, 328, 96, 34, "Head h", "Long-range", fill=PALETTE["sky"], stroke="#111827", rx=8, title_size=11.5, subtitle_size=9)}

  <!-- Soft divider inside right panel -->
  <line x1="812" y1="384" x2="1182" y2="384" stroke="#D1D5DB" stroke-width="1.2" stroke-dasharray="5,4"/>

  <!-- Sub-block 2: Scaled Dot-Product Circuit (Left) + Causal Mask Heatmap (Right) -->
  <text x="997" y="408" text-anchor="middle" class="ui" font-size="12.5" font-weight="700" fill="#111827">Single-Head Circuit &amp; Causal Mask Matrix</text>

  <!-- Left micro-circuit -->
  {node_box(816, 430, 112, 32, "MatMul (· V)", fill=PALETTE["mint"], stroke="#111827", rx=8, title_size=12)}
  {arrow(872, 480, 872, 465, color="#111827", stroke_width=1.3)}
  {circle_op(872, 496, "σ", r=14, fill=PALETTE["sky"])}
  <text x="850" y="500" text-anchor="end" class="ui" font-size="10.5" font-weight="700" fill="#4B5563">Softmax</text>

  {arrow(872, 534, 872, 513, color="#111827", stroke_width=1.3)}
  {hatch_box(812, 536, 108, 30, "+ Mask M", pattern="hatchYellowSoft", stroke=PALETTE["crimson"], rx=7, title_size=11.5)}

  {arrow(872, 588, 872, 569, color="#111827", stroke_width=1.3)}
  {node_box(812, 590, 108, 32, 'Q·K<tspan baseline-shift="super" font-size="8.5">⊤</tspan> / √d<tspan baseline-shift="sub" font-size="8.5">k</tspan>', fill=PALETTE["yellow"], stroke="#111827", rx=7, title_size=12, raw_svg=True)}

  <!-- Q, K, V inputs -->
  {node_box(808, 650, 44, 28, "Q", fill=PALETTE["peach"], stroke="#111827", rx=7, title_size=12.5)}
  {node_box(864, 650, 44, 28, "K", fill=PALETTE["sky"], stroke="#111827", rx=7, title_size=12.5)}
  {node_box(926, 650, 44, 28, "V", fill=PALETTE["sage"], stroke="#111827", rx=7, title_size=12.5)}

  {ortho_arrow([(830, 650), (830, 636), (852, 636), (852, 624)], color="#111827", stroke_width=1.25, radius=4)}
  {ortho_arrow([(886, 650), (886, 636), (880, 636), (880, 624)], color="#111827", stroke_width=1.25, radius=4)}
  {ortho_arrow([(948, 650), (948, 446), (931, 446)], color="#065F46", marker="arrGreen", stroke_width=1.4, radius=6)}

  <!-- Right Hero Micro-Artifact: 4x4 Causal Mask Heatmap -->
  <text x="1086" y="440" text-anchor="middle" class="ui" font-size="11.5" font-weight="700" fill="{PALETTE['crimson']}">Causal Attention Weights</text>
  {matrix_heatmap(
      1006, 466, 38, causal_mat,
      row_labels=["bos", "Le", "chat", "dort"],
      col_labels=["bos", "Le", "chat", "dort"],
      palette="thermal", vmax=1.0,
      highlight_row=2,
      show_values=True, value_fmt="{:.2f}",
      label_size=10, value_size=8.8
  )}

  <!-- Link from Mask M -> Heatmap -->
  {arrow(920, 551, 976, 551, color=PALETTE["crimson"], marker="arrRed", dashed=True, stroke_width=1.35)}

  <!-- Compact Scholarly Callout at Bottom of Right Card -->
  <rect x="810" y="706" width="374" height="68" rx="10" fill="{PALETTE['cream']}" stroke="#111827" stroke-width="1.2"/>
  <text x="997" y="729" text-anchor="middle" class="ui" font-size="12.5" font-weight="700" fill="{PALETTE['crimson']}">Why Two Attention Types?</text>
  <text x="997" y="749" text-anchor="middle" class="ui" font-size="11" fill="#374151">Encoder sees all source tokens in O(1) parallel hops;</text>
  <text x="997" y="765" text-anchor="middle" class="ui" font-size="11" fill="#374151">Decoder masks upper triangle (−∞) to prevent peeking ahead.</text>
"""

    svg = svg_header(W, H) + body + svg_footer()
    out_dir = Path(__file__).resolve().parent
    svg_p, pdf_p, png_p = render_svg(svg, out_dir, "example_transformer_architecture", png_width=2600)
    print(f"Rendered: {svg_p}, {pdf_p}, {png_p}")


if __name__ == "__main__":
    build()
