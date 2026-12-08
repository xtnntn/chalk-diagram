# Composition & Sensemaking Guide

Use this guide to turn raw codebases, documentation, or prose descriptions into **original, subject-native diagrams** before writing any SVG coordinates.

---

## 1. Distilling Input Before Sketching

### A. From a Codebase or Technical Docs
Do **not** mirror the folder tree or draw one box per file/class. Instead:
1. Read the entry points (`main`, CLI, server bootstrap, primary API), core domain modules, and README/config manifests.
2. Identify **runtime/data boundaries** (what enters, what transforms or orchestrates, what persists, what leaves).
3. Collapse helper utilities, thin wrappers, and repetitive adapters into **conceptual roles** (e.g., collapse 6 route handlers into one `"API Router"` or `"Connectors"` tier).
4. Highlight the **non-obvious architectural seam** (e.g., async queue, cache invalidation, isolation boundary, plugin registry, reconciliation loop) — that is what makes the diagram worth reading.

### B. From Prose, a Process, or a Concept Description
Do **not** transcribe paragraphs sentence-by-sentence into boxes. Instead:
1. Extract the **single core thesis** (the 3-second takeaway).
2. Separate **primary actors/stages** from illustrative examples or caveats.
3. Ask what **tension, transformation, or loop** drives the mechanism, and let that relationship dictate the geometry.

### Target Information Budget
- **Focal nodes**: Aim for **6–14 primary nodes** (up to ~18 only for inherently dense multi-layer systems).
- **Label length**: **1–5 crisp words** per node title; optional short 2–5 word subtitle. Never embed multi-sentence prose inside nodes.
- **Semantic color axes**: Identify **2–4 conceptual categories** in *this* diagram (e.g., *Control vs. Data vs. Storage*, or *Authoring vs. Runtime vs. Verification*) and bind **3–5 pastel hues** consistently to them.

---

## 2. Structural Topology Vocabulary

Choose the geometry that **physically mirrors the subject's relationships** — or freely hybridize two topologies (e.g., Hub-and-Spoke above a Split Plane, or Pipeline feeding a Cycle).

### 1. Cycle / Feedback Loop
*Use for*: control loops, agent observe-plan-act cycles, state machines, reconciliation, training-evaluation loops.
*Canvas*: Balanced / near-square (`980×880` to `1080×920`).
```text
         ┌───────────┐
      ╭──┤  Stage A  ├──╮
      │  └───────────┘  ▼
┌─────┴───┐  [Core  ┌───┴─────┐
│ Stage D │  State] │ Stage B │
└─────▲───┘         └───┬─────┘
      │  ┌───────────┐  │
      ╰──┤  Stage C  ├──╯
         └───────────┘
```
*Tip*: Use `curved_arrow` for clean circular arcs and place shared state or the central artifact in the middle (`circle_node` or `cylinder`).

### 2. Hub-and-Spoke / Star
*Use for*: orchestrators, API gateways, message brokers, event buses, plugin hosts, shared registries.
*Canvas*: Square or balanced (`1000×860` to `1100×900`).
```text
 [Spoke 1]       [Spoke 2]
      ╲             ╱
       ▼           ▼
       ╭───────────╮
       │ Central   │◀──▶ [Store]
       │   Hub     │
       ╰───────────╯
      ╱             ╲
     ▼               ▼
 [Spoke 3]       [Spoke 4]
```
*Tip*: Make the hub visually unmistakable (`circle_node` or prominent `header_card`) and radiate satellites symmetrically with ample gutter space for edge labels.

### 3. Layered Stack (with Optional Cross-Cutting Rails)
*Use for*: protocol stacks, OS/SDK/platform architectures, frontend-to-storage tiers, abstraction layers.
*Canvas*: Portrait or balanced (`880×960` to `1040×920`).
```text
┌─ Layer 1 ──┬─────────────────────────┐  ┌──────┐
├─ Layer 2 ──┼─────────────────────────┤  │Cross │
├─ Layer 3 ──┼─────────────────────────┤  │ Rail │
└─ Layer 4 ──┴─────────────────────────┘  └──────┘
```
*Tip*: Use `layer_band` for clean full-width tiers; reserve a narrow vertical rail on the right or left for cross-cutting concerns (Auth, Telemetry, Config).

### 4. Split-Plane / Bridge
*Use for*: Client ↔ Server, Compile-time vs. Runtime, Control Plane vs. Data Plane, Local vs. Remote, Untrusted vs. Trusted, Before vs. After.
*Canvas*: Balanced landscape (`1120×720`) for Left/Right split, or portrait (`960×980`) for Top/Bottom split.
```text
   World A (e.g. Control)  ┃  World B (e.g. Data)
   [Node] ──▶ [Node]       ┃  [Node] ──▶ [Node]
              │       ──Bridge──▶  ▲
              └────────────────────┘
                     Boundary Line
```
*Tip*: Use `boundary_line` (horizontal or vertical) to mark the seam explicitly, and label the exact contract/protocol crossing it.

### 5. Staged Flow / Pipeline
*Use for*: ETL, compiler passes, request lifecycles, sequential workflows, build-test-deploy chains.
*Canvas*: Wide (`1220×560` to `1280×660`) for L→R, or tall (`860×1020`) for T→B.
*Tip*: Do **not** default to numbered top `stage_pill` strips unless stage numbers genuinely add clarity. Let flow arrows, spacing, and subtle `zone` groupings carry the reading order.

### 6. Branch / Tree / Fan-out–Fan-in
*Use for*: routers, query planners, decision trees, map-reduce, parallel worker fan-out, taxonomies.
*Canvas*: Portrait (`900×980`) for top-down trees, or balanced (`1140×720`) for left-to-right fan-out.
*Tip*: Use `diamond` for explicit branching predicates and `ortho_arrow` for crisp fork/join buses.

### 7. Matrix / Swimlanes / Trade-off Grid
*Use for*: multi-actor interaction lanes, architectural trade-off matrices, 2D capability comparisons.
*Canvas*: Wide (`1200×680`) for horizontal swimlanes; square (`980×920`) for 2×2 quadrants.
*Tip*: Align column and row coordinates on an explicit grid; use pastel tints sparingly so the contrast pops.

### 8. Macro + Magnified Zoom Inset
*Use for*: high-level system architecture where **one** internal kernel/module also needs micro-level explanation.
*Canvas*: Balanced landscape (`1160×760`).
*Tip*: Only add a zoom inset when two spatial scales are truly essential. Connect the focal module to the inset with `zoom_cone` — and never force `(a)/(b)` badges onto single-scale diagrams.

---

## 3. Editorial Visual Craft & Anti-Boring Playbook

Free composition alone can still produce flat, forgettable "boxes-and-arrows" charts. Apply these **five editorial craft upgrades** to give every original topology immediate publication-grade punch:

1. **White-Interior Restraint (60–70% `#FFFFFF` Ground Inside Cards)**:
   - Avoid painting every box edge-to-edge with medium pastel fills and rainbow-colored borders ("pastel patchwork soup").
   - Place rich artifacts inside crisp `#FFFFFF` `white_card` / `data_table_card` / `bar_chart_card` containers framed with uniform `1.4px #111827` dark charcoal ink. Reserve saturated/luminous accents for **1–2 hero focal moments** so they pop like jewels.
2. **Multi-Silhouette Rhythm (Break Box Fatigue)**:
   - Mix at least **3–4 distinct physical silhouettes** per diagram (e.g., `trapezoid` projections, `cube_row` / `blended_vector` 3D vectors, `token_strip` tile arrays, `cylinder` stores, `diamond` gates, `circle_op` math nodes, `hero_pill` climax badges). Never let plain `node_box` rectangles exceed ~60% of the canvas.
3. **"Show, Don't Tell" Domain Artifacts**:
   - Before writing a 2–3 line sentence inside a box, ask: *Can I draw the mechanism itself?*
     - **ML / AI / Math**: Show a `matrix_heatmap` (attention/similarity matrix), `token_strip` (tokens/patches), `cube_row` / `blended_vector` (weighted semantic fusion), and `math_text` serif equations.
     - **Distributed Systems / Storage / Infra**: Show a `token_strip` (WAL log segments, SSTable key ranges, Bloom filter bit-array, pod replicas), `bar_chart_card` (latency/throughput breakdown), `cylinder` stores, and `boundary_line` plane seams.
     - **Evaluations / Trade-offs / Routing**: Show a `data_table_card` with a warm-cream top-1 row and bold crimson protruding metric, or a `bar_chart_card` with explicit delta callouts.
4. **Two-Tier Connector Hierarchy**:
   - Separate **macro stage handoffs** (short, authoritative slate `block_arrow` chevrons or thick `2.2–2.8px` weighted `curved_arrow` arcs) from **micro signal wires** (`1.3–1.5px #111827`).
   - Avoid long `>350px` perimeter wires snaking around margins; co-locate coupled stages or bridge across scales with `zoom_cone`.
5. **Scholarly Math & Short Zone Headers**:
   - Keep `zone` titles to **2–5 words** (never a 25-character sentence slicing across a dashed top border) — or drop unnecessary outer dashed zones when whitespace and `white_card` alignment already group elements cleanly.
   - Render all math variables/formulas with `.math` / `math_text` (`STIXGeneral` italic + `<tspan baseline-shift>`), never raw ASCII underscores or plain Unicode subscripts (`x₁`, `αⱼ`) in sans-serif.

---

## 4. Spatial Craft & Layout Hygiene

1. **Whitespace First (≥ 28–35% open `#FFFFFF` canvas)**:
   - Keep `24–36px` inner margin inside the `10px` outer border frame.
   - Leave `28–48px` gutters between sibling nodes so arrows and `edge_label` pills breathe freely.
2. **Explicit Coordinate Grid**:
   - Align sibling cards to shared `x`, `y`, or centerline coordinates before adjusting fine offsets.
   - Reserve dedicated horizontal/vertical channels for return paths or cross-cutting connectors so lines never cut across unrelated boxes.
3. **Typography & Bilingual Sizing**:
   - Keep body titles around `13–14.5px` and subtitles `10.5–11.5px`.
   - For Chinese / CJK labels, remember each character is ~`1.8×` wider than a narrow Latin letter — size boxes generously (`≥ 16–20px` horizontal padding on each side).
   - For math symbols, use `.math` / `.math-rm` with SVG `<tspan baseline-shift="sub|super">` — never raw ASCII underscores (`W_O`).
4. **Connector Discipline**:
   - Attach arrows cleanly to box edges (`x`, `x+w`, `y`, `y+h`) or circle perimeters (`cx + r*cos θ`, `cy + r*sin θ`) with a `2–3px` visual gap before arrowheads so markers never bury inside strokes.
   - Always label arrows with `edge_label` (or the `label="..."` parameter on `arrow` / `curved_arrow` / `ortho_arrow`) so text has a crisp white backdrop and never collides with lines.
5. **Contrast Over Hatches**:
   - Always use `hatch_box(...)` (which includes an automatic translucent white scrim) rather than placing text directly on `url(#hatchYellowSoft)`.
