---
name: chalk-diagram
description: "Distill a codebase, technical document, or process description into an original, publication-grade pastel technical diagram compiled from native SVG to lossless vector PDF + high-DPI PNG via rsvg-convert. Combines subject-native free composition with editorial visual craft: white-interior contrast, 3-tier focal hierarchy, multi-silhouette geometry, and Show-Don't-Tell data artifacts."
license: MIT
---

# Chalk Diagram — Original Publication-Grade Pastel Technical Diagrams

Create crisp, airy, editorial diagrams that look **hand-crafted for a top-tier paper or flagship technical explainer** — never dark corporate dashboards, cluttered box-and-line dumps, pastel patchwork grids, or recycled templates.

> **Dual First Principle — Original Topology + Signature Visual Craft.**
> 1. **Composition Is Invented Fresh**: Derive spatial topology, reading direction, canvas aspect ratio, and visual metaphors directly from the subject's own structure. Never copy a layout skeleton.
> 2. **Visual Craft Creates Instant Memorability**: Lock the aesthetic DNA (pure white canvas, `#111827` dark ink outlines, white-interior restraint, 3-tier focal hierarchy, multi-silhouette geometry, and concrete "Show, Don't Tell" data artifacts).

---

## Workflow (Follow Every Time)

### Phase 1 — Distill & Design Your Visual Hook (Before Sketching)
- **If reading a codebase or docs**: Inspect entry points, module boundaries, data/control flows, and configs. Abstract **conceptual roles and contracts** — never mirror raw directory trees or dump every file/class.
- **If given prose, a mechanism, or a workflow**: Extract the driving relationship (loop, trade-off, transformation, boundary, hierarchy) and strip secondary implementation noise.
- Formulate a brief internal **Diagram Plan** before coding:
  1. **3-Second Thesis**: One sentence capturing what the viewer should grasp at a glance.
  2. **1–2 Hero Visual Artifacts ("Show, Don't Tell")**: Decide *what physical/data artifact* makes this subject unforgettable instead of writing sentences inside boxes (e.g., a `matrix_heatmap` of attention/dependencies, a `blended_vector` or `cube_row` showing feature/shard composition, a `token_strip` of patches/log entries/bits, a `bar_chart_card` or `data_table_card` with a crimson focal readout, a `cylinder` state store, or a `trapezoid` projection funnel).
  3. **Focal Budget**: Target **6–14 primary nodes** (up to ~18 only for dense systems). Keep titles to **1–4 crisp words** (+ optional ≤6-word subtitle); never pack explanatory paragraphs into boxes.
  4. **Semantic Color Axes**: Pick **3–5 pastel hues** bound consistently to conceptual roles in *this* diagram, while keeping **60–70% of card interiors pure `#FFFFFF` white**.

### Phase 2 — Invent Structural Topology & Canvas
Choose (or hybridize) the geometry that physically mirrors the subject's relationships — read `references/composition_guide.md` for spatial blueprints and craft rules:

- **Cycle / Feedback Loop** → balanced canvas (`~980×880`), `curved_arrow` arcs around a central state/artifact.
- **Hub-and-Spoke / Star** → square/balanced canvas (`~1040×900`), central `circle_node` or `white_card` radiating to satellites.
- **Layered Stack** → portrait/tall canvas (`~900×980`), full-width `layer_band` tiers + optional vertical cross-cutting rail.
- **Split-Plane / Bridge** → two opposing halves separated by a horizontal or vertical `boundary_line`.
- **Staged Flow / Pipeline** → wide (`~1220×680`) or tall (`~860×1020`) progression with fat `block_arrow` stage handoffs.
- **Branch / Tree / Fan-out–Fan-in** → `diamond` decisions + `ortho_arrow` fork/join channels.
- **Matrix / Swimlanes** → explicit row × column grid or visual comparison matrix.
- **Macro + Zoom Inset** → *only* when two spatial scales are truly essential; connect with `zoom_cone`.

**Anti-Anchoring Rules**:
- **Do NOT read `examples/*.py` to copy a layout skeleton** — `examples/` is a human-facing gallery, not a template library.
- **Never** force `(a)/(b)` dashed sub-panels, 4-column `stage_pill` strips, or speech bubbles onto unrelated subjects.

### Phase 3 — Compose with Editorial Pastel Craft (`chalk_diagram`)

Always obey these **6 Visual Craft Invariants** (single source of truth: `design_tokens.json`):

1. **White-Interior Restraint & Crisp Ink Discipline**:
   - Pure `#FFFFFF` canvas with a `1.5px #111827` outer border (`svg_header`) and **≥ 30% open white space**.
   - Keep container/card interiors (`white_card`, `data_table_card`, `bar_chart_card`) **pure `#FFFFFF`** so pastel actors, heatmaps, 3D vectors, and crimson metrics pop like jewels.
   - Use **uniform `#111827` dark charcoal ink strokes (`1.3–1.5px`)** on primary structural shapes. Reserve colored strokes strictly for focal emphasis (active crimson path, focal highlight) — never paint borders in 6 competing dark hues.
2. **3-Tier Visual Hierarchy (Clear 0.5-Second Landing Point)**:
   - **Tier 1 (Hero Anchors — 1–2 per figure)**: Highest visual richness (`matrix_heatmap`, `blended_vector`, luminous `hero_pill` climax, or bold crimson readout). Reserve `hero_pill` strictly for 1–3 final outputs / focal takeaways — never on ordinary boxes.
   - **Tier 2 (Structural Operators)**: Directional silhouettes (`trapezoid`, `cylinder`, `diamond`, `circle_op`, `white_card`, `header_card`) carrying the transformation.
   - **Tier 3 (Quiet Context)**: Restrained dashed `zone` frames (short crisp titles, never 25-word sentences slicing a border), thin `#111827` wiring, and muted annotations.
3. **Break Box Fatigue (Multi-Silhouette Rule)**:
   - Combine at least **3–4 distinct geometric silhouettes** per diagram; never let plain rounded rectangles (`node_box`) exceed ~60% of visual elements.
4. **"Show, Don't Tell" Visual Encoding**:
   - Replace prose explanations inside boxes with tactile visual objects: `token_strip` (tokens, patches, log entries, bits), `cube_row` / `blended_vector` (3D feature vectors, weighted mixtures, shard splits), `matrix_heatmap` (attention, similarity, dependency, latency grids), `bar_chart_card` / `data_table_card` (rankings, weights, comparisons).
   - Empirical visuals (heatmaps, metrics) must reflect **real measured or explicitly illustrative domain-grounded values** (label clearly when illustrative).
5. **Two-Tier Connector Hierarchy**:
   - Use fat slate `block_arrow` (or bold `2.2–2.8px` weighted `curved_arrow` arcs) for **macro stage handoffs**, and crisp `1.3–1.5px` lines for **fine signal links**.
   - Avoid long snaking perimeter wires (`>350px`) by placing coupled components close together or using `zoom_cone` / clean visual references.
6. **Scholarly Typography & Math Rhythm**:
   - Pair warm rounded `.ui` labels (size CJK boxes generously: ~`1.8×` ASCII width) with authoritative `.math` / `.math-rm` (`STIXGeneral` serif italic via `math_text` or `<tspan baseline-shift="sub|super">`).
   - **Never** use raw ASCII underscores (`W_O`, `d_k`) or ugly plain Unicode subscripts (`x₁`, `αⱼ`) inside `.ui` sans-serif when `.math` serif `<tspan>` is cleaner.

Full primitive signatures are in `references/primitives_reference.md`.

### Phase 4 — Compile & Mandatory Visual QA
1. Write a clean Python script importing `chalk_diagram` (add the skill directory to `sys.path` if not installed) and compile via `render_svg(svg, out_dir, stem)` to emit `.svg`, lossless `.pdf`, and high-DPI `.png` (`rsvg-convert`).
2. **Visually inspect the rendered PNG before finishing**, verifying:
   - **0.5-Second Pop Test**: Does the eye immediately land on 1–2 unmistakable visual highlights (heatmap, blended vector, hero pill, crimson readout) against crisp white breathing room? Or does it look like uniform pastel boxes?
   - **Silhouette & Prose Check**: Are ≥3–4 distinct shapes used, with short crisp labels and zero paragraph-stuffed boxes?
   - **Zero Layout Defects**: Zero text clipping/overflow (especially CJK), zero arrows slicing through text or boxes, crisp contrast over hatch scrims (`hatch_box`), zero raw ASCII/Unicode math glitches, and balanced margins.
   - **Originality Check**: Does the spatial geometry uniquely express *this* subject rather than a recycled pipeline?
3. If the first render feels flat, boxy, or text-heavy, elevate its visual artifacts and contrast — then re-render and re-inspect until publication-grade.
