# React + PptxGenJS build and QA

Read this reference for steps 7-9 of the workflow: composing slides, adding speaker notes, generating PPTX, validating the package, and inspecting rendered slides.

## Authoring model

Use React as a declarative component model and PptxGenJS as the native PowerPoint renderer. React does not need to render a browser UI. Define a small vocabulary of semantic components (for example `Text`, `Image`, `Shape`, `Table`, `Chart`, and layout groups), compose slides with `React.createElement` or JSX, then recursively map those nodes to the corresponding `slide.addText`, `addImage`, `addShape`, `addTable`, or `addChart` calls.

The `.pptx` must contain editable PowerPoint text, shapes, tables, and charts wherever the content permits. Paper figures can be embedded as original image assets. Do not screenshot or rasterize whole slides from React/HTML and insert them as slide backgrounds. Do not create a parallel Reveal.js/HTML deck unless the user separately requests one.

Prefer a compact, reproducible generator at `output/build_deck.cjs`. Keep layout data and styles close to the React components that use them. Preserve source notes and all scientific values from the approved slide plan. Set `pptx.layout = 'LAYOUT_WIDE'` before creating slides. Use fresh option objects per PptxGenJS call because the library may mutate them.

Use readable English fonts and leave generous width/height slack. Set a minimalist white slide background and a restrained palette. Keep each slide on one 16:9 canvas, use relative asset paths from the generator, and attach conversational English presenter notes with PptxGenJS `slide.addNotes(...)` rather than visible paragraphs.

For methods or algorithm papers, place the overall architecture/algorithm diagram near the deck midpoint. The notes should use it to explain the end-to-end path from inputs through stages to outputs, and connect that explanation to the slides before and after it.

## Build sequence

1. Load the configured Node runtime and resolve `pptxgenjs`, `react`, and `react-dom`. If React is unavailable, add it as a project-local dependency and save the manifest/lockfile; do not install globally.
2. Set a theme and `LAYOUT_WIDE` before adding slides.
3. Build each slide as a React component tree. Give slide-level metadata a title, source/citation, and optional notes.
4. Map semantic component nodes into editable PowerPoint objects. Use native PowerPoint tables/charts for explicit numeric comparisons when practical.
5. Add figure assets with preserved aspect ratio and visible source labels.
6. Put each complete source equation in a real Markdown `$$ ... $$` display-math block and render it through the deck's Markdown math parser/renderer. Wait for web fonts and layout to settle, then screenshot only the rendered equation element with a transparent background and tight crop; do not render the LaTeX string directly as a standalone KaTeX document, include page chrome, or add artificial padding. Store the resulting transparent PNG under `output/assets/formulas/` and add it to the relevant React-described slide while preserving its aspect ratio. Never abbreviate equations or use text approximations.
7. Add speaker notes, then write `output/final_presentation.pptx`.

### Required equation font loading

When using Playwright `page.setContent()`, a `file://` base URL does not allow local KaTeX font files to load. This produces screenshots with fallback fonts even after `document.fonts.ready` resolves. Embed the font URLs in the KaTeX CSS as `data:font/woff2;base64,...` (or serve the page and fonts from the same HTTP origin). Before capturing each equation, inspect `document.fonts`: every used font must have status `loaded`, and `KaTeX_Main` must be among them. Abort the build on a used font with status `error`. Waiting for `document.fonts.ready` alone is insufficient. Visually compare serif shapes, bold W, subscripts, and brackets against the supplied Markdown reference before reporting success.

Avoid known PptxGenJS footguns: omit `#` from hex colors; use `margin: 0` when precise text alignment matters; never reuse mutable style option objects; do not position objects outside the slide; and use native chart options that produce valid OOXML. See the general `pptx` skill for further API and XML constraints.

## Required structural QA

Run the PPTX skill validator after each final build:

```bash
python <PPTX_SKILL_DIR>/scripts/office/validate.py output/final_presentation.pptx
```

Check that:

- the package validator reports no errors,
- the deck has at most 20 slides and follows the planned sequence,
- for methods papers, the overall process figure is near the deck midpoint,
- the experimental-results section spans no more than two slides and has no ablation slide,
- all intended source figures are embedded and no placeholder remains,
  - every equation is complete and source-faithful; its transparent image is a tight screenshot of the rendered Markdown display-math element and remains clear at presentation scale,
- notes are attached to the correct slides,
- notes are conversational, source-grounded, connect the slides, and explain the main process end to end,
- visible source labels match the cited paper figures/tables,
- comparison-method citations use real numbered references from the paper,
- all tables and charts retain readable labels and values.

Extract slide text with `markitdown` when available and inspect it for omissions, wrong ordering, malformed symbols, and placeholder text. Do not treat a successful package validation as visual QA.

## Rendered-slide QA

Render the deck to PDF with the PPTX skill's LibreOffice wrapper, then render the PDF pages to images (for example using `pdftoppm`). Inspect every slide at presentation scale and a contact sheet at sorter scale. Check especially for:

- text overflow, clipping, or unintended line wraps,
- overlapping text, images, tables, or captions,
- insufficient slide-edge margins or cramped gutters,
- figure labels and source attributions that became unreadable,
- font substitutions that change text width,
- varied visual rhythm and readable emphasis,
- correct slide count/order and appropriate source-note placement.

Fix high-severity issues and reasonable medium-severity issues in the React composition/generator, rebuild, revalidate, rerender, and inspect the changed slides again. Record the actual structural and visual QA in `output/qa_report.md`. If rendering or validation is unavailable, state the limitation plainly rather than implying the deck was verified.
