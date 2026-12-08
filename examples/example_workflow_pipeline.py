#!/usr/bin/env python3
"""Template Example 3: Left-to-Right Horizontal Workflow / System Pipeline (1280x520).

Demonstrates how to use chalk-diagram's pastel aesthetic for non-ML
software, agent, and README explainers — using universal primitives (speech_bubble,
stage_pill, header_card, isolation_wall, callout_box) without ML-specific motifs.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from chalk_diagram import (
    PALETTE,
    callout_box,
    header_card,
    isolation_wall,
    render_svg,
    speech_bubble,
    stage_pill,
    svg_footer,
    svg_header,
)


def build() -> None:
    W, H = 1280, 520

    body = f"""
  <!-- ================= TOP HEADER STRIP ================= -->
  <text x="42" y="48" class="ui" font-size="22" font-weight="700" fill="#111827">Agent Workflow Pipeline</text>
  <text x="310" y="47" class="ui" font-size="13.5" fill="#4B5563">— Left-to-right pastel storytelling for software, agents, and README explainers</text>

  {stage_pill(42, 70, 234, 24, "1 · Raw Input", "#FEF3C7", "#D97706", "#92400E")}
  {stage_pill(316, 70, 332, 24, "2 · Validation Gate &amp; Sieve", "#EDE9FE", "#7C3AED", "#5B21B6")}
  {stage_pill(688, 70, 252, 24, "3 · Structured Brief", "#D1FAE5", "#059669", "#065F46")}
  {stage_pill(1014, 70, 224, 24, "4 · Isolated Execution", "#DBEAFE", "#2563EB", "#1E40AF")}


  <!-- ================= STAGE 1: SPEECH BUBBLE ================= -->
  {speech_bubble(42, 114, 234, 212, rx=16, tail_offset_x=40, tail_w=22, tail_h=24, fill=PALETTE['cream'])}
  <text x="159" y="140" text-anchor="middle" class="ui" font-size="14.5" font-weight="700" fill="#111827">"Nightly job is too slow..."</text>

  <rect x="58" y="156" width="202" height="32" rx="8" fill="{PALETTE['sky']}" stroke="#111827" stroke-width="1.2"/>
  <text x="159" y="177" text-anchor="middle" class="ui" font-size="12" fill="#111827">10m → 2h latency <tspan font-weight="700" fill="#1E3A8A">[Fact]</tspan></text>

  <rect x="58" y="198" width="202" height="32" rx="8" fill="{PALETTE['peach']}" stroke="#111827" stroke-width="1.2"/>
  <text x="159" y="219" text-anchor="middle" class="ui" font-size="12" fill="#111827">"Must be CPU lock" <tspan font-weight="700" fill="#7C2D12">[Guess]</tspan></text>

  <rect x="58" y="240" width="202" height="32" rx="8" fill="url(#hatchYellowSoft)" stroke="{PALETTE['crimson']}" stroke-width="1.2" stroke-dasharray="4,2"/>
  <rect x="64" y="245" width="190" height="22" rx="4" fill="#FFFFFF" fill-opacity="0.72"/>
  <text x="159" y="261" text-anchor="middle" class="ui" font-size="12" font-weight="700" fill="{PALETTE['crimson']}">"Rewrite + Add Queue" [HOW]</text>

  <rect x="58" y="282" width="202" height="32" rx="8" fill="{PALETTE['yellow']}" stroke="#111827" stroke-width="1.2"/>
  <text x="159" y="303" text-anchor="middle" class="ui" font-size="12" fill="#111827">Keep output schema <tspan font-weight="700" fill="#78350F">[Rule]</tspan></text>

  {callout_box(
      42, 382, 234, 96,
      "Why Naive Prompting Fails",
      ["Feeding raw guesses anchors", "the solver onto heavy rewrites", "before profiling the real cause."],
      fill="#F9FAFB", stroke="#D1D5DB", title_color=PALETTE["crimson"], body_color="#4B5563"
  )}

  <line x1="278" y1="220" x2="314" y2="220" stroke="#111827" stroke-width="1.8" marker-end="url(#arrBlk)"/>


  <!-- ================= STAGE 2: GATE + SIEVE + AUDIT TRAY ================= -->
  <rect x="318" y="132" width="144" height="176" rx="16" fill="{PALETTE['lavender']}" fill-opacity="0.32" stroke="#5B21B6" stroke-width="1.5"/>
  <rect x="330" y="146" width="120" height="36" rx="10" fill="{PALETTE['lavender']}" stroke="#111827" stroke-width="1.3"/>
  <text x="390" y="169" text-anchor="middle" class="ui" font-size="13.5" font-weight="700" fill="#111827">Gate Check</text>
  <text x="390" y="203" text-anchor="middle" class="ui" font-size="11.5" font-weight="700" fill="#374151">Delete First</text>
  <text x="390" y="220" text-anchor="middle" class="ui" font-size="11" fill="#4B5563">Should this exist?</text>
  <line x1="336" y1="234" x2="444" y2="234" stroke="#A799CE" stroke-width="1" stroke-dasharray="3,2"/>
  <rect x="334" y="244" width="112" height="22" rx="7" fill="#FFFFFF" stroke="#047857" stroke-width="1.1"/>
  <text x="390" y="259" text-anchor="middle" class="ui" font-size="11" font-weight="700" fill="#065F46">Proceed / Reframe</text>
  <rect x="334" y="274" width="112" height="22" rx="7" fill="#FEF5E7" stroke="#B45309" stroke-width="1.1"/>
  <text x="390" y="289" text-anchor="middle" class="ui" font-size="11" font-weight="700" fill="#B45309">Drop / Escalate</text>

  <line x1="464" y1="220" x2="494" y2="220" stroke="#111827" stroke-width="1.6" marker-end="url(#arrBlk)"/>

  {header_card(498, 118, 150, 204, "Signal Sieve", header_fill=PALETTE['mint'], header_h=34, title_color="#064E3B", font_size=13.0)}
  <rect x="510" y="164" width="126" height="26" rx="7" fill="{PALETTE['sage']}" stroke="#111827" stroke-width="1.1"/>
  <text x="573" y="181" text-anchor="middle" class="ui" font-size="11.5" font-weight="700" fill="#111827">Core Objective</text>
  <rect x="510" y="198" width="126" height="26" rx="7" fill="{PALETTE['sky']}" stroke="#111827" stroke-width="1.1"/>
  <text x="573" y="215" text-anchor="middle" class="ui" font-size="11.5" font-weight="700" fill="#111827">Verified Facts</text>
  <rect x="510" y="232" width="126" height="26" rx="7" fill="{PALETTE['yellow']}" stroke="#111827" stroke-width="1.1"/>
  <text x="573" y="249" text-anchor="middle" class="ui" font-size="11.5" font-weight="700" fill="#111827">Hard Bounds</text>
  <line x1="510" y1="269" x2="636" y2="269" stroke="{PALETTE['crimson']}" stroke-width="1.4" stroke-dasharray="4,3"/>
  <text x="573" y="287" text-anchor="middle" class="ui" font-size="10.5" font-weight="700" fill="{PALETTE['crimson']}">Constraint Filter</text>
  <text x="573" y="304" text-anchor="middle" class="ui" font-size="10.5" fill="#6B7280">Drop bias ↓</text>

  <path d="M 552 322 V 376" fill="none" stroke="{PALETTE['crimson']}" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#arrRed)"/>

  <rect x="318" y="382" width="330" height="96" rx="14" fill="{PALETTE['cream']}" stroke="{PALETTE['crimson']}" stroke-width="1.4"/>
  <text x="483" y="405" text-anchor="middle" class="ui" font-size="13" font-weight="700" fill="{PALETTE['crimson']}">Filtered-Out Audit Log</text>
  <rect x="334" y="416" width="142" height="26" rx="7" fill="{PALETTE['peach']}" stroke="#111827" stroke-width="1.1"/>
  <text x="405" y="433" text-anchor="middle" class="ui" font-size="11.5" font-weight="700" fill="#7C2D12">Unverified Guesses</text>
  <rect x="488" y="416" width="144" height="26" rx="7" fill="url(#hatchYellowSoft)" stroke="{PALETTE['crimson']}" stroke-width="1.1" stroke-dasharray="3,2"/>
  <rect x="494" y="420" width="132" height="18" rx="4" fill="#FFFFFF" fill-opacity="0.72"/>
  <text x="560" y="433" text-anchor="middle" class="ui" font-size="11.5" font-weight="700" fill="{PALETTE['crimson']}">Preconceived HOW</text>
  <text x="483" y="464" text-anchor="middle" class="ui" font-size="11" fill="#4B5563">Logged transparently · never silently dropped</text>

  <path d="M 606 382 C 626 364, 626 344, 606 326" fill="none" stroke="#B45309" stroke-width="1.5" stroke-dasharray="3,2" marker-end="url(#arrAmber)"/>
  <text x="646" y="357" text-anchor="middle" class="ui" font-size="10.5" font-weight="700" fill="#B45309">1-click</text>
  <text x="646" y="371" text-anchor="middle" class="ui" font-size="10.5" font-weight="700" fill="#B45309">restore</text>

  <line x1="650" y1="210" x2="684" y2="210" stroke="#065F46" stroke-width="2.2" marker-end="url(#arrGreen)"/>


  <!-- ================= STAGE 3: STRUCTURED BRIEF CARD ================= -->
  {header_card(688, 114, 252, 232, "Clean Task Brief", header_fill="url(#pillMint)", header_h=38, stroke="#065F46", title_color="#064E3B", stroke_width=1.8, font_size=15.0)}

  <rect x="703" y="166" width="222" height="32" rx="8" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.1"/>
  <text x="715" y="187" class="ui" font-size="12" font-weight="700" fill="#065F46">Goal:</text>
  <text x="753" y="187" class="ui" font-size="11.5" fill="#1F2937">Restore overnight job SLA</text>

  <rect x="703" y="206" width="222" height="32" rx="8" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.1"/>
  <text x="715" y="227" class="ui" font-size="12" font-weight="700" fill="#1E40AF">Facts:</text>
  <text x="757" y="227" class="ui" font-size="11.5" fill="#1F2937">10m → 2h · batch script</text>

  <rect x="703" y="246" width="222" height="32" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.1"/>
  <text x="715" y="267" class="ui" font-size="12" font-weight="700" fill="#92400E">Bounds:</text>
  <text x="769" y="267" class="ui" font-size="11.5" fill="#1F2937">Output schema immutable</text>

  <rect x="703" y="286" width="222" height="32" rx="8" fill="#F3F4F6" stroke="#D1D5DB" stroke-width="1.1"/>
  <text x="715" y="307" class="ui" font-size="12" font-weight="700" fill="#374151">Criteria:</text>
  <text x="773" y="307" class="ui" font-size="11.5" fill="#1F2937">Profile first · ~10m target</text>

  <text x="814" y="336" text-anchor="middle" class="ui" font-size="10.5" font-weight="700" fill="#047857">Self-contained · Solution-agnostic</text>

  <rect x="688" y="366" width="252" height="112" rx="14" fill="#F9FAFB" stroke="#111827" stroke-width="1.3"/>
  <text x="814" y="390" text-anchor="middle" class="ui" font-size="13" font-weight="700" fill="#111827">Guardrails</text>
  <rect x="703" y="402" width="222" height="28" rx="8" fill="{PALETTE['cream']}" stroke="{PALETTE['crimson']}" stroke-width="1.1"/>
  <text x="814" y="420" text-anchor="middle" class="ui" font-size="11.5" font-weight="700" fill="{PALETTE['crimson']}">✕ No injected new HOW</text>
  <rect x="703" y="438" width="222" height="28" rx="8" fill="{PALETTE['cream']}" stroke="{PALETTE['crimson']}" stroke-width="1.1"/>
  <text x="814" y="456" text-anchor="middle" class="ui" font-size="11.5" font-weight="700" fill="{PALETTE['crimson']}">✕ No negative "don't use X"</text>


  <!-- ================= ISOLATION BOUNDARY ================= -->
  {isolation_wall(977, 108, 482, ("Context", "Wall"), PALETTE['zoom_purple'], badge_y=114)}

  <line x1="942" y1="224" x2="1010" y2="224" stroke="#065F46" stroke-width="2.2" marker-end="url(#arrGreen)"/>
  <rect x="953" y="232" width="48" height="28" rx="4" fill="#FFFFFF"/>
  <text x="977" y="244" text-anchor="middle" class="ui" font-size="9.5" font-weight="700" fill="#065F46">Brief</text>
  <text x="977" y="256" text-anchor="middle" class="ui" font-size="9.5" font-weight="700" fill="#065F46">only</text>

  <circle cx="977" cy="422" r="11" fill="#FFFFFF" stroke="{PALETTE['crimson']}" stroke-width="1.4"/>
  <text x="977" y="426.5" text-anchor="middle" class="ui" font-size="13" font-weight="700" fill="{PALETTE['crimson']}">✕</text>
  <rect x="952" y="437" width="50" height="26" rx="4" fill="#FFFFFF"/>
  <text x="977" y="449" text-anchor="middle" class="ui" font-size="9.5" font-weight="700" fill="{PALETTE['crimson']}">Raw ask</text>
  <text x="977" y="461" text-anchor="middle" class="ui" font-size="9.5" font-weight="700" fill="{PALETTE['crimson']}">blocked</text>


  <!-- ================= STAGE 4: ISOLATED SOLVER ================= -->
  {header_card(1014, 114, 224, 232, "Zero-History Solver", header_fill=PALETTE['sky'], header_h=38, stroke="#1E40AF", title_color="#1E3A8A", stroke_width=1.7, font_size=15.0)}

  <rect x="1029" y="168" width="194" height="44" rx="10" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1.2"/>
  <text x="1126" y="187" text-anchor="middle" class="ui" font-size="12.5" font-weight="700" fill="#1E3A8A">Isolated Worker</text>
  <text x="1126" y="203" text-anchor="middle" class="ui" font-size="10.5" fill="#4B5563">Zero inherited chat history</text>

  <text x="1126" y="228" text-anchor="middle" class="ui" font-size="11" font-weight="700" fill="#6B7280">— or —</text>

  <rect x="1029" y="238" width="194" height="44" rx="10" fill="#F9FAFB" stroke="#D1D5DB" stroke-width="1.2"/>
  <text x="1126" y="257" text-anchor="middle" class="ui" font-size="12.5" font-weight="700" fill="#111827">Fresh Session</text>
  <text x="1126" y="273" text-anchor="middle" class="ui" font-size="10.5" fill="#4B5563">Paste clean brief anywhere</text>

  <rect x="1029" y="298" width="194" height="34" rx="11" fill="{PALETTE['sage']}" stroke="#065F46" stroke-width="1.4"/>
  <text x="1126" y="320" text-anchor="middle" class="ui" font-size="13" font-weight="700" fill="#064E3B">First-Principles Fix</text>

  {callout_box(
      1014, 366, 224, 112,
      "Outcome Contrast",
      ["Profiles query plan first,", "fixes indexing &amp; batching", "in 20 lines — zero rewrite."],
      fill="#ECFDF5", stroke="#047857", title_color="#065F46", body_color="#1F2937"
  )}
"""

    svg = svg_header(W, H) + body + svg_footer()
    out_dir = Path(__file__).resolve().parent
    svg_p, pdf_p, png_p = render_svg(svg, out_dir, "example_workflow_pipeline", png_width=2560)
    print(f"Rendered: {svg_p.name}, {pdf_p.name}, {png_p.name}")


if __name__ == "__main__":
    build()
