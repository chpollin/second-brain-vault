#!/usr/bin/env python3
"""Build the verified evidence manifest for the synthetic decision view.

Only curated passages from docs/example/ enter docs/explorer.json. Each entry is
resolved at build time with its exact frontmatter-inclusive line number, plain quote
and rendered GitHub source URL, so a broken passage fails the build rather than the
browser. Run python scripts/build_explorer.py, or add --check to detect a stale file.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
EXAMPLE = ROOT / "docs" / "example"
TARGET = ROOT / "docs" / "explorer.json"
REPO_BLOB = "https://github.com/chpollin/second-brain-vault/blob/main/docs/"
DECISION = "Data Management/Decision Image Master Format.md"
RE_WIKILINK = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")

SPECS: dict[str, tuple[str, str]] = {
    "information": (DECISION, "An [[Archival Master]]"),
    "format": (DECISION, "TIFF is openly documented"),
    "scanner": ("Sources/Scan Protocol 2025.md", "- Output:"),
    "master": (DECISION, "Archival masters of photographs"),
    "copy": ("Data Management/Access Copy.md", "An access copy is"),
    "alternative": (DECISION, "Keeping only high-quality"),
    "scope": (DECISION, "The decision covers"),
    "audio": (
        "Projects/Project Overview Oral History Collection.md",
        "- [[Decision Image Master Format]] was checked",
    ),
}


def read_text(path: Path) -> str:
    """Normalise line endings to LF so line numbers and checksums stay deterministic."""
    return path.read_text(encoding="utf-8").replace("\r\n", "\n").replace("\r", "\n")


def plain_quote(line: str) -> str:
    stripped = re.sub(r"^[-*]\s+", "", line.strip())
    return RE_WIKILINK.sub(lambda m: m.group(2) or m.group(1), stripped)


def build(example: Path = EXAMPLE) -> dict:
    """Resolve every curated evidence passage and refuse to emit a partial manifest."""
    if not example.is_dir():
        raise FileNotFoundError(f"Example directory missing: {example}")
    cache: dict[str, str] = {}
    evidence: dict[str, dict] = {}
    errors: list[dict[str, str]] = []
    for key, (rel_path, prefix) in SPECS.items():
        source_path = example / rel_path
        if rel_path not in cache:
            try:
                cache[rel_path] = read_text(source_path)
            except (OSError, UnicodeError) as err:
                errors.append({"key": key, "path": rel_path, "error": str(err)})
                continue
        lines = cache[rel_path].split("\n")
        index = next((i for i, line in enumerate(lines) if prefix in line), -1)
        if index < 0:
            errors.append({"key": key, "path": rel_path, "error": f"prefix not found: {prefix}"})
            continue
        doc_rel = "example/" + rel_path
        evidence[key] = {
            "path": doc_rel,
            "title": source_path.stem,
            "url": REPO_BLOB + quote(doc_rel, safe="/"),
            "line": index + 1,
            "quote": plain_quote(lines[index]),
        }
    if errors:
        raise ValueError("Evidence manifest errors: " + json.dumps(errors, ensure_ascii=False))
    digest = hashlib.sha256()
    for rel_path in sorted(cache):
        payload = ("example/" + rel_path).encode("utf-8") + b"\0" + cache[rel_path].encode("utf-8") + b"\0"
        digest.update(payload)
    return {
        "schemaVersion": 2,
        "provenance": {
            "synthetic": True,
            "source": "docs/example/",
            "method": (
                "Curated evidence passages resolved and verified at build time from docs/example/. "
                "No inferred semantic relations."
            ),
            "sourceChecksum": digest.hexdigest(),
        },
        "evidence": evidence,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the generated payload is stale")
    args = parser.parse_args()
    try:
        content = json.dumps(build(), ensure_ascii=False, indent=2) + "\n"
        if args.check:
            if not TARGET.exists() or read_text(TARGET) != content:
                print("ERROR: docs/explorer.json is stale; run scripts/build_explorer.py", file=sys.stderr)
                return 1
        else:
            temporary = TARGET.with_suffix(".json.tmp")
            temporary.write_text(content, encoding="utf-8", newline="\n")
            temporary.replace(TARGET)
            print("OK: built docs/explorer.json evidence manifest from synthetic example notes")
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    raise SystemExit(main())
