# Toolchain policy and fast path

## Toolchain policy

Keep paper-reading and figure-extraction separate from slide authoring:

- PyMuPDF for PDF metadata, text extraction, page rendering, and page-level crops,
- Pillow or an equivalent image library for selected crops and contact sheets,
- React for declarative slide composition,
- PptxGenJS for editable native PowerPoint text, shapes, tables, charts, notes, and image placement,
- KaTeX for rendering complete mathematical equations as transparent formula assets,
- LibreOffice/Poppler or another reliable PowerPoint renderer for visual QA.

Use a React component tree as a structured slide description, then map supported components to native PptxGenJS operations (`addText`, `addShape`, `addImage`, `addTable`, `addChart`). Do not render complete slides to screenshots; only source-paper figures and genuinely non-editable scientific visuals should remain images. Prefer native tables/charts whenever values are explicit and a faithful recreation is practical.

Load the configured workspace dependency runtime when available. Resolve `pptxgenjs`, `react`, and `react-dom` from that runtime; when equations are included, also resolve `katex`. If a required package is missing, install it as a project-local dependency and preserve a package manifest/lockfile for reproducibility. Avoid global installs.

Set a widescreen 16:9 layout and a white slide background before adding slides. Use project-local output paths and relative asset references in the generator. Add presenter notes through PptxGenJS speaker-note support. Follow the general `pptx` skill for XML safety, unsupported features, package validation, conversion, and visual inspection.

### Equation rendering

Render each complete source equation as a Markdown display-math block with KaTeX. Keep all terms, operators, indices, superscripts, limits, and conditions intact. Embed the KaTeX fonts in the preview page or serve them from the same HTTP origin. Before taking a screenshot, require every used formula font to be loaded. Stop the build on a font loading failure. Follow the [build reference](../../references/pptxgenjs-react-build-and-qa.md#required-equation-font-loading) for the browser checks.

Capture a tight, high-resolution, transparent PNG of only the formula and store it under `output/assets/formulas/`. Keep the slide itself editable, preserve source equation numbering when needed, and inspect the formula for missing glyphs, clipping, and legibility on the rendered slide. If KaTeX is unavailable in the configured runtime, add it as a project-local dependency.

## Default fast path

For a normal selectable-text paper PDF, use the shortest complete path:

1. Extract metadata, abstract, headings, figure legends, and table captions with PyMuPDF.
2. Identify the paper type, argument, and candidate figures before rendering high-resolution pages.
3. Render low-resolution contact sheets only when figure locations are unclear.
4. Render high-resolution images only for selected figure/table pages and crop only assets that will appear in the deck.
5. Build `output/final_presentation.pptx` from React slide components and PptxGenJS native elements; keep the generator in `output/build_deck.cjs` when useful for reproducibility.
6. Run the self-review and revision loop: inspect crop quality, slide density, source labels, notes, rendered slides, and figure readability; fix high- and medium-severity issues before delivery.
7. Validate the PPTX package, render the deck to PDF or images, and inspect every slide. Create a PDF deliverable only when requested or useful for review.

OCR, full supplementary extraction, all-page high-resolution rendering, long script files, and bulk image recreation are opt-in or justified exceptions, not defaults.
