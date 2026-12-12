# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Mechanical report QA & anti-AI-slop linter for project-forensic-analyst.

Validates Markdown forensic reports (banned AI clichés, evidence-tier tags,
P0/P1/P2 severity tags, structure, safe Mermaid syntax) and adapted HTML
reports (zero leftover placeholders, valid 10-key report-data JSON).
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from html.parser import HTMLParser
from typing import Any


def _configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


BANNED_PHRASES_EN = [
    "delve into",
    "testament to",
    "game-changer",
    "seamless experience",
    "clean and intuitive ui",
    "shows great potential",
    "room for improvement",
    "in conclusion",
    "robust and scalable",
    "stands out in today's fast-paced landscape",
]

BANNED_PHRASES_CJK = [
    # Traditional Chinese
    "展現出極大潛力",
    "介面簡潔直觀",
    "總而言之",
    "值得注意的是",
    "不可否認的是",
    "仍有進步空間",
    "賦能",
    "打造無縫體驗",
    "兼具美感與實用性",
    "整體而言表現亮眼",
    # Simplified Chinese
    "展现出巨大潜力",
    "界面简洁直观",
    "总而言之",
    "值得注意的是",
    "不可否认的是",
    "仍有提升空间",
    "赋能",
    "打造无缝体验",
    "整体表现亮眼",
    # Japanese
    "非常に魅力的",
    "さらなる発展が期待される",
    "シームレスな体験",
    "直感的でわかりやすいui",
    "総じて",
    "注目に値する",
    "ポテンシャルを秘めている",
]

EVIDENCE_TOKENS = ("[EVIDENCE]", "[實證]", "[实证]", "[実証]", "[실증]")
INFERENCE_TOKENS = ("[INFERENCE]", "[推論]", "[推论]", "[추론]")
SEVERITY_PATTERN = re.compile(r"(?:\[(?:P0|P1|P2)\]|(?:^|[\s(（`])P[012](?:[\s:：)）`.,]|$))")
PLACEHOLDER_PATTERN = re.compile(r"\{\{[A-Z0-9_]+\}\}")
RAW_HTML_IN_MERMAID_PATTERN = re.compile(r"<\s*/?\s*(?:br|b|i|strong|em|p|div|span)\b", re.IGNORECASE)

REQUIRED_JSON_KEYS = (
    "scorecard",
    "recon_facts",
    "peers",
    "intent",
    "extrapolations",
    "timeline",
    "autopsy",
    "branches",
    "blind_spots",
    "interrogation",
)
REQUIRED_NON_EMPTY_LISTS = ("scorecard", "recon_facts", "timeline", "branches", "interrogation")
REQUIRED_AUTOPSY_KEYS = ("hits", "misses", "timebombs", "undervalued")


class ReportDataExtractor(HTMLParser):
    """Extracts <html lang> and <script id='report-data'> text cleanly."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.html_lang: str | None = None
        self.html_open_count = 0
        self.html_close_count = 0
        self.script_open_count = 0
        self.script_close_count = 0
        self._in_report_data = False
        self._buf: list[str] = []
        self.report_data_raw: str | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        if t == "html":
            self.html_open_count += 1
            if "lang" in attr_map:
                self.html_lang = attr_map["lang"].strip()
        elif t == "script":
            self.script_open_count += 1
            if attr_map.get("id") == "report-data":
                self._in_report_data = True
                self._buf = []

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t == "html":
            self.html_close_count += 1
        elif t == "script":
            self.script_close_count += 1
            if self._in_report_data:
                self.report_data_raw = "".join(self._buf).strip()
                self._in_report_data = False

    def handle_data(self, data: str) -> None:
        if self._in_report_data:
            self._buf.append(data)


def validate_markdown(path: pathlib.Path, allow_no_severity: bool = False) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    if not path.is_file():
        return {"path": str(path), "ok": False, "errors": [f"Markdown file not found: {path}"], "warnings": []}

    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()

    in_code_fence = False
    in_mermaid = False
    mermaid_blocks: list[list[tuple[int, str]]] = []
    current_mermaid: list[tuple[int, str]] = []
    banned_hits: list[dict[str, Any]] = []
    h2_count = 0

    for lineno, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith("```"):
            if not in_code_fence:
                in_code_fence = True
                if stripped.lower().startswith("```mermaid"):
                    in_mermaid = True
                    current_mermaid = []
            else:
                if in_mermaid:
                    mermaid_blocks.append(current_mermaid)
                    in_mermaid = False
                in_code_fence = False
            continue

        if in_mermaid:
            current_mermaid.append((lineno, line))
            continue

        if in_code_fence:
            continue

        if stripped.startswith("## "):
            h2_count += 1

        lower_line = line.lower()
        for phrase in BANNED_PHRASES_EN:
            if phrase in lower_line:
                banned_hits.append({"line": lineno, "phrase": phrase})
        for phrase in BANNED_PHRASES_CJK:
            if phrase in lower_line:
                banned_hits.append({"line": lineno, "phrase": phrase})

    for hit in banned_hits:
        errors.append(f"Markdown line {hit['line']}: banned AI-slop phrase '{hit['phrase']}'.")

    evidence_count = sum(text.count(tok) for tok in EVIDENCE_TOKENS)
    inference_count = sum(text.count(tok) for tok in INFERENCE_TOKENS)
    if evidence_count < 3:
        errors.append(f"Insufficient evidence tags: found {evidence_count}, expected at least 3.")
    if inference_count < 1:
        errors.append(f"Missing inference tags: found {inference_count}, expected at least 1.")

    severity_matches = SEVERITY_PATTERN.findall(text)
    if not severity_matches:
        msg = "No P0/P1/P2 severity tags found in Markdown report."
        if allow_no_severity:
            warnings.append(msg)
        else:
            errors.append(msg)

    if h2_count < 5:
        errors.append(f"Expected at least 5 '##' section headings, found {h2_count}.")

    has_table = bool(re.search(r"^\|\s*:?-{3,}", text, flags=re.MULTILINE))
    if not has_table:
        errors.append("Expected at least one Markdown table (e.g., Scorecard or Peer Benchmark).")

    if not mermaid_blocks:
        warnings.append("No ```mermaid timeline block found.")
    else:
        for idx, block in enumerate(mermaid_blocks, start=1):
            block_text = "\n".join(line for _, line in block)
            if "flowchart" not in block_text.lower():
                errors.append(f"Mermaid block #{idx} must use 'flowchart LR' or 'flowchart TD'.")
            for lineno, line in block:
                if RAW_HTML_IN_MERMAID_PATTERN.search(line):
                    errors.append(f"Markdown line {lineno}: raw HTML tags inside Mermaid labels are forbidden.")

    return {
        "path": str(path),
        "ok": len(errors) == 0,
        "stats": {
            "lines": len(lines),
            "h2_headings": h2_count,
            "evidence_tags": evidence_count,
            "inference_tags": inference_count,
            "severity_tags": len(severity_matches),
            "mermaid_blocks": len(mermaid_blocks),
            "banned_phrase_hits": len(banned_hits),
        },
        "errors": errors,
        "warnings": warnings,
    }


def validate_html(path: pathlib.Path) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    if not path.is_file():
        return {"path": str(path), "ok": False, "errors": [f"HTML file not found: {path}"], "warnings": []}

    text = path.read_text(encoding="utf-8", errors="replace")

    leftover = sorted(set(PLACEHOLDER_PATTERN.findall(text)))
    if leftover:
        errors.append(f"Unreplaced template placeholders in HTML ({len(leftover)}): {', '.join(leftover[:15])}")

    extractor = ReportDataExtractor()
    extractor.feed(text)
    extractor.close()

    if extractor.html_open_count != 1 or extractor.html_close_count != 1:
        errors.append(
            f"Unbalanced <html> tags: open={extractor.html_open_count}, close={extractor.html_close_count}."
        )
    if extractor.script_open_count != extractor.script_close_count:
        errors.append(
            f"Unbalanced <script> tags: open={extractor.script_open_count}, close={extractor.script_close_count}."
        )
    if not extractor.html_lang or "{{" in extractor.html_lang:
        errors.append(f"Invalid or missing <html lang='...'> attribute: {extractor.html_lang!r}.")

    json_keys_found: list[str] = []
    if extractor.report_data_raw is None:
        errors.append("Missing <script id='report-data' type='application/json'> block.")
    else:
        try:
            payload = json.loads(extractor.report_data_raw)
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in #report-data: {exc}")
            payload = None

        if not isinstance(payload, dict):
            if payload is not None:
                errors.append("#report-data JSON root must be an object.")
        else:
            json_keys_found = sorted(payload.keys())
            missing_keys = [k for k in REQUIRED_JSON_KEYS if k not in payload]
            if missing_keys:
                errors.append(f"Missing required keys in #report-data: {', '.join(missing_keys)}")

            for list_key in REQUIRED_NON_EMPTY_LISTS:
                val = payload.get(list_key)
                if not isinstance(val, list) or len(val) == 0:
                    errors.append(f"#report-data['{list_key}'] must be a non-empty list.")

            autopsy = payload.get("autopsy")
            if not isinstance(autopsy, dict):
                errors.append("#report-data['autopsy'] must be an object.")
            else:
                missing_quads = [q for q in REQUIRED_AUTOPSY_KEYS if q not in autopsy]
                if missing_quads:
                    errors.append(f"#report-data['autopsy'] missing keys: {', '.join(missing_quads)}")

    return {
        "path": str(path),
        "ok": len(errors) == 0,
        "stats": {
            "html_lang": extractor.html_lang,
            "leftover_placeholders": len(leftover),
            "json_keys": json_keys_found,
        },
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    _configure_stdio()
    parser = argparse.ArgumentParser(
        description="Validate Markdown and/or HTML forensic reports for anti-AI-slop & schema compliance."
    )
    parser.add_argument("--md", type=pathlib.Path, help="Path to the generated Markdown forensic report.")
    parser.add_argument("--html", type=pathlib.Path, help="Optional path to the adapted interactive HTML report.")
    parser.add_argument(
        "--allow-no-severity",
        action="store_true",
        help="Downgrade missing P0/P1/P2 severity tags from error to warning.",
    )
    args = parser.parse_args()

    if not args.md and not args.html:
        print(
            json.dumps(
                {"ok": False, "errors": ["Provide at least --md <file> or --html <file>."]},
                ensure_ascii=False,
                indent=2,
            )
        )
        return 2

    all_errors: list[str] = []
    all_warnings: list[str] = []
    result: dict[str, Any] = {"ok": True}

    if args.md:
        md_res = validate_markdown(args.md, allow_no_severity=args.allow_no_severity)
        result["md"] = md_res
        all_errors.extend(md_res["errors"])
        all_warnings.extend(md_res["warnings"])

    if args.html:
        html_res = validate_html(args.html)
        result["html"] = html_res
        all_errors.extend(html_res["errors"])
        all_warnings.extend(html_res["warnings"])

    result["ok"] = len(all_errors) == 0
    result["errors"] = all_errors
    result["warnings"] = all_warnings
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
