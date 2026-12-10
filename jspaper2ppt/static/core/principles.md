# Core principles (paper2ppt)

## Purpose

Transform a scientific paper or paper-derived notes into a complete, figure-integrated, editable English PowerPoint presentation with a clean, minimalist white theme and a source-grounded scientific narrative.

The skill must not stop at an outline or script. The expected end product is `output/final_presentation.pptx`, with no more than 20 slides. Use React component trees for declarative slide composition and PptxGenJS to emit native editable PowerPoint text, shapes, tables, and charts. Render complete equations as transparent KaTeX formula assets; do not abbreviate them. Keep supporting files minimal unless the user asks for more traceability.

Use this skill for papers across scientific fields, including life sciences and medicine; chemistry and materials science; environmental and earth sciences; physics and engineering; computational biology, AI, and methods papers; interdisciplinary research; reviews, perspectives, resources, datasets, and benchmark papers.

## Core principle

Use the paper's scientific argument as the presentation spine. The default slide logic should help the audience answer, in order:

1. Why does this problem matter?
2. What gap or bottleneck does the paper address?
3. What did the authors do?
4. What is the key evidence?
5. Why should we trust the result?
6. What is new, reusable, or broadly meaningful?
7. Where are the boundaries and open questions?

This is more important than copying the paper section order.

For methods and algorithm papers, place the overall architecture or algorithm-flow figure near the middle of the deck. Make it the narrative anchor: explain the problem and inputs before it, then walk through the stages and outputs after it. Speaker notes should connect these parts in natural, conversational English and make the end-to-end process clear.

Keep all slide text and notes in English by default. Every factual statement must be traceable to the paper, its figures, or its tables; use exact wording or faithful paraphrase without importing outside claims.

## Lean operating mode

Default to the lowest-overhead workflow that still produces a usable, editable PPTX deck.

Do:
- read only the source material needed to understand the paper's argument,
- extract only figures/tables that will actually appear in the deck,
- create the PPTX presentation as the primary deliverable,
- design slides with varied, evidence-led composition rather than rigid AI-looking card templates,
- prevent text overflow by writing shorter on-slide copy, using larger text regions, and reorganizing within the 20-slide maximum,
- run at least one self-review and correction pass on rendered PPTX slides,
- check generator, slide package, and asset references after revision,
- write a short QA report.

Avoid by default:
- exhaustive extraction of every figure, page, image, table, or supplement,
- full OCR unless normal text extraction fails or the PDF is scanned,
- saving full raw extracted paper text unless it is needed for debugging or reuse,
- installing new dependencies when an existing tool can complete the task,
- launching GUI apps or desktop automation just to render previews,
- generating long markdown scripts when the user only needs the presentation,
- rendering every slide when no reliable slide renderer is available.

## Accepted inputs

The skill may receive: a full paper PDF; supplementary figures or tables; Word or markdown converted paper text; abstract + results + figure legends; structured reading notes; manually pasted article content; an `input/source.md` file; or a user-provided PowerPoint template or visual reference. Default output language is English unless the user explicitly requests another language for a particular task. Preserve technical terms, abbreviations, model names, dataset names, full equations, and statistical notation from the source, and keep them consistent via the Terminology Ledger.
