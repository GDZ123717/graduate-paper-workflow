# Graduate Paper Workflow

面向研究生写论文的 Codex Skill。它根据你正在做的任务选择对应的科研 Skill，覆盖选题、查文献、读论文、搭结构、写作、制图、统计检查、投稿前审查和回复审稿意见。

## 安装

下载或克隆本仓库。选择项目目录下的 `.agents/skills/`，或用户目录下的 `~/.agents/skills/`，作为安装位置。

1. 创建 `graduate-paper-workflow/`，把仓库根目录的 `SKILL.md` 和 `agents/` 放进去。
2. 把仓库 [`skills/`](skills) 里的所需目录直接放在 `graduate-paper-workflow/` 旁边。完整安装时复制其中全部 22 个目录。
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

## 使用示例

提供稿件和目标刊会的作者指南后，在 Codex 中输入以下提示词。

```text
$graduate-paper-workflow
请做一次投稿前检查。根据我提供的稿件和目标刊会作者指南，
检查论文结构、图表和格式。按严重程度列出问题、所在位置和修改建议。
```

## 随附的 Skill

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

进行跨阶段协作或明确调用 ARS 时，请另装 [ARS Codex 插件](https://github.com/Imbad0202/academic-research-skills-codex)。各任务的主 Skill 和备选见 [流程规则](SKILL.md#capability-map)。

## 来源与许可

- 选题、论文结构、写作和投稿检查中的 8 个 Skill 源于 HKUSTDial 的 Supervisor Skills（Yuyu Luo 和贡献者）。仓库收录了本地调整版，按上游 CC BY-NC-SA 4.0 分发。[上游](https://github.com/HKUSTDial/Supervisor-Skills) · [许可文本](licenses/supervisor-skills.txt)
- Nature 系列 Skill 保留本地版本。来源包括 Yuan1z0825 的 Nature Skills（Apache 2.0）及 dragonadam 的 Nature Skills 分支（MIT）。绘图图例链接到上游公开图库，第三方示例集中见来源说明。[Apache 2.0](licenses/nature-skills-apache.txt) · [MIT](licenses/nature-skills-mit.txt) · [第三方示例说明](skills/nature-figure/assets/figures4papers/THIRD_PARTY_NOTICES.md)
- `drawio` 和 `drawio-academic-skills` 源于 bahayonghang 的 Draw.io Skills（MIT）。本仓库以 JSON 保存图形目录，`drawio` 内的第三方组件附有各自的许可。[上游](https://github.com/bahayonghang/drawio-skills) · [许可文本](licenses/drawio-skills.txt)
