# chalk-diagram

> **Hand-Crafted Pastel Technical Diagram Kit & Agent Skill** — distill codebases, technical documents, or process descriptions into original, airy PowerPoint/Visio-style diagrams rendered from native vector SVG → lossless PDF & high-DPI PNG via `rsvg-convert`.

> **Core Philosophy — Visual Language Is Invariant; Composition Is Invented Fresh.**
> Lock the pastel visual grammar (pure white canvas, crisp dark ink frame & strokes, low-saturation flat pastel palette, rounded Latin+CJK typography, generous whitespace), while deriving topology, direction, aspect ratio, and visual metaphors directly from each subject's intrinsic structure.

---

## Visual Gallery (Cohesive Style Across Distinct Topologies)

> Note for Agent users: `examples/` is a human-facing visual showcase — not a fixed template menu. When invoked as a skill, `chalk-diagram` invents layout topology fresh for each subject using the domain-agnostic primitives in `chalk_diagram/` and guidance in `references/`.

### 1. Horizontal Multi-Stage Pipeline (`examples/example_workflow_pipeline.py`)
![Horizontal Workflow Pipeline Example](examples/example_workflow_pipeline.png)

### 2. Dual-Tower Neural Architecture + Zoom Inset (`examples/example_transformer_architecture.py`)
![Transformer Architecture Example](examples/example_transformer_architecture.png)

### 3. Hybrid Retrieval Architecture & Trade-offs (`examples/example_rag_comparison.py`)
![RAG Architecture & Comparison Example](examples/example_rag_comparison.png)

---

## Visual Design Grammar (`design_tokens.json`)

Use **3–5 pastel hues per diagram** and bind each hue consistently to one semantic axis of your subject (plane, actor, lifecycle state, or abstraction tier):

| Visual Token | Hex | Domain-Agnostic Role |
|---|---|---|
| Primary Ink & Outlines | `#111827` (`1.2–1.6px`) | Crisp borders for shapes, connectors, and the outer canvas frame |
| Soft Dashed Zone | `#9CA3AF` (`6,4`) | Logical grouping regions (`zone`) |
| Butter Yellow | `#FCE8A6` | Primary inputs, entry points, focal specs or concepts |
| Sky Blue | `#C6DCFA` | Active runtime, execution engines, data stores, technical processing |
| Soft Mint / Sage | `#9AD5C5` / `#A8DF96` | Verified outputs, healthy/converged states, target outcomes |
| Soft Lavender | `#A799CE` | Control, orchestration, routing, policy/gate layers, static schemas |
| Soft Peach | `#F9C89B` | High-attention operators, active transforms, bottlenecks, alternatives |
| Warm Gray | `#EFEFEF` | Neutral infrastructure, structural glue, secondary context |
| Warm Cream + Crimson | `#FEF5E7` + `#991B1B` | Callouts, key insights, warnings, exclusions, retry/error paths |
| Diagonal Hatch | `hatch_box(...)` | Masked, optional, external/untrusted, or deprecated items (auto white scrim) |
| Boundary / Zoom Accent | `#4C1D95` (`7,5` / `6,4`) | Control/data plane seams (`boundary_line`) or dual-scale zoom cones (`zoom_cone`) |

**Typography**
- Labels (`.ui`): `"Comic Sans MS", "Chalkboard SE", "Arial Rounded MT Bold", "Hiragino Maru Gothic ProN", "PingFang SC", "Noto Sans CJK SC", sans-serif`
- Math (`.math` / `.math-rm`): `"STIXGeneral", "Times New Roman", Georgia, serif` with SVG `<tspan baseline-shift="sub|super">` subscripts/superscripts (never raw ASCII underscores).

---

## Universal Primitives (`chalk_diagram`)

- **Visual-Craft & Data Artifacts ("Show, Don't Tell")**: `white_card`, `hero_pill`, `matrix_heatmap`, `blended_vector`, `token_strip`, `bar_chart_card`, `data_table_card`, `step_badge`, `math_text`
- **Layout-Agnostic Shapes**: `node_box`, `hatch_box`, `circle_node`, `cylinder`, `doc_card`, `diamond`, `pill`, `header_card`, `layer_band`, `zone`, `callout`, `title_bar`
- **Connectors & Boundaries**: `block_arrow`, `arrow`, `curved_arrow`, `ortho_arrow`, `edge_label`, `boundary_line`, `zoom_cone`
- **Optional Domain Motifs** (`chalk_diagram.motifs`, re-exported for convenience): `speech_bubble`, `cube_row`, `trapezoid`, `circle_op`, `mini_grid`, `circle_badge`, `stage_pill`, `isolation_wall`

---

## Quickstart

### Prerequisites
- Python 3.9+ (standard library only — zero Python package dependencies)
- `librsvg` (`rsvg-convert`) for native vector PDF + high-DPI PNG compilation:
  ```bash
  brew install librsvg                  # macOS
  # or: sudo apt install librsvg2-bin   # Ubuntu/Debian
  ```

### Run Showcase Examples
```bash
python3 examples/example_workflow_pipeline.py
python3 examples/example_transformer_architecture.py
python3 examples/example_rag_comparison.py
```
Each script outputs `.svg` (editable native vector source), `.pdf` (lossless vector PDF for LaTeX/papers), and `.png` (high-DPI crisp image for READMEs/slides).

### Use as an Agent Skill
Install with the open `skills` CLI:
```bash
npx skills add xtnntn/chalk-diagram -g
```
Or clone/symlink into your agent's skills directory (e.g., `~/.agents/skills/chalk-diagram`).

---

## Repository Structure

```text
chalk-diagram/
├── README.md
├── SKILL.md                             # 4-phase workflow, aesthetic invariants & anti-anchoring rules
├── design_tokens.json                   # Single source of truth for palette, strokes, typography & ratios
├── references/
│   ├── composition_guide.md             # Sensemaking (codebase/prose) & 8 structural topology blueprints
│   └── primitives_reference.md          # Compact API reference for universal shapes & connectors
├── chalk_diagram/
│   ├── __init__.py
│   ├── primitives.py                    # Core tokens, layout-agnostic shapes, connectors & rsvg renderer
│   └── motifs.py                        # Optional domain-specific shapes (ML tensors, speech bubbles, etc.)
└── examples/
    ├── example_workflow_pipeline.{py,svg,pdf,png}
    ├── example_transformer_architecture.{py,svg,pdf,png}
    └── example_rag_comparison.{py,svg,pdf,png}
```
