# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Whole-plugin integrity self-test for the Personality Antigravity Plugin.

Verifies plugin.json, .agents/skills.json, rules/AGENTS.md, all 4 character
skills (he, she, it, user), relative links, HTML template slot parity, JS
syntax (when node is installed), and Python script compilation.
"""

from __future__ import annotations

import json
import os
import pathlib
import py_compile
import re
import shutil
import subprocess
import sys
import tempfile
from typing import Any


def _configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


EXPECTED_SKILLS = ("he", "she", "it", "user")


def main() -> int:
    _configure_stdio()
    root = pathlib.Path(__file__).resolve().parent.parent
    errors: list[str] = []
    warnings: list[str] = []
    summary: dict[str, Any] = {"root": str(root), "skills": {}}

    # 1. plugin.json
    plugin_path = root / "plugin.json"
    if not plugin_path.is_file():
        errors.append("Missing root plugin.json")
    else:
        try:
            pdata = json.loads(plugin_path.read_text(encoding="utf-8"))
            if pdata.get("name") != "personality":
                errors.append(f"plugin.json 'name' expected 'personality', got {pdata.get('name')!r}")
            summary["plugin"] = pdata.get("name")
        except Exception as exc:
            errors.append(f"Invalid plugin.json: {exc}")

    # 2. .agents/skills.json
    skills_cfg_path = root / ".agents" / "skills.json"
    if not skills_cfg_path.is_file():
        errors.append("Missing .agents/skills.json")
    else:
        try:
            scfg = json.loads(skills_cfg_path.read_text(encoding="utf-8"))
            entries = scfg.get("entries") or []
            if not entries:
                errors.append(".agents/skills.json has empty entries")
            for entry in entries:
                target_dir = root / str(entry.get("path", ""))
                if not target_dir.is_dir():
                    errors.append(f".agents/skills.json path missing: {target_dir}")
        except Exception as exc:
            errors.append(f"Invalid .agents/skills.json: {exc}")

    # 3. rules/AGENTS.md
    agents_rule = root / "rules" / "AGENTS.md"
    if not agents_rule.is_file():
        errors.append("Missing rules/AGENTS.md")

    # 4. Validate all 4 skills
    for skill_id in EXPECTED_SKILLS:
        sdir = root / "skills" / skill_id
        sfile = sdir / "SKILL.md"
        if not sfile.is_file():
            errors.append(f"Missing skill file: {sfile}")
            continue
        txt = sfile.read_text(encoding="utf-8")
        if not re.match(rf"^---\s*\r?\nname:\s*{re.escape(skill_id)}\r?\n", txt):
            errors.append(f"{sfile}: YAML frontmatter must declare 'name: {skill_id}'")
        links = re.findall(r"\[[^\]]+\]\((\./[^)]+)\)", txt)
        missing = [lnk for lnk in links if not (sdir / lnk).exists()]
        if missing:
            errors.append(f"{sfile}: broken relative links: {missing}")
        summary["skills"][skill_id] = {"links_checked": len(links), "missing_links": missing}

    # 5. she HTML placeholder parity + JS check
    tpl_path = root / "skills" / "she" / "resources" / "report-template.html"
    contract_path = root / "skills" / "she" / "references" / "report-contract.md"
    if tpl_path.is_file() and contract_path.is_file():
        tpl_slots = set(re.findall(r"\{\{[A-Z0-9_]+\}\}", tpl_path.read_text(encoding="utf-8")))
        doc_slots = set(re.findall(r"\{\{[A-Z0-9_]+\}\}", contract_path.read_text(encoding="utf-8")))
        diff1 = sorted(tpl_slots - doc_slots)
        diff2 = sorted(doc_slots - tpl_slots)
        if diff1 or diff2:
            errors.append(f"HTML slot mismatch: tpl_only={diff1}, doc_only={diff2}")
        summary["she_html_slots"] = len(tpl_slots)

        scripts = re.findall(r"<script(?:\s+[^>]*)?>(.*?)</script>", tpl_path.read_text(encoding="utf-8"), flags=re.S)
        js_scripts = [s for s in scripts if "JSON.parse" in s]
        if len(js_scripts) != 1:
            errors.append(f"Expected 1 main JS block in report-template.html, found {len(js_scripts)}")
        elif shutil.which("node"):
            with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as tmp:
                tmp.write(js_scripts[0])
                tmp_path = tmp.name
            try:
                res = subprocess.run(["node", "--check", tmp_path], capture_output=True, text=True)
                if res.returncode != 0:
                    errors.append(f"node --check failed on report-template.html JS: {res.stderr.strip()}")
                summary["node_check_rc"] = res.returncode
            finally:
                os.unlink(tmp_path)
        else:
            warnings.append("node binary not found; skipped JS syntax check.")

    # 6. Compile all Python scripts
    py_files = [p for p in root.rglob("*.py") if ".git" not in p.parts]
    compiled: list[str] = []
    for pyf in py_files:
        try:
            py_compile.compile(str(pyf), doraise=True)
            compiled.append(str(pyf.relative_to(root)))
        except py_compile.PyCompileError as exc:
            errors.append(f"Python syntax error in {pyf}: {exc}")
    summary["python_scripts_compiled"] = compiled

    # 7. Cross-directory CLI execution check (must work from outside the plugin directory)
    cli_targets = (
        root / "skills" / "she" / "scripts" / "recon.py",
        root / "skills" / "she" / "scripts" / "validate_report.py",
        root / "skills" / "it" / "scripts" / "slop_check.py",
    )
    cross_dir_rc: dict[str, int] = {}
    uv_bin = shutil.which("uv")
    if uv_bin:
        with tempfile.TemporaryDirectory() as ext_cwd:
            for script_path in cli_targets:
                res = subprocess.run(
                    [uv_bin, "run", str(script_path), "--help"],
                    cwd=ext_cwd,
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                )
                rel_key = str(script_path.relative_to(root))
                cross_dir_rc[rel_key] = res.returncode
                if res.returncode != 0:
                    errors.append(f"Cross-dir execution failed for {rel_key}: {res.stderr.strip()}")
        summary["cross_dir_cli_rc"] = cross_dir_rc
    else:
        warnings.append("uv binary not found; skipped cross-directory CLI execution check.")

    payload = {
        "ok": len(errors) == 0,
        "summary": summary,
        "errors": errors,
        "warnings": warnings,
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0 if payload["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
