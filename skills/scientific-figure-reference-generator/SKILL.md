---
name: scientific-figure-reference-generator
description: Turn scientific method, architecture, workflow, mechanism, or module descriptions and optional uploaded style references directly into editable .drawio and SVG figures through drawio-academic-skills. Use when the user explicitly requests this scientific-content-to-academic-figure workflow.
---

# Scientific Figure Draw.io Workflow

Create a publication-oriented, editable scientific figure directly from the user's scientific description and optional uploaded style-reference image.

Run the following stages in the same task:

1. Extract the scientific structure and document a concise layout plan and authoritative handoff specification.
2. Invoke the sibling [drawio-academic-skills](../drawio-academic-skills/SKILL.md) to create and verify an editable `figure.drawio` and standalone `figure.svg`.

Continue directly into drawing. Pause for user review only when requested or when a material scientific ambiguity blocks correct drawing.

## Required outcome

Save the following deliverables in `scientific_figure_output/`, honoring any active task output-directory rules:

- `diagram_spec.md`: authoritative modules, labels, hierarchy, connections, and layout plan.
- `drawio_handoff.md`: instructions passed to `drawio-academic-skills` in the same task.
- `figure.drawio`: editable scientific figure.
- `figure.svg`: standalone exported figure.

Keep canonical YAML, `.arch.json`, and diagnostics in a project-local work directory such as `.drawio-tmp/figure/`.

## Tool boundary

Use `drawio-academic-skills` and its sibling base CLI for direct YAML-first, offline figure creation.

- Read `../drawio-academic-skills/SKILL.md` before drawing and verify `../drawio/scripts/cli.js` exists. If either dependency is unavailable, preserve the prepared package and report the drawing stage as blocked.
- Follow the overlay's academic preflight, export policy, and quality gates.
- Carry the direct drawing route through the overlay; concept-image generation is outside this workflow.
- Treat any uploaded style-reference image as visual guidance for local drawing.

## Inputs

Identify or infer, conservatively:

- Scientific topic and figure purpose.
- Input data, sample, signal, or initial state.
- Main modules or process stages.
- Submodules and internal hierarchy.
- Intermediate representations.
- Output, prediction, decision, or experimental endpoint.
- Directed information flow, causal flow, or procedural order.
- Parallel branches, fusion points, feedback loops, losses, constraints, and optimization steps.
- Exact labels, variables, symbols, abbreviations, and formulas that must remain unchanged.
- Desired orientation or aspect ratio.
- Visual properties of the uploaded style-reference image.

Do not ask for clarification when the supplied content supports a conservative, scientifically valid diagram. If a material relationship is missing, do not fabricate it; represent the uncertainty neutrally in the specification.

## Workflow

### 1. Parse the scientific content

Extract a structured inventory:

- Figure objective.
- Inputs.
- Main stages.
- Submodules.
- Intermediate states.
- Outputs.
- Connections.
- Arrow labels.
- Repeated or shared modules.
- Feedback or iterative paths.
- Equations or symbols that should appear.
- Terms that must be preserved verbatim.

Classify every relationship as one of:

- `explicit`: directly stated by the user or supplied paper text.
- `strongly implied`: necessary to connect explicitly stated stages without changing scientific meaning.
- `unknown`: not supported and therefore must not be invented.

Only `explicit` and conservative `strongly implied` relationships may appear in the figure.

### 2. Build the authoritative diagram specification

Write `diagram_spec.md` using the template in `references/handoff-template.md`.

The specification is authoritative for the figure's scientific structure, exact labels, and connections. It must include:

- Orientation and aspect ratio.
- Academic audience or venue, figure type (`architecture`, `roadmap`, or `workflow`), color policy, caption/legend needs, formulas, export expectations, and estimated node budget. Use general academic-paper defaults when venue details are absent.
- Panel or region layout.
- Exact module IDs and exact labels.
- Parent-child hierarchy.
- Connections in `source -> target` form.
- Arrow labels.
- Visual emphasis.
- Style summary.
- Simplification rules.
- Uncertainties or intentionally omitted relationships.

Assign stable IDs such as `M01`, `M02`, `S01`, and `O01` to modules. Keep IDs independent of visual position so revisions do not break the connection list.

### 3. Analyze the style-reference image

When a style-reference image is supplied, use it only to infer transferable visual properties:

- Overall composition and reading direction.
- Panel proportions.
- Shape language.
- Border thickness and corner radius.
- Color palette and contrast.
- Typography hierarchy.
- Icon language.
- Arrow style.
- Whitespace and density.
- Background treatment.
- Degree of visual decoration.

Do not copy or reuse:

- Scientific content unrelated to the user's description.
- Logos, watermarks, publisher marks, signatures, or branding.
- Author-specific illustrations that are not needed to express the user's structure.
- Exact copyrighted decorative compositions when a generic style abstraction is sufficient.

Treat the uploaded image as **style guidance**, not content authority.

### 4. Select a draw.io-friendly layout

Choose the simplest layout that preserves scientific meaning. Preferred archetypes:

- Left-to-right pipeline.
- Top-to-bottom workflow.
- Input–processing–output architecture.
- Encoder–fusion–decoder architecture.
- Parallel branches converging at a fusion node.
- Multi-panel mechanism diagram.
- Hierarchical system architecture.
- Iterative optimization loop.
- Experimental preparation–measurement–analysis workflow.

Avoid unnecessarily complex panel structures merely to resemble the style reference.

### 5. Enforce draw.io-friendly visual design

Prefer:

- Flat vector infographic style.
- White or light solid background.
- Clearly separated modules and containers.
- Rectangles, rounded rectangles, circles, ellipses, diamonds, cylinders, brackets, and simple icons.
- Straight or orthogonal connectors.
- Large readable labels.
- Short text inside modules.
- Consistent alignment, spacing, and line weight.
- Limited and coherent color palette.
- Distinct section boundaries.
- Minimal overlap.
- Clear foreground/background separation.

Avoid:

- Photorealism.
- Complex 3D perspective.
- Dense textures.
- Heavy shadows or glow.
- Strong multi-stop gradients.
- Hand-painted detail.
- Tiny labels.
- Paragraphs inside modules.
- Crossing or ambiguous arrows.
- Decorative objects with no scientific function.
- Fused visual masses that cannot be decomposed into editable draw.io primitives.
- Excessive curves or freeform shapes.
- Unnecessary biological or mechanical realism when a symbolic icon is sufficient.

### 6. Control text density and label fidelity

Use exact labels in editable text elements.

- Prefer labels of 1–5 words.
- Preserve exact model names, module names, variables, symbols, abbreviations, datasets, and technical terms.
- Do not translate labels unless the user requests translation.
- Do not rewrite established terminology merely for visual balance.
- Keep manuscript paragraphs outside modules.
- For long labels, adjust wrapping, module size, or use an established abbreviation with its full wording in a legend. Preserve the complete authoritative label in `diagram_spec.md` and `drawio_handoff.md`; maintain paper-scale readability.

### 7. Prepare the academic drawing handoff

Write `drawio_handoff.md` from the authoritative specification using `references/handoff-template.md`. Pass the scientific structure, exact labels, directed connections, layout plan, optional style reference, academic decisions, and output paths.

Require frames, text, arrows, containers, and simple icons to remain independently editable. Preserve all scientific modules and connection directions. Simplify decorative details only.

### 8. Invoke drawio-academic-skills and verify the final figure

Read `../drawio-academic-skills/SKILL.md` and use its `academic-create` route. Supply `diagram_spec.md`, `drawio_handoff.md`, and the optional uploaded style-reference image. The specification governs scientific content and exact labels; the image guides visual properties only.

Reuse the established inventory and layout plan. Resolve academic decisions from that context; ask only for blocking information or explicitly required approvals. Use `references/drawio-friendly-design.md` for supporting layout guidance when needed.

Create canonical YAML, validate through the sibling base CLI, and export `figure.drawio` and `figure.svg`. Keep sidecars and diagnostics in the work directory. Inspect the exported SVG or Desktop-exported artifact for missing modules, incorrect arrows, overlap, clipping, label clearance, formula fidelity, and paper-scale readability. Correct visible defects in YAML and rerender before reporting completion.

Use the overlay's completion status. Report actual artifacts, checks performed, unavailable requested exports, and remaining user-owned venue decisions.

## Scientific accuracy rules

Never:

- Add a scientific module merely to fill empty space.
- Change arrow or causal direction without evidence.
- Convert association into causation.
- Add formulas not provided or directly required by the described method.
- Infer numerical parameters.
- Insert experimental results not supplied by the user.
- Replace the user's method with a more fashionable architecture.
- Copy scientific content from the style-reference image.
- Treat visual similarity as more important than scientific correctness.

If the description contains conflicting relationships, record the conflict in `diagram_spec.md` and omit the disputed arrow when possible. Ask for resolution when it blocks a scientifically valid figure.

## Output language

Use the user's language for explanations and handoff instructions. Preserve technical labels in their original language unless the user explicitly asks for translation.

## Completion format

Link the actual specification, handoff, editable `.drawio`, and SVG. State validation and exported-artifact visual-check results. Report completion only after the required artifacts and checks succeed; list remaining user-owned venue decisions separately.
