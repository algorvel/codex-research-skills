# Design and layout

Open this reference when planning visual rhythm, writing slide content, or building the PowerPoint deck. It holds composition, typography, alignment, and anti-template rules.

## Plan the visual rhythm

Before authoring, assign each slide a role and a composition. For methods and algorithm papers, place the overall architecture or process diagram near the deck midpoint. Build toward it with the problem and inputs; build away from it through modules, outputs, and the key comparison evidence.

Useful compositions include:

- `figure-dominant`: one figure owns the slide; text stays in a quiet margin or bottom strip,
- `process-wide`: a full-width workflow with short stage labels,
- `claim-led`: one source-grounded claim with a few supporting details,
- `comparison`: a paper figure or editable table with a concise conclusion,
- `discussion`: an open layout with a few specific limitations or implications.

Do not repeat one layout family throughout the deck. Avoid generic card grids, metric pills, decorative dashboards, and symmetrical columns when they do not fit the evidence. Vary layouts according to each figure's aspect ratio, density, and role.

## On-slide text and evidence

Write for the slide, not for the manuscript. Keep titles short, prefer one-line titles, and use only the labels and callouts needed to read the evidence. Move fuller explanation into speaker notes. All English claims and facts in slides and notes must come from the source paper, its figures, or tables; exact wording or a faithful paraphrase is acceptable, while unsupported background claims are not.

For result slides, place the strongest evidence first: the paper's figure/table, then a concise interpretation, then minimal labels. Keep citations attached to the figure or comparison method. Use the actual numbered references in the paper (for example, `[12]`), never a guessed number or literal placeholder.

Keep the experimental-results section to one or two slides. Choose the comparison results that best demonstrate the paper's main finding, include the original effect figure, name the compared methods, and omit ablation slides.

## Layout and alignment

Choose layout from the evidence rather than defaulting to a 50/50 split:

- use full-width visuals for wide or complex evidence,
- use a tall visual with a narrow text rail when the figure is vertical,
- use top/bottom stacking when the figure needs horizontal room,
- use asymmetric splits when one side clearly carries more weight,
- split a dense figure instead of shrinking it until labels become unreadable.

Use stable guides for the title, main figure, caption/source label, interpretation area, and footer. Align edges and baselines deliberately. For paired content regions, keep their top and bottom edges visually aligned, balance their heights, and reduce excessive line spacing so one side does not feel looser or taller than the other. Center the main overview diagram and its stage sequence; center other content only when it strengthens the hierarchy.

Attach captions and source labels to the figure they describe. Avoid orphan text, floating sources, inconsistent gutters, and large unused areas. Use whitespace to separate content roles, not to create empty symmetry.

## White theme and typography

Use a minimalist white background, dark readable text, and one restrained accent color (a second muted accent is acceptable when it carries meaning). Avoid gradients, stock decoration, unnecessary frames, and marketing-style section slides. Keep contrast strong and hierarchy clear.

Use a clear title/body/caption hierarchy. Prefer readable sizes at presentation distance; as a starting point, use roughly 28-36 pt titles, 18-24 pt body text, and 9-12 pt source/caption text, adjusting for the chosen font and slide size. Use one primary sans-serif family with a consistent companion for math or symbols. Keep labels and metrics from competing with the main figure.

## Formula rendering

Every equation shown in the deck must be complete and faithful to the source, rendered in LaTeX style with KaTeX. Preserve all terms, operators, indices, superscripts, limits, and conditions; do not abbreviate or replace the expression with a textual summary. Use an equation-only transparent SVG or high-resolution transparent PNG. Never place a white rectangle behind the formula. Keep formula scale and surrounding whitespace balanced, and verify the expression remains readable after insertion into the slide.

## Speaker notes and narrative flow

Write speaker notes as a natural spoken script in English, not as a copy of the slide bullets. Every factual statement must remain grounded in the paper. Each slide's notes should connect from the previous point, explain the current evidence or method stage, and lead into the next point. For methods papers, use the central overview to narrate the complete input-to-output path, then explain how later slides unpack the stages and validate the result.

## Final layout check

Inspect every rendered slide at presentation scale and the full deck at slide-sorter scale. Check text fit, image legibility, formula rendering, citations, line spacing, aligned region heights, slide order, and whether each note advances the same story as its slide. No clipping, overlap, unreadable formula, or untraceable claim should remain.
