# chalk-diagram

English | [简体中文](README.zh-CN.md)

[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-111827)](https://agentskills.io/specification)
[![Python](https://img.shields.io/badge/Python-stdlib%20only-2563eb)](#quickstart)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Turn your codebase, paper, or system idea into crisp, hand-crafted pastel diagrams — compiled straight to editable **SVG**, lossless **PDF** (for LaTeX papers), and high-DPI **PNG** (for READMEs & slides).

![Transformer Architecture rendered with chalk-diagram](examples/example_transformer_architecture.png)

```bash
# Install as an Agent Skill (works with any Agent Skills-compatible client)
npx skills add xtnntn/chalk-diagram -g
```

---

## More Examples — Same Clean Look, Different Layouts

`chalk-diagram` is **not** a rigid template pack. Your AI agent reads your project or description, picks the layout that fits the idea best, and draws it in the same airy pastel style.

### Agent & Software Workflow
![Horizontal Workflow Pipeline Example](examples/example_workflow_pipeline.png)

### System Architecture & Trade-off Comparison
![RAG Architecture & Comparison Example](examples/example_rag_comparison.png)

---

## Why `chalk-diagram`?

AI models understand complex architectures well, yet the diagrams they generate often look like cluttered flowcharts or dark corporate dashboards that don't belong in a paper or flagship README.

- **Looks hand-drawn, not AI-generated**: pure white card interiors, crisp dark outlines, soft pastel accents, and rounded Latin + CJK typography — styled like carefully crafted PowerPoint / Visio paper figures.
- **Shows real structure instead of walls of text**: includes heatmaps, 3D feature vectors, ranked probability tables, token strips, and clean callouts out of the box.
- **Ready for papers & GitHub**: every run produces an editable `.svg`, a lossless vector `.pdf` for LaTeX, and a razor-sharp high-DPI `.png`.
- **Zero Python dependencies**: pure Python standard library + `rsvg-convert`.

---

## Quickstart

### 1. Install `rsvg-convert` (once)
```bash
brew install librsvg                  # macOS
# or: sudo apt install librsvg2-bin   # Ubuntu / Debian
```

### 2. Install as an Agent Skill
```bash
# Global install
npx skills add xtnntn/chalk-diagram -g

# Or project-only install
npx skills add xtnntn/chalk-diagram
```

Then just ask your agent naturally:
- *"Read this repository and draw an architecture diagram with `chalk-diagram`."*
- *"Use `chalk-diagram` to draw a clear diagram explaining how self-attention works."*

### 3. Or Run the Examples Locally
```bash
python3 examples/example_transformer_architecture.py
python3 examples/example_workflow_pipeline.py
python3 examples/example_rag_comparison.py
```

---

## How It Works Under the Hood

Rather than being a single prompt, `chalk-diagram` combines four layers so models produce consistent, publication-grade visuals without falling into repetitive templates:

1. **4-Step Agent Workflow (`SKILL.md` + `references/`)**: guides the agent to distill the codebase or prose first, choose a natural layout (cycle, hub-and-spoke, layered stack, split-plane, pipeline, branch, matrix, or macro+zoom), draw with native SVG, and visually inspect the rendered PNG before finishing.
2. **Design Tokens (`design_tokens.json`)**: locks the visual rules — white interiors, `#111827` ink strokes, 3–5 pastel hues per figure, Latin + CJK rounded fonts, and `STIXGeneral` math typography.
3. **Python SVG Component Library (`chalk_diagram/`)**: ~50 ready-to-use vector primitives with zero third-party Python dependencies.
4. **Native Vector Compiler (`rsvg-convert`)**: compiles SVG directly to crisp vector PDF and high-DPI PNG.

<details>
<summary><strong>Palette & Python Component Reference</strong></summary>

### Pastel Palette (`design_tokens.json`)

| Role | Hex | Typical Use |
|---|---|---|
| Ink & Outlines | `#111827` | Crisp borders, arrows, outer canvas frame |
| Dashed Zone | `#9CA3AF` | Subtle grouping regions (`zone`) |
| Butter Yellow | `#FCE8A6` | Inputs, entry points, focal specs |
| Sky Blue | `#C6DCFA` | Engines, runtimes, data stores |
| Soft Mint / Sage | `#9AD5C5` / `#A8DF96` | Clean outputs, healthy states, main paths |
| Soft Lavender | `#A799CE` | Control, routing, orchestration, gates |
| Soft Peach | `#F9C89B` | Active transforms, bottlenecks, key operators |
| Warm Gray | `#EFEFEF` | Neutral containers, glue layers |
| Cream + Crimson | `#FEF5E7` + `#991B1B` | Key callouts, winning rows, warnings, exclusions |
| Purple Accent | `#4C1D95` | Plane boundaries (`boundary_line`) & zoom cones (`zoom_cone`) |

### Python Components (`chalk_diagram`)
- **Data & Focal Artifacts**: `white_card`, `hero_pill`, `matrix_heatmap`, `blended_vector`, `token_strip`, `bar_chart_card`, `data_table_card`, `step_badge`, `math_text`
- **General Shapes**: `node_box`, `hatch_box`, `circle_node`, `cylinder`, `doc_card`, `diamond`, `pill`, `header_card`, `layer_band`, `zone`, `callout`, `title_bar`
- **Connectors & Boundaries**: `block_arrow`, `arrow`, `curved_arrow`, `ortho_arrow`, `edge_label`, `boundary_line`, `zoom_cone`
- **Optional Specialized Shapes** (`chalk_diagram.motifs`): `speech_bubble`, `cube_row`, `trapezoid`, `circle_op`, `mini_grid`, `circle_badge`, `stage_pill`, `isolation_wall`

</details>

## Repository Structure

```text
chalk-diagram/
├── README.md
├── README.zh-CN.md
├── LICENSE
├── SKILL.md                             # Agent skill workflow & visual quality rules
├── design_tokens.json                   # Palette, strokes, typography & spacing rules
├── references/
│   ├── composition_guide.md             # Distillation tips & layout patterns
│   └── primitives_reference.md          # Compact Python API reference
├── chalk_diagram/
│   ├── __init__.py
│   ├── primitives.py                    # Core shapes, data visuals, connectors & renderer
│   └── motifs.py                        # Optional domain shapes (tensors, speech bubbles, etc.)
└── examples/
    ├── example_transformer_architecture.{py,svg,pdf,png}
    ├── example_workflow_pipeline.{py,svg,pdf,png}
    └── example_rag_comparison.{py,svg,pdf,png}
```

## License

[MIT](LICENSE)
