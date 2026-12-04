#!/usr/bin/env python3
"""Lightweight, zero-dependency static UX copy linter for HTML/JSX/TSX/Vue/MD.

Checks for placeholder residue, dead links, vague CTAs, and EN/ZH AI filler words.
Supports custom rules via --config <rules.json> for team/admin configurability.
Exit code: 0 if no FAIL items, 1 if any FAIL items exist.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

DEFAULT_RULES = {
    "fail_placeholders": [
        r"\blorem ipsum\b",
        r"\[TODO[^\]]*\]",
        r"\[NEED[^\]]*\]",
        r"\byour name here\b",
        r"\bto be added\b",
        r"待补充",
        r"占位文本",
    ],
    "fail_dead_links": [
        r'href\s*=\s*["\']\s*#\s*["\']',
        r'href\s*=\s*["\']\s*["\']',
    ],
    "fail_slop_words": [
        r"\bseamless(?:ly)?\b",
        r"\beffortless(?:ly)?\b",
        r"\bcutting-edge\b",
        r"\bgame-chang(?:er|ing)\b",
        r"\bnext-generation\b",
        r"\bsupercharge\b",
        r"\breimagine\b",
        r"一站式赋能",
        r"极致丝滑",
        r"颠覆性重塑",
        r"全方位打造",
    ],
    "warn_vague_ctas": [
        r">\s*(?:learn more|read more|explore|discover|click here|submit|ok)\s*<",
        r">\s*(?:了解更多|立即探索|点击这里|查看更多)\s*<",
    ],
    "warn_overused_ai_names": [
        r"\b(?:Kestrel|Halcyon|Lumen|Nimbus|Fieldnote)\b",
    ],
}

ALLOWED_EXTS = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".md"}


def load_rules(config_path: str | None) -> dict[str, list[str]]:
    rules = {k: list(v) for k, v in DEFAULT_RULES.items()}
    if config_path:
        custom = json.loads(Path(config_path).read_text(encoding="utf-8"))
        for key, patterns in custom.items():
            if isinstance(patterns, list):
                rules[key] = patterns
    return rules


def collect_files(targets: list[str]) -> list[Path]:
    files: list[Path] = []
    for raw in targets:
        p = Path(raw)
        if p.is_file():
            files.append(p)
        elif p.is_dir():
            for child in sorted(p.rglob("*")):
                if child.is_file() and child.suffix.lower() in ALLOWED_EXTS:
                    if not any(part in {"node_modules", ".git", "dist", "build"} for part in child.parts):
                        files.append(child)
    return files


def scan_file(path: Path, rules: dict[str, list[str]]) -> list[dict]:
    findings: list[dict] = []
    try:
        lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    except OSError as exc:
        return [{"file": str(path), "line": 0, "severity": "FAIL", "rule": "read_error", "match": str(exc)}]

    for lineno, line in enumerate(lines, start=1):
        for rule_name, patterns in rules.items():
            severity = "FAIL" if rule_name.startswith("fail_") else "WARN"
            for pat in patterns:
                for m in re.finditer(pat, line, flags=re.IGNORECASE):
                    findings.append({
                        "file": str(path),
                        "line": lineno,
                        "severity": severity,
                        "rule": rule_name,
                        "match": m.group(0).strip(),
                    })
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Static UX copy linter (EN/ZH anti-AI slop & placeholders).")
    parser.add_argument("targets", nargs="+", help="Files or directories to scan")
    parser.add_argument("--config", help="Optional JSON file overriding/extending rule regex lists")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    args = parser.parse_args()

    rules = load_rules(args.config)
    files = collect_files(args.targets)
    all_findings: list[dict] = []
    for f in files:
        all_findings.extend(scan_file(f, rules))

    fail_count = sum(1 for item in all_findings if item["severity"] == "FAIL")
    warn_count = sum(1 for item in all_findings if item["severity"] == "WARN")

    if args.json:
        print(json.dumps({
            "files_scanned": len(files),
            "fail_count": fail_count,
            "warn_count": warn_count,
            "findings": all_findings,
        }, ensure_ascii=False, indent=2))
    else:
        print(f"Scanned {len(files)} file(s): {fail_count} FAIL, {warn_count} WARN")
        for item in all_findings:
            print(f"[{item['severity']}] {item['file']}:{item['line']} ({item['rule']}): {item['match']}")

    return 1 if fail_count > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
