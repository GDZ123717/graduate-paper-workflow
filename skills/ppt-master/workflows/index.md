---
description: Registry of standalone PPT Master workflows
---

# Workflow Registry

Registry for standalone workflows referenced by `SKILL.md` and [`routing.md`](./routing.md).

**Hard rule**: When adding a standalone workflow, update this registry and [`routing.md`](./routing.md) in the same change. The workflow file owns step-by-step execution; this registry owns discoverability and trigger boundaries.

---

## 1. Registry

| ID | Path | Trigger | Preconditions | Route exclusion | Entry step | Output contract | Blocking points |
|---|---|---|---|---|---|---|---|
| `topic-research` | [`topic-research.md`](./topic-research.md) | Topic-only request with no substantive source material | Topic or requirements exist | Do not invent facts in the main pipeline | Before `SKILL.md` Step 1 | Source material suitable for Step 1 | Stops if usable source facts cannot be gathered |
| `template-fill-pptx` | [`template-fill-pptx.md`](./template-fill-pptx.md) | Raw PPTX template plus new material/topic; clone/fill native slides | Source PPTX plus content material or topic brief | No SVG generation; no `create-template` unless reusable package is requested | Workflow Step 1 | Native PPTX in project `exports/` | Stops if no PPTX or no fill material |
| `beautify-pptx` | [`beautify-pptx.md`](./beautify-pptx.md) | Existing PPTX should be re-laid out while preserving slide count/order and wording 1:1 | Single source PPTX | Not for merge/split/drop/reorder or re-outline | Workflow Step 1 | Regenerated 1:1 deck through SVG pipeline | Blocks on source-slide mapping and final confirmation gates defined in the workflow |
| `create-template` | [`create-template.md`](./create-template.md) | Build a reusable layout/deck template from a PPTX or design reference | Design source or explicit template-creation request | Not a one-off generated deck | Workflow Step 1 | Template directory with `design_spec.md` and assets | Stops after template creation until user supplies the directory path to main Step 3 |
| `create-brand` | [`create-brand.md`](./create-brand.md) | Build/extract a reusable brand identity preset | Logo/site/branded deck/PDF or explicit brand setup request | Not a layout/deck template roster | Workflow Step 1 | Brand directory under `templates/brands/<id>/` | Blocks on brand evidence and validation defined in the workflow |
| `resume-execute` | [`resume-execute.md`](./resume-execute.md) | Continue an existing split-mode project | Planning-session artifacts exist | Reuse the recorded native-live file/window; do not re-run planning | Execution-session entry | Completed working PPTX; explicit SVG route retains SVG export | Stops if `design_spec.md` or `spec_lock.md` is missing |
| `refine-spec` | [`refine-spec.md`](./refine-spec.md) | User explicitly opts into spec refinement before generation | Strategist confirmation stage completed | Do not enter by default | After Step 4, before Step 5/6 | Revised `design_spec.md` and `spec_lock.md` | Blocks for user review/approval before generation |
| `verify-charts` | [`verify-charts.md`](./verify-charts.md) | Explicit SVG route contains data charts requiring calibration | SVG pages exist | Native-live checks native data/geometry through `powerpoint-preview` | Between Step 6 and Step 7 | Verified/fixed chart geometry | Blocks on chart coordinate errors |
| `customize-animations` | [`customize-animations.md`](./customize-animations.md) | User asks for object-level animation order/effect/timing | Target deck/SVG groups exist | Do not add per-element builds by default | Before or during export configuration | `animations.json` or equivalent validated config | Blocks if target objects cannot be identified |
| `native-enhance-pptx` | [`native-enhance-pptx.md`](./native-enhance-pptx.md) | Finished PPTX should keep content/layout stable while adding notes/audio/timing/transitions | Source PPTX exists | No SVG regeneration | Workflow Step 1 | Patched PPTX through OOXML | Blocks on source archive/validation failures |
| `native-narration-pptx` | [`native-narration-pptx.md`](./native-narration-pptx.md) | Compatibility reference for the narration subset of native enhancement | Existing PPTX exists | Prefer `native-enhance-pptx` for new requests | Compatibility entry | Narration-enhanced PPTX | Follow compatibility doc |
| `powerpoint-preview` | [`powerpoint-preview.md`](./powerpoint-preview.md) | Default live execution and final inspection | Local PowerPoint MCP; confirmed plan/spec | One persistent working PPTX and document window; preserve user edits | Open before construction; object/page updates; save and inspect in place | Same working/final PPTX, session metadata, screenshots | Report unavailable live operations/checks; retain the same deck |
| `live-preview` | [`live-preview.md`](./live-preview.md) | Explicit browser editor, browser preview, or browser annotations request | Project exists; SVGs required only for annotation apply/export | Do not apply annotations during active generation | Explicit browser startup or workflow Step 1/2 | Running preview or applied browser edits/annotations | Blocks only when project/SVG target is missing |
| `visual-review` | [`visual-review.md`](./visual-review.md) | User explicitly asks for per-page visual review or visual rubric | Native working presentation or explicit SVG pages exist | Never inferred from deck size/model identity | Between Step 6 and Step 7 | Findings and corrections to owning presentation/SVG source | Blocks on selected severe findings if the workflow says to fix |
| `generate-audio` | [`generate-audio.md`](./generate-audio.md) | User asks for recorded narration, voiceover, audio, or video-style export | Post-processing/export context exists; notes available | Do not call `notes_to_audio.py` directly | After Step 7 | Audio files and optional narration-embedded PPTX | Single backend/voice/settings confirmation |

---

## 2. Update Checklist

When adding or changing a standalone workflow:

1. Update the row in §1.
2. Update route selection in [`routing.md`](./routing.md).
3. Add a short pointer in `SKILL.md` only if the workflow is part of the main pipeline's normal control flow.
4. Keep detailed commands and recovery behavior in the workflow file, not in this registry.

**Forbidden - duplicated matrices**: Do not copy the full route matrix from [`routing.md`](./routing.md) into `SKILL.md`. Link to the authority instead.
