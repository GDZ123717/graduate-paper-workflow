# Graduate Paper Workflow

`graduate-paper-workflow` 是研究生准备期刊或会议论文时在 Codex 里的统一入口。你描述眼下要做的事，Codex 判断任务属于哪个环节，再用对应的已安装 Skill 处理。例如，想判断选题能否做成，就用 `idea-evaluator` 做可行性分析。已有完整稿件要检查，就用 `pre-submission-reviewer` 给出修改清单。

你可以从选题、查文献、读论文、搭结构、写作、制图、统计检查、投稿前检查或返修开始。单环节任务使用一个主 Skill。需要统筹多个阶段、规划完整研究流程或显式调用 ARS 时，另装 [ARS Codex 插件](https://github.com/Imbad0202/academic-research-skills-codex)。

## 怎么用

按下文安装入口和当前任务所需的 Skill。在 Codex 中输入 `$graduate-paper-workflow`，说明手头有哪些材料、这次要做什么、希望拿到什么结果，并提供相关文件。

### 例 1：判断选题值不值得做

提供初步选题、拟用方法和现有条件，例如已有数据、算力和时间。

```text
$graduate-paper-workflow
请评估附件中的选题和初步方案。结合我提供的数据、算力和时间条件，
指出最可能影响论文成立的风险，并给出一个能检验核心假设的最小实验。
```

对应 [idea-evaluator](skills/idea-evaluator)。你会得到一份可行性评估、主要风险和优先验证的实验。

### 例 2：把一篇论文读成精读卡

提供一篇论文的 PDF。

```text
$graduate-paper-workflow
请精读我上传的论文，整理成一张精读卡。概括研究问题、方法的关键步骤和论文的局限。
逐条写出主要结论及其对应的实验，并标明原文页码、图号或表号。
```

对应 [nature-paper-card](skills/nature-paper-card)。你会得到一张能回到原文核对的精读卡。

### 例 3：整理投稿前的修改清单

提供论文稿件和目标期刊或会议的作者指南。

```text
$graduate-paper-workflow
请对照我提供的稿件和目标刊会作者指南做一次投稿前检查。
检查论文结构、论证、语言、图表和格式。按严重程度列出每个问题、所在位置和修改建议。
```

对应 [pre-submission-reviewer](skills/pre-submission-reviewer)。你会得到一份按严重程度排序的投稿前修改清单。

## 安装

下载或克隆本仓库。选择项目目录下的 `.agents/skills/`，或用户目录下的 `~/.agents/skills/`，作为安装位置。

1. 创建 `graduate-paper-workflow/`，把仓库根目录的 `SKILL.md` 和 `agents/` 放进去。
2. 把仓库 [`skills/`](skills) 里的所需目录直接放在 `graduate-paper-workflow/` 旁边。完整安装工作流配套的 22 个 Skill 时，复制下文工作流配套表中的所有目录。也可以一并安装仓库提供的独立科研绘图 Skill。
3. 打开 Codex，输入 `$graduate-paper-workflow`，并描述论文任务。

例如，安装主 Skill 和投稿前检查后，目录如下。

```text
.agents/skills/
├── graduate-paper-workflow/
│   ├── SKILL.md
│   └── agents/
└── pre-submission-reviewer/
    ├── SKILL.md
    └── references/
```

## 工作流配套 Skill

| 论文环节 | Skill |
| --- | --- |
| 选题与可行性 | [idea-evaluator](skills/idea-evaluator) |
| 文献检索和综述 | [nature-academic-search](skills/nature-academic-search)、[deep-research](skills/deep-research) |
| 论文精读和双语阅读 | [nature-paper-card](skills/nature-paper-card)、[nature-paper-xray](skills/nature-paper-xray)、[nature-reader](skills/nature-reader) |
| 论文结构 | [tech-paper-template](skills/tech-paper-template)、[benchmark-paper-template](skills/benchmark-paper-template) |
| 写作和润色 | [paper-writer](skills/paper-writer)、[intro-drafter](skills/intro-drafter)、[nature-writing](skills/nature-writing)、[nature-polishing](skills/nature-polishing)、[anti-defensive-writing](skills/anti-defensive-writing) |
| 架构图、数据图和图表设计 | [drawio-academic-skills](skills/drawio-academic-skills)、[drawio](skills/drawio)、[nature-figure](skills/nature-figure)、[figure-designer](skills/figure-designer) |
| 统计报告 | [nature-statistics](skills/nature-statistics) |
| 投稿前检查和模拟审稿 | [pre-submission-reviewer](skills/pre-submission-reviewer)、[nature-reviewer](skills/nature-reviewer) |
| 返修和论文汇报 | [nature-response](skills/nature-response)、[nature-paper2ppt](skills/nature-paper2ppt) |

学术 Draw.io 制图需要并排安装 `drawio-academic-skills` 和 `drawio`，并准备 Node.js 20+。首次使用时，在已安装的 `drawio` 目录运行 `npm install --prefix scripts --no-save js-yaml@4`。数据图按选用的后端准备 Python 或 R。文献检索的数据源和可选 MCP 配置见 [nature-academic-search](skills/nature-academic-search/README.md)。

各任务的主 Skill 和备选见 [流程规则](SKILL.md#capability-map)。

## 独立 Skill：scientific-figure-reference-generator

这是仓库附带的独立科研绘图 Skill。常规科研绘图直接使用 `$graduate-paper-workflow`即可，由工作流根据图的类型选择 `drawio-academic-skills` 或 `nature-figure` 等绘图 Skill。

当你在阅读论文时发现一张心仪的框架图、模型架构图、技术路线图、机制图或实验流程图，希望借鉴它的布局、配色和视觉风格来表达自己的研究方法时，可以单独调用 `$scientific-figure-reference-generator`，上传参考图和自己的论文方法描述就能得到和参考图同样风格的科研图

安装时将 `scientific-figure-reference-generator`、`drawio-academic-skills` 和 `drawio` 三个目录放在同一技能目录中。

```text
$scientific-figure-reference-generator
请根据我提供的方法章节绘制论文的方法框架图，并参考附件例图的配色和布局。
保留原有模块名称、公式和信息流方向，采用横向布局，输出可编辑的 Draw.io 文件和 SVG。
```

它先把科学内容整理为模块、层级、精确标签和连接关系，再在同一任务中调用 `drawio-academic-skills` 完成离线绘图、导出和检查。参考图提供视觉风格，科学内容以自己的论文描述为准。

默认在 `scientific_figure_output/` 中交付四个文件。

- `diagram_spec.md`：科学结构和布局说明。
- `drawio_handoff.md`：用于执行学术绘图的详细指令。
- `figure.drawio`：模块、文字和箭头可独立编辑的图。
- `figure.svg`：适合论文排版的独立矢量图。

完整的调用提示词见 [CALL_PROMPT_CN.md](skills/scientific-figure-reference-generator/CALL_PROMPT_CN.md)，详细说明见 [README_CN.md](skills/scientific-figure-reference-generator/README_CN.md)。

## 来源与许可

- 选题、论文结构、写作和投稿检查中的 8 个 Skill 源于 HKUSTDial 的 Supervisor Skills（Yuyu Luo 和贡献者）。仓库收录了本地调整版，按上游 CC BY-NC-SA 4.0 分发。[上游](https://github.com/HKUSTDial/Supervisor-Skills) · [许可文本](licenses/supervisor-skills.txt)
- Nature 系列 Skill 保留本地版本。来源包括 Yuan1z0825 的 Nature Skills（Apache 2.0）及 dragonadam 的 Nature Skills 分支（MIT）。绘图图例链接到上游公开图库，第三方示例集中见来源说明。[Apache 2.0](licenses/nature-skills-apache.txt) · [MIT](licenses/nature-skills-mit.txt) · [第三方示例说明](skills/nature-figure/assets/figures4papers/THIRD_PARTY_NOTICES.md)
- `drawio` 和 `drawio-academic-skills` 源于 bahayonghang 的 Draw.io Skills（MIT）。本仓库以 JSON 保存图形目录，`drawio` 内的第三方组件附有各自的许可。[上游](https://github.com/bahayonghang/drawio-skills) · [许可文本](licenses/drawio-skills.txt)
