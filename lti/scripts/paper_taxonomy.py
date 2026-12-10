#!/usr/bin/env python3
"""Read or update Paperhybrid's shared paper taxonomy (stdlib only)."""

from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen


DEFAULT_CATEGORIES = ["图像去雾", "遥感去雾", "低光增强"]


def find_root(path: Path) -> Path | None:
    for candidate in (path, *path.parents):
        if (candidate / "reference" / "paper").is_dir() and (candidate / "apps" / "frontend").is_dir():
            return candidate
    return None


def taxonomy_file(root: Path) -> Path:
    return root / "reference" / "paper" / "paperhybrid-taxonomy.json"


def api_candidates(explicit: str | None) -> list[str]:
    values = [explicit or os.getenv("PAPERHYBRID_API_BASE", "")]
    if not values[0]:
        values.extend(["http://127.0.0.1:8281", "http://127.0.0.1:8080", "http://127.0.0.1:8282"])
    return list(dict.fromkeys(value.rstrip("/") for value in values if value.strip()))


def fetch_api(base: str) -> dict:
    request = Request(f"{base}/api/papers/taxonomy", headers={"Accept": "application/json"})
    with urlopen(request, timeout=2.5) as response:
        value = json.load(response)
    if not isinstance(value, dict) or not isinstance(value.get("contentCategories"), list):
        raise ValueError("taxonomy endpoint returned an unexpected response")
    return value


def get_taxonomy(root: Path, api_base: str | None) -> dict:
    for base in api_candidates(api_base):
        try:
            return {"source": "api", "apiBase": base, "taxonomy": fetch_api(base)}
        except (OSError, ValueError, URLError):
            continue
    path = taxonomy_file(root)
    if path.is_file():
        value = json.loads(path.read_text(encoding="utf-8"))
    else:
        value = {"paperTypes": [], "contentCategories": DEFAULT_CATEGORIES}
    return {"source": "file", "apiBase": None, "taxonomy": value}


def save_taxonomy(root: Path, source: str, api_base: str | None, renamed: dict[str, str]) -> dict:
    value = json.load(sys.stdin)
    value.setdefault("paperTypes", [])
    value.setdefault("contentCategories", [])
    value["renamedContentCategories"] = renamed
    if source == "api":
        if not api_base:
            raise ValueError("--api-base is required when saving through the API")
        request = Request(
            f"{api_base.rstrip('/')}/api/papers/taxonomy",
            data=json.dumps(value, ensure_ascii=False).encode("utf-8"),
            headers={"Content-Type": "application/json", "Accept": "application/json"},
            method="PUT",
        )
        with urlopen(request, timeout=10) as response:
            return json.load(response)

    path = taxonomy_file(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    clean_value = {"paperTypes": value["paperTypes"], "contentCategories": value["contentCategories"]}
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, prefix=".taxonomy-", suffix=".tmp", delete=False) as temporary:
        json.dump(clean_value, temporary, ensure_ascii=False, indent=2)
        temporary.write("\n")
        temporary_path = Path(temporary.name)
    temporary_path.replace(path)
    return clean_value


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("get", "save"))
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--api-base")
    parser.add_argument("--source", choices=("api", "file"), default="file")
    parser.add_argument("--renamed-json", default="{}", help="JSON map from old category to renamed category")
    args = parser.parse_args()
    root = find_root(args.root.resolve())
    if root is None:
        raise SystemExit("Could not locate the Paperhybrid project root (expected apps/frontend and reference/paper).")
    if args.action == "get":
        result = get_taxonomy(root, args.api_base)
    else:
        result = save_taxonomy(root, args.source, args.api_base, json.loads(args.renamed_json))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
