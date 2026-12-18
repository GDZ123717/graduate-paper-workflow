---
description: Live authoring and inspection in one persistent PowerPoint file and window
---

# PowerPoint Live Authoring

Default for generation, template filling, beautification, and resume: create one working PPTX, open it once, and build directly in that presentation through PowerPoint MCP. Keep the same file path and visible document window through final delivery. Changes become visible as each object or small logical group is applied.

## 1. Prepare one working presentation

Verify source, design, and resource prerequisites. For new Default decks use Generate Step 4. For template fill, the reviewed fill plan and native template govern layout, styles and content in place of a generated spec lock. For other native edits, preserve the original in a single working copy and verify requested changes against source objects. Honor user-requested review points. Discover `manage_presentation`, `evaluate`, `populate_placeholder`, `add_speaker_notes`, `switch_slide`, and `slide_snapshot`. Choose `<project>/exports/<project_name>_<timestamp>.pptx` once at initialization. It is both the live author source and delivery file; its existence does not establish completion.

For a new deck, initialize one blank slide locally with the existing `python-pptx` dependency, then open the file once with MCP. The current `evaluate` requires an existing slide; an empty deck from `manage_presentation(create)` cannot bootstrap itself through `evaluate`. Example initialization, only if the target is absent:

```python
from pathlib import Path
from pptx import Presentation
from pptx.util import Pt

target = Path('<absolute working PPTX path>')
assert not target.exists(), 'Resume the existing working file instead'
target.parent.mkdir(parents=True, exist_ok=True)
deck = Presentation()
deck.slide_width = Pt(960)   # example: confirmed 1280px canvas at 0.75pt/px
deck.slide_height = Pt(540)
deck.slides.add_slide(deck.slide_layouts[6])
deck.save(target)
```

Use the confirmed canvas dimensions. For a supplied PPTX template, copy it once to the working path and open only that copy; section 4 owns filling. Preserve the supplied source.

Record the absolute path, window identity when exposed by the host, and completed slide IDs in `validation/powerpoint/session.json`; store screenshots beside it. Resume the exact open presentation. Open the saved file only if it is no longer open. Verify `presentation.FullName` before each mutation. If focus moved elsewhere, activate the existing task window. Never close unrelated presentations.

## 2. Build visibly in place

Read Executor design references and locked mode/style. Palette, typography, page rhythm, image handling, attribution, and content rules remain mandatory. SVG syntax and export commands apply only to an explicitly selected SVG route. Native-live uses the working PPTX as author source.

Before each page, re-read `spec_lock.md`, read its brief/source evidence, and declare its layout reference. The main agent authors pages sequentially. Read referenced layout/chart SVGs once as design references and implement their structure with native objects. Preserve mirror geometry, fonts, colors, and pictures. If required reference fidelity cannot be achieved with available tools, report the affected page before authoring it.

For flowcharts and architecture diagrams, prefer editable PowerPoint native shapes, connectors and text boxes; keep connections and groups editable. For data charts, prefer PowerPoint native chart objects with editable categories, series and source values. Use another rendering route when explicitly requested or when native objects cannot represent the required visual; explain the limitation before changing the route.

Navigate to the page being built. Use the initial blank slide for page 1. Append later slides to the same presentation through `evaluate`, for example:

```python
assert presentation.FullName == r'<absolute working PPTX path>'
page = presentation.Slides.Add(presentation.Slides.Count + 1, 12)
presentation.Windows(1).View.GotoSlide(page.SlideIndex)
```

Apply small visible operations: background/title, then each content block, image, diagram, or chart. Keep PowerPoint screen updates enabled. Do not hide the entire deck build in one long `evaluate` call. Use COM for geometry, grouping, fills, pictures, connectors, and font size/family. Use `skills.populate_placeholder` / the corresponding MCP tool for text content and rich formatting, and `skills.add_speaker_notes` for notes. Give objects stable names; read snapshots to resolve existing targets. Never assign `TextRange.Text` directly.

Convert locked pixel coordinates, lengths, line widths, and font sizes consistently to PowerPoint points using `slide_width_pt / canvas_width_px`; verify the same scale matches height. A 1280x720 canvas on a 960x540pt slide uses 0.75. Preserve image aspect/crop constraints, original EMF/WMF assets, readable formulas, and sourced-image credits.

Save this same presentation after meaningful changes and each page. Retain its path, document window, and existing slide IDs. Do not generate per-page PPTX files, reopen exports to refresh, recreate the deck, or create another document window. Finalization uses `save` on this presentation.

## 3. Inspect and correct in the same window

After each page, call `slide_snapshot(slide_number=N, include_screenshot=true)` with an absolute screenshot path. Open the returned image and read object data. Check text fit, spacing, alignment, fonts, stacking, image labels, diagram arrows/hierarchy, and every table/chart header, value, unit, legend, and footnote. Reinspect corrected pages. Continue without per-page approval unless requested.

Check geometry against the canvas/design, text overflow against actual text bounds, and chart data/geometry against source values. These replace SVG syntax checking for native-live. Do not claim `svg_quality_checker.py` or SVG chart verification ran on a native-only deck.

PowerPoint is the live source, including user edits. Read current objects before changing them and preserve edits outside the requested change. Reconcile current content if the user edits during generation. An unsaved flag alone does not identify who edited. Resume from saved IDs and current objects.

## 4. Fill a supplied template live

Keep `template-fill-pptx` intake, full `fill_plan.json`, confirmation, and `check-plan` gates. Copy the source once and keep one working window. Inspect source pages through this copy using snapshots and opened screenshots.

Record original template slides by stable `SlideID`. For output page N, duplicate its selected original inside this presentation, move the duplicate to position N, navigate there, and apply confirmed replacements in small visible operations. Resolve originals by ID because indexes shift. Record each new output ID immediately so retries update it. Keep original library slides at the end during construction; after all outputs are built, remove only recorded originals as required by the confirmed plan. Final count/order must match the full plan. Preserve the source file.

Read back old target content and capture position, size, font and AutoSize before replacement. Compare the resulting bounds to the template after each content call. If AutoSize changes the box, restore the recorded geometry, disabling automatic resizing only when required to hold it. Verify font, alignment, text fit and final bounds after saving. Retain template geometry, styling, images, animations, and layout except where authorized. Use supported content helpers for grouped text/table cells; update native chart data through available local automation and verify categories/series/values. If helpers cannot address a required object while preserving formatting, report that target as blocked, continue independent pages, and preserve this deck. Do not silently flatten the object or switch to offline regeneration.

Apply confirmed notes and transitions directly to this presentation. Save and run the existing template-fill read-back validator on the exact working file. Offline OOXML `apply` is an explicitly selected alternative; it does not implement live authoring.

## 5. Complete and hand off

Generate `notes/total.md` with the existing narration contract and insert each slide's notes through MCP into this same presentation. Verify note count/content. Honor image readiness, frozen-content/page-count constraints, and route validators. Beautify preserves wording, values, count, and order exactly.

Save and read back the exact working file using existing `ppt_to_md.py` or the route validator. Compare required text/data and notes. Inspect every final slide through snapshots plus opened images. Verify the working path/window remain unchanged and no duplicate task window exists. Mark delivery complete only after all requested slides and checks are complete. Leave this same presentation open and report its path.

If MCP disconnects, preserve the file, reconnect to the same open deck, and inspect state before retrying the affected operation. Retry once after addressing the cause. Continue independent preparation when safe and report unavailable live editing/inspection accurately. Required live preview remains incomplete while unavailable. Start another preview surface only at the user's request.
