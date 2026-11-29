"""Tests for validate.py, the checks run on the web edition before the site build."""

from __future__ import annotations

import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("validate", HERE.parent / "validate.py")
validate = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(validate)


def run(tmp_path, monkeypatch, md: str, flat: str = "") -> int:
    (tmp_path / "page.md").write_text(md, encoding="utf-8")
    (tmp_path / "flat.tex").write_text(flat, encoding="utf-8")
    monkeypatch.setattr(validate, "MD", tmp_path / "page.md")
    monkeypatch.setattr(validate, "FLAT", tmp_path / "flat.tex")
    monkeypatch.setattr(validate, "REPORT", tmp_path / "report.txt")
    monkeypatch.setattr(validate.shutil, "which", lambda _: None)  # no site build here
    return validate.main()


GOOD = "---\ntitle: T\n---\n\n(sec-a)=\n# A\n\nSee [](#sec-a) and $\\RIC$.\n"


def test_a_clean_page_passes(tmp_path, monkeypatch):
    assert run(tmp_path, monkeypatch, GOOD) == 0


def test_latex_left_in_the_text_fails(tmp_path, monkeypatch):
    assert run(tmp_path, monkeypatch, GOOD + "\nA stray \\GICRaw here.\n") == 1


def test_math_and_citations_are_not_latex_left(tmp_path, monkeypatch):
    page = GOOD + "\nAs {cite:t}`a` showed, $\\cncl{\\RIC}$.\n\n```{math}\n\\Rfree\n```\n"
    assert run(tmp_path, monkeypatch, page) == 0


def test_a_link_without_a_target_fails(tmp_path, monkeypatch):
    assert run(tmp_path, monkeypatch, GOOD + "\nSee [](#nowhere).\n") == 1


def test_an_equation_label_missing_from_the_output_fails(tmp_path, monkeypatch):
    assert run(tmp_path, monkeypatch, GOOD, flat="\\label{eq:lost}") == 1


def test_an_indented_label_counts(tmp_path, monkeypatch):
    page = GOOD + "\n1. Item\n\n   ```{math}\n   :label: eq-lost\n   x\n   ```\n"
    assert run(tmp_path, monkeypatch, page, flat="\\label{eq:lost}") == 0


def test_a_private_path_fails(tmp_path, monkeypatch):
    assert run(tmp_path, monkeypatch, GOOD + "\nSee /home/someone/notes.\n") == 1


def page(*children) -> dict:
    """A parsed page (mdast) holding the given nodes, each at line 7."""
    at = {"start": {"line": 7}}
    return {"type": "root", "children": [dict(c, position=at) for c in children]}


def test_a_clean_parsed_page_passes():
    md = page({"type": "paragraph", "children": [{"type": "text", "value": "See "},
                                                 {"type": "inlineMath", "value": r"\RIC", "html": "<span/>"},
                                                 {"type": "inlineCode", "value": "test_a.sh"}]})
    assert validate.parsed_page_problems(md) == []


def test_an_indented_paragraph_read_as_code_fails():
    # what the published page of 2026-11-13 shows in the box "Friedman-Muth Income Process"
    md = page({"type": "code", "value": r"for iid random variable $\tranShkEmp_{t}$"})
    assert validate.parsed_page_problems(md)[0].startswith("code blocks (1): line 7")


def test_math_the_parser_missed_fails():
    assert validate.parsed_page_problems(page({"type": "text", "value": r"$$\begin{aligned}"}))
    assert validate.parsed_page_problems(page({"type": "text", "value": r"a \CLvl b"}))


def test_an_escape_shown_in_inline_code_fails():
    assert validate.parsed_page_problems(page({"type": "inlineCode", "value": r"test\_a.sh"}))


def test_math_katex_cannot_render_fails():
    bad = {"type": "math", "value": r"\nosuch", "html": '<span class="katex-error">'}
    assert validate.parsed_page_problems(page(bad))


def test_unresolved_references_citations_and_footnotes_fail():
    assert validate.parsed_page_problems(page({"type": "crossReference", "identifier": "x", "resolved": False}))
    assert validate.parsed_page_problems(page({"type": "cite", "label": "nobody", "error": True}))
    assert validate.parsed_page_problems(page({"type": "footnoteReference", "identifier": "n1"}))
    ok = page({"type": "footnoteReference", "identifier": "n1"}, {"type": "footnoteDefinition", "identifier": "n1"})
    assert validate.parsed_page_problems(ok) == []
