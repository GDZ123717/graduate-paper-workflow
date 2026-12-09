# Graduate Paper Workflow

面向研究生短论文的 Codex Skill。它根据你正在做的任务选择对应的科研 Skill，覆盖选题、查文献、读论文、搭结构、写作、制图、统计检查、投稿前审查和回复审稿意见。

## 安装

把本仓库下载或克隆到下面任一位置，确保该目录中有 `SKILL.md`：

- **当前项目**：`.agents/skills/graduate-paper-workflow/`
- **当前用户**：`~/.agents/skills/graduate-paper-workflow/`（Windows 对应 `%USERPROFILE%\.agents\skills\graduate-paper-workflow\`）

在 Codex 中输入 `$graduate-paper-workflow`，并描述要完成的论文任务。

## 使用示例

提供稿件和目标刊会的作者指南后，在 Codex 中输入：

```text
$graduate-paper-workflow
请做一次投稿前检查。根据我提供的稿件和目标刊会作者指南，
检查论文结构、图表和格式。按严重程度列出问题、所在位置和修改建议。
```

## 依赖

本仓库提供任务分流规则。执行具体任务时，需要先在 Codex 中安装对应的 Skill。上面的示例需要 `pre-submission-reviewer`。其他任务的主 Skill 和备选见 [SKILL.md](SKILL.md#capability-map)，例如论文撰写用 `paper-writer`，数据绘图用 `nature-figure`。
