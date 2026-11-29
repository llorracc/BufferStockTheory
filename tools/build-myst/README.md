# `tools/build-myst/`: the web edition

Writes the paper's web edition, `BufferStockTheory.md` and `mystmd-math-macros.yml` at the repo
root, from the LaTeX, and builds it with mystmd. No pandoc.

```bash
make myst              # tex2myst.py, then validate.py (which runs `myst build --html`)
make myst-test         # pytest tools/build-myst/tests/
make myst-validate     # validate.py alone
make myst-site         # rebuild _build/site/ with mystmd (one page)
make myst-site-check   # assert exactly one content page in the site
make myst-clean        # delete _build/myst/ and BufferStockTheory.md
```

`tex2myst.py --check` reports whether the two outputs are current, without writing them.

## How it works

`tex2myst.py` reads the master file's body, follows its `\subfile`s and `\input`s, and converts
the part of LaTeX the paper uses. **On any command or environment it does not know, it stops and
names it**, so nothing is dropped silently. Its docstring lists the rules; in short:

- **Math keeps its macros.** Their definitions come from the notation registry's KaTeX export
  (`@resources/notation/econark-math.yml`) and the paper's own notation
  (`@local/local-notation.sty`, whose definitions win), written together to
  `mystmd-math-macros.yml`. `local-notation.sty` holds one definition per macro, in LaTeX that
  KaTeX also reads; the script stops on one it can't copy.
- **Text macros come from their definitions:** `\statement` and `\GPFacRawName` from `local.sty`,
  `\ARKurl` and `\REMARK` from `econark-shortcuts.sty`, `\owner` from `@local/owner.sty`. A
  condition's name (`\RIC`, `\GICRaw`, ...: `\BSTcondref{label}{name}` in `local-notation.sty`)
  becomes a link to its definition, as in the PDF.
- **Numbers are LaTeX's.** Equations, theorem-like environments (each with its own counter;
  assumptions L.n, S.n, I.n), figures, tables and labeled list items carry explicit MyST
  enumerators counted as LaTeX counts them, and a `\ref` prints what LaTeX prints. Checked against
  the `.aux` of a PDF build on 2026-11-25: all 215 labels with a number agree.
- **References to headings** show the heading's title (the web's headings are unnumbered).
- **Citations are MyST's own**, from `BufferStockTheory.bib`: `\cite` is `{cite:t}`, `\citep`
  `{cite:p}`, `\citeyear`/`\citeyearpar` `{cite:year}`/`{cite:yearpar}`. One unreadable entry
  stops MyST reading the whole `.bib`; llorracc/texmf-local's `scripts/bib/lint-economics-bib.py`
  checks it.
- **Labels** become MyST labels with every character outside `[A-Za-z0-9_.-]` turned into `-`
  (`eq:GICRaw` is `eq-GICRaw`), as the old pipeline wrote them. MyST gives a node one label; when
  several land on one (a `\hypertarget` and a `\label` on a heading, say), one is kept and links to
  the others are pointed at it.

`validate.py` then checks the output (front matter, no LaTeX left in the text, every link's target
and every source equation label present, figure files present, no private paths) and runs
`myst build --html`, failing on a render error.

## Writing LaTeX the web edition can take

- New math macros go in `@local/local-notation.sty` (`\newcommand`, or `\renewcommand` to override
  a registry symbol; never `\providecommand`), new text macros in `@local/local.sty`; neither in a
  body file (the pre-commit hook `tools/git-hooks/lint-no-inline-defs.sh` checks).
- There is no web/print switch: the web edition prints what the PDF prints.
- A new command or environment needs a rule in `tex2myst.py`; the script will say so.

## History

Until 2026-11-25 this directory held a twelve-phase pipeline around pandoc: placeholders hid
citations, cross-references, theorems and condition names from pandoc, which drops any command it
doesn't know, and later phases put them back; a file of KaTeX shims patched the macros. It was
retired on 2026-11-25, when the paper's macros moved to definitions the converter can read.
