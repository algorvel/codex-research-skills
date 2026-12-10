---
name: jspaper2ppt
description: Create an editable, source-grounded English PowerPoint presentation from a scientific paper, preprint, PDF, article text, figure legends, or reading notes, using React and PptxGenJS.
---

# Paper-to-PPTX — Router

This skill preserves the paper-reading, scientific-story, and figure-selection workflow of `nature-paper2ppt`, then authors an editable English PowerPoint with a minimalist white theme using React and PptxGenJS. The general `pptx` skill remains the reference for OOXML safety, rendering, and file validation.

## Routing protocol

### 1. Load the manifest and shared content layer

Read [manifest.yaml](manifest.yaml), then load all files listed under `always_load`. These include the paper-to-presentation principles, workflow, React/PptxGenJS toolchain and output rules, and terminology ledger used to keep model names, datasets, metrics, and abbreviations consistent.

### 2. Classify the paper type

Use the user's stated framing first; otherwise classify from the source:

- `discovery` — discovery or mechanism papers; question-to-evidence arc.
- `methods` — methods, AI, tools, or algorithms; problem-to-solution arc.
- `resource` — datasets, atlases, omics resources, or benchmarks; workflow-to-validation arc.
- `clinical` — clinical, population, or intervention studies; design-to-inference arc.
- `materials` — materials, chemistry, physics, or engineering; property-to-mechanism or design-to-performance arc.
- `review` — reviews, perspectives, commentaries, or meta-analyses; evidence-map arc.

State the selected paper type briefly before designing the slides so the user can correct it early.

### 3. Load the matching presentation arc

Read only the fragment mapped to the selected `paper_type` in `manifest.yaml`. Do not load all six fragments.

### 4. Build the English presentation using the source-grounded content workflow

Extract paper information; establish the argument and evidence; choose the appropriate narrative arc; plan slide order; select and crop figures; and write concise English slide content, captions, takeaways, and speaker notes. Every scientific claim, method name, value, definition, and caveat in the slides and notes must come from the original paper or its figures/tables. Use exact source wording when useful, or a faithful paraphrase when needed for clarity; do not add outside facts or strengthen the authors' claims. Follow a user's explicit language override for a particular task.

For methods and algorithm papers, make the overall architecture or process diagram the deck's central anchor near the midpoint. Use earlier slides to establish the problem and need for the method, then use later slides to trace and explain its stages before presenting the key evidence. Speaker notes must tell this whole story in conversational, presentation-ready English, including transitions between slides and the complete input-to-output flow.

In the JavaScript generator, write each slide's speaker notes in a backtick-delimited template literal with actual line breaks. Keep source lines short by breaking at natural sentence or clause boundaries. Use blank lines between paragraphs when the script moves to a new point.

Keep the entire deck at 20 slides or fewer. Limit the experimental-results section to one or two slides showing the most informative comparisons. Include the paper's strongest comparison figure and identify comparison methods with their actual bibliography references (for example, `[12]`). Do not include an ablation slide.

Use a clean, minimalist white theme with dark readable text and restrained accent colors. Render every equation shown in the deck in complete LaTeX style. For equation appearance, put the source in a real Markdown `$$ ... $$` display-math block, parse it with the deck's Markdown math renderer, wait for fonts/layout to settle, then take a transparent screenshot cropped tightly to the rendered equation and embed that image in the PPTX. Keep the full mathematical content; do not abbreviate, simplify, or replace formulas with plain-text approximations. Do not render the LaTeX string directly as a standalone KaTeX document or add decorative formula styling; do not capture surrounding page content. Inspect the formula in the rendered slide at presentation scale and adjust its image box to preserve legibility and aspect ratio.

Apply the loaded material in this order:

1. Core principles — scientific argument, lean source reading, English-by-default output, source fidelity, and consistent terminology.
2. Paper-type arc — narrative order and slide structure.
3. Workflow — run the nine steps end to end.
4. Output and quality rules — editable PPTX implementation, review, and delivery.

### 5. Load design and figure references only when needed

- For composition, visual rhythm, typography, or on-slide text budget, read [references/design-and-layout.md](references/design-and-layout.md).
- For figure selection, extraction, cropping, and traceability, read [references/figure-assets.md](references/figure-assets.md).
- For React/PptxGenJS implementation, rendering, speaker notes, and export checks, read [references/pptxgenjs-react-build-and-qa.md](references/pptxgenjs-react-build-and-qa.md).

## Output contract

For formula screenshots, embed KaTeX fonts in the rendered page or serve fonts from the page's HTTP origin. `page.setContent()` cannot load local `file://` fonts; `document.fonts.ready` can resolve after font failure. Require used formula fonts to have status `loaded` and fail the build on fallback-font conditions. See the font-loading requirement in [the build reference](references/pptxgenjs-react-build-and-qa.md).

The primary deliverable is `output/final_presentation.pptx`, with local paper figures under `output/assets/`. Build slide content as React component trees and map those components to native PptxGenJS text, shapes, tables, and charts; do not rasterize entire React slides. Formula images are allowed as a focused exception; keep their backgrounds transparent and their original mathematical content complete. Include `output/build_deck.cjs` when useful for reproducibility, plus `output/qa_report.md` and `output/asset_manifest.md` when figures are used. Create a PDF only when requested or materially useful for review.
