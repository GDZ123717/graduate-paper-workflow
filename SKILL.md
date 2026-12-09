---
name: graduate-paper-workflow
description: "Route graduate student short-paper work for journal or conference submission to the smallest non-duplicating set of research skills. Use for graduate papers, manuscript drafting, literature search, paper reading, figures, statistics, submission review, and rebuttal workflows."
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
| Draw an editable scientific diagram inspired by a preferred style-reference figure | `scientific-figure-reference-generator` | Use on explicit request; it invokes `drawio-academic-skills` in the same task |
| Data plots and quantitative visualizations | `nature-figure` | Use for charts based on experimental, observational, or computed data |
| Quantitative statistical reporting | `nature-statistics` | Skip when no statistical analysis is present |
| Submission readiness, structure, language, LaTeX and figure audit | `pre-submission-reviewer` | Check the supplied target journal or conference requirements |
| Mock peer review of scientific validity and significance | `nature-reviewer` | Use for an explicit simulated-review request, across journals and conferences |
| Reviewer response package | `nature-response` | Use only for revision or rebuttal tasks |
| Paper presentation | `nature-paper2ppt` | Use only when slides are requested |

Route routine scientific figure requests directly to the appropriate drawing skill by figure type. For a composite figure containing both diagrams and data plots, route each panel to its matching skill. Use `figure-designer` only when figure planning is requested or needed.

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
