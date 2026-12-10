# PDFPaPerTranslate

Translate using the model executing this skill. PDFMathTranslate supplies paragraph extraction and PDF typesetting; do not use Google, Ollama, a separate API model, or another translation backend unless the user explicitly requests it. Deliver a translated PDF and a Chinese-only Markdown translation; do not deliver a bilingual PDF.

## Two-pass workflow

Resolve the input PDF uniquely and preserve it. Use a new empty work directory outside the final outputs. With `uv` available, run the bundled bridge using its pinned upstream version and compatibility dependencies:

```bash
uv run --no-project --python 3.12 --with 'pdf2zh==1.9.11' --with 'tencentcloud-sdk-python-tmt==3.1.70' --with 'bitstring>=4.3,<5' python '<absolute-path-to-lti-skill>/scripts/codex_bridge.py' extract '<source.pdf>' '<workdir>'
```

Extraction produces `sources.jsonl`, `occurrences.jsonl`, `page_texts.jsonl`, and `metadata.json`. It uses the upstream layout engine, stores stable source IDs, and does not contact any translation service. First use may download the layout model and Chinese font. A textless or scanned PDF may require OCR; inspect it and report unresolved coverage rather than silently skipping it.

Read `sources.jsonl` in manageable batches. **The current Codex model translates every `text` into Simplified Chinese**, preserving each `{vN}` and `<bN>` placeholder verbatim and with the same multiplicity, plus citations, numbers, units, figure/table/equation references, and URLs. Resolve terminology across batches. Write UTF-8 `workdir/translations.jsonl` with exactly one object per source ID: `{"id":"<source ID>","translation":"<Chinese translation>"}`. Resume existing work rather than redoing completed batches; do not use identity strings except where source names, notation, URLs, or bibliographic data should remain unchanged. Verify every source ID has exactly one translation.

Run the bridge again with `render '<source.pdf>' '<workdir>' '<output-zh.pdf>'`, using the same `uv run` prefix above. Supply `--markdown '<output.md>'` when a specific Markdown path is needed; otherwise the Markdown path is the PDF path with `.md`. The bridge verifies the original PDF hash, exact translation-ID coverage, formula placeholders, and the re-extracted paragraph sequence. It invokes the original upstream renderer in a temporary directory and publishes only the translated PDF and a Markdown **draft**; the upstream may transiently generate a bilingual PDF inside the temporary directory, which is discarded. It refuses to overwrite existing outputs.

## Completeness check

The upstream extractor may skip footnotes, embedded figure text, or other regions; its `{vN}` placeholders may include reference numbers, not just formulas. The Markdown draft is not a completed translation. Compare `page_texts.jsonl` and rendered source pages with the draft, restore figure/table/equation and bibliography reference numbers from the source, translate missing prose, captions and footnotes, and resolve placeholders that represent text or references. Equations and images need not be recreated unless requested; mark an omitted equation or image accurately and retain references to it. Remove the draft warning only after page-by-page review. Inspect the translated PDF for skipped prose, clipping, and corrupted formulas; fix what is feasible, and explicitly report any remaining locations and limitations. Do not claim completeness solely because the bridge succeeded. Use the PDF skill for rendering and inspection when available.

The helper is pinned to `pdf2zh==1.9.11` because it adapts that version's translator interface. If the package or `uv` is unavailable, report the dependency and preserve progress; never silently fall back to another model. Keep intermediate files until checks pass so interrupted work can resume, then remove only task-created temporary files.
