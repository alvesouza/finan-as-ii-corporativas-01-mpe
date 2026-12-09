# Plan — worked solutions for the exam review list

Goal: `Listas/lista-exam-review-solutions.tex` (+ PDF) for the 30 questions of
`Listas/lista-exam-review.md`, each full statement immediately before its worked solution.

## Reuse, not rewrite

Every question already has a checked worked solution in one of 20 source files (its
`**From list:**` line names file and exercise). The file is assembled with the project's tools:

1. `tools/splice_solutions.py` copies each source section in at a
   `%% INSERT-FROM <src>.tex EX <m> AS <n>` marker.
2. `tools/statements_into_solutions.py` drops the statement blocks the spliced sections carry
   and inserts each block `### n.` of `lista-exam-review.md` right after heading `\exsec{n. ...}`.

Run in that order; both are idempotent, so re-run both after editing any source.

## Gaps and how they are closed

- **`\section`-numbered sources** (PS1–PS5, R2, R3) have no `\exsec`, so `splice_solutions.py`
  cannot copy from them. Extend `section()`: when the source has no `\exsec`, take its m-th
  `\section{...}` (the same ordinal rule `statements_into_solutions.py` already uses) and
  rewrite the heading to `\exsec{<n>. ...}`. Smallest change that serves both families.
- **Conflicting macros.** Three families define `\answer`, `\intuition`, `\notation`,
  `\refbib` differently (PS: boxed `\answer{text}`, `\intuition{text}`, `notation`
  environment; R2: label `\answer`, `\intuition{text}`, `notation` env; R3: no-arg
  `\intuition`, `\refbib{text}`; class/R lists: no-arg `\intuition`, `\notation`, `\refbib`).
  `\Rc` is `\mathcal{R}_b` in Topic 4A and `\mathcal{R}` in R10. The target preamble defines
  the union and four switches (`\exstylePS`, `\exstyleRtwo`, `\exstyleRthree`,
  `\exstyleClass`); each marker is preceded by its switch, outside the BEGIN/END block so a
  re-splice keeps it.
- **Equation numbers.** PS/R2/R3 number equations within sections. The target's `\exsec`
  steps the section counter, with `\numberwithin{equation}{section}`, so `\ref`/`\eqref`
  resolve to the exam-review number.

## Verification

- splice: 30 sections, 0 failures; statements: 30 statements.
- pdflatex twice: no undefined control sequence, no undefined or multiply-defined label.
- `pdffonts`: Type 1 only, uni = yes.
- Source number checks (`*-solutions_check.py` of the 20 sources) all PASS — the spliced text
  is theirs.
