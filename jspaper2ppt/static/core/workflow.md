# Workflow

Run these nine steps for any paper-to-deck job. The paper-type fragment loaded for this job sets the narrative arc; this workflow is the shared spine. Deep design, figure, and self-review material lives in the on-demand references named below.

## Step 1. Read and extract source material

Extract, when available: title, authors, journal/preprint server, year, DOI; field and subfield; paper type; central problem and knowledge gap; main claim or thesis; study design, workflow, model, dataset, or experimental system; key methods and controls; main results and quantitative findings; key figures, tables, figure legends, and complete equations; validation, robustness, sensitivity analyses, and limitations. All factual English wording in the deck and speaker notes must be grounded in this source material.

Do not invent missing numbers, mechanisms, datasets, or figure details. Use a two-pass reading strategy: first capture metadata, abstract, headings, figure legends, and table captions; then read only the result and methods pages needed to support the slides. Start the Terminology Ledger here.

## Step 2. Classify the paper and choose the presentation logic

The router detected the `paper_type` axis and loaded the matching arc fragment. Confirm the classification against the source, then follow that fragment's arc (`claim-first`, `question-to-evidence`, `problem-to-solution`, `workflow-to-validation`, or `evidence-map`) when ordering slides.

## Step 3. Build the English presentation plan

Plan no more than 20 slides, including the cover and closing slide. A 12-16 slide deck is a useful starting point for a 15-20 minute report; shorten it for a brief talk. Use the paper-type arc without forcing a fixed template. Limit the experimental-results section to one or two slides with the strongest comparison evidence; include the paper's effect figure and actual reference numbers for comparison methods, and omit ablation slides.

For methods and algorithm papers, position the overall architecture or process diagram near the middle of the deck. Build toward it with the problem, inputs, and motivation; then move from this central overview into the modules or stages, outputs, and key comparison evidence.

Before authoring, plan the visual rhythm: assign each slide a visual role and a composition type, and avoid repeating the same role/composition too often. For the composition-type catalogue and the rule against single-layout-family decks, open `references/design-and-layout.md`.

## Step 4. Select figures as evidence, not decoration

Prioritize figures that carry the argument: design/workflow, main evidence, validation/robustness, mechanism/model/synthesis, then practical/conceptual implication. Prefer a few readable key panels over many unreadable full figures. For the full selection checklist, open `references/figure-assets.md`.

## Step 5. Extract and prepare figure assets

Extract or render only selected figures, crop dense panels, keep original data visuals unchanged, save under `output/assets/figures/`, and record traceability in `output/asset_manifest.md`. For a standard 10-14 slide deck, usually select 4-8 assets. Use editable PowerPoint tables or native charts for explicit values when a faithful visual recreation is useful; otherwise preserve the paper's original table or chart as a crop. Run the figure-crop self-check before insertion. A crop that removes panel letters, axes, legends, scale bars, method labels, table headers, or scientifically necessary annotations is a high-severity defect and must be re-extracted, expanded, or split across slides. Full selection, crop, and self-check rules are in `references/figure-assets.md`.

## Step 6. Write slide-by-slide content

For each slide write: an English title, slide purpose, suggested layout, concise on-slide copy, selected figure/table asset if any, English caption/source label, and conversational speaker notes. Keep scientific terminology and claims traceable to the original paper; exact quotes or faithful paraphrases are both acceptable. Notes should sound natural aloud, connect the prior slide to the current one, explain the visual or method stage, and lead into the next step. For methods papers, the notes must narrate the complete input-to-output process around the central overview diagram. Each slide makes one point.

Respect the on-slide text budget: write for the slide, not the manuscript; most explanation belongs in speaker notes. Order each result slide as hero evidence first, then a narrow interpretation rail, then only the minimum labels. The detailed text budget, evidence hierarchy, layout-adaptation, anti-template, archetype, title, and density rules are in `references/design-and-layout.md`.

## Step 7. Build the PowerPoint presentation

Create `output/final_presentation.pptx` as the primary deliverable and place the generator at `output/build_deck.cjs` when useful for reproducibility. Use React component trees to describe slide structure, then map those components to native PptxGenJS text, shapes, images, tables, and charts. Do not rasterize complete React/HTML slides. Keep local figure and formula assets under `output/assets/`, use a consistent 16:9 canvas, clean white background, aligned regions, readable English typography, visible source labels, and conversational speaker notes on the appropriate slides.

Render every complete equation in a Markdown preview. Verify that its math fonts loaded before capturing the equation as a transparent PNG. Follow the [build reference](../../references/pptxgenjs-react-build-and-qa.md) for implementation and verification.

## Step 8. Self-review and corrective revision loop

After the first draft, run an explicit defect-finding pass: inspect the generator, selected assets, PPTX package, and rendered slides; write a severity-graded defect list (`high`/`medium`/`low`) with slide numbers; fix every high-severity issue and every reasonable medium one; render again after revisions; and update `output/qa_report.md`. Check that the deck has at most 20 slides, the experiment section has one or two pages and no ablation slide, the overview is near the midpoint, English content is source-grounded, notes explain the main flow, equations are complete and legible, and regions align with balanced spacing. Use the PPTX checklist in `references/pptxgenjs-react-build-and-qa.md`.

## Step 9. Final verification

Run the PPTX package validator and verify `output/final_presentation.pptx` contains the planned slides, notes, source labels, and local images. Convert it to PDF or slide images with the available office renderer and inspect every rendered slide at presentation scale, then scan the deck at slide-sorter scale. Do not deliver a draft with unresolved high-severity issues; document any remaining limitation in `output/qa_report.md`.
