# chalk-diagram

[English](README.md) | 简体中文

[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-111827)](https://agentskills.io/specification)
[![Python](https://img.shields.io/badge/Python-stdlib%20only-2563eb)](#快速开始)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

让 AI 把你的代码仓库、论文机制或系统思路，直接画成**清爽耐看的手绘粉彩技术架构图**——一键输出可编辑 **SVG**、无损 **PDF**（直插 LaTeX 论文）和高清 **PNG**（直贴 README 与幻灯片）。

![使用 chalk-diagram 生成的 Transformer 架构图](examples/example_transformer_architecture.png)

```bash
# 一键安装为 Agent Skill（兼容任意支持 Agent Skills 规范的客户端）
npx skills add xtnntn/chalk-diagram -g
```

---

## 更多效果展示——同一套风格，完全不同的版式

`chalk-diagram` **不是**死板的固定模板库。AI 会先读懂你的项目代码或流程说明，按内容本身决定最自然的版面结构，同时保持统一清爽的手绘粉彩质感。

### 多阶段工作流 / Agent 流程
![横向多阶段工作流图示例](examples/example_workflow_pipeline.png)

### 系统架构与方案对比
![RAG 混合检索架构与记忆权衡对比示例](examples/example_rag_comparison.png)

---

## 为什么要做 `chalk-diagram`？

现在的 AI 已经能很好地理解复杂技术架构，但直接让它画架构图时，结果往往像杂乱的流程图或笨重的深色看板，很难直接放进科研论文和高质量开源文档。

- **像人用心画出来的，不像 AI 拼凑的**：大量纯白留白、利落深炭墨描边、低饱和粉彩点缀与中英圆体混排，接近顶会论文 / PowerPoint / Visio 的手工质感。
- **用实物讲机理，不靠方框塞文字**：内置热力图矩阵、3D 向量与按比例融合条、悬浮概率表、Token 序列条等常用组件，一眼就能看出重点。
- **论文与开源文档一步到位**：每次运行同时输出 `.svg`（原生矢量源码）、`.pdf`（LaTeX 无损插图）与高清 `.png`。
- **零 Python 第三方依赖**：纯 Python 标准库 + `rsvg-convert`，开箱即用。

---

## 快速开始

### 1. 安装 `rsvg-convert`（仅需一次）
```bash
brew install librsvg                  # macOS
# 或：sudo apt install librsvg2-bin   # Ubuntu / Debian
```

### 2. 安装为 Agent Skill
```bash
# 全局安装
npx skills add xtnntn/chalk-diagram -g

# 或仅安装到当前项目工作空间
npx skills add xtnntn/chalk-diagram
```

安装后直接对 AI 自然表达即可：
- “用 `chalk-diagram` 读一下当前项目，帮我画一张系统架构图。”
- “用 `chalk-diagram` 画一张自注意力机制的原理讲解图。”

### 3. 本地直接运行示例脚本
```bash
python3 examples/example_transformer_architecture.py
python3 examples/example_workflow_pipeline.py
python3 examples/example_rag_comparison.py
```

---

## 实现原理（面向开发者）

`chalk-diagram` 不是简单的 Prompt 集合，而是将四层能力组合在一起，确保模型既不套死模板，又能稳定产出出版级质感：

1. **四阶段创作规范（`SKILL.md` + `references/`）**：引导 Agent 先提炼项目/文本的核心角色与主次，按内容自然选定构图方式（循环、星型、分层、双平面、流水线、分支、矩阵或局部放大），再用原生 SVG 绘图，并强制目视核验渲染后的 PNG 直到零重叠。
2. **统一视觉规范（`design_tokens.json`）**：沉淀纯白内底克制、统一 `#111827` 描边、每图 3–5 组语义粉彩、中英圆体与 `STIXGeneral` 数学公式排版等视觉标准。
3. **Python 矢量绘图组件库（`chalk_diagram/`）**：提供约 50 个开箱即用的矢量组件，零第三方 Python 依赖。
4. **原生矢量编译（`rsvg-convert`）**：直接从 SVG 编译出无损 PDF 与高清 PNG。

<details>
<summary><strong>展开查看：配色规范与 Python 组件清单</strong></summary>

### 粉彩色板（`design_tokens.json`）

| 视觉角色 | 色值 | 常见用途 |
|---|---|---|
| 主墨色描边 | `#111827` | 图形外框、箭头、画布边框 |
| 柔和虚线区 | `#9CA3AF` | 逻辑分组区域（`zone`） |
| 奶油黄 | `#FCE8A6` | 输入、入口、核心规格/概念 |
| 天空蓝 | `#C6DCFA` | 执行引擎、运行时、数据存储 |
| 薄荷绿 / 鼠尾草绿 | `#9AD5C5` / `#A8DF96` | 干净产出、收敛状态、主成功路径 |
| 柔薰衣草紫 | `#A799CE` | 控制层、编排、路由、策略关卡 |
| 柔和桃色 | `#F9C89B` | 高关注算子、核心变换、瓶颈/候选 |
| 暖灰 | `#EFEFEF` | 中性基础设施、结构粘合层 |
| 暖米底 + 深红 | `#FEF5E7` + `#991B1B` | 核心结论、高亮首行、警示与剔除项 |
| 紫色边界/放大 | `#4C1D95` | 平面边界线（`boundary_line`）与放大锥（`zoom_cone`） |

### Python 绘图组件（`chalk_diagram`）
- **数据与视觉焦点组件**：`white_card`、`hero_pill`、`matrix_heatmap`、`blended_vector`、`token_strip`、`bar_chart_card`、`data_table_card`、`step_badge`、`math_text`
- **通用图形**：`node_box`、`hatch_box`、`circle_node`、`cylinder`、`doc_card`、`diamond`、`pill`、`header_card`、`layer_band`、`zone`、`callout`、`title_bar`
- **连线与边界**：`block_arrow`、`arrow`、`curved_arrow`、`ortho_arrow`、`edge_label`、`boundary_line`、`zoom_cone`
- **可选领域图元（`chalk_diagram.motifs`）**：`speech_bubble`、`cube_row`、`trapezoid`、`circle_op`、`mini_grid`、`circle_badge`、`stage_pill`、`isolation_wall`

</details>

## 仓库结构

```text
chalk-diagram/
├── README.md                            # 英文文档
├── README.zh-CN.md                      # 中文文档
├── LICENSE                              # MIT 许可证
├── SKILL.md                             # Agent Skill 工作流与视觉质量准则
├── design_tokens.json                   # 色板、描边、字体与留白规范
├── references/
│   ├── composition_guide.md             # 内容提炼启发式与构图模式参考
│   └── primitives_reference.md          # Python 组件速查表
├── chalk_diagram/
│   ├── __init__.py
│   ├── primitives.py                    # 核心图形、数据可视化组件、连线与渲染器
│   └── motifs.py                        # 可选领域图元（3D 向量块、梯形、气泡等）
└── examples/
    ├── example_transformer_architecture.{py,svg,pdf,png}
    ├── example_workflow_pipeline.{py,svg,pdf,png}
    └── example_rag_comparison.{py,svg,pdf,png}
```

## License

[MIT](LICENSE)
