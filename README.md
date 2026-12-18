# Graduate Paper Workflow

`graduate-paper-workflow` 是研究生准备期刊或会议论文时在 Codex 里的统一入口。你描述眼下要做的事，Codex 判断任务属于哪个环节，再用对应的已安装 Skill 处理。例如，想判断选题能否做成，就用 `idea-evaluator` 做可行性分析。已有完整稿件要检查，就用 `pre-submission-reviewer` 给出修改清单。

你可以从选题、查文献、读论文、搭结构、写作、制图、统计检查、投稿前检查、返修或制作汇报 PPT 开始。单环节任务使用一个主 Skill。需要统筹多个阶段、规划完整研究流程或显式调用 ARS 时，另装 [ARS Codex 插件](https://github.com/Imbad0202/academic-research-skills-codex)。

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

### 例 4｜做组会汇报或修改现有 PPT

```text
$graduate-paper-workflow
把附件中的论文 PDF 做成 10 页中文组会 PPT。结果页标明原文图号，每页写讲稿备注。
```

工作流会选择 [nature-paper2ppt](skills/nature-paper2ppt)，按论文的研究问题、方法和证据组织汇报。

```text
$graduate-paper-workflow
请在 PowerPoint 里修改附件第 3 页。放大左侧图片，让右侧说明与图片顶端对齐，保留原文和页序。
```

工作流会选择改编版 [ppt-master](skills/ppt-master)。从提纲新建 PPT、填充现有 PPTX 模板和修改已有幻灯片也走这条流程。配置 PowerPoint MCP 后，可以在桌面版 PowerPoint 里看到对象逐步加入或更新，保存后继续编辑原生文本框、形状和图表。

### 例 5｜判断是否需要补充实验

```text
$graduate-paper-workflow
请先读论文的核心主张和已有结果，再判断拟加的实验能提供什么新证据。
结合近三年本领域代表性论文中类似实验的用途，说明省略它会影响哪条结论。先给判断，暂停运行实验。
```

[实验设计与必要性评估](skills/research-experiments/references/experiment-design.md)用于区分探索和验证。验证阶段先核对现有证据能否支持核心结论，再决定是否需要追加实验。

## 安装

支持 Agent Skills（`SKILL.md`）的 Agent 可以按自身的 Skill 安装规则使用本仓库，例如 Codex、Claude Code 等。各 Agent 的安装目录及调用方式由其运行环境决定。

### 方法一：让 Agent 帮你安装（推荐）

下面的提示词可直接发送给你正在使用的 Agent。

```text
请从 https://github.com/GDZ123717/graduate-paper-workflow 下载并安装论文工作流。
先确认你当前运行环境是否支持 Agent Skills（SKILL.md），
并确定实际技能安装目录及调用方式，优先选择用户级安装，使其在多个论文项目中可用。
将仓库根目录的 SKILL.md 和 agents/ 放入 graduate-paper-workflow/，
再将仓库 skills/ 中的 26 个工作流配套 Skill 完整复制到同一级目录。
scientific-figure-reference-generator 是独立绘图 Skill，可一并安装并单独调用。
保留每个 Skill 的脚本、参考资料及其他资源，并确保相对路径和依赖关系有效。
如果已经安装了同名 Skill，请保留现有版本并告诉我如何更新。
安装完成后，检查主 Skill 及配套 Skill 是否可被当前 Agent 识别，
告诉我实际安装路径、调用方式及尚需配置的依赖。
如果当前 Agent 不支持 Skill 安装，请说明可用的替代使用方式，
例如将 SKILL.md 及配套资源保存在项目中并按需读取。
```

如果只想在当前论文项目使用，把提示词中的用户级安装改为项目级安装。

### 方法二：手动安装

1. 在仓库首页点击绿色 **Code** 按钮，选择 **Download ZIP**，下载并解压。
2. 根据当前 Agent 的文档或设置，找到它的用户级或项目级 Skill 目录。以 Codex 为例，用户级目录为 `~/.agents/skills/`（Windows 为 `%USERPROFILE%\.agents\skills\`），项目级目录为论文项目下的 `.agents/skills/`。
3. 在技能目录中创建 `graduate-paper-workflow/`，将解压后的仓库根目录 `SKILL.md` 和 `agents/` 复制进去。
4. 打开解压后的仓库 `skills/` 文件夹，将所需 Skill 的完整子目录逐个复制到同一个技能目录中。工作流包含 26 个配套 Skill，另有 1 个按需安装、独立调用的科研绘图 Skill。

例如，完整安装后的目录结构如下（其余配套 Skill 省略展示）。

```text
<Agent 的技能目录>/
├── graduate-paper-workflow/
│   ├── SKILL.md
│   └── agents/
├── pre-submission-reviewer/
│   ├── SKILL.md
│   └── references/
├── drawio-academic-skills/
│   └── SKILL.md
├── drawio/
│   ├── SKILL.md
│   └── scripts/
└── scientific-figure-reference-generator/  # 按需安装
    ├── SKILL.md
    └── references/
```

### 检查安装

打开 Agent 的技能列表或按照其支持的方式调用 `graduate-paper-workflow`。在 Codex 中，可输入 `$graduate-paper-workflow`；如果列表未显示新 Skill，重启应用后再检查。其他 Agent 使用各自的 Skill 调用方式，也可以直接说明“请使用 graduate-paper-workflow 帮我完成论文任务”。

绘图、文献检索等功能所需的运行工具和数据源按下文说明配置。实际可用功能取决于当前 Agent 提供的文件、命令执行等能力。

### 配置 PowerPoint MCP

`ppt-master` 和 `nature-paper2ppt` 的实时制作流程需要 Windows 桌面版 Microsoft PowerPoint 和 PowerPoint MCP。安装 `uv` 后，可按上游说明为 Codex 注册服务，再重启 Codex 并检查是否能看到 PowerPoint 工具。其他客户端的配置见 [PowerPoint MCP 上游及中文安装指南](https://github.com/Ayushmaniar/powerpoint-mcp/blob/main/README.zh-CN.md)。

```powershell
codex mcp add powerpoint -- cmd /c uvx powerpoint-mcp
```

改编版 `ppt-master` 在新建 PPT 时使用 `python-pptx` 初始化工作文件。可在使用该 Skill 的 Python 环境中运行 `python -m pip install python-pptx`。源文件转换等功能所需的依赖见 [PPT Master 依赖清单](skills/ppt-master/requirements.txt)。

本仓库的 [ppt-master](skills/ppt-master/SKILL.md) 基于上游 v7.3.0。使用现成 PPTX 模板时，先核对页面清单和完整填充计划，确认后运行 `check-plan`。实时制作在同一 PowerPoint 工作副本中逐页进行，保存后回读文字、备注和对象尺寸，检查每页截图。需要 SVG 或离线处理时请明确指定。

## 工作流配套 Skill

| 论文环节 | Skill |
| --- | --- |
| 选题与论文表述规范 | [research-principles](skills/research-principles) |
| 实验设计、必要性评估和验收 | [research-experiments](skills/research-experiments) |
| 文档图表核对与 PPT 设计 | [office-review](skills/office-review) |
| 选题与可行性 | [idea-evaluator](skills/idea-evaluator) |
| 文献检索和综述 | [nature-academic-search](skills/nature-academic-search)、[deep-research](skills/deep-research) |
| 论文精读和双语阅读 | [nature-paper-card](skills/nature-paper-card)、[nature-paper-xray](skills/nature-paper-xray)、[nature-reader](skills/nature-reader) |
| 论文结构 | [tech-paper-template](skills/tech-paper-template)、[benchmark-paper-template](skills/benchmark-paper-template) |
| 写作和润色 | [paper-writer](skills/paper-writer)、[intro-drafter](skills/intro-drafter)、[nature-writing](skills/nature-writing)、[nature-polishing](skills/nature-polishing)、[anti-defensive-writing](skills/anti-defensive-writing) |
| 架构图、数据图和图表设计 | [drawio-academic-skills](skills/drawio-academic-skills)、[drawio](skills/drawio)、[nature-figure](skills/nature-figure)、[figure-designer](skills/figure-designer) |
| 统计报告 | [nature-statistics](skills/nature-statistics) |
| 投稿前检查和模拟审稿 | [pre-submission-reviewer](skills/pre-submission-reviewer)、[nature-reviewer](skills/nature-reviewer) |
| 返修 | [nature-response](skills/nature-response) |
| 论文和文献汇报 PPT | [nature-paper2ppt](skills/nature-paper2ppt) |
| 新建 PPT、填充模板和编辑现有 PPT | [ppt-master](skills/ppt-master) |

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

## 许可证与来源

本仓库收录了来自多个上游项目的 Skill，并包含本地编写和调整的工作流。各组件按其适用许可证使用、修改和分发，详见 [licenses/](licenses)。

| 组件 | 许可证或授权状态 | 来源及许可文本 |
| --- | --- | --- |
| `benchmark-paper-template`、`deep-research`、`figure-designer`、`idea-evaluator`、`intro-drafter`、`paper-writer`、`pre-submission-reviewer`、`tech-paper-template` | CC BY-NC-SA 4.0（本仓库声明的分发许可，上游现行许可） | [Supervisor Skills](https://github.com/HKUSTDial/Supervisor-Skills) · [许可说明](licenses/supervisor-skills.txt) |
| Nature 系列 11 个 Skill（`nature-*`） | Apache 2.0、MIT，依各自来源及原始授权适用 | [Nature Skills](https://github.com/Yuan1z0825/Nature-Skills) · [Apache 2.0](licenses/nature-skills-apache.txt) · [Nature Skills 分支](https://github.com/dragonadam/nature-skills) · [MIT](licenses/nature-skills-mit.txt) |
| `drawio`、`drawio-academic-skills` | MIT | [Draw.io Skills](https://github.com/bahayonghang/drawio-skills) · [许可文本](licenses/drawio-skills.txt) |
| `ppt-master`（本地改编，默认通过 PowerPoint MCP 实时制作） | MIT，图标、音效和形状数据按各自声明使用 | [PPT Master 上游](https://github.com/hugohe3/ppt-master) · [许可文本](skills/ppt-master/LICENSE) · [图标来源和许可](skills/ppt-master/templates/icons/THIRD_PARTY_NOTICES.md) · [音效来源和许可](skills/ppt-master/templates/sounds/THIRD_PARTY_NOTICES.md) · [形状数据说明](skills/ppt-master/scripts/pptx_shapes/data/NOTICE.md) |
| 主 Skill `graduate-paper-workflow`、`research-principles`、`research-experiments`、`office-review`、`anti-defensive-writing`、`scientific-figure-reference-generator` | 尚未单独声明许可 | 本地版本 |

### 使用与再分发

- CC BY-NC-SA 4.0 材料允许非商业使用和改编，分发时须署名、提供许可链接并注明修改，按相同许可证分发改编作品。[完整条款](https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode)
- Apache 2.0 和 MIT 材料按各自条款使用和分发，保留适用的版权及许可声明。
- 部分 Supervisor Skills 的本地历史版本仍保留 CC BY 4.0 字段；上表反映本仓库现有的分发声明及上游现行许可。历史版本的原始许可须结合相应版本核实。
- `drawio` 内的第三方组件沿用各自许可。Nature 绘图示例的授权见 [第三方素材说明](skills/nature-figure/assets/figures4papers/THIRD_PARTY_NOTICES.md)。

Supervisor Skills 源于 Yuyu Luo 和贡献者。本仓库收录的上述 Skill 为本地调整版。Nature 系列保留本地版本，Draw.io 图形目录采用 JSON 格式。
