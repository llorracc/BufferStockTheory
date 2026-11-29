#!/usr/bin/env python3
"""Write the paper's web edition from its LaTeX: BufferStockTheory.md and mystmd-math-macros.yml.

No pandoc. This script reads the part of LaTeX the paper uses and stops, naming the command, on
anything else, so nothing is dropped silently. It replaces the twelve-phase pandoc pipeline that
ran until 2026-11-25.

The math keeps its macros, exactly as the .tex writes them (\\cNrm, \\RPFac, ...). Their definitions
come from two files and nothing else:
  - the notation registry's KaTeX export, @resources/notation/econark-math.yml (vendored from
    econ-ark/econ-ark-tools, as the PDF's econark-shortcuts.sty is);
  - the paper's own notation, @local/local-notation.sty, whose definitions are copied as they stand
    and win over the registry's, as \\renewcommand does in LaTeX. The one translation:
    \\BSTcondref{label}{name}, which in LaTeX links a condition's name to its definition, prints
    the name (\\textrm{name}) in the math, where KaTeX has no links.
Both are written to mystmd-math-macros.yml, which myst.yml extends.

The text macros come from their definitions too, read when the script runs:
  - a condition's or factor's name (\\RIC, \\GICRaw, ... in local-notation.sty) becomes a link to
    its definition, [RIC](#RIC), as in the PDF;
  - \\statement, \\GPFacRawName (local.sty), \\ARKurl and \\REMARK (econark-shortcuts.sty) and \\owner
    (@local/owner.sty) are expanded from their definitions.

Citations are MyST's own, from BufferStockTheory.bib (myst.yml): \\cite is {cite:t}, \\citep
{cite:p}, \\citeyear {cite:year}, \\citeyearpar {cite:yearpar}, which print as natbib does.

Labels become MyST labels with every character outside [A-Za-z0-9_.-] turned into `-` (so
eq:GICRaw is eq-GICRaw), as the old pipeline wrote them, so links into the published page keep
working. A \\hypertarget in a paragraph becomes a target on the line before that paragraph.

Usage: tex2myst.py [--check] [--flat PATH]
  --check  write nothing; exit 1 if either output is not what this script would write.
  --flat   also write the flattened LaTeX body (for the validation step).
"""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MASTER = ROOT / "BufferStockTheory.tex"
OUT_MD = ROOT / "BufferStockTheory.md"
OUT_MACROS = ROOT / "mystmd-math-macros.yml"
REGISTRY_YML = ROOT / "@resources/notation/econark-math.yml"
SHORTCUTS_STY = ROOT / "@resources/texlive/texmf-local/tex/latex/econark-shortcuts.sty"
THEOREMS_STY = ROOT / "@resources/texlive/texmf-local/tex/latex/econark-theorems.sty"
NOTATION_STY = ROOT / "@local/local-notation.sty"
LOCAL_STY = ROOT / "@local/local.sty"
OWNER_STY = ROOT / "@local/owner.sty"
DIR_PATHS = ROOT / "@local/dir-paths.tex"
IFSUBFILE_STY = ROOT / "@resources/texlive/texmf-local/tex/latex/econark-ifsubfile.sty"

# Theorem-like environments and the MyST (sphinx-proof) directive each becomes. econark-theorems
# defines claim, proposition, corollary, fact and remark; local.sty the rest. sphinx-proof has no
# claim or fact.
THEOREM_KINDS = {
    "theorem": "theorem", "lemma": "lemma", "proposition": "proposition", "corollary": "corollary",
    "definition": "definition", "remark": "remark", "claim": "property", "fact": "remark",
    "assumL": "assumption", "assumS": "assumption", "assumI": "assumption", "proof": "proof",
}
# Theorem-like environments sphinx-proof lacks: written as admonitions titled as LaTeX prints them.
ADMONITION_KINDS = {"claim": "Claim", "fact": "Fact"}
# Display-math environments: (numbered?, environment to wrap the lines in inside the math block).
DISPLAY_MATH = {
    "equation": (True, None), "equation*": (False, None),
    "align": (True, "aligned"), "align*": (False, "aligned"),
    "eqnarray": (True, "aligned"), "eqnarray*": (False, "aligned"),
    "multline": (True, "gathered"), "multline*": (False, "gathered"),
    "gather": (True, "gathered"), "gather*": (False, "gathered"),
}
# Text macros taken from their definitions: (file, names).
TEXT_MACRO_SOURCES = [
    (LOCAL_STY, ("statement", "GPFacRawName")),
    (SHORTCUTS_STY, ("ARKurl", "REMARK")),
    (OWNER_STY, ("owner",)),
]
# Commands that only lay out the PDF: dropped, with the number of brace arguments they take.
LAYOUT = {
    "noindent": 0, "medskip": 0, "bigskip": 0, "smallskip": 0, "newpage": 0, "clearpage": 0,
    "pagebreak": 0, "centering": 0, "raggedright": 0, "relax": 0, "unskip": 0, "leavevmode": 0,
    "small": 0, "footnotesize": 0, "normalsize": 0, "large": 0, "sloppy": 0, "appendix": 0,
    "maketitle": 0, "tableofcontents": 0, "listoffigures": 0, "listoftables": 0, "qed": 0,
    "titlepagefinish": 0, "appendixpage": 0, "par": 0, "hline": 0, "protect": 0,
    "vspace": 1, "vspace*": 1, "hspace": 1, "hspace*": 1, "phantom": 1, "pagenumbering": 1,
    "setcounter": 2, "addcontentsline": 3, "hypersetup": 1, "typeout": 1, "captionsetup": 1,
    "chead": 1, "linewidth": 0, "textwidth": 0, "ignorespaces": 0, "hfill": 0, "vfill": 0,
    "nobreak": 0, "allowbreak": 0, "linebreak": 0, "nolinebreak": 0, "xspace": 0, "break": 0,
}
# Commands whose last argument is text and whose other arguments only size it.
WRAPPERS = {"parbox": 1, "resizebox": 2, "fbox": 0, "scalebox": 1}
# Box registers that size the PDF's tables: dropped with their arguments.
LAYOUT.update({"usebox": 1, "sbox": 2, "savebox": 2, "settowidth": 2, "newsavebox": 1,
               "newlength": 1, "setlength": 2})
GROUP_BEGIN, GROUP_END = "\x02", "\x03"  # a \\subfile's group, in the flattened text
SAFE_LABEL = re.compile(r"[^A-Za-z0-9_.\-]")


class ConversionError(Exception):
    pass


def safe_label(label: str) -> str:
    out = SAFE_LABEL.sub("-", label.strip())
    return re.sub(r"-+", "-", out).strip("-")


# ---- reading LaTeX ---------------------------------------------------------------------------

def code_span(text: str) -> str:
    """A Markdown code span showing `text` (converted text) literally.

    Markdown reads no escapes inside backticks, so the escapes the converter writes for running text
    (`\\_`, `\\$`) would show as written there: undo every backslash escape of ASCII punctuation.
    """
    lit = re.sub(r"\\([!-/:-@\[-`{-~])", r"\1", text)
    fence = "``" if "`" in lit else "`"
    pad = " " if lit.startswith("`") or lit.endswith("`") else ""
    return f"{fence}{pad}{lit}{pad}{fence}"


def strip_comments(s: str) -> str:
    """Drop comments: an unescaped % to the end of its line, with the line's end (as TeX does)."""
    return re.sub(r"(?<!\\)%[^\n]*\n?[ \t]*", "", s)


def skip_spaces(s: str, i: int, newlines: bool = True) -> int:
    ws = " \t\n" if newlines else " \t"
    while i < len(s) and s[i] in ws:
        i += 1
    return i


def read_group(s: str, i: int) -> tuple[str, int]:
    """Return (content, index after) for the brace group that opens at s[i] (spaces skipped)."""
    i = skip_spaces(s, i)
    if i >= len(s) or s[i] != "{":
        # A one-token argument, as in \frac12 or \textit x.
        m = re.match(r"\\[A-Za-z]+|\\.|\S", s[i:])
        if not m:
            raise ConversionError(f"expected an argument at: {s[i:i + 60]!r}")
        return m.group(0), i + len(m.group(0))
    depth, j = 0, i
    while j < len(s):
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    raise ConversionError(f"unbalanced braces from: {s[i:i + 60]!r}")


def read_optional(s: str, i: int) -> tuple[str | None, int]:
    """Return (content, index after) for an optional [argument] at s[i], or (None, i)."""
    k = skip_spaces(s, i, newlines=False)
    if k >= len(s) or s[k] != "[":
        return None, i
    depth, j = 0, k
    while j < len(s):
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c in "[{":
            depth += 1
        elif c in "]}":
            depth -= 1
            if depth == 0:
                return s[k + 1:j], j + 1
        j += 1
    raise ConversionError(f"unclosed [ at: {s[k:k + 60]!r}")


def find_end(s: str, env: str, start: int) -> int:
    """Index of the \\end{env} that closes an environment opened before `start` (nesting counted)."""
    pat = re.compile(r"\\(begin|end)\{" + re.escape(env) + r"\}")
    depth = 1
    for m in pat.finditer(s, start):
        depth += 1 if m.group(1) == "begin" else -1
        if depth == 0:
            return m.start()
    raise ConversionError(f"no \\end{{{env}}}")


def definitions(path: Path, names=None) -> dict[str, tuple[int, str, str]]:
    """Read \\newcommand-style definitions: {name: (nargs, body, kind)}; a later one wins."""
    text = strip_comments(path.read_text(encoding="utf-8"))
    pat = re.compile(r"\\(newcommand|renewcommand|providecommand|ARKcommand|def)\*?"
                     r"(?:\{\\([A-Za-z]+)\}|\\([A-Za-z]+))(?:\[(\d)\])?")
    found: dict[str, tuple[int, str, str]] = {}
    for m in pat.finditer(text):
        name = m.group(2) or m.group(3)
        if names is not None and name not in names:
            continue
        body, _ = read_group(text, m.end())
        if m.group(1) == "providecommand" and name in found:
            continue
        found[name] = (int(m.group(4) or 0), body, m.group(1))
    if names is not None:
        missing = [n for n in names if n not in found]
        if missing:
            raise ConversionError(f"{path.name} does not define: {', '.join(missing)}")
    return found


def subfile_macros() -> dict[str, bool]:
    """Whether the full build prints the argument of each of econark-ifsubfile's macros.

    local.sty's own definitions of \\onlyinsubfile and \\notinsubfile win; the others follow
    econark-ifsubfile.sty. Until econ-ark-tools#74 (2026-11-25) its test decided that every build
    was a subfile build (no \\@mainfile is defined before it), so \\compilingassubfile printed in
    the full build too; since then it asks whether the subfiles class is loaded.
    """
    pkg = strip_comments(IFSUBFILE_STY.read_text(encoding="utf-8"))  # its comments quote the old test
    if "\\@ifundefined{@mainfile}" in pkg:
        as_subfile = True    # the bug: the full build takes the subfile branch
    elif "\\@ifclassloaded{subfiles}" in pkg or "\\ifSubfilesClassLoaded" in pkg:
        as_subfile = False   # the subfiles class is loaded only for a subfile compiled alone
    else:
        raise ConversionError("econark-ifsubfile.sty changed: tell tex2myst.py which branch the "
                              "full build takes")
    out = {"onlyinsubfile": as_subfile, "compilingassubfile": as_subfile,
           "compilingasstandalone": as_subfile, "notinsubfile": not as_subfile}
    for name, (_, body, _) in definitions(LOCAL_STY, None).items():
        if name in out:
            out[name] = body.strip() == "#1"
    return out


def path_macros() -> dict[str, str]:
    """The directory macros of @local/dir-paths.tex, relative to the repo root."""
    out = {}
    for name, (_, body, _) in definitions(DIR_PATHS).items():
        out[name] = body.replace("\\econtexRoot/", "").replace("\\econtexRoot", ".")
    return out


# ---- the document's text, flattened -----------------------------------------------------------

def body_of(text: str) -> str:
    """The part of a file between \\begin{document} and \\end{document}, or all of it."""
    if "\\begin{document}" in text:
        text = text[text.index("\\begin{document}") + len("\\begin{document}"):]
        if "\\end{document}" in text:
            text = text[:text.index("\\end{document}")]
    return text


def flatten(paths: dict[str, str]) -> str:
    """The master's body with every \\subfile and \\input replaced by its file's body."""

    def resolve(arg: str) -> Path:
        for name, value in sorted(paths.items(), key=lambda kv: -len(kv[0])):
            arg = arg.replace("\\" + name, value)
        arg = arg.replace("\\econtexRoot/", "").strip().lstrip("/")
        p = ROOT / arg
        for cand in (p, p.with_name(p.name + ".tex")):
            if cand.is_file():
                return cand
        raise ConversionError(f"cannot find the file of \\input or \\subfile {arg!r}")

    written: dict[str, str] = {}  # verbatimwrite's files, as LaTeX writes them before \input

    def expand(text: str, depth: int) -> str:
        if depth > 12:
            raise ConversionError("\\input nested too deep")
        out, i = [], 0
        pat = re.compile(r"\\(subfile|input)\s*\{|\\begin\{verbatimwrite\}")
        while True:
            m = pat.search(text, i)
            if not m:
                out.append(text[i:])
                return "".join(out)
            out.append(text[i:m.start()])
            if m.group(0).startswith("\\begin"):
                target, k = read_group(text, m.end())
                e = text.index("\\end{verbatimwrite}", k)
                written[str(resolve_new(target))] = text[k:e]
                i = e + len("\\end{verbatimwrite}")
                continue
            arg, i = read_group(text, m.end() - 1)
            key = str(resolve_new(arg))
            if key in written:
                child = written[key]
            else:
                child = strip_comments(resolve(arg).read_text(encoding="utf-8"))
            inner = expand(body_of(child), depth + 1)
            if m.group(1) == "subfile":  # the subfiles package puts each body in a group
                inner = GROUP_BEGIN + inner + GROUP_END
            out.append("\n" + inner + "\n")

    def resolve_new(arg: str) -> Path:
        """The path a \\input or verbatimwrite names, whether or not the file exists yet."""
        for name, value in sorted(paths.items(), key=lambda kv: -len(kv[0])):
            arg = arg.replace("\\" + name, value)
        p = ROOT / arg.replace("\\econtexRoot/", "").strip().lstrip("/")
        return p if p.suffix == ".tex" else p.with_name(p.name + ".tex")

    master = strip_comments(MASTER.read_text(encoding="utf-8"))
    flat = expand(body_of(master), 0)
    flat = re.sub(r"\\begin\{comment\}.*?\\end\{comment\}", "", flat, flags=re.S)
    return flat


# ---- the math macros ----------------------------------------------------------------------------

KATEX_FORBIDDEN = re.compile(r"\\(ensuremath|ifthenelse|boolean|hyperlink|hypertarget|href|"
                             r"providecommand|newcommand|renewcommand|def|mbox\b)")


def math_macros() -> tuple[dict[str, str], dict[str, tuple[str, str]]]:
    """(the math macros for KaTeX, {condition macro: (label, name)})."""
    registry = yaml.safe_load(REGISTRY_YML.read_text(encoding="utf-8"))["project"]["math"]
    macros = {k: v for k, v in registry.items()}
    conditions: dict[str, tuple[str, str]] = {}
    for name, (nargs, body, kind) in definitions(NOTATION_STY).items():
        if kind == "providecommand":
            raise ConversionError(f"local-notation.sty: \\{name} is defined with \\providecommand, "
                                  "which this file does not allow (see its header)")
        cond = re.fullmatch(r"\s*\\BSTcondref\{([^{}]*)\}\{([^{}]*)\}\s*", body)
        if cond:
            conditions[name] = (cond.group(1), cond.group(2))
            body = "\\textrm{" + cond.group(2) + "}"
        if KATEX_FORBIDDEN.search(body):
            raise ConversionError(f"local-notation.sty: \\{name} uses LaTeX KaTeX lacks: {body!r}")
        # mystmd drops a macro whose definition is empty; {} prints the same nothing.
        macros["\\" + name] = " ".join(body.split()) or "{}"
    # Operators the econark-theorems package defines (\argmax ...), unless already defined.
    for name, (nargs, body, kind) in definitions(THEOREMS_STY).items():
        macros.setdefault("\\" + name, " ".join(body.split()))
    return dict(sorted(macros.items())), conditions


def render_macros(macros: dict[str, str]) -> str:
    head = [
        "# mystmd-math-macros.yml -- WRITTEN BY tools/build-myst/tex2myst.py; DO NOT EDIT.",
        "# The registry's macros (@resources/notation/econark-math.yml) and the paper's own",
        "# (@local/local-notation.sty, which win). Edit those files and run `make myst`.",
        "version: 1",
        "project:",
        "  math:",
    ]
    lines = [f"    '{k.replace(chr(39), chr(39) * 2)}': '{v.replace(chr(39), chr(39) * 2)}'"
             for k, v in macros.items()]
    return "\n".join(head + lines) + "\n"


# ---- converting the text ------------------------------------------------------------------------

ACCENTS = {"'": "\u0301", "`": "\u0300", "^": "\u0302", '"': "\u0308", "~": "\u0303",
           "c": "\u0327", "v": "\u030c", "=": "\u0304", ".": "\u0307", "u": "\u0306", "H": "\u030b"}
SYMBOLS = {"ldots": "…", "dots": "…", "S": "§", "P": "¶", "aa": "å", "AA": "Å", "o": "ø", "O": "Ø",
           "ss": "ß", "ae": "æ", "AE": "Æ", "i": "ı", "j": "ȷ", "l": "ł", "L": "Ł", "copyright": "©",
           "today": "", "LaTeX": "LaTeX", "TeX": "TeX", "enspace": " ", "quad": " ", "qquad": " "}


class Converter:
    def __init__(self):
        self.paths = path_macros()
        self.macros, self.conditions = math_macros()
        self.text_macros = {}
        for path, names in TEXT_MACRO_SOURCES:
            for name, (nargs, body, _) in definitions(path, names).items():
                self.text_macros[name] = (nargs, body)
        self.subfile_macros = subfile_macros()
        self.footnotes: list[tuple[str, str]] = []
        # What a \\ref to each label prints, filled while converting and used once the whole
        # text is read, so that a reference may come before its label:
        # {label: ("heading", "") | ("number", "12") | ("item", "(a)") | ("target", "")}.
        self.labels: dict[str, tuple[str, str]] = {}
        self.equation = 0                    # LaTeX's equation counter
        self.figure_count = 0                # and its figure and table counters
        self.table_count = 0
        self.stack = [""]                    # LaTeX's \\@currentlabel, local to each group
        self.sections = [0, 0, 0]            # section, subsection, subsubsection
        self.in_appendix = False
        self.counters: dict[str, int] = {}  # one counter per theorem-like environment

    def define(self, label: str, kind: str, text: str = "") -> bool:
        """Record a label; False if it was defined before (\\labelsafe keeps only the first)."""
        key = safe_label(label)
        if key in self.labels:
            return False
        self.labels[key] = (kind, text)
        return True

    # ---- errors -------------------------------------------------------------------------------
    def fail(self, s: str, i: int, what: str = "unknown LaTeX") -> None:
        line = s.count("\n", 0, i) + 1
        raise ConversionError(f"{what} at line {line} of the flattened text: {s[i:i + 70]!r}")

    # ---- math -----------------------------------------------------------------------------------
    def clean_math(self, m: str) -> tuple[str, list[str]]:
        """Math as KaTeX takes it: (content, labels found in it), with \\label and \\notag removed."""
        labels = re.findall(r"\\label(?:safe)?\{([^}]+)\}", m)
        m = re.sub(r"\\label(?:safe)?\{[^}]+\}", "", m)
        targets = re.findall(r"\\hypertarget\{([^}]*)\}\{\}", m)
        m = re.sub(r"\\hypertarget\{([^}]*)\}\{\}", "", m)
        m = re.sub(r"\\eqref\{([^}]+)\}", lambda g: f"\x01mathref:{safe_label(g.group(1))}\x01", m)
        return m, labels + targets

    def inline_math(self, body: str, s: str, i: int) -> str:
        body, labels = self.clean_math(body)
        marks = "".join(self.mark(t) for t in labels if self.define(t, "target"))
        if re.search(r"\\(eqref|ref|cite|hyperlink|href)\b", body):
            self.fail(s, i, "a reference inside inline math")
        return marks + "$" + " ".join(body.split()) + "$"

    def display_math(self, env: str, body: str, s: str, i: int) -> str:
        numbered, wrap = DISPLAY_MATH[env]
        body, labels = self.clean_math(body)
        # LaTeX's numbers: one per equation or multline, one per line of an align, eqnarray or
        # gather; none for a line with \\notag, \\nonumber or \\tag (which prints the tag itself).
        count = 0
        if numbered:
            if env in ("equation", "multline"):
                count = 0 if re.search(r"\\(notag|nonumber|tag)\b", body) else 1
            else:
                rows = re.split(r"\\\\", body)
                count = sum(1 for r in rows if r.strip() and not re.search(r"\\(notag|nonumber|tag)\b", r))
        first = self.equation + 1
        self.equation += count
        body = re.sub(r"\\(notag|nonumber)\b", "", body)
        tag = None
        tm = re.search(r"\\tag\*?\s*\{", body)
        if tm:
            tag, _ = read_group(body, tm.end() - 1)
        if count:
            labels = [lb for lb in labels if self.define(lb, "number", str(first))]
            self.stack[-1] = str(self.equation)
        elif tag:  # a \\ref to a tagged equation prints its tag
            labels = [lb for lb in labels if self.define(lb, "number", tag.strip())]
        elif env == "eqnarray*":  # eqnarray* steps the counter as it opens and takes it back
            labels = [lb for lb in labels if self.define(lb, "number", str(self.equation + 1))]
        elif numbered and env in ("equation", "multline"):
            # amsmath steps the counter for the whole display and takes it back at \\notag,
            # so a label in it gets the next number
            labels = [lb for lb in labels if self.define(lb, "number", str(self.equation + 1))]
        elif self.stack[-1]:  # a label in an unnumbered display takes the last number stepped
            labels = [lb for lb in labels if self.define(lb, "number", self.stack[-1])]
        else:
            labels = [lb for lb in labels if self.define(lb, "target")]
        if re.search(r"\\(eqref|ref|cite|hyperlink|href)\b", body):
            self.fail(s, i, "a reference inside display math")
        if env.startswith("eqnarray"):
            body = body.replace("&=&", "&=").replace("& = &", "&=")
        if wrap:
            body = f"\\begin{{{wrap}}}\n{body.strip()}\n\\end{{{wrap}}}"
        lines = [ln.strip() for ln in body.strip().splitlines() if ln.strip()]
        head = ["```{math}"]
        extra = []
        if labels:
            head.append(f":label: {safe_label(labels[0])}")
            extra = labels[1:]
        if count:
            head.append(f":enumerator: {first}")
        else:
            head.append(":enumerated: false")
        targets = "".join(f"({safe_label(t)})=\n" for t in extra)
        return "\n\n" + targets + "\n".join(head + lines + ["```"]) + "\n\n"

    # ---- text -----------------------------------------------------------------------------------
    def convert(self, s: str) -> str:
        """Convert text-mode LaTeX to MyST Markdown, passing math through with its macros."""
        out: list[str] = []
        i, n = 0, len(s)
        while i < n:
            c = s[i]
            if c == "$":
                if s.startswith("$$", i):
                    j = s.find("$$", i + 2)
                    if j < 0:
                        self.fail(s, i, "an unclosed $$")
                    out.append(self.display_math("equation*", s[i + 2:j], s, i))
                    i = j + 2
                    continue
                j = i + 1
                while j < n and not (s[j] == "$" and s[j - 1] != "\\"):
                    j += 1
                if j >= n:
                    self.fail(s, i, "an unclosed $")
                out.append(self.inline_math(s[i + 1:j], s, i))
                i = j + 1
            elif s.startswith("\\(", i):
                j = s.find("\\)", i)
                out.append(self.inline_math(s[i + 2:j], s, i))
                i = j + 2
            elif s.startswith("\\[", i):
                j = s.find("\\]", i)
                out.append(self.display_math("equation*", s[i + 2:j], s, i))
                i = j + 2
            elif s.startswith("``", i):
                out.append("“")
                i += 2
            elif s.startswith("''", i):
                out.append("”")
                i += 2
            elif c == "`":
                out.append("‘")
                i += 1
            elif c == "'":
                out.append("’")
                i += 1
            elif s.startswith("---", i):
                out.append("—")
                i += 3
            elif s.startswith("--", i):
                out.append("–")
                i += 2
            elif c == "~":
                out.append(" ")
                i += 1
            elif c == GROUP_BEGIN:
                self.stack.append(self.stack[-1])
                i += 1
            elif c == GROUP_END:
                self.stack.pop()
                i += 1
            elif c == "{" or c == "}":
                i += 1  # a bare group only scopes declarations, which have no web form
            elif c == "\n":
                out.append("\n")  # TeX ignores the spaces that begin a line; Markdown would not
                i = skip_spaces(s, i + 1, newlines=False)
            elif c in " \t" and out and out[-1].endswith(("\n", " ")):
                i += 1  # nor may a line begin with one after a block (four would make code)
            elif c == "\\":
                i = self.command(s, i, out)
            elif c in "*_" and (i == 0 or s[i - 1] in " \n(") :
                out.append("\\" + c)  # would start emphasis in Markdown
                i += 1
            else:
                out.append(c)
                i += 1
        return "".join(out)

    def inline(self, s: str) -> str:
        """Convert a span that must stay on one line (a cell, a title, a link's text)."""
        return " ".join(self.convert(s).split())

    def command(self, s: str, i: int, out: list[str]) -> int:
        m = re.match(r"\\([A-Za-z]+\*?)", s[i:])
        if not m:  # a control symbol
            sym = s[i + 1:i + 2]
            if sym in ACCENTS:
                arg, k = read_group(s, i + 2)
                arg = {"\\i": "i", "\\j": "j"}.get(arg, arg)
                out.append(unicodedata.normalize("NFC", arg[:1] + ACCENTS[sym]) + arg[1:])
                return k
            simple = {" ": " ", "%": "%", "&": "&", "#": "#", "_": "\\_", ",": " ", "\n": " ",
                      "$": "\\$", "{": "{", "}": "}", "\\": " ", "-": "", "/": "", "@": "",
                      ";": " ", ":": " ", "!": ""}
            if sym not in simple:
                self.fail(s, i)
            out.append(simple[sym])
            return i + 2
        name = m.group(1)
        j = i + 1 + len(name)
        if name in ACCENTS:  # \c{c}, \v{s}, \u{a}, \H{o}
            arg, k = read_group(s, j)
            out.append(unicodedata.normalize("NFC", arg[:1] + ACCENTS[name]) + arg[1:])
            return k

        if name == "begin":
            env, k = read_group(s, j)
            e = find_end(s, env, k)
            body, after = s[k:e], e + len(f"\\end{{{env}}}")
            out.append(self.environment(env, body, s, i))
            return after
        if name in ("section", "section*", "subsection", "subsection*", "subsubsection",
                    "subsubsection*", "paragraph", "paragraph*"):
            _, k = read_optional(s, j)
            title, k = read_group(s, k)
            level = {"section": 1, "subsection": 2, "subsubsection": 3, "paragraph": 4}[name.rstrip("*")]
            if level <= 3 and not name.endswith("*"):  # LaTeX numbers these, \\paragraph not
                self.sections[level - 1] += 1
                for lv in range(level, 3):
                    self.sections[lv] = 0
                first = self.sections[0]
                head_n = chr(ord("A") + first - 1) if self.in_appendix else str(first)
                self.stack[-1] = ".".join([head_n] + [str(x) for x in self.sections[1:level]])
            labels = []
            while True:
                k2 = skip_spaces(s, k)
                lm = re.match(r"\\label(?:safe)?\{([^}]+)\}", s[k2:])
                if not lm:
                    break
                if self.define(lm.group(1), "heading"):
                    labels.append(lm.group(1))
                k = k2 + lm.end()
            targets = "".join(f"({safe_label(t)})=\n" for t in labels)
            out.append(f"\n\n{targets}{'#' * level} {self.inline(title)}\n\n")
            return k
        if name == "footnote":
            body, k = read_group(s, j)
            text = self.convert(body).strip()
            fn = self.footnote_name(text)
            self.footnotes.append((fn, text))
            out.append(f"[^{fn}]")
            return k
        if name == "href":
            url, k = read_group(s, j)
            text, k = read_group(s, k)
            out.append(f"[{self.inline(text)}]({self.url(url)})")
            return k
        if name == "url":
            url, k = read_group(s, j)
            u = self.url(url)
            out.append(f"[{u}]({u})")
            return k
        if name in ("hyperlink", "hyperref"):
            if name == "hyperref":
                target, k = read_optional(s, j)
            else:
                target, k = read_group(s, j)
            text, k = read_group(s, k)
            out.append(f"[{self.inline(text)}](#{safe_label(target)})")
            return k
        if name == "hypertarget":
            target, k = read_group(s, j)
            text, k = read_group(s, k)
            if target.strip() and self.define(target, "target"):
                out.append(self.mark(target))
            out.append(self.convert(text))
            return k
        if name in ("label", "labelsafe"):
            target, k = read_group(s, j)
            if self.define(target, "target"):
                out.append(self.mark(target))
            return k
        if name in ("ref", "eqref", "autoref"):
            label, k = read_group(s, j)
            out.append(f"\x01{name}:{safe_label(label)}\x01")
            return k
        if name in ("cite", "citet", "citep", "citeyear", "citeyearpar", "citealp", "citeauthor"):
            note, k = read_optional(s, j)
            if note:
                self.fail(s, i, "a citation with a note")
            keys, k = read_group(s, k)
            role = {"cite": "cite:t", "citet": "cite:t", "citep": "cite:p", "citeyear": "cite:year",
                    "citeyearpar": "cite:yearpar", "citealp": "cite:alp",
                    "citeauthor": "cite:author"}[name]
            out.append(f"{{{role}}}`{','.join(x.strip() for x in keys.split(','))}`")
            return k
        if name in ("textit", "emph", "textsl"):
            body, k = read_group(s, j)
            inner = self.convert(body).strip()
            out.append(f"*{inner}*" if inner else "")
            return k
        if name == "textbf":
            body, k = read_group(s, j)
            inner = self.convert(body).strip()
            out.append(f"**{inner}**" if inner else "")
            return k
        if name == "texttt":
            body, k = read_group(s, j)
            inner = self.convert(body)
            out.append(inner if inner.startswith("[") else code_span(inner))
            return k
        if name in ("textrm", "textup", "textsc", "textsf", "textnormal", "mbox", "text",
                    "centerline", "uline", "makecell", "thead"):
            body, k = read_group(s, j)
            out.append(self.convert(body))
            return k
        if name in WRAPPERS:  # skip the leading arguments, keep the last one's text
            k = j
            for _ in range(WRAPPERS[name]):
                _, k = read_optional(s, k)
                _, k = read_group(s, k)
            body, k = read_group(s, k)
            out.append(self.convert(body))
            return k
        if name == "texorpdfstring":
            tex_form, k = read_group(s, j)
            _, k = read_group(s, k)
            out.append(self.convert(tex_form))
            return k
        if name == "cncl":  # a failed condition: struck through, as math so KaTeX draws it
            arg, k = read_group(s, j)
            arg = arg.strip()
            if not arg.startswith("\\"):
                arg = "\\text{" + arg + "}"
            out.append(f"$\\cncl{{{arg}}}$")
            return k
        if name in self.conditions:
            label, short = self.conditions[name]
            out.append(f"[{short}](#{safe_label(label)})")
            return j
        if name in self.text_macros:
            nargs, body = self.text_macros[name]
            k = j
            for a in range(1, nargs + 1):
                arg, k = read_group(s, k)
                body = body.replace(f"#{a}", arg)
            text = self.convert(body)
            out.append(text.strip() + (" " if name == "statement" else ""))
            return k
        if name in SYMBOLS:
            out.append(SYMBOLS[name])
            return skip_spaces(s, j, newlines=False) if SYMBOLS[name] and name not in ("enspace", "quad", "qquad") else j
        if name == "item":
            self.fail(s, i, "an \\item outside a list")
        if name in ("ifSubfilesClassLoaded",):
            _, k = read_group(s, j)
            other, k = read_group(s, k)
            out.append(self.convert(other))
            return k
        if name in self.subfile_macros:  # what the full build does with it (subfile_macros)
            body, k = read_group(s, j)
            if self.subfile_macros[name]:
                out.append(self.convert(body))
            return k
        if name == "setcounter":
            counter, k = read_group(s, j)
            value, k = read_group(s, k)
            counter = counter.strip()
            if counter in THEOREM_KINDS or counter.startswith("assumption"):
                self.counters[counter] = int(value)
            elif counter in ("equation", "figure", "table"):
                setattr(self, {"equation": "equation", "figure": "figure_count",
                               "table": "table_count"}[counter], int(value))
            return k
        if name == "appendix":
            self.in_appendix = True
            self.sections = [0, 0, 0]
            return j
        if name in LAYOUT:
            k = j
            _, k = read_optional(s, k)
            for _ in range(LAYOUT[name]):
                _, k = read_group(s, k)
            return k
        if name in ("renewcommand", "newcommand", "providecommand"):
            target, k = read_group(s, j)
            if target.strip() in ("\\arraystretch", "\\contentsname"):
                _, k = read_optional(s, k)
                _, k = read_group(s, k)
                return k
        if name == "let":
            mm = re.match(r"\\let\\[A-Za-z]+\s*=?\s*\\[A-Za-z]+", s[i:])
            if mm:
                return i + mm.end()
        if name in ("bibliography", "bibliographystyle", "bibfilesfind"):
            _, k = read_group(s, j)
            return k
        if name in ("bibfilesfound",):
            return j
        self.fail(s, i)
        return j

    def url(self, raw: str) -> str:
        raw = raw.strip()
        out, k = [], 0
        while k < len(raw):
            if raw[k] == "\\" and k + 1 < len(raw) and raw[k + 1].isalpha():
                m = re.match(r"\\([A-Za-z]+)", raw[k:])
                name = m.group(1)
                if name in self.text_macros:
                    out.append(self.text_macros[name][1].strip())
                elif name in self.paths:
                    out.append(self.paths[name])
                else:
                    raise ConversionError(f"unknown macro \\{name} in the address {raw!r}")
                k += m.end()
            elif raw[k] == "\\" and k + 1 < len(raw):
                out.append(raw[k + 1])
                k += 2
            else:
                out.append(raw[k])
                k += 1
        return "".join(out).replace(" ", "%20")

    def footnote_name(self, text: str) -> str:
        plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
        plain = re.sub(r"\{cite:[a-z]+\}`([^`]*)`", r"\1", plain)
        plain = re.sub(r"\$[^$]*\$", " ", plain)
        words = re.findall(r"[a-z0-9]+", plain.lower().replace("’", "").replace("'", ""))
        taken = {n for n, _ in self.footnotes}
        for k in range(3, len(words) + 1):
            name = "-".join(words[:k])
            if name not in taken:
                return name
        k = 2
        while f"note-{k}" in taken:
            k += 1
        return f"note-{k}"

    # ---- environments ---------------------------------------------------------------------------
    def environment(self, env: str, body: str, s: str, i: int) -> str:
        """Each environment is a group: what it sets as the current label ends with it."""
        self.stack.append(self.stack[-1])
        try:
            return self.environment_body(env, body, s, i)
        finally:
            self.stack.pop()

    def environment_body(self, env: str, body: str, s: str, i: int) -> str:
        if env in DISPLAY_MATH:
            return self.display_math(env, body, s, i)
        if env in THEOREM_KINDS:
            return self.theorem(env, body)
        if env in ("itemize", "enumerate"):
            return self.listing(env, body)
        if env == "figure":
            return self.figure(body, s, i)
        if env == "table":
            return self.table(body, s, i)
        if env in ("center", "samepage", "minipage", "footnotesize", "small", "flushleft"):
            if env == "minipage":
                _, k = read_optional(body, 0)
                _, k = read_group(body, k)
                body = body[k:]
            return self.convert(body)
        if env == "abstract":
            self.abstract = self.convert(body).strip()
            return ""
        if env in ("tabbing",):
            return ""  # the title page's address block; its addresses go to the front matter
        if env == "thebibliography":
            return ""
        self.fail(s, i, f"unknown environment {env}")
        return ""

    def fence(self, body: str) -> str:
        runs = [len(m.group(1)) for m in re.finditer(r"^(:{3,})", body, flags=re.M)]
        return ":" * max([3] + [r + 1 for r in runs])

    def theorem(self, env: str, body: str) -> str:
        title, k = read_optional(body, 0)
        rest = body[k:]
        labels = []
        while True:  # labels and a "(Title)." the paper writes in place of [Title], in any order
            k2 = skip_spaces(rest, 0)
            lm = re.match(r"\\label(?:safe)?\{([^}]+)\}|\\hypertarget\{([^}]+)\}\{\}", rest[k2:])
            if lm:
                labels.append(lm.group(1) or lm.group(2))
                rest = rest[k2 + lm.end():]
                continue
            tm = re.match(r"\(([^()]*(?:\([^()]*\)[^()]*)*)\)\.?", rest[k2:])
            if tm and title is None and env != "proof":
                title = tm.group(1)
                rest = rest[k2 + tm.end():]
                continue
            break
        number = ""
        if env != "proof":
            counter = {"assumL": "L.", "assumS": "S.", "assumI": "I."}.get(env, "")
            key = {"assumL": "assumptionL", "assumS": "assumptionS", "assumI": "assumptionI"}.get(env, env)
            self.counters[key] = self.counters.get(key, 0) + 1
            number = f"{counter}{self.counters[key]}"
            self.stack[-1] = number
        labels = [lb for lb in labels if self.define(lb, "number" if number else "target", number)]
        content = self.convert(rest).strip()
        f = self.fence(content)
        if env in ADMONITION_KINDS:  # sphinx-proof has no claim or fact: say so in the title
            head = f"{f}{{admonition}} {ADMONITION_KINDS[env]} {number}" + (
                f" ({self.inline(title)})" if title else "")
            opts = f"\n:label: {safe_label(labels[0])}" if labels else ""
            opts += f"\n:class: {env}"
            targets = "".join(f"({safe_label(t)})=\n" for t in labels[1:])
            return f"\n\n{targets}{head}{opts}\n\n{content}\n{f}\n\n"
        head = f"{f}{{prf:{THEOREM_KINDS[env]}}}" + (f" {self.inline(title)}" if title else "")
        opts = f"\n:label: {safe_label(labels[0])}" if labels else ""
        opts += f"\n:enumerator: {number}" if number else ""
        targets = "".join(f"({safe_label(t)})=\n" for t in labels[1:])
        return f"\n\n{targets}{head}{opts}\n\n{content}\n{f}\n\n"

    def listing(self, env: str, body: str) -> str:
        opt, k = read_optional(body, 0)
        body = body[k:]
        style = None
        if opt:
            sm = re.search(r"label\s*=\s*\{?([^,}]*)\}?", opt)
            if not sm:
                raise ConversionError(f"a list option this script does not know: [{opt}]")
            style = sm.group(1).strip()
        # Split at top-level \item only.
        items, depth, last, pos = [], 0, None, 0
        pat = re.compile(r"\\(begin|end)\{(itemize|enumerate)\}|\\item\b")
        for m in pat.finditer(body):
            if m.group(1) == "begin":
                depth += 1
            elif m.group(1) == "end":
                depth -= 1
            elif depth == 0:
                if last is not None:
                    items.append(body[last:m.start()])
                last = m.end()
        if last is None:
            raise ConversionError(f"a list with no \\item: {body[:60]!r}")
        if body[:body.find("\\item")].strip():
            raise ConversionError(f"text before the first \\item: {body[:60]!r}")
        items.append(body[last:])
        out = []
        for n, it in enumerate(items, 1):
            _, k = read_optional(it, 0)
            item_text = ""
            if style:
                item_text = style.replace("\\alph*", "abcdefghijklmnopqrstuvwxyz"[n - 1]).replace(
                    "\\roman*", ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x"][n - 1]).replace(
                    "\\arabic*", str(n))
            lm = re.match(r"\s*\\label\{([^}]+)\}", it[k:])
            if env == "enumerate":
                self.stack[-1] = item_text or str(n)
            if lm and env == "enumerate":
                self.define(lm.group(1), "item", item_text or str(n))
                k += lm.end()
                it = it[:k] + "\x00" + safe_label(lm.group(1)) + "\x00" + it[k:].lstrip()
            text = self.convert(it[k:]).strip()
            if item_text:
                text = f"{item_text} {text}"
            if style:  # Markdown numbers lists only 1., 2., ...: an item labeled (a) is a paragraph
                out.append(text)
                continue
            marker = f"{n}." if env == "enumerate" else "-"
            pad = " " * (len(marker) + 1)
            lines = text.splitlines()
            first = f"{marker} {lines[0] if lines else ''}"
            rest = [(pad + ln) if ln.strip() else "" for ln in lines[1:]]
            out.append("\n".join([first] + rest))
        return "\n\n" + "\n\n".join(out) + "\n\n"

    def image_path(self, raw: str) -> str:
        p = raw.strip()
        for name, value in sorted(self.paths.items(), key=lambda kv: -len(kv[0])):
            p = p.replace("\\" + name, value)
        p = p.lstrip("./")
        base = ROOT / p
        if base.suffix:
            base = base.with_suffix("")
        for ext in (".svg", ".png", ".jpg", ".jpeg"):
            if base.with_suffix(ext).is_file():
                return str(base.with_suffix(ext).relative_to(ROOT))
        raise ConversionError(f"no web image (.svg/.png/.jpg) for {raw!r}")

    def figure(self, body: str, s: str, i: int) -> str:
        _, k = read_optional(body, 0)
        body = body[k:]
        g = re.search(r"\\includegraphics\s*(\[[^\]]*\])?\s*\{([^}]+)\}", body)
        if not g:
            self.fail(s, i, "a figure with no \\includegraphics")
        path = self.image_path(g.group(2))
        width = "100%"
        wm = re.search(r"width\s*=\s*([0-9.]*)\s*\\(linewidth|textwidth)", g.group(1) or "")
        if wm:
            width = f"{round(float(wm.group(1) or 1) * 100)}%"
        captions = [m for m in re.finditer(r"\\caption\s*\{", body)]
        caption = ""
        for cm in captions:  # the last non-empty caption wins, as in LaTeX
            text, _ = read_group(body, cm.end() - 1)
            if text.strip():
                caption = text
        self.figure_count += len(captions)  # each \\caption steps the counter, an empty one too
        number = str(self.figure_count)
        if captions:
            self.stack[-1] = number
        labels = [lb for lb in re.findall(r"\\label(?:safe)?\{([^}]+)\}", body)
                  if self.define(lb, "number", number)]
        notes = ""
        nm = re.search(r"\\footnotesize\s*\{", body)
        if nm:
            notes, _ = read_group(body, nm.end() - 1)
        lines = [f"```{{figure}} {path}"]
        if labels:
            lines.append(f":label: {safe_label(labels[0])}")
        if captions:
            lines.append(f":enumerator: {number}")
        lines.append(f":width: {width}")
        lines.append("")
        lines.append(self.inline(caption) if caption else "")
        if notes.strip():
            lines += ["", self.inline(notes)]
        lines.append("```")
        return "\n\n" + "\n".join(lines) + "\n\n"

    def table(self, body: str, s: str, i: int) -> str:
        _, k = read_optional(body, 0)
        body = body[k:]
        cm = re.search(r"\\caption\s*\{", body)
        caption = read_group(body, cm.end() - 1)[0] if cm else ""
        self.table_count += len(re.findall(r"\\caption\s*\{", body))
        number = str(self.table_count)
        if cm:
            self.stack[-1] = number
        labels = [lb for lb in re.findall(r"\\label(?:safe)?\{([^}]+)\}", body)
                  if self.define(lb, "number", number)]
        tm = re.search(r"\\begin\{tabular\}", body)
        if not tm:
            self.fail(s, i, "a table with no tabular")
        _, k = read_group(body, tm.end())  # the column spec
        e = find_end(body, "tabular", k)
        rows = self.tabular_rows(body[k:e])
        # The table's notes: the rest of the environment, without the tabular, caption and labels.
        rest = body[:tm.start()] + body[e + len("\\end{tabular}"):]
        if cm:
            cap_start = rest.find("\\caption")
            _, cap_end = read_group(rest, rest.index("{", cap_start))
            rest = rest[:cap_start] + rest[cap_end:]
        rest = re.sub(r"\\label(?:safe)?\{[^}]+\}", "", rest)
        notes = " ".join(self.convert(rest).split())
        if not rows:
            self.fail(s, i, "an empty table")
        width = max(len(r) for r in rows)
        rows = [r + [""] * (width - len(r)) for r in rows]
        md = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * width]
        md += ["| " + " | ".join(r) + " |" for r in rows[1:]]
        head = "```{table} " + self.inline(caption)
        opts = [f":label: {safe_label(labels[0])}"] if labels else []
        opts += [f":enumerator: {number}"] if cm else []
        table = "\n\n" + "\n".join([head] + opts + [""] + md + ["```"]) + "\n\n"
        return table + (notes + "\n\n" if notes else "")

    def tabular_rows(self, t: str) -> list[list[str]]:
        """Rows of cells; \\multicolumn spans and \\multirow cells keep their text in the first cell."""
        t = re.sub(r"\\(hline|toprule|midrule|bottomrule)\b|\\cline\{[^}]*\}", "", t)
        rows, row, cell, depth, k = [], [], [], 0, 0
        while k < len(t):
            c = t[k]
            if c == "\\" and t.startswith("\\\\", k) and depth == 0:
                row.append("".join(cell)); cell = []
                rows.append(row); row = []
                k += 2
                _, k = read_optional(t, k)
                continue
            if c == "\\":
                cell.append(t[k:k + 2]); k += 2
                continue
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
            if c == "&" and depth == 0:
                row.append("".join(cell)); cell = []
                k += 1
                continue
            cell.append(c)
            k += 1
        if "".join(cell).strip() or row:
            row.append("".join(cell)); rows.append(row)
        out = []
        for r in rows:
            cells = []
            for c in r:
                c = c.strip()
                span = 1
                mm = re.match(r"\\multicolumn\s*\{(\d+)\}", c)
                if mm:
                    _, kk = read_group(c, mm.end())
                    c, _ = read_group(c, kk)
                    span = int(mm.group(1))
                mr = re.match(r"\\multirow\s*\{[^}]*\}\s*\{[^}]*\}", c)
                if mr:
                    c, _ = read_group(c, mr.end())
                text = self.inline(c).replace("|", "\\|")
                cells += [text] + [""] * (span - 1)
            if any(x.strip() for x in cells):
                out.append(cells)
        return out

    # ---- paragraphs and targets -----------------------------------------------------------------
    @staticmethod
    def mark(target: str) -> str:
        """A target met inside a paragraph, as a marker that place_targets moves before it."""
        return f"\x00{safe_label(target)}\x00"

    def place_targets(self, md: str) -> str:
        """Move each target marker (\\x00label\\x00) to its own line before its paragraph."""
        blocks = re.split(r"\n\s*\n", md)
        fixed = []
        for b in blocks:
            targets = re.findall(r"\x00([^\x00]+)\x00", b)
            if targets:
                b = re.sub(r"\x00[^\x00]+\x00", "", b).strip("\n")
                seen = []
                for t in targets:
                    if t not in seen:
                        seen.append(t)
                b = "".join(f"({t})=\n" for t in seen) + b.lstrip("\n")
            fixed.append(b)
        return "\n\n".join(fixed)

    # ---- the document -----------------------------------------------------------------------------
    def document(self, flat: str) -> str:
        self.abstract = ""
        front, body = self.front_matter(flat)
        md = self.place_targets(self.convert(body))
        # Tidy: no indentation or trailing spaces outside fenced blocks, no runs of blank lines.
        lines, fenced = [], 0
        for ln in md.splitlines():
            st = ln.strip()
            if st.startswith("```"):
                fenced = 0 if (fenced and st == "```") else 1
                lines.append(ln.rstrip())  # keep a fence's indentation inside a list item
                continue
            lines.append(ln.rstrip() if fenced else ln.rstrip())
        md = re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()
        md, aliases = self.one_label_per_node(md)
        md = self.alias(self.resolve(md), aliases)
        notes = "\n\n".join(self.render_footnote(n, self.alias(self.resolve(t), aliases))
                            for n, t in self.footnotes)
        head = (
            "---\n" + yaml.safe_dump(front, sort_keys=False, allow_unicode=True, width=10_000) + "---\n\n"
            "% Written from the LaTeX by tools/build-myst/tex2myst.py; don't edit it. Edit the .tex\n"
            "% and run `make myst`. The math keeps its macros, defined in mystmd-math-macros.yml.\n\n"
        )
        return head + md + ("\n\n" + notes if notes else "") + "\n"

    def one_label_per_node(self, md: str) -> tuple[str, dict[str, str]]:
        """MyST gives a node one label: keep one of the targets before each node, alias the rest.

        A heading's or a numbered block's own label wins (it is what \\ref names); otherwise the
        target nearest the node. Returns the text and {dropped label: the label kept}.
        """
        target = re.compile(r"^\s*\(([A-Za-z0-9_.\-]+)\)=\s*$")
        lines, out, pending, aliases = md.split("\n"), [], [], {}
        k = 0
        while k < len(lines):
            ln = lines[k]
            tm = target.match(ln)
            if tm:
                pending.append((tm.group(1), ln))
                k += 1
                continue
            if not ln.strip() and pending:
                k += 1
                continue
            if pending:
                names = [n for n, _ in pending]
                own = None
                if ln.lstrip().startswith(("```{", ":::")):  # a directive: its :label: is its own
                    for opt in lines[k + 1:k + 6]:
                        om = re.match(r"^\s*:label:\s*(\S+)", opt)
                        if om:
                            own = om.group(1)
                            break
                        if not opt.lstrip().startswith(":"):
                            break
                if own:
                    keep = own
                else:
                    ranked = [n for n in names if self.labels.get(n, ("",))[0] in ("heading", "number")]
                    keep = ranked[-1] if ranked else names[-1]
                for n in names:
                    if n != keep:
                        aliases[n] = keep
                if not own:
                    indent = re.match(r"^\s*", ln).group(0)
                    out.append(f"{indent}({keep})=")
                pending = []
            out.append(ln)
            k += 1
        for n, ln in pending:  # targets at the very end
            out.append(ln)
        return "\n".join(out), aliases

    @staticmethod
    def alias(md: str, aliases: dict[str, str]) -> str:
        return re.sub(r"\]\(#([A-Za-z0-9_.\-]+)\)", lambda m: f"](#{aliases.get(m.group(1), m.group(1))})", md)

    def resolve(self, md: str) -> str:
        """Write each reference as what LaTeX prints for it, now that every label is known."""
        def one(m: re.Match) -> str:
            kind, label = m.group(1), m.group(2)
            what, text = self.labels.get(label, ("missing", ""))
            if kind == "mathref":
                return f"\\text{{({text})}}" if what == "number" else f"\\text{{({label})}}"
            if what == "number":
                return f"[({text})](#{label})" if kind == "eqref" else f"[{text}](#{label})"
            if what == "item":
                return f"[{text}](#{label})"
            return f"[](#{label})"
        return re.sub(r"\x01(ref|eqref|autoref|mathref):([^\x01]+)\x01", one, md)

    def render_footnote(self, name: str, text: str) -> str:
        text = re.sub(r"\x00[^\x00]+\x00", "", text)  # a footnote can hold no target
        paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
        first = " ".join(paras[0].split()) if paras else ""
        rest = []
        for p in paras[1:]:
            rest.append("\n".join("    " + ln for ln in p.splitlines()))
        return "\n\n".join([f"[^{name}]: {first}"] + rest)

    def front_matter(self, flat: str) -> tuple[dict, str]:
        """Take the title page's parts out of the text: (front matter, the rest)."""
        def take(cmd: str) -> str:
            nonlocal flat
            m = re.search(r"\\" + cmd + r"\s*\{", flat)
            if not m:
                raise ConversionError(f"no \\{cmd} on the title page")
            val, end = read_group(flat, m.end() - 1)
            flat = flat[:m.start()] + flat[end:]
            return val

        title = self.inline(take("title").replace("\\\\", " "))
        authors = [a.strip() for a in re.split(r"\\and\b|~and\b|\band\b", take("author")) if a.strip()]
        keywords = [k.strip() for k in take("keywords").split(",")]
        jel = take("jelclass")
        jel_codes = [c.strip() for c in jel.split("\\par")[0].split(",")]
        take("date")
        thanks = definitions(ROOT / "Introduction.tex", ("thankstext",))["thankstext"][1]
        front = {
            "title": title,
            "short_title": "BufferStockTheory",
            "authors": [{"name": self.inline(a)} for a in authors],
            "keywords": keywords,
            "jel_codes": jel_codes,
        }
        # The abstract and the acknowledgements are converted text.
        am = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", flat, re.S)
        front["abstract"] = " ".join(self.convert(am.group(1)).split()) if am else ""
        flat = flat[:am.start()] + flat[am.end():] if am else flat
        front["acknowledgements"] = " ".join(self.convert(thanks).split())
        return front, flat


# ---- entry point -----------------------------------------------------------------------------------

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="write nothing; exit 1 if an output is stale")
    ap.add_argument("--flat", type=Path, help="also write the flattened LaTeX body here")
    args = ap.parse_args()
    try:
        conv = Converter()
        flat = flatten(conv.paths)
        md = conv.document(flat)
        macros = render_macros(conv.macros)
    except ConversionError as e:
        print(f"tex2myst: {e}", file=sys.stderr)
        return 2
    outputs = {OUT_MD: md, OUT_MACROS: macros}
    if args.check:
        stale = [p.name for p, text in outputs.items()
                 if not p.exists() or p.read_text(encoding="utf-8") != text]
        if stale:
            print(f"tex2myst: out of date: {', '.join(stale)}; run `make myst`", file=sys.stderr)
            return 1
        print("tex2myst: BufferStockTheory.md and mystmd-math-macros.yml are current")
        return 0
    for p, text in outputs.items():
        p.write_text(text, encoding="utf-8")
        print(f"tex2myst: wrote {p.relative_to(ROOT)}")
    if args.flat:
        args.flat.parent.mkdir(parents=True, exist_ok=True)
        args.flat.write_text(flat, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
