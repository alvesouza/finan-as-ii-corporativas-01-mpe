# Plan — whole-course cheat sheet (full + short)

Goal: `Notas/cheatsheet-whole-course.tex/.pdf` (full) and `Notas/cheatsheet-whole-course-short.tex/.pdf`
(one page) covering every lectured topic — 1, 2A, 2B, 3, 4A, 4B, 5 — with terms, names (authors,
models), formulas, definitions and a theory summary per topic.

## Sources, in order of authority
- Slides `Aula/Topic*.pdf` (text in `Aula/markitdown/`): notation and which results are lectured.
- Topics 1–2B: condense `Notas/formula-sheet-topics-1-2b.tex` and `Notas/midterm-cheatsheet-topics-1-2b.tex`
  (already checked against slides and PS1–PS2) — reuse, do not re-derive.
- Topics 3–5: slides first; Tirole chapters for statements of results; the worked solutions
  (PS3–PS5, class lists) for the numeric forms of conditions.

## Format
- Preamble and look of the existing midterm sheet (10pt, multicols, `\blk`, colours); lmodern + cmap.
- Per topic: Theory in brief · Definitions/terms · Names (model — authors — idea) · Formulas · Watch out.
- Short version (revised 2026-12-10, user request): two pages at 8pt (`extarticle`), same section order.
  Per topic: a Symbols line (every variable used, with its meaning), Terms (one-line definitions of the
  concepts), Names (model/author: idea), then the formulas. All content taken from the full version.
- Scope guard: lectured topics only; nothing beyond the slides and course bibliography.

## Verification
- pdflatex twice, no errors/undefined refs; `pdffonts` Type 1 only, uni = yes.
- Every formula in topics 3–5 checked against the slide text (grep the key symbol/expression).
- Page counts: full 9, short 2.
- Link both PDFs from `Notas/00-index.md` and `Map/study-guide.md`.
