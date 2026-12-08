#!/usr/bin/env python3
"""Example 3: Side-by-Side RAG Architecture & Memory Comparison (1180x540).

Illustrates Retrieval-Augmented Generation (Lewis et al., NeurIPS 2020) in a
two-panel horizontal detail layout:
  (a) Dense Retrieval + Grounded Generation pipeline
  (b) Parametric-Only vs. Hybrid RAG comparison card
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from chalk_diagram import (
    PALETTE,
    callout_box,
    circle_badge,
    cube_row,
    dashed_panel,
    header_card,
    pill_badge,
    render_svg,
    speech_bubble,
    svg_footer,
    svg_header,
)


def build() -> None:
    W, H = 1180, 540

    body = f"""
  <!-- ================= PANEL (a): RETRIEVAL-AUGMENTED GENERATION (LEFT) ================= -->
  {dashed_panel(24, 24, 718, 492, rx=10)}
  {circle_badge(712, 54, "a", r=20)}
  <text x="356" y="58" text-anchor="middle" class="ui" font-size="18.5" font-weight="700" fill="#111827">Retrieval-Augmented Generation (RAG)</text>

  <!-- Left: User Query Bubble -> Query Encoder -> Dense Vector -->
  {speech_bubble(46, 94, 174, 74, rx=12, tail_offset_x=28, tail_w=16, tail_h=16, fill=PALETTE['cream'])}
  <text x="133" y="123" text-anchor="middle" class="ui" font-size="13" font-weight="700" fill="#111827">User Query <tspan class="math" font-size="13.5">q</tspan></text>
  <text x="133" y="145" text-anchor="middle" class="ui" font-size="11" fill="#4B5563">"Latest Q4 policy?"</text>

  <line x1="133" y1="186" x2="133" y2="218" stroke="#111827" stroke-width="1.4" marker-end="url(#arrBlk)"/>

  <rect x="46" y="222" width="174" height="44" rx="10" fill="{PALETTE['yellow']}" stroke="#111827" stroke-width="1.4"/>
  <text x="133" y="249" text-anchor="middle" class="ui" font-size="13.5" font-weight="700" fill="#111827">Query Encoder <tspan class="math" font-size="13.5">E</tspan><tspan baseline-shift="sub" font-size="9.5" class="math-rm">q</tspan></text>

  <line x1="133" y1="266" x2="133" y2="296" stroke="#111827" stroke-width="1.3" marker-end="url(#arrBlk)"/>
  {cube_row(84, 306, ["#C6DCFA", "#A8DF96", "#FCE8A6", "#A799CE"], cell_w=22, cell_h=18, dx=6, dy=5)}
  <text x="133" y="344" text-anchor="middle" class="ui" font-size="12" font-weight="700" fill="#374151">Dense Query <tspan class="math" font-size="12.5">v</tspan><tspan baseline-shift="sub" font-size="9" class="math-rm">q</tspan></text>

  <!-- Center: Vector Index + Top-k Retrieved Docs -->
  <line x1="184" y1="314" x2="254" y2="314" stroke="#111827" stroke-width="1.5" marker-end="url(#arrBlk)"/>
  <text x="220" y="304" text-anchor="middle" class="ui" font-size="10.5" font-weight="700" fill="#4B5563">MIPS</text>

  {header_card(258, 176, 198, 224, "Non-Parametric Index", header_fill=PALETTE['sky'], header_h=34, stroke="#1E40AF", title_color="#1E3A8A", font_size=13.5)}

  <rect x="274" y="224" width="166" height="32" rx="8" fill="{PALETTE['cream']}" stroke="{PALETTE['crimson']}" stroke-width="1.2"/>
  <text x="357" y="244" text-anchor="middle" class="ui" font-size="11.5" font-weight="700" fill="{PALETTE['crimson']}">Doc 1 · sim 0.91</text>

  <rect x="274" y="264" width="166" height="32" rx="8" fill="#ECFDF5" stroke="#047857" stroke-width="1.1"/>
  <text x="357" y="284" text-anchor="middle" class="ui" font-size="11.5" font-weight="700" fill="#065F46">Doc 2 · sim 0.86</text>

  <rect x="274" y="304" width="166" height="32" rx="8" fill="#F3F4F6" stroke="#9CA3AF" stroke-width="1.1"/>
  <text x="357" y="324" text-anchor="middle" class="ui" font-size="11.5" fill="#4B5563">Doc k · sim 0.79</text>

  <text x="357" y="362" text-anchor="middle" class="ui" font-size="11" font-weight="700" fill="#1E40AF">Hot-swappable Corpus</text>
  <text x="357" y="380" text-anchor="middle" class="ui" font-size="10.5" fill="#6B7280">No LLM retraining needed</text>

  <!-- Right: Context Assembly -> Generator -> Grounded Answer -->
  <line x1="458" y1="276" x2="500" y2="276" stroke="#065F46" stroke-width="1.6" marker-end="url(#arrGreen)"/>
  <text x="479" y="266" text-anchor="middle" class="ui" font-size="10.5" font-weight="700" fill="#065F46">top-k</text>

  <!-- Bypass query straight to Generator -->
  <path d="M 220 130 H 610 V 188" fill="none" stroke="#6B7280" stroke-width="1.3" stroke-dasharray="5,3" marker-end="url(#arrBlk)"/>
  <rect x="372" y="118" width="124" height="22" rx="6" fill="#FFFFFF" stroke="#9CA3AF" stroke-width="1"/>
  <text x="434" y="133" text-anchor="middle" class="ui" font-size="10.5" font-weight="700" fill="#4B5563">Original Query q</text>

  {header_card(504, 192, 212, 188, "Generator LLM", header_fill=PALETTE['lavender'], header_h=34, stroke="#5B21B6", title_color="#111827", font_size=14.0)}
  <rect x="520" y="238" width="180" height="34" rx="8" fill="{PALETTE['gray']}" stroke="#111827" stroke-width="1.1"/>
  <text x="610" y="259" text-anchor="middle" class="ui" font-size="11.5" font-weight="700" fill="#111827">Context: [q ; d<tspan baseline-shift="sub" font-size="8.5">1</tspan> ... d<tspan baseline-shift="sub" font-size="8.5">k</tspan>]</text>

  <line x1="610" y1="274" x2="610" y2="298" stroke="#111827" stroke-width="1.3" marker-end="url(#arrBlk)"/>
  <rect x="520" y="302" width="180" height="30" rx="8" fill="{PALETTE['sage']}" stroke="#065F46" stroke-width="1.2"/>
  <text x="610" y="321" text-anchor="middle" class="ui" font-size="12" font-weight="700" fill="#064E3B">Grounded Answer</text>
  <text x="610" y="358" text-anchor="middle" class="ui" font-size="10.5" fill="#4B5563">With source citations</text>

  <!-- Bottom Takeaway Bar inside (a) -->
  {callout_box(
      46, 424, 670, 74,
      "Core Separation: Reasoning (Weights) vs. Knowledge (External Index)",
      ["Updating facts only requires re-indexing documents — zero gradient updates to the generator."],
      fill=PALETTE["cream"], stroke="#111827", title_color=PALETTE["crimson"], body_color="#374151"
  )}


  <!-- ================= PANEL (b): MEMORY TRADE-OFF COMPARISON (RIGHT) ================= -->
  {dashed_panel(764, 24, 392, 492, rx=10)}
  {circle_badge(1126, 54, "b", r=20)}
  <text x="938" y="58" text-anchor="middle" class="ui" font-size="18.5" font-weight="700" fill="#111827">Memory Trade-offs</text>

  <!-- Card 1: Parametric Only -->
  {header_card(788, 92, 344, 150, "Parametric-Only LLM", header_fill=PALETTE['peach'], header_h=34, stroke="#9A3412", title_color="#7C2D12", font_size=14.0)}
  <text x="810" y="150" class="ui" font-size="12.5" fill="#111827">Knowledge Update</text>
  <rect x="962" y="136" width="150" height="20" rx="6" fill="url(#hatchYellowSoft)" stroke="{PALETTE['crimson']}" stroke-width="1.1"/>
  <rect x="966" y="138.5" width="142" height="15" rx="4" fill="#FFFFFF" fill-opacity="0.78"/>
  <text x="1037" y="150" text-anchor="middle" class="ui" font-size="10.5" font-weight="700" fill="{PALETTE['crimson']}">Retrain / Fine-tune</text>

  <text x="810" y="184" class="ui" font-size="12.5" fill="#111827">Provenance</text>
  <rect x="962" y="170" width="150" height="20" rx="6" fill="#F3F4F6" stroke="#9CA3AF" stroke-width="1"/>
  <text x="1037" y="184" text-anchor="middle" class="ui" font-size="10.5" fill="#4B5563">Opaque weights</text>

  <text x="810" y="218" class="ui" font-size="12.5" fill="#111827">Inference Latency</text>
  <rect x="962" y="204" width="150" height="20" rx="6" fill="#ECFDF5" stroke="#047857" stroke-width="1"/>
  <text x="1037" y="218" text-anchor="middle" class="ui" font-size="10.5" font-weight="700" fill="#065F46">Single pass (Low)</text>

  <!-- Card 2: Hybrid RAG -->
  {header_card(788, 260, 344, 150, "Hybrid RAG (Parametric + Index)", header_fill="url(#pillMint)", header_h=34, stroke="#065F46", title_color="#064E3B", font_size=14.0)}
  <text x="810" y="318" class="ui" font-size="12.5" fill="#111827">Knowledge Update</text>
  <rect x="962" y="304" width="150" height="20" rx="6" fill="{PALETTE['sage']}" stroke="#065F46" stroke-width="1.1"/>
  <text x="1037" y="318" text-anchor="middle" class="ui" font-size="10.5" font-weight="700" fill="#064E3B">Instant index swap</text>

  <text x="810" y="352" class="ui" font-size="12.5" fill="#111827">Provenance</text>
  <rect x="962" y="338" width="150" height="20" rx="6" fill="{PALETTE['sky']}" stroke="#1E40AF" stroke-width="1.1"/>
  <text x="1037" y="352" text-anchor="middle" class="ui" font-size="10.5" font-weight="700" fill="#1E3A8A">Explicit doc citations</text>

  <text x="810" y="386" class="ui" font-size="12.5" fill="#111827">Failure Mode</text>
  <rect x="962" y="372" width="150" height="20" rx="6" fill="{PALETTE['yellow']}" stroke="#B45309" stroke-width="1.1"/>
  <text x="1037" y="386" text-anchor="middle" class="ui" font-size="10.5" font-weight="700" fill="#92400E">Retrieval recall bound</text>

  <!-- Bottom Summary Pill inside (b) -->
  {pill_badge(808, 434, 304, 42, "Fresh Facts · Auditable Citations", "url(#pillPurple)", "#5B21B6", "#111827")}
  <text x="960" y="498" text-anchor="middle" class="ui" font-size="11.5" fill="#4B5563">Lewis et al. (NeurIPS 2020) · Classic Architecture</text>
"""

    svg = svg_header(W, H) + body + svg_footer()
    out_dir = Path(__file__).resolve().parent
    svg_p, pdf_p, png_p = render_svg(svg, out_dir, "example_rag_comparison", png_width=2400)
    print(f"Rendered: {svg_p.name}, {pdf_p.name}, {png_p.name}")


if __name__ == "__main__":
    build()
