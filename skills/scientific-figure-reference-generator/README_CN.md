# 科研 Draw.io 绘图工作流

当你发现一张心仪的论文框架图、模型架构图、技术路线图、机制图或实验流程图，希望借鉴它的视觉风格来绘制自己的科研图时，可以显式调用这个 Skill。它提取自己的论文描述中的科学结构，参考例图的布局和配色，并调用 `drawio-academic-skills` 绘制可编辑学术图。

常规科研绘图使用 `$graduate-paper-workflow`，由主工作流根据图的类型选择对应的绘图 Skill。

## 功能边界

输入：

- 论文中的方法、模型或模块描述；
- 可选的视觉风格参考图。

输出：

- `diagram_spec.md`；
- `drawio_handoff.md`；
- 可编辑的 `figure.drawio` 和独立 `figure.svg`。

同一任务中连续完成科学结构解析与学术绘图。上传的风格参考图指导视觉样式，说明文件提供精确标签、连接关系与布局方案。

## 安装

将整个 `scientific-figure-reference-generator` 文件夹复制到以下任一位置：

### 用户级安装

```text
$HOME/.agents/skills/scientific-figure-reference-generator/
```

### 当前项目安装

```text
项目根目录/.agents/skills/scientific-figure-reference-generator/
```

将 `drawio-academic-skills` 和它依赖的 `drawio` 基础技能安装在同一技能目录，确保 `drawio/scripts/cli.js` 可用。

复制后重新启动 Codex；部分环境也可能自动检测文件变化。

## 调用

在 Codex 中显式输入：

```text
$scientific-figure-reference-generator
```

上传心仪的风格参考图，粘贴自己的论文模块描述。完整中文调用提示词见 `CALL_PROMPT_CN.md`。

## 推荐工作流

1. 解析论文描述，整理模块、层级、精确标签与连接关系。
2. 整理布局方案、说明文件和交接提示词，从可选的风格参考图中提取视觉样式。
3. 在同一任务中直接调用 `drawio-academic-skills`，根据说明文件绘制学术图。
4. 按 YAML 优先、离线流程生成并验证 `figure.drawio` 和 `figure.svg`。
5. 检查导出图的文字可读性、模块完整性、箭头方向、重叠与裁切，交付通过检查的结果。

默认连续执行；用户要求先审核布局方案时，在绘图前等待反馈。

## 注意

- 最终产物默认保存至 `scientific_figure_output/`，当前任务有输出目录规则时遵循该规则；YAML、`.arch.json` 和诊断文件放在项目内的 `.drawio-tmp/figure/` 等工作目录。
- `diagram_spec.md` 和 `drawio_handoff.md` 是精确文字与连接关系的权威来源，最终图中文字和公式通过可编辑元素呈现。
- 风格参考图只用于视觉风格，不应用于复制原图科学内容、Logo 或水印。
