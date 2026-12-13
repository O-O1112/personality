# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Pure de-AI-ification & visual-slop scanner for Personality / it.

Checks Markdown/text files for multilingual AI clichés, sycophantic openers,
customer-service closers, and bold-bullet wall density; checks HTML/CSS/JSX/TSX
files for cliché neon gradient combos, !important abuse, and blur spam.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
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
    "unlock the power",
    "tapestry",
    "stands out in today's fast-paced landscape",
]

BANNED_PHRASES_CJK = [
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
    "展现出巨大潜力",
    "界面简洁直观",
    "总而言之",
    "不可否认的是",
    "仍有提升空间",
    "赋能",
    "打造无缝体验",
    "整体表现亮眼",
    "非常に魅力的",
    "さらなる発展が期待される",
    "シームレスな体験",
    "直感的でわかりやすいui",
    "総じて",
    "注目に値する",
    "ポテンシャルを秘めている",
]

SYCOPHANTIC_OPENERS = [
    "great question!",
    "that's a great question",
    "certainly!",
    "i'd be happy to help",
    "這是一個很好的問題",
    "這是一個非常好的問題",
    "当然可以",
    "當然沒問題",
]

FILLER_CLOSERS = [
    "hope this helps",
    "feel free to ask",
    "let me know if you have any questions",
    "希望這對你有幫助",
    "希望對你有幫助",
    "希望這對您有幫助",
    "如有任何問題歡迎隨時",
    "如有任何疑問歡迎隨時",
]

TEXT_EXTS = {".md", ".txt", ".markdown"}
UI_EXTS = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx"}

PURPLE_TOKENS = ("#6366f1", "#7c3aed", "#8b5cf6", "#a855f7", "indigo", "purple", "violet")
NEON_COMPANIONS = ("#06b6d4", "#22d3ee", "#ec4899", "#f472b6", "cyan", "magenta", "fuchsia")
BOLD_BULLET_RE = re.compile(r"^\s*(?:[-*]|\d+\.)\s+\*\*[^*]{2,40}\*\*[:：]")


INLINE_BACKTICK_RE = re.compile(r"`[^`]+`")


def scan_text_file(path: pathlib.Path, strict: bool) -> tuple[list[str], list[str], dict[str, Any]]:
    errors: list[str] = []
    warnings: list[str] = []
    raw = path.read_bytes()
    if len(raw) == 0:
        warnings.append(f"{path}: empty file (0 bytes) — skipped content check.")
        return errors, warnings, {"lines": 0, "phrase_hits": 0, "max_bold_bullet_run": 0, "skipped": "empty"}

    if b"\x00" in raw:
        warnings.append(f"{path}: binary content detected (NUL bytes) — skipped prose scan.")
        return errors, warnings, {"lines": 0, "phrase_hits": 0, "max_bold_bullet_run": 0, "skipped": "binary"}

    text = raw.decode("utf-8", errors="replace")
    if "\ufffd" in text:
        warnings.append(f"{path}: non-UTF-8 or binary bytes detected — skipped prose scan.")
        return errors, warnings, {"lines": 0, "phrase_hits": 0, "max_bold_bullet_run": 0, "skipped": "non_utf8"}

    lines = text.splitlines()

    in_fence = False
    consecutive_bold_bullets = 0
    max_bold_run = 0
    phrase_hits = 0

    for lineno, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            consecutive_bold_bullets = 0
            continue
        if in_fence:
            continue

        prose_only = INLINE_BACKTICK_RE.sub("", line)
        lower = prose_only.lower()
        for phrase in BANNED_PHRASES_EN + BANNED_PHRASES_CJK + SYCOPHANTIC_OPENERS + FILLER_CLOSERS:
            if phrase in lower:
                phrase_hits += 1
                errors.append(f"{path}:{lineno}: AI-slop phrase detected: '{phrase}'.")

        if BOLD_BULLET_RE.match(line):
            consecutive_bold_bullets += 1
            max_bold_run = max(max_bold_run, consecutive_bold_bullets)
        elif stripped:
            consecutive_bold_bullets = 0

    if max_bold_run >= 6:
        msg = f"{path}: dense bold-label bullet wall ({max_bold_run} consecutive lines) — mix natural prose."
        if strict:
            errors.append(msg)
        else:
            warnings.append(msg)

    stats = {"lines": len(lines), "phrase_hits": phrase_hits, "max_bold_bullet_run": max_bold_run}
    return errors, warnings, stats


def scan_ui_file(path: pathlib.Path, strict: bool) -> tuple[list[str], list[str], dict[str, Any]]:
    errors: list[str] = []
    warnings: list[str] = []
    text = path.read_text(encoding="utf-8", errors="replace")
    lower = text.lower()

    gradient_matches = re.findall(r"(?:linear|radial)-gradient\([^)]{1,220}\)", lower)
    neon_hits = 0
    for grad in gradient_matches:
        has_purple = any(p in grad for p in PURPLE_TOKENS)
        has_neon = any(n in grad for n in NEON_COMPANIONS)
        if has_purple and has_neon:
            neon_hits += 1
            errors.append(f"{path}: cliché AI purple-cyan/pink neon gradient detected: {grad[:90]}...")

    important_count = lower.count("!important")
    if important_count >= 5:
        errors.append(f"{path}: excessive '!important' usage ({important_count} occurrences).")

    blur_count = len(re.findall(r"backdrop-filter\s*:\s*blur", lower))
    if blur_count >= 4:
        msg = f"{path}: heavy 'backdrop-filter: blur' spam ({blur_count} occurrences)."
        if strict:
            errors.append(msg)
        else:
            warnings.append(msg)

    if path.suffix.lower() in (".html", ".htm"):
        text_errs, text_warns, text_stats = scan_text_file(path, strict)
        errors.extend(text_errs)
        warnings.extend(text_warns)
    else:
        text_stats = {}

    stats = {
        "neon_gradients": neon_hits,
        "important_count": important_count,
        "backdrop_blur_count": blur_count,
        **text_stats,
    }
    return errors, warnings, stats


def main() -> int:
    _configure_stdio()
    parser = argparse.ArgumentParser(
        description="Scan prose and UI files for AI-slop clichés and visual template tropes."
    )
    parser.add_argument("files", nargs="+", type=pathlib.Path, help="Files to scan.")
    parser.add_argument("--strict", action="store_true", help="Promote warnings (bullet walls, blur spam) to errors.")
    args = parser.parse_args()

    all_errors: list[str] = []
    all_warnings: list[str] = []
    file_results: list[dict[str, Any]] = []

    for fpath in args.files:
        if not fpath.is_file():
            err = f"File not found: {fpath}"
            all_errors.append(err)
            file_results.append({"path": str(fpath), "ok": False, "errors": [err], "warnings": []})
            continue

        ext = fpath.suffix.lower()
        if ext in UI_EXTS:
            errs, warns, stats = scan_ui_file(fpath, args.strict)
        elif ext in TEXT_EXTS or not ext:
            errs, warns, stats = scan_text_file(fpath, args.strict)
        else:
            errs, warns, stats = scan_text_file(fpath, args.strict)

        all_errors.extend(errs)
        all_warnings.extend(warns)
        file_results.append({
            "path": str(fpath),
            "ok": len(errs) == 0,
            "stats": stats,
            "errors": errs,
            "warnings": warns,
        })

    payload = {
        "ok": len(all_errors) == 0,
        "files": file_results,
        "errors": all_errors,
        "warnings": all_warnings,
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0 if payload["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
