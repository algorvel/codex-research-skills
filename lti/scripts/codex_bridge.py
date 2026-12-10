#!/usr/bin/env python3
"""Two-pass PDFMathTranslate adapter; the Codex agent supplies all translations."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import shutil
import sys
import tempfile

FONT_REGEX = r"(CM[^R]|MS.M|XY|MT|BL|RM|EU|LA|RS|LINE|LCIRCLE|TeX-|rsfs|txsy|wasy|stmary|.*Mono|.*Code|.*Sym|.*Math)"
PLACEHOLDERS = re.compile(r"\{v\d+\}|</?b\d+>")

def digest(data):
    return hashlib.sha256(data).hexdigest()

def read_jsonl(path):
    with path.open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]

def write_jsonl(path, rows):
    with path.open("x", encoding="utf-8") as stream:
        for row in rows:
            stream.write(json.dumps(row, ensure_ascii=False) + "\n")

def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="mode", required=True)
    extract = sub.add_parser("extract")
    extract.add_argument("pdf", type=Path)
    extract.add_argument("workdir", type=Path)
    render = sub.add_parser("render")
    render.add_argument("pdf", type=Path)
    render.add_argument("workdir", type=Path)
    render.add_argument("output", type=Path)
    render.add_argument("--markdown", type=Path, help="Chinese Markdown path (defaults to the PDF output name with .md)")
    args = parser.parse_args()
    pdf = args.pdf.expanduser().resolve()
    workdir = args.workdir.expanduser().resolve()
    if not pdf.is_file() or pdf.suffix.lower() != ".pdf":
        parser.error(f"PDF does not exist: {pdf}")
    workdir.mkdir(parents=True, exist_ok=True)
    metadata_path = workdir / "metadata.json"
    sources_path = workdir / "sources.jsonl"
    occurrences_path = workdir / "occurrences.jsonl"
    page_texts_path = workdir / "page_texts.jsonl"
    if args.mode == "extract" and any(p.exists() for p in (metadata_path, sources_path, occurrences_path, page_texts_path)):
        parser.error("Work directory already contains an extraction; choose a new directory.")

    from importlib.metadata import version
    if version("pdf2zh") != "1.9.11":
        parser.error("This adapter requires pdf2zh==1.9.11; run using the skill's pinned uv command.")

    expected = []
    translations = {}
    if args.mode == "render":
        meta = json.loads(metadata_path.read_text(encoding="utf-8"))
        if meta["pdf_sha256"] != digest(pdf.read_bytes()):
            parser.error("Source PDF changed after extraction; extract it again.")
        sources = read_jsonl(sources_path)
        expected = read_jsonl(occurrences_path)
        rows = read_jsonl(workdir / "translations.jsonl")
        translations = {row["id"]: row["translation"] for row in rows}
        if len(translations) != len(rows):
            parser.error("Duplicate translation IDs.")
        if set(translations) != {row["id"] for row in sources}:
            parser.error("Translation IDs do not exactly match source IDs.")
        for row in sources:
            translated = translations[row["id"]]
            if not isinstance(translated, str) or not translated.strip():
                parser.error(f"Empty translation: {row['id']}")
            if Counter(PLACEHOLDERS.findall(row["text"])) != Counter(PLACEHOLDERS.findall(translated)):
                parser.error(f"Formula placeholders changed: {row['id']}")
        output = args.output.expanduser().resolve()
        markdown = args.markdown.expanduser().resolve() if args.markdown else output.with_suffix(".md")
        if output.suffix.lower() != ".pdf" or markdown.suffix.lower() != ".md":
            parser.error("Output paths must end in .pdf and .md respectively.")
        if output == pdf or output.exists() or markdown.exists():
            parser.error(f"Output already exists or is the input PDF: {output}")

    import pdf2zh.converter as converter
    from pdf2zh.pdf2zh import main as pdf2zh_main
    rows_by_id = {}
    occurrences = []
    errors = []
    current_page = [None]
    original_receive_layout = converter.TranslateConverter.receive_layout

    def receive_layout(self, page):
        current_page[0] = page.pageid
        return original_receive_layout(self, page)

    class CodexTranslator:
        name = "codex"
        def __init__(self, lang_in, lang_out, model, **kwargs):
            self.lang_in, self.lang_out = lang_in, lang_out
        def translate(self, text):
            key = digest(text.encode("utf-8"))
            row = {"id": key, "page": current_page[0]}
            occurrences.append(row)
            if key in rows_by_id and rows_by_id[key] != text:
                errors.append("Hash collision")
            rows_by_id[key] = text
            if args.mode == "extract":
                return text
            if key not in translations:
                errors.append(f"Unexpected source paragraph: {key}")
                return text
            return translations[key]

    converter.GoogleTranslator = CodexTranslator
    converter.TranslateConverter.receive_layout = receive_layout
    with tempfile.TemporaryDirectory(prefix="pdfmath-codex-", dir=workdir) as temp:
        temp_path = Path(temp)
        staged_pdf = temp_path / "source.pdf"
        shutil.copyfile(pdf, staged_pdf)
        result = pdf2zh_main([str(staged_pdf), "-li", "en", "-lo", "zh", "-s", "codex", "-t", "1", "-f", FONT_REGEX, "-o", str(temp_path)])
        if result or errors:
            raise RuntimeError(f"PDFMathTranslate failed: {errors}")
        if not occurrences:
            raise RuntimeError("PDFMathTranslate found no translatable paragraphs; inspect the PDF and OCR needs.")
        if args.mode == "extract":
            import fitz
            with fitz.open(pdf) as document:
                page_texts = [{"page": index + 1, "text": page.get_text("text")} for index, page in enumerate(document)]
            write_jsonl(sources_path, ({"id": key, "text": value} for key, value in rows_by_id.items()))
            write_jsonl(occurrences_path, occurrences)
            write_jsonl(page_texts_path, page_texts)
            metadata_path.write_text(json.dumps({"pdf_sha256": digest(pdf.read_bytes()), "pdf2zh": version("pdf2zh"), "source_file": str(pdf), "pages": len(page_texts), "paragraphs": len(rows_by_id), "occurrences": len(occurrences)}, ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"Extracted {len(rows_by_id)} unique paragraphs, {len(occurrences)} occurrences to {workdir}")
        else:
            if occurrences != expected:
                raise RuntimeError("Extracted paragraph sequence changed; output not published.")
            mono = temp_path / "source-mono.pdf"
            if not mono.is_file() or mono.stat().st_size == 0:
                raise RuntimeError("PDFMathTranslate did not produce a translated PDF.")
            output.parent.mkdir(parents=True, exist_ok=True)
            with mono.open("rb") as source, output.open("xb") as destination:
                shutil.copyfileobj(source, destination)
            print(f"Translated PDF: {output}")
            markdown.parent.mkdir(parents=True, exist_ok=True)
            with markdown.open("x", encoding="utf-8") as stream:
                stream.write(f"# {pdf.stem} 中文翻译\n\n")
                stream.write("> 草稿：请逐页对照原文补齐遗漏，并核对 {v数字} 占位符及图表、公式、文献引用后移除此提示。\n\n")
                last_page = None
                for row in occurrences:
                    page = row["page"] + 1
                    if page != last_page:
                        stream.write(f"\n## 第 {page} 页\n\n")
                        last_page = page
                    stream.write(f"<!-- source-id: {row['id']} -->\n{translations[row['id']]}\n\n")
            print(f"Markdown draft for source audit: {markdown}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
