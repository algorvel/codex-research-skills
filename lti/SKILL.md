---
name: lti
description: "Find or download research papers, create an organized paper workspace, produce source-anchored full-text Chinese translations, and write detailed explanations. Use when a user asks to download, translate, read, or explain a paper."
metadata:
  short-description: "Download, fully translate, and explain research papers"
---

# LTI Paper Pipeline

Complete the requested paper workflow: identify and verify the source, keep the paper in an organized workspace, translate the entire available paper, and write a separate grounded explanation. A summary is never a substitute for a requested full translation.

## 1. Translation standard: current Codex model and PDFMathTranslate

For PDF translation, use the self-contained bridge and instructions bundled here: read [references/pdfpapertranslate.md](references/pdfpapertranslate.md) and run `scripts/codex_bridge.py` from this skill. The current Codex model translates the extracted paragraphs; the upstream PDFMathTranslate package handles extraction and PDF layout. Do not fall back to Google, Ollama, another model or the old `translation-method` instructions. Produce a translated PDF and a complete Chinese-only `translation/translate.md`; do not deliver bilingual output. The PDF translation and Markdown share a paragraph map, with Markdown independently audited and supplemented against the source. Preserve references to equations, figures, tables and citations even when the equation or image is omitted. Load the PDF skill when available.

The old `references/translation-method` files are retained as historical material and are not the active translation workflow.

## 2. Identify and acquire the paper

- Accept a DOI, title, publisher/preprint URL, local PDF, or a paper clearly identified in the conversation. If the target cannot be identified uniquely, ask one concise question before creating files.
- Search the workspace first for the same DOI/title. Continue the existing paper workspace where appropriate, inspect existing translations and explanations, and preserve useful material while fixing omissions. Respect an explicit output path. Otherwise follow the workspace's paper taxonomy and naming convention.
- If the source is not local, use current web lookup to identify the publisher or preprint record, then obtain the PDF from an official open source or the user's already-authorized access. Verify title and identifier against the requested paper. Do not bypass access controls or substitute an unrelated version. If no lawful full text is available, ask the user to provide the PDF and continue once available.
- Save the source PDF with a readable title/identifier filename. Record source URL, DOI or stable identifier, and version/date. Do not download supplementary material unless requested.
- Briefly tell the user the detected source type (PDF text, scanned PDF, HTML, DOI/arXiv, or pasted text) before processing; resolve DOI/arXiv first, then handle the resolved source format.

## 3. Search for an existing open Chinese version before translating

After identifying the English paper and before translating it, search for an existing Chinese full-text version or complete Chinese translation. Search by exact English title and variants, DOI/arXiv ID, authors, and venue; include GitHub, the authors' project pages or repositories, arXiv HTML/PDF/source, and other clearly attributable open repositories. Use current web search when needed.

- Verify that a candidate is the same work and version using title, author list, DOI/arXiv ID, and publication/version details. A similar title or a Chinese abstract alone is not a matching full-text version.
- Prefer a complete, openly accessible Chinese version whose reuse terms are stated. Record its stable URL, version, and license or reuse status in `translation_notes.md`.
- If a complete reusable Chinese version exists, use it as the translation basis instead of translating the same prose from scratch. Compare it against the English source page by page and block by block; restore any omitted text, captions, tables, references, or changes between versions, and create LTI's source map and output files.
- If only a partial version is found, use it as a terminology/reference aid for the covered passages, then translate all missing or mismatched blocks using the bundled PDFMathTranslate bridge and the current Codex model. If its identity, completeness, provenance, or reuse permission is unclear, do not copy its text wholesale; note the candidate and proceed with the existing translation workflow.
- If no matching usable Chinese version is found, record the search scope and result briefly in `translation_notes.md`, then follow the current-model PDF translation process in section 5.

## 4. Create the paper workspace

### Assign one shared content category

For every paper added to the Paperhybrid library, classify it before writing its root `paper.json`:

1. Read the shared taxonomy with `python3 reference/paper/lti.skill/scripts/paper_taxonomy.py get --root <project-root>`. It checks the running Paperhybrid API first (ports 8281, 8080, then 8282, or `PAPERHYBRID_API_BASE`) and falls back to `reference/paper/paperhybrid-taxonomy.json`. Keep the returned `source` and `apiBase` so any taxonomy change is saved back to the same store.
2. Compare the paper's title, abstract, keywords and main task against the configured `contentCategories`. Prefer an existing broad category whenever the task is semantically the same; do not create a new label just because the title uses different wording. Choose the paper's main task, not a secondary technique or venue.
3. Use these canonical matches to avoid near-duplicates: low-light/low-illumination enhancement or restoration, including event-camera low-light enhancement, is `低光增强`; multimodal image matching and image matching/registration are `图像匹配`; ordinary image dehazing is `图像去雾`, while remote-sensing dehazing is `遥感去雾`. Treat phrases such as “low-light image enhancement” and “low-light image restoration” as the same topic when the paper's main task is low-light enhancement.
4. If no configured category fits, create one concise Chinese label of at most four characters, preferably a task name. First check for synonyms or a broader configured parent. Add the new value to `contentCategories` through the same store returned in step 1, then put that exact canonical value in `paper.json`. Do not leave a one-off verbose category in the manifest.

To save a changed taxonomy, write the complete options as JSON to a temporary file and pass that JSON on stdin to `paper_taxonomy.py save`; use the `source` and `apiBase` reported by `get`. For example, when the API is active, run `python3 reference/paper/lti.skill/scripts/paper_taxonomy.py save --root <project-root> --source api --api-base <apiBase> < taxonomy.json`; when the API is unavailable, use `--source file`. The saved JSON contains `paperTypes` and `contentCategories` arrays.

Use the established project layout unless the user requests different filenames:

```text
<paper-folder>/
├── <paper-title-or-id>.pdf
├── paper.json
├── translation/
│   ├── translate.md
│   ├── <paper-id>-zh.pdf
│   ├── source_map.json
│   ├── translation_notes.md
│   └── assets/                 # figure/table/equation crops when needed
└── explain/
    └── <PaperName>.md
```

The paper workspace must contain a `paper.json` reader manifest at its root so the local Paperhybrid library can display the paper:

```json
{
  "id": "short-lowercase-slug",
  "title": "Paper title",
  "authors": ["First Author", "Second Author"],
  "year": 2026,
  "category": "classic",
  "contentCategory": "低光增强",
  "pdf": "paper.pdf",
  "translation": "translation/translate.md",
  "explanation": "explain/PaperName.md"
}
```

`contentCategory` must exactly match one value in the shared `contentCategories` list. If there is no fitting category, add one to that list before writing the manifest.

Use paths relative to the paper folder. Keep `id` unique, lowercase, and URL-safe. Fill fields from the paper itself; do not invent missing metadata. If authors or year cannot be verified, use an empty author list or `null` year. Ensure the PDF, translation, and explanation paths exist. Keep the original PDF intact.

## 5. Build the translated PDF and Markdown

Follow [references/pdfpapertranslate.md](references/pdfpapertranslate.md) using this skill's copy of `scripts/codex_bridge.py`. Extract source blocks into an isolated work directory. Translate each block using the current Codex model and save the exact-ID `translations.jsonl`; preserve formula placeholders and all textual references. The bridge validates ID coverage, placeholders, original PDF hash, and the extracted sequence before generating a translated PDF and a Chinese-only Markdown draft. It discards the upstream temporary bilingual output.

Copy the checked translated PDF to `translation/<paper-id>-zh.pdf` and the checked Chinese Markdown to `translation/translate.md`, without overwriting existing user files. Build `source_map.json` from the extraction records and document page-by-page review and unresolved gaps in `translation_notes.md`. Compare with the original PDF on every page: the upstream extractor may omit footnotes or embedded text and may encode reference numbers in placeholders. Translate missing textual material and restore figure, table, equation, and bibliography references. Formula typesetting and image extraction are optional unless requested. If the renderer omits text or has layout problems that cannot be corrected, identify the affected locations and do not claim full PDF coverage.

For non-PDF sources, translate the full source directly with the current Codex model into Chinese-only `translation/translate.md`, maintaining a source map; create a translated PDF only when there is a suitable source PDF or the user requests one. For publisher content, follow the user's lawful access and keep chat excerpts short.

## 6. Write the separate explanation

Explain the paper for a beginner who knows Python and CNNs but may not know the paper's specialist area. Use plain Chinese and build from familiar concepts toward the method. The explanation supplements, never replaces, the full translation.

- Start with the problem, why it matters, and the main idea. Then cover background, method flow, important modules, experiments, reported results, limitations, and what the paper does not establish.
- Define every acronym and symbol at first use. Explain tensor dimensions and letter meanings in this paper's specific context.
- For each equation, explain in words what its terms do and what it computes; point to its original equation number and the source PDF. The explanation need not duplicate equation typesetting.
- Use short Python examples or pseudocode where useful. Label pseudocode and illustrative/non-runnable snippets clearly; do not present invented helper functions as real library APIs.
- Explain relevant figures, tables, and results with their source IDs/pages. Separate author-reported findings from interpretation and avoid unsupported claims.
- If the workspace contains a user-provided explanation example, inspect it for preferred depth and style; use it as style guidance only.

## 7. Completeness and consistency check

Compare every source page and block with the Chinese Markdown; account for headings, paragraphs, captions, tables, footnotes, acknowledgements, appendices and references. Verify citations, numbers, units and all references to figures, tables and equations. Equations and images need not be recreated unless requested. Check the PDF for untranslated or clipped regions, check the source map and manifest paths, and review the explanation against the original. Record exact unresolved pages and limitations in `translation_notes.md`; never claim complete coverage while gaps remain.
