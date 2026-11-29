# `_ai/` — machine-legible companions to *BufferStockTheory*

This tree holds AI/RAG-oriented artifacts derived from the paper
`BufferStockTheory.md`, *generated and curated for machine consumption*.

## [`concepts/`](concepts/) — the rendered concept atlas

A curated, machine-readable graph of the paper's named scholarly objects
(patience conditions, theorems, definitions) with, for each concept: its
defining equation, an English gloss, typed cross-references to other concepts,
and source anchors back into `BufferStockTheory.md`. The atlas exists to make
the paper's math legible to AI/RAG tooling.

- **What it is:** one rendered `<id>.md` page per concept, plus an
  [`index.md`](concepts/index.md) with a one-line gloss and relation summary
  per concept. Start at the index.
- **Source of truth:** these `.md` pages are **rendered artifacts** — the
  authored source is the YAML in [`../concepts/`](../concepts/) (`<id>.yml`),
  one file per concept, following [`../concepts/_schema.yml`](../concepts/_schema.yml).
  See [`../concepts/README.md`](../concepts/README.md) for authoring and review
  status.
- **How it is regenerated** (PyYAML required; use the interpreter that has it):

  ```
  python3 tools/concepts_validate.py    # schema + no-line-number checks
  python3 tools/concepts_render.py      # regenerates _ai/concepts/*.md + index.md
  python3 tools/concepts_freshness.py   # asserts #YAML == #rendered == #index
  ```

  Never hand-edit the rendered `.md`; edit the YAML and re-render. The
  freshness check is the authority on the concept count (do not trust any
  frozen number in prose).

## Citation discipline

**Stable anchors only, never line numbers.** Citations point to `eq-…`,
`thm-…`, `prop-…`, `lemma-…`, `claim-…`, `ass-…`, `sec-…` anchors in
`BufferStockTheory.md`. Line-number citations rot across re-renders and are
rejected by `tools/concepts_validate.py`.
