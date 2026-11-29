"""Tests for tex2myst.py, the converter that writes the web edition from the LaTeX (no pandoc)."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("tex2myst", HERE.parent / "tex2myst.py")
t2m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(t2m)


@pytest.fixture()
def conv():
    return t2m.Converter()


def body(conv, tex: str) -> str:
    """Convert a fragment as the document is converted: targets placed, references resolved."""
    md = conv.place_targets(conv.convert(tex))
    md, aliases = conv.one_label_per_node(md)
    return conv.alias(conv.resolve(md), aliases)


def test_safe_label_keeps_the_old_pipelines_anchors():
    assert t2m.safe_label("eq:GICRaw") == "eq-GICRaw"
    assert t2m.safe_label("fig:cNrm Target") == "fig-cNrm-Target"


def test_comments_go_with_their_line_end():
    assert t2m.strip_comments("a % note\nb 50\\% c%\nd") == "a b 50\\% cd"


def test_citations_print_as_natbib_does(conv):
    out = body(conv, r"as \cite{deatonLiqConstr} and \citep{a, b}; Deaton~\citeyearpar{x}")
    assert "{cite:t}`deatonLiqConstr`" in out
    assert "{cite:p}`a,b`" in out
    assert "{cite:yearpar}`x`" in out


def test_a_citation_with_a_note_stops_the_converter(conv):
    with pytest.raises(t2m.ConversionError):
        conv.convert(r"\citep[p.~5]{a}")


def test_condition_names_link_to_their_definitions(conv):
    assert body(conv, r"the \GICRaw~fails") == "the [GIC](#GICRaw) fails"
    assert conv.macros["\\GICRaw"] == "\\textrm{GIC}"


def test_a_failed_condition_is_struck_through_in_math(conv):
    assert body(conv, r"because \cncl{\RIC})") == "because $\\cncl{\\RIC}$)"
    assert body(conv, r"with \cncl{FHWC}") == "with $\\cncl{\\text{FHWC}}$"


def test_statement_is_an_italic_lead_in(conv):
    assert body(conv, r"\statement{Step 1.} By").startswith("*Step 1.* By")


def test_an_unknown_command_stops_the_converter(conv):
    with pytest.raises(t2m.ConversionError, match="unknown LaTeX"):
        conv.convert(r"some \inventedmacro{x} text")


def test_equations_are_numbered_as_latex_numbers_them(conv):
    out = body(conv, "\\begin{equation}a\\label{eq:one}\\end{equation}\n"
                     "\\begin{equation}b\\notag\\end{equation}\n"
                     "\\begin{equation*}c\\end{equation*}\n"
                     "\\begin{equation}d\\tag{$\\mathscr{P}$}\\label{eq:tag}\\end{equation}\n"
                     "\\begin{equation}e\\label{eq:two}\\end{equation}\n"
                     "See \\eqref{eq:two}, \\ref{eq:one} and \\eqref{eq:tag}.")
    assert ":label: eq-one\n:enumerator: 1" in out
    assert ":label: eq-two\n:enumerator: 2" in out
    assert "See [(2)](#eq-two), [1](#eq-one) and [($\\mathscr{P}$)](#eq-tag)." in out


def test_a_reference_may_come_before_its_label(conv):
    out = body(conv, "By \\eqref{eq:later}.\n\n\\begin{equation}x\\label{eq:later}\\end{equation}")
    assert "By [(1)](#eq-later)." in out


def test_theorems_carry_latexs_numbers(conv):
    out = body(conv, "\\begin{assumI}\\label{ass:a}A\\end{assumI}\n"
                     "\\begin{assumI}\\label{ass:b}B\\end{assumI}\n"
                     "\\begin{assumL}\\label{ass:c}C\\end{assumL}\n"
                     "\\begin{claim}\\label{claim:x}D\\end{claim}\n"
                     "Assumption~\\ref{ass:b}, \\ref{ass:c}, Claim~\\ref{claim:x}.")
    assert ":::{prf:assumption}\n:label: ass-b\n:enumerator: I.2" in out
    assert ":label: ass-c\n:enumerator: L.1" in out
    assert ":::{admonition} Claim 1\n:label: claim-x\n:class: claim" in out
    assert "Assumption [I.2](#ass-b), [L.1](#ass-c), Claim [1](#claim-x)." in out


def test_a_reference_to_a_heading_shows_its_title(conv):
    out = body(conv, "\\subsection{Setup}\\label{subsec:Setup}\nText.\n\nSee \\ref{subsec:Setup}.")
    assert "(subsec-Setup)=\n## Setup" in out
    assert "See [](#subsec-Setup)." in out


def test_labelled_list_items_print_their_labels(conv):
    out = body(conv, "\\begin{enumerate}[label=(\\alph*)]\n\\item\\label{item:x} One.\n"
                     "\\item Two.\n\\end{enumerate}\nCase~\\ref{item:x}.")
    assert "(item-x)=\n(a) One." in out
    assert "(b) Two." in out
    assert "Case [(a)](#item-x)." in out


def test_a_target_in_a_paragraph_goes_before_it(conv):
    out = body(conv, "First words \\hypertarget{spot}{} and more.")
    assert out.startswith("(spot)=\nFirst words")


def test_one_label_per_node_and_links_follow(conv):
    out = body(conv, "\\hypertarget{Intro}{}\n\\section{Introduction}\\label{sec:intro}\n"
                     "See \\hyperlink{Intro}{the start}.")
    assert out.count(")=") == 1
    assert "(sec-intro)=\n# Introduction" in out
    assert "[the start](#sec-intro)" in out


def test_a_labelsafe_label_is_kept_once(conv):
    out = body(conv, "\\begin{equation}a\\labelsafe{eq:x}\\end{equation}\n"
                     "\\begin{equation}a\\labelsafe{eq:x}\\end{equation}")
    assert out.count(":label: eq-x") == 1
    assert ":enumerator: 2" in out  # the second copy is numbered all the same


def test_a_reference_inside_math_prints_its_number(conv):
    out = body(conv, "\\begin{equation}a\\label{eq:a}\\end{equation}\n"
                     "\\begin{equation}b \\text{ by \\eqref{eq:a}}\\end{equation}")
    assert "\\text{ by \\text{(1)}}" in out


def test_leading_spaces_never_make_code(conv):
    out = body(conv, "\\begin{equation}x\\end{equation}\n      text after")
    assert "\n    " not in out


def test_typewriter_text_shows_its_characters(conv):
    # Markdown reads no escapes inside backticks: `test\_a.sh` would show its backslashes
    assert body(conv, r"see \texttt{test\_a\_b.sh} and \texttt{a\$b}").strip() == "see `test_a_b.sh` and `a$b`"
    assert t2m.code_span("a`b") == "``a`b``"


def test_the_notation_file_allows_no_providecommand(tmp_path, monkeypatch):
    bad = tmp_path / "local-notation.sty"
    bad.write_text("\\providecommand{\\foo}{x}\n")
    monkeypatch.setattr(t2m, "NOTATION_STY", bad)
    with pytest.raises(t2m.ConversionError, match="providecommand"):
        t2m.math_macros()


def test_an_empty_math_macro_gets_a_body_mystmd_keeps():
    macros, _ = t2m.math_macros()
    assert macros["\\usual"] == "{}"


def test_the_paper_converts(conv):
    md = conv.document(t2m.flatten(conv.paths))
    assert md.startswith("---\ntitle: Theoretical Foundations of Buffer Stock Saving\n")
    assert "\x00" not in md and "\x01" not in md


def test_the_subfile_tests_follow_the_package_and_local_sty():
    macros = t2m.subfile_macros()
    # econ-ark-tools#74 (vendored 2026-11-25): the full build is not a subfile build, and since
    # 2026-11-25 local.sty no longer overrides \\onlyinsubfile/\\notinsubfile
    assert macros["onlyinsubfile"] is False and macros["notinsubfile"] is True
    assert macros["compilingassubfile"] is False and macros["compilingasstandalone"] is False
    assert set(macros) == {"onlyinsubfile", "notinsubfile", "compilingassubfile", "compilingasstandalone"}
