#!/usr/bin/env python3
"""Check the web edition tex2myst.py wrote, then build it with mystmd.

Reads:  BufferStockTheory.md, and _build/myst/flat.tex (the flattened LaTeX body tex2myst.py
        writes with --flat).
Writes: _build/myst/validation.txt, and _build/myst/myst-build.log.

Fails (exit 1) on any of:
  - front matter that does not parse as YAML;
  - LaTeX left in the text outside math (a command tex2myst.py should have converted);
  - an equation label of the source with no label in the output (its \\eqref would be dead);
  - a link to a label that the page does not define;
  - a figure whose image file is missing;
  - a private path or name in the text (/home/, /Users/, _private, @local);
  - `myst build --html` failing, or reporting a render error (⛔);
  - in the page mystmd parsed (_build/html/index.json), what the checks of the Markdown text cannot
    see: a code block (the paper has none: Markdown reads an indented paragraph as code), text with
    `$` or a LaTeX command (math the parser did not take as math), an escape shown in inline code,
    math KaTeX cannot render, an unresolved reference or citation, a footnote without its text.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
MD = ROOT / "BufferStockTheory.md"
FLAT = ROOT / "_build/myst/flat.tex"
REPORT = ROOT / "_build/myst/validation.txt"
BUILD_LOG = ROOT / "_build/myst/myst-build.log"
PAGE = ROOT / "_build/html/index.json"  # the page as mystmd parsed it, written by `myst build --html`
MYST_TIMEOUT = 900  # seconds; a loaded machine has taken over 200

ANCHOR = re.compile(r"^[ \t]*\(([A-Za-z0-9_.-]+)\)=\s*$", re.M)
LABEL = re.compile(r"^[ \t]*:label:\s+([A-Za-z0-9_.-]+)\s*$", re.M)
LINK = re.compile(r"\]\(#([A-Za-z0-9_.-]+)\)")
FIGURE = re.compile(r"^[ \t]*```\{figure\}\s+(\S+)", re.M)
SRC_EQ_LABEL = re.compile(r"\\label(?:safe)?\{(eq:[^}]+)\}")
PRIVATE = re.compile(r"/home/|/Users/|_private|@local\b|paperpile")


def safe_label(label: str) -> str:
    out = re.sub(r"[^A-Za-z0-9_.\-]", "-", label.strip())
    return re.sub(r"-+", "-", out).strip("-")


def parsed_page_problems(mdast: dict) -> list[str]:
    """Problems in the page as mystmd parsed it, each with its line in BufferStockTheory.md."""
    found: dict[str, list[str]] = {}
    defined, referenced = set(), {}

    def note(kind: str, node: dict, what: str) -> None:
        line = (node.get("position") or {}).get("start", {}).get("line", "?")
        found.setdefault(kind, []).append(f"line {line}: {what[:80]!r}")

    def walk(node: dict) -> None:
        kind, value = node.get("type"), node.get("value") or ""
        if kind == "code":
            note("code blocks", node, value)
        elif kind == "text" and ("$" in value or re.search(r"\\[A-Za-z]", value)):
            note("LaTeX in the text", node, value)
        elif kind == "inlineCode" and re.search(r"\\[!-/:-@\[-`{-~]", value):
            note("escapes shown in inline code", node, value)
        elif kind in ("math", "inlineMath") and (node.get("error") or "katex-error" in (node.get("html") or "")):
            note("math KaTeX cannot render", node, value)
        elif kind == "crossReference" and node.get("resolved") is False:
            note("unresolved references", node, node.get("identifier") or "")
        elif kind == "cite" and node.get("error"):
            note("citations not found", node, node.get("label") or "")
        elif kind == "footnoteDefinition":
            defined.add(node.get("identifier"))
        elif kind == "footnoteReference":
            referenced.setdefault(node.get("identifier"), node)
        for child in node.get("children") or []:
            walk(child)

    walk(mdast)
    for ident, node in referenced.items():
        if ident not in defined:
            note("footnotes without their text", node, ident or "")
    return [f"{kind} ({len(v)}): " + "; ".join(v[:5]) for kind, v in found.items()]


def text_outside_math(body: str) -> str:
    body = re.sub(r"```\{math\}.*?```", "", body, flags=re.S)
    body = re.sub(r"(?<!\\)\$[^$\n]*?(?<!\\)\$", "", body)
    return re.sub(r"\{cite:[a-z]+\}`[^`]*`", "", body)


def main() -> int:
    text = MD.read_text(encoding="utf-8")
    problems: list[str] = []
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    try:
        front = yaml.safe_load(m.group(1)) if m else None
        if not isinstance(front, dict):
            problems.append("no front matter")
    except yaml.YAMLError as e:
        problems.append(f"front matter does not parse: {e}")
    body = text[m.end():] if m else text

    latex_left = sorted(set(re.findall(r"(?<!\\)\\[A-Za-z]+", text_outside_math(body))))
    if latex_left:
        problems.append(f"LaTeX left in the text: {' '.join(latex_left[:20])}")

    anchors = set(ANCHOR.findall(body)) | set(LABEL.findall(body))
    links = set(LINK.findall(body))
    missing_links = sorted(links - anchors)
    if missing_links:
        problems.append(f"links to labels the page lacks: {' '.join(missing_links[:20])}")

    src_eq = {safe_label(x) for x in SRC_EQ_LABEL.findall(FLAT.read_text(encoding="utf-8"))} \
        if FLAT.exists() else set()
    missing_eq = sorted(src_eq - anchors)
    if missing_eq:
        problems.append(f"equation labels missing from the output: {' '.join(missing_eq[:20])}")

    missing_figs = [f for f in FIGURE.findall(body) if not (ROOT / f).is_file()]
    if missing_figs:
        problems.append(f"missing figure files: {' '.join(missing_figs)}")

    private = sorted(set(PRIVATE.findall(body)))
    if private:
        problems.append(f"private paths or names in the text: {' '.join(private)}")

    lines = [
        "Web edition: validation",
        f"labels and targets:     {len(anchors)}",
        f"links to them:          {len(links)} ({len(missing_links)} without a target)",
        f"source equation labels: {len(src_eq)} ({len(missing_eq)} missing)",
        f"figures:                {len(FIGURE.findall(body))} ({len(missing_figs)} missing)",
        f"LaTeX left in text:     {len(latex_left)}",
        f"private names:          {len(private)}",
    ]
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines + problems) + "\n", encoding="utf-8")
    for ln in lines:
        print(f"  {ln}")
    if problems:
        print("\nFAIL:\n  " + "\n  ".join(problems))
        return 1

    myst = shutil.which("myst")
    if myst is None:
        print("\nNOTE: no myst on PATH; the site build was not checked.")
        return 0
    print(f"\n  running `myst build --html` (up to {MYST_TIMEOUT} s)...")
    try:
        result = subprocess.run([myst, "build", "--html"], cwd=ROOT, capture_output=True,
                                text=True, timeout=MYST_TIMEOUT)
    except subprocess.TimeoutExpired:
        print(f"\nFAIL: myst build did not finish in {MYST_TIMEOUT} s")
        return 1
    out = result.stdout + "\n--- stderr ---\n" + result.stderr
    BUILD_LOG.write_text(out, encoding="utf-8")
    n_err, n_warn = out.count("⛔"), out.count("⚠️")
    print(f"  myst build exit={result.returncode}, warnings={n_warn}, errors={n_err}; log: "
          f"{BUILD_LOG.relative_to(ROOT)}")
    if result.returncode != 0 or n_err:
        print("\nFAIL: myst build failed or reported render errors:")
        for ln in out.splitlines():
            if "⛔" in ln:
                print(f"  {ln.strip()}")
        return 1
    try:
        mdast = json.loads(PAGE.read_text(encoding="utf-8"))["mdast"]
    except (OSError, ValueError, KeyError) as e:
        print(f"\nFAIL: cannot read the parsed page {PAGE.relative_to(ROOT)}: {e}")
        return 1
    parsed = parsed_page_problems(mdast)
    with REPORT.open("a", encoding="utf-8") as f:
        f.write(f"parsed page:            {len(parsed)} kinds of problem\n" + "".join(p + "\n" for p in parsed))
    print(f"  parsed page ({PAGE.relative_to(ROOT)}): {len(parsed)} kinds of problem")
    if parsed:
        print("\nFAIL: the page as mystmd parsed it:\n  " + "\n  ".join(parsed))
        return 1
    print("\nOK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
