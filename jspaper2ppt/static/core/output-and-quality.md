# Output, attribution, and quality rules

## Citation and attribution rules

Include source information:

- title slide: paper title, authors if useful, journal/preprint server, year, DOI if available,
- figure slides: concise source labels such as `Source: Fig. 2b, Nature, 2024`,
- adapted or redrawn content: label as `Adapted from` or `Redrawn from`,
- do not remove original figure labels or alter scientific data.
- comparison methods: use the actual numbered references from the paper's bibliography (for example, `[12]`); never use a guessed or placeholder reference number.

Place source information visibly near figures and claims. Use speaker notes for fuller explanations, citations, and caveats that would crowd the slide.

## Output files

Generate a minimal but complete editable PowerPoint project by default.

### 1. `output/final_presentation.pptx`

The primary deliverable: a working widescreen PPTX with English titles, concise evidence-led copy, figures, captions, visible source labels, and conversational speaker notes. Text, shapes, tables, and charts should remain editable PowerPoint objects. Scientific source figures and complete transparent formula renders may remain images.

### 2. `output/qa_report.md`

A short quality report: deck creation status; slide count; React/PptxGenJS approach; figures inserted; missing or placeholder figures; figure-crop QA; notes and source labels; package validation method/result; rendering and visual-inspection method; slide order, text fit, design rhythm, issues found and corrected, remaining limitations, and any manual follow-up needed.

### 3. `output/assets/`

Local extracted/cropped paper figures and other assets used by the deck. Keep filenames descriptive and paths relative to the generator.

### 4. `output/asset_manifest.md`

Create when source figures or tables are extracted. Record asset filename; original figure/panel; source page or source file; extraction method; slide placement; crop rectangle or render method when known; whether titles, axes, legends, scale bars, table headers, and panel labels are preserved; and crop QA status.

### Optional files

Create these only when useful for review, debugging, or user-requested traceability:

- `output/build_deck.cjs` — reproducible React + PptxGenJS deck generator,
- `output/package.json` and lockfile — local dependency declaration when packages are not available in the configured runtime,
- `output/ppt_outline_en.md` — English outline: paper information, paper type, central argument, slide structure, and slide purpose,
- `output/figure_plan.md` — figure selection plan: figure/panel, what it shows, why it matters, recommended slide, English caption, and interpretation,
- `output/ppt_script_en_with_figures.md` — slide-by-slide content plan with purpose, layout, on-slide text, figure, takeaway, and notes,
- `output/final_presentation.pdf` — optional PDF export when the user requests it or it materially helps review.

## Quality rules

- Build the PPTX whenever the required runtime is available; do not stop at an outline or script.
- Use React for declarative slide composition and PptxGenJS for native PowerPoint elements. Do not rasterize entire slides from React or HTML.
- Do not fabricate results, methods, numbers, or figure details.
- Keep every English claim and factual phrase in slides and notes traceable to the paper, its figures, or its tables; quote or faithfully paraphrase without adding outside claims.
- Keep the deck at 20 slides or fewer. Limit the experimental-results section to one or two slides with the strongest comparison evidence and an original paper figure; do not include an ablation slide.
- For methods and algorithm papers, place the overall process or architecture figure near the deck midpoint and build the earlier and later sections around that visual anchor.
- Render every displayed equation in complete LaTeX style with KaTeX as a transparent SVG or high-resolution PNG. Never shorten formulas or use plain-text substitutes.
- Keep the theme minimalist and white. Align content regions intentionally; paired regions should have balanced heights and line spacing without unnecessary leading.
- Do not add expensive processing steps unless they improve the deck or were requested.
- Do not overload slides with text.
- Do not make result slides text-only when figures are available.
- Make every slide serve the paper's argument.
- Ensure figures are readable at presentation scale and selected crops preserve all scientifically necessary context. Cropped-off axes, legends, panel labels, scale bars, method labels, or table headers are blockers.
- Ensure text, captions, and figures do not overlap or clip at the chosen slide size.
- Keep figure sources visible and presenter notes attached to the intended PPTX slides.
- Ensure font hierarchy and visual rhythm are consistent without repeating one layout mechanically.
- Ensure English copy is concise, natural, presentation-ready, and source-specific; remove generic filler and repeated slogan patterns.
- Run at least one self-review and corrective revision pass; do not deliver a first draft with known high-severity defects.
- Validate the finished PPTX with the general `pptx` skill's validator, then render and inspect every slide. Include the method and remaining limitations in `output/qa_report.md`.

## Fallback rules

If only partial content is available, still create a useful PPTX structure when possible; clearly mark uncertainty or missing details; use placeholders only when a required figure is unavailable; do not invent exact values or claims; and explain the limitation in `output/qa_report.md`.

If the required runtime, PPTX validator, or slide renderer is unavailable, preserve the reproducible generator and all available assets; explain exactly what could not be built or verified in `output/qa_report.md`. Do not silently switch to another slide backend.
