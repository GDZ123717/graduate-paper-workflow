---
name: graduate-paper-workflow
description: "Route graduate paper work to the appropriate research skill. Use for experiment design and review, manuscript drafting, literature search, paper reading, figures, statistics, submission review, rebuttals, paper presentations (论文汇报、文献汇报), and PowerPoint creation or editing (做PPT、改PPT)."
---

# Graduate Paper Workflow

Use this skill as a router, not as another writing or review layer.

## Routing rules

1. Identify the requested stage before selecting skills.
2. For a single-stage request, call only the one primary skill for that stage.
3. Use `ars-codex:academic-research-suite` when the user requests an end-to-end pipeline, cross-stage coordination, or an explicit ARS command. Choose by the goal and need for coordination, not by a stage count.
4. Select one primary skill for each capability at a time. Supporting writing constraints and file-processing tools may assist without repeating the primary task. Switch primary skills only for an unmet concrete need or an explicit user request; reuse the existing work.
5. For bounded edits, translations, figures, statistics checks, or paper summaries, load only the matching workflow. Reuse established scope, materials, choices, and authorization.
6. If an installed Nature Skills module is unavailable in the current environment, use the listed local fallback.

## Supporting rules

Load the relevant sibling SKILL.md and the references it selects. Apply each matching rule alongside the primary skill. If a required skill is missing, identify it and continue independent work.

- `research-principles` for research directions, novelty, drafting, revision, polishing and review.
- `research-experiments` for designing, assessing, running or checking experiments. For a proposed supplementary experiment during validation or writing, first identify the claim, the evidence gap, comparable recent studies and what changes if the experiment is omitted. Report anomalies promptly.
- `office-review` for reading or checking documents and for slide design, template filling and editing. Inspect figures and tables within the requested scope.

## Capability map

| Need | Primary | Fallback or condition |
|---|---|---|
| Research idea and feasibility | `idea-evaluator` | Keep this separate from writing skills |
| Normal literature search and citation lookup | `nature-academic-search` | `deep-research` for a broad or systematic field review |
| One-paper deep reading | `nature-paper-card` | `nature-paper-xray` |
| Difficult paper mechanism analysis | `nature-paper-xray` | `nature-paper-card` |
| Source-aligned bilingual reader or full-text translation | `nature-reader` | Use only when aligned text or translation is requested |
| General paper structure | `tech-paper-template` | `benchmark-paper-template` for benchmark papers |
| General manuscript drafting | `paper-writer` | `intro-drafter` for a standalone technical Introduction; `nature-writing` for an explicit request for that workflow, Nature style, or initial-submission materials |
| Academic polishing and Chinese-to-English rewriting | `nature-polishing` | Follow the target journal or conference style |
| Schematics, flowcharts, framework and architecture diagrams | `drawio-academic-skills` | Use for conceptual structures, mechanisms, processes, and relationships |
| Data plots and quantitative visualizations | `nature-figure` | Use for charts based on experimental, observational, or computed data |
| Quantitative statistical reporting | `nature-statistics` | Skip when no statistical analysis is present |
| Submission readiness, structure, language, LaTeX and figure audit | `pre-submission-reviewer` | Check the supplied target journal or conference requirements |
| Mock peer review of scientific validity and significance | `nature-reviewer` | Use for an explicit simulated-review request, across journals and conferences |
| Reviewer response package | `nature-response` | Use only for revision or rebuttal tasks |
| Make a new presentation explaining a paper from its PDF, text, figures, or reading notes (论文汇报、文献汇报) | `nature-paper2ppt` | `ppt-master` if the paper-specific skill is unavailable |
| Create a PowerPoint from a topic, outline, or other material, fill a PPTX template, or edit an existing deck (做PPT、套模板、改PPT) | `ppt-master` | Use the installed adapted version, which defaults to editing in PowerPoint through MCP |

For slide requests, honor an explicitly named presentation skill. Otherwise, choose `ppt-master` when the action is to fill a supplied PPTX template or edit an existing deck, including a paper presentation. Choose `nature-paper2ppt` for a new deck whose purpose is to explain a paper. Use one presentation skill with the applicable supporting rules.

Choose the figure skill by figure type. For a composite figure containing both diagrams and data plots, route each panel to its matching skill. Use `figure-designer` only when figure planning is requested or needed.

## Default graduate-paper sequence

For an explicitly requested end-to-end journal-or-conference short paper, select the needed stages from:

```text
idea-evaluator
-> nature-academic-search
-> nature-paper-card
-> tech-paper-template
-> paper-writer
-> nature-statistics (only if needed)
-> drawio-academic-skills (for schematics, flowcharts, or framework diagrams, if needed)
-> nature-figure (for data plots, if needed)
-> pre-submission-reviewer
-> nature-polishing (for English)
```

Do not invoke `ars-codex` for every step. Use it only when the user requests an end-to-end research workflow, a coordinated plan, or a cross-stage audit.

`anti-defensive-writing` is a writing constraint, not a second drafting pass. Apply it when relevant without duplicating `nature-polishing` or `paper-writer`.
