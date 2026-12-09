# Toolchain policy and fast path

## Default: one live PowerPoint presentation

Use local PowerPoint MCP for slide authoring, visible preview, revisions, notes, and saving. Keep one working PPTX and one visible document window for the whole build. Python prepares source material/assets and performs read-only audits of saved files:

- PyMuPDF for metadata, text extraction, page rendering, and selected page crops.
- Pillow for figure crops and asset contact sheets.
- `python-pptx` for a one-time blank-file bootstrap and read-only package inspection; `zipfile` for package checks.
- PowerPoint MCP `evaluate`, `populate_placeholder`, `add_speaker_notes`, `switch_slide`, and `slide_snapshot` for live construction and inspection; `manage_presentation` for the initial open and subsequent save.

Use project-local paths and available Office/theme fonts. Discover actual tool schemas and use the bundled workspace runtime when available. No new dependency is needed when existing tools cover the task.

### Initialize once

Choose `output/final_presentation_cn.pptx` before construction, or the user's requested delivery path. If the host specifies a delivery directory, use it as the output root consistently for the PPTX, reports, and assets. The working file is also the final file; it is complete only after all content and checks are finished.

If the file already exists, inspect it and resume the intended working presentation. Do not overwrite an unrelated existing output. For a new deck, create that file with one blank slide using `python-pptx`, then open it once through MCP. Example bootstrap (only when the target does not exist):

```python
from pathlib import Path
from pptx import Presentation
from pptx.util import Pt

target = Path('<absolute output path>/final_presentation_cn.pptx')
assert not target.exists()
target.parent.mkdir(parents=True, exist_ok=True)
deck = Presentation()
deck.slide_width, deck.slide_height = Pt(960), Pt(540)
deck.slides.add_slide(deck.slide_layouts[6])
deck.save(target)
```

The current MCP `evaluate` needs an existing slide, so bootstrap one blank slide before opening. Use confirmed dimensions, including the supplied template's dimensions when applicable. A 960x540pt canvas is 16:9. With a supplied PPTX template, copy it once to the working path, open only the working copy, and retain its layouts, theme, and source objects as required. Preserve the source file. Inspect the template's objects and screenshots before filling it; duplicate/move selected template slides inside the working presentation and remove only unused library slides authorized by the slide plan. Resolve slides by stable ID as indexes change.

### Construct in place

Record the absolute working path, document window identity when available, slide IDs, and current progress in `output/validation/powerpoint/session.json`. Before each mutation assert the active `presentation.FullName` matches the working path. Resume the already-open task presentation; if another deck has focus, activate the existing task window. Open the saved file only when it is no longer open. Preserve unrelated presentations.

Use the initial blank slide for page 1. Add subsequent pages inside the same open presentation, for example via `evaluate`:

```python
assert presentation.FullName == r'<absolute working PPTX path>'
page = presentation.Slides.Add(presentation.Slides.Count + 1, 12)
presentation.Windows(1).View.GotoSlide(page.SlideIndex)
```

Author pages sequentially. Navigate to the page being built, then apply small visible operations: title, evidence figure/table, interpretation, caption/source label, and notes. Keep screen updates enabled; do not hide the deck build in one long call. Use native geometry and embedded images with stable object names. Use `skills.populate_placeholder` or its MCP tool for text/rich formatting and `skills.add_speaker_notes` for notes. Use COM for shape geometry, image insertion, grouping, and font size/family. Never assign `TextRange.Text` or notes text directly. Geometry and font sizes in this skill are PowerPoint points.

Keep original evidence images intact; fit their full selected crop to the available area with preserved aspect ratio. Preserve scientific labels and source attribution. Prefer native editable tables/charts for explicit source data when available helpers can populate them correctly. Verify cell/series values; if a native target cannot be edited safely, report it and use a faithful, attributed source crop when available. Never invent missing values or flatten an entire slide to an image.

After meaningful changes and each page, save the same open presentation. Keep its path, document window, and existing slide IDs. Read current objects before revisions to preserve user edits. Do not create per-page PPTX files, reopen exports for refresh, or rewrite the open file through an offline builder. Final delivery uses `save` on the same presentation.

### Inspect and recover

After each page, use `slide_snapshot(include_screenshot=true)` to read objects, native tables/charts, and the actual rendered page. Open every returned screenshot. Check figures/panel labels, values/units, captions, source labels, text bounds, spacing, and alignment. Correct affected objects in place and reinspect. Save before running the XML audit; inspect every final slide again during final verification. Store screenshots in `output/validation/powerpoint/`.

If MCP fails, preserve the working file and window, inspect the failure, and retry once when recovery is possible. Report the failure. For ordinary PPTX delivery, continue locally from a separate working copy of the latest verified file, preserve user edits, render and open every final slide, and read back the saved content, tables, charts, and notes. If user edits exist only in the open window, protect them before continuing. For explicitly requested live editing, a specific window, or a specified tool, continue independent work and obtain consent before switching editing methods. A denied action remains subject to that denial.

## Default fast path

1. Extract metadata, abstract, headings, figure legends, and table captions with PyMuPDF.
2. Identify the paper type, argument, and candidate figures before high-resolution rendering.
3. Use low-resolution asset contact sheets only when figure locations are unclear.
4. Prepare only selected figure/table assets and check complete crops.
5. Open one working PPTX and build it visibly in that same PowerPoint window, page by page and object by object.
6. Inspect each page with MCP snapshots and opened screenshots; fix issues in place. Run the evidence, terminology, notes, language, and layout review plus the saved-file audit.
7. Save, read back the exact file without reopening its UI window, verify all final pages through MCP, and leave the same final presentation open.

Full supplementary extraction, all-page high-resolution paper rendering, OCR, and long helper scripts remain opt-in or justified exceptions. The required live slide inspection is part of the normal path.
