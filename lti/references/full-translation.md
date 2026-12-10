# Full-text translation workflow bundled with LTI

Use this reference whenever the user asks to translate, read, or explain a research paper. LTI includes a local copy of the source-map-first full-text translation method under `translation-method/`; this workflow adapts it to LTI's existing `translation/translate.md` layout. Do not require or load the separately installed `nature-reader` skill.

## 1. Load the translation method

Before processing a paper, read `translation-method/manifest.yaml`, every file listed under `always_load`, and the source-format fragment selected by the manifest. Load the local on-demand figure/table or output-schema references when needed. For PDF inputs, also load the `pdf` skill before extraction. Apply the bundled method's extraction and completeness rules while keeping LTI's filenames, paper manifest, and separate explanation document.

Detect whether the source is selectable-text PDF, scanned PDF, HTML, DOI/arXiv, or pasted text. Resolve DOI/arXiv sources first, then follow the resolved format. Briefly state the detected source format to the user before processing.

## 2. Check for a matching open Chinese version first

Follow section 3, “Search for an existing open Chinese version before translating,” in LTI's `SKILL.md`. Do this before drafting translations. Record searches and source/license/version decisions in `translation_notes.md`; if no complete reusable Chinese version is found, continue below.

## 3. Build a source inventory before translating

Process the entire available source, not a sample. Extract all pages and reconstruct natural reading order, especially for two-column PDFs. Inspect page renders wherever extraction may have lost columns, math, captions, tables, footnotes, or text embedded in figures.

Create a page-by-page inventory before drafting. Give stable IDs in reading order: `S001...` for headings and prose, `E001...` for displayed equations, `C001...` for captions, `F001...` for figures, `T001...` for tables, `N001...` for notes/footnotes, and `R001...` for references. Preserve each block's source page and nearby references. The final source map should list every block, its original content, Chinese translation, page, order, type, confidence, and related figure/table IDs.

Inventory front matter and all back matter too: title, authors and affiliations, abstract, keywords, section headings, body paragraphs, algorithms, equations, tables and notes, figure captions and legible embedded labels, acknowledgements, appendices, disclosures, funding, data/code statements, and the complete reference list. Exclude only repeated publisher furniture that carries no article content; retain bibliographic identifiers and publication metadata.

## 4. Translate paragraph by paragraph

The default reader is bilingual and aligned at paragraph/block level. For every substantive source block, preserve the original and add a faithful Chinese translation immediately beside or below it. Keep paragraph order, section structure, evidence, caveats, quantitative details, citations, symbols, units, and technical identifiers. Translate every sentence; do not summarize, merge distinct claims, replace prose with takeaways, or leave a paragraph represented only by a heading.

Use stable anchors and page references, for example:

```markdown
<a id="S001"></a>
**Source:** p.1 S001

**Original:** [complete source paragraph]

**中文：** [faithful Chinese translation]
```

If the user explicitly requests Chinese-only output, omit the visible English blocks but retain the stable anchors, page map, and complete source-to-translation audit in `source_map.json`.

Build a terminology ledger before drafting. Choose one Chinese equivalent for each recurring term, define acronyms on first use, preserve notation, and record genuine symbol collisions. Apply these choices consistently in the translation and explanation. Keep translator notes clearly separate from translated source text.

## 5. Preserve equations, figures, and tables

- **Equations:** Preserve each displayed equation in its original mathematical form, with its equation number, and translate all surrounding prose. Do not replace equations with `[公式省略]`, a paraphrase, or an empty numbered placeholder unless the user explicitly requests omission. Prefer faithful extracted LaTeX/MathML. If extraction is unreliable, inspect the rendered source and either transcribe and verify the exact equation or place a tight equation crop with a source anchor. If neither is possible, mark that exact equation and page as unresolved in the translation and notes; keep the task in draft status. Preserve inline math and notation.
- **Figures:** Crop each figure tightly into `translation/assets/` when the source and tools permit; place it near the first substantive discussion, with stable figure and caption IDs. Keep the original caption and its Chinese translation together. Translate every legible English word/label embedded in the image; preserve proper names, abbreviations, symbols, and numeric values. Add a short reading note only as a clearly separate note, never as a substitute for the caption or image. If cropping is not feasible, give the exact source page and figure anchor, translate the full caption and visible labels, and record the limitation.
- **Tables:** Preserve every row, column, cell, unit, note, and relationship. Recreate a clean Markdown table when the content is extractable; otherwise crop the table and provide a complete transcription where readable. Never replace a data table with a prose summary.
- **Algorithms and code:** Preserve executable syntax, identifiers, and exact values. Translate comments and surrounding explanation without changing behavior. Clearly label explanatory pseudocode as pseudocode.
- **References:** Include every reference. Preserve author order/names, citation key, venue, year, volume, pages, DOI, and other identifiers. Translate descriptive titles alongside the exact original title; do not normalize away differences in the source citation.

## 6. LTI output layout

Keep LTI's established locations and the `paper.json` fields:

```text
<paper-folder>/
├── <paper>.pdf
├── paper.json
├── translation/
│   ├── translate.md          # primary full-text bilingual reader
│   ├── source_map.json       # all source blocks and page anchors
│   ├── translation_notes.md  # terminology, extraction confidence, unresolved items
│   └── assets/               # figure/table/equation crops when needed
└── explain/
    └── <PaperName>.md        # separate beginner-friendly explanation
```

The `translate.md` must have a metadata header, a page/section index for long works, paragraph-level aligned blocks, figures/tables near the relevant discussion, original/Chinese captions, and a compact recurring-terms table. `source_map.json` must parse as JSON and use the same stable IDs as the Markdown. `translation_notes.md` records the source version, coverage, terminology decisions, crop/OCR confidence, and every unresolved or unreadable region. A clean extraction may state that none remain; do not claim this without checking.

## 7. Completeness audit before delivery

Compare the final translation against the source page by page and block by block:

1. Every inventoried source ID appears once in the translation or has an explicit unresolved note; every page with article content is represented.
2. Every original paragraph has its complete Chinese counterpart. Verify no sentence, clause, list item, heading, footnote, or qualifying phrase disappeared during layout reconstruction.
3. Equation IDs and mathematical content are present and exact; every figure/table/caption and its labels or cells are covered; references and in-text citation numbers are complete and consistent.
4. Section and figure/table order follows the source's reading order, even if a layout-aware placement moves an image next to its first substantive discussion. Keep the original page anchor.
5. Check terminology consistency, relative links, image assets, JSON validity, and manifest paths. Compare the source inventory count with translated block count.
6. Only then describe the translation as complete. If any block remains uncertain, disclose the exact page/ID and label the artifact as a draft rather than hiding the gap.

The explanation document supplements the translation; it never replaces it. Explain equations in plain language in the explanation, but keep the actual source equations in the translation.
