# Diagram specification and Draw.io handoff template

Use the following structure for `diagram_spec.md`.

```markdown
# Scientific Figure Diagram Specification

## 1. Figure purpose
[One concise paragraph]

## 2. Scientific evidence boundary
- Explicit relationships:
- Strongly implied relationships:
- Unknown or intentionally omitted relationships:

## 3. Canvas and academic requirements
- Audience or venue:
- Figure type: architecture / roadmap / workflow
- Color policy:
- Caption, legend, and title needs:
- Formula and text-fidelity needs:
- Estimated node budget:
- Exports: editable .drawio and standalone SVG
- Orientation:
- Aspect ratio:
- Reading direction:
- Background:

## 4. Regions or panels
| Region ID | Title | Position | Purpose |
|---|---|---|---|
| R01 | ... | ... | ... |

## 5. Modules
| Module ID | Exact label | Parent region | Shape | Functional role | Visual priority |
|---|---|---|---|---|---|
| M01 | ... | R01 | rounded rectangle | ... | high |

## 6. Connections
| Source | Target | Direction | Arrow label | Relationship status |
|---|---|---|---|---|
| M01 | M02 | left-to-right | ... | explicit |

## 7. Visual style
- Palette:
- Border style:
- Corner radius:
- Typography hierarchy:
- Arrow style:
- Icon style:
- Whitespace and density:

## 8. Label authority
- Exact labels used in editable text:
- Long labels and approved abbreviations or legend entries:
- Symbols or formulas requiring exact typesetting:

## 9. Simplification rules
- Must preserve:
- May simplify:
- Must omit:

## 10. Known uncertainties
[State none when there are no material uncertainties]
```

Use the following structure for `drawio_handoff.md`.

```markdown
# drawio-academic-skills handoff prompt

Invoke $drawio-academic-skills in the same task to create a fully editable academic draw.io figure and standalone SVG directly from the scientific specification and optional uploaded style reference. Read its SKILL.md and use the academic-create route with the direct YAML-first, offline drawing workflow.

The specification below is the authority for exact text, module identity, hierarchy, connections, and layout. Use any uploaded style reference only for transferable composition, palette, shape language, spacing, and visual hierarchy. Keep drawing local through canonical YAML and the sibling base CLI.

## Academic requirements
- Audience or venue: ...
- Figure type: architecture / roadmap / workflow
- Color policy: ...
- Caption, legend, and title needs: ...
- Formula and text-fidelity needs: ...
- Estimated node budget: ...
- Output directory: ...
- Work directory: .drawio-tmp/figure/

## Canvas
- Orientation: ...
- Aspect ratio: ...
- Reading direction: ...
- Background: ...

## Regions
- R01: ...

## Exact modules
- M01 — Exact label: "..."; parent: R01; shape: rounded rectangle

## Exact connections
- M01 -> M02; arrow label: "..."

## Drawing requirements
1. Create all frames, modules, labels, arrows, containers, and simple icons as independent editable draw.io elements.
2. Do not place the full reference image as a background or use it as a substitute for editable drawing.
3. Preserve every listed scientific module and arrow direction.
4. Do not add modules, formulas, results, or relationships.
5. Use the exact labels in this prompt in editable text elements.
6. Follow the layout plan and optional style guidance using standard draw.io primitives.
7. Simplify decorative details only when they are difficult to reproduce; do not simplify scientific structure.
8. Avoid arrow crossings and ambiguous endpoints.
9. Check text clipping, alignment, spacing, overlap, and connector endpoints before saving.
10. Author canonical YAML with the academic-paper profile, validate through the sibling drawio base CLI, and export `figure.drawio` and standalone `figure.svg`; keep YAML, .arch.json, and diagnostics in the work directory.
11. Apply the overlay's academic preflight, node-budget, paper-readability, formula, and label-fidelity gates. Inspect the exported SVG or Desktop-exported artifact, correct visible defects in YAML, and rerender.
12. Report actual deliverables, validation and visual-check results, unavailable requested exports, and any remaining venue-specific user decisions.

## Elements that may be simplified
- ...

## Elements that must not be simplified
- ...
```
