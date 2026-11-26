# Plan: one fresh real-exercise list per class + 3 NotebookLM exercise prompts per class (2026-11-20)

User request: "map the new lectures, write the lists using real exercises. After that write notebooklm
prompts discussing the problems and solutions (make 3 per class) in detail and things to be careful
to not get it wrong" — "do it for this repo".

## 0. New lectures
None: `Aula/` holds Topic 1, 2A, 2B, 3, 4A, 4B, 5 (all mapped in `Map/lectures-index.md`). The
Nov 20 downloads (`Lecture06/07.pdf`, short-paper rubric) are the O&I course. Finance files in
Downloads not yet in the repo: `Q2_Resolucao_Midterm_FinancasII.pdf`, `Guia_de_Estudo_...pdf`
(offered, not imported).

## 1. Lists — one per class, 10 real exercises each, easy → really hard
Fresh exercises only: none used in any `Listas/*.md` or mock (`Simulados/*statements.tex`).
Pools are disjoint across classes (below), built from `Map/exercises-index.md` minus the used set.

| Class | File | Pool (book rows not yet used) |
|---|---|---|
| Topic 1 accounting review | `Listas/lista-class-topic1-accounting-review.md` | Berk Ch. 1–2; Ross Cap. 1–3 intro rows; G&T Ch. 1–3; Higgins Ch. 1–2 |
| Topic 2A valuation, NPV, MM | `Listas/lista-class-topic2a-valuation-npv-mm.md` | Berk/Ross/Higgins/G&T valuation rows (TVM, NPV, cost of capital, bonds, state prices); Amaro Ch. 1 + 2.1.5 #2; Berk 16.4; G&T 13.13, 13.14, 16.7; Higgins 6.8 |
| Topic 2B taxes, distress, trade-off, payout | `Listas/lista-class-topic2b-taxes-distress-payout.md` | Berk 16.8, 16.14, 16.15, 16.17, 16.20, 16.21, Ch. 17; Ross Cap. 16–17; G&T Ch. 14–15; Amaro 2.1.5 #1, #5, 2.2.7 #2, 4.1.7; Higgins Ch. 6 (not 6.4, 6.8), 8.9 |
| Topic 3 asymmetric information | `Listas/lista-class-topic3-asymmetric-information.md` | Tirole 6.4; Amaro 3.2.6 #3, #6, 4.2.5, 6.1.4, 6.2.7 (#1, 2, 3, 5, 7–11); G&T Ch. 19; Higgins 5.7, 5.8, 5.13; Ross Cap. 15 IPO, CQ 17.5–17.6 |
| Topic 4A moral hazard, credit rationing | `Listas/lista-class-topic4a-moral-hazard-rationing.md` | Tirole 3.4, 3.7, 3.9, 3.12, 3.16, 3.17, 3.19; Tirole 4.1–4.8, 4.12, 4.13, 4.16; Amaro 3.1.5 #1, #2; Ross CQ 1.7 |
| Topic 4B asset substitution, overhang, renegotiation | `Listas/lista-class-topic4b-substitution-overhang.md` | G&T 13.12, 16.4, 16.5, 16.8, 16.9, 16.15, 16.16, Ch. 17; Berk 15.3, 16.26–16.28, 21.14–21.15; Amaro 3.1.5 #8, #10; Tirole 4.15; Higgins 6.4; Ross CQ 16.7–16.9 |
| Topic 5 nonverifiable income, termination, sovereign | `Listas/lista-class-topic5-nonverifiable-termination.md` | Amaro 5.1.6 (#1, 2, 4, 5, 6); Tirole 4.11, 5.3, 5.4, 10.1; anything else verified on topic and unused |

Out of scope everywhere: Tirole Ch. 7 and Ch. 12 (`.agent/notes/topic-coverage.md`).
Tiers: 1–3 Easy · 4–7 Exam level · 8–10 Really hard. Format and checks:
`.agent/notes/exercise-list-spec.md` (verbatim, `**Source:**` first, Context sub-block), global rule
on exercise lists. If a class has fewer than 10 fitting real exercises, the list is shorter, the
intro names the gap, and no original is written (ask the user afterwards).

Per list: `.md` → `.pdf` (`tools/list_pdf.py`), worked solutions `-solutions.tex/.pdf` per
`.agent/notes/solutions-and-roadmap-spec.md` §B–C (statements spliced in by
`tools/statements_into_solutions.py`), `-solutions_check.py` (PASS), `check_lists.py` PASS,
`pdffonts` Type 1 / uni yes.

## 2. NotebookLM — 3 audio prompts per class (21)
`NotebookLM/audio/<class>-exercises-part{1,2,3}.md`: part 1 = items 1–3, part 2 = 4–7, part 3 = 8–10
plus the class's consolidated traps. Each problem: set-up, the solution path with the key numbers,
why each step, and the specific ways to get it wrong. < 5,000 characters, no language line.
Sources copied to `NotebookLM/sources/`: `Lista_Class <id> - <title>.md` and
`Resolucao_Class <id> - <title>.pdf`; prompts cite those names and the slides `Aula_Topic*.pdf`.

## 2b. Exercise prompts for the topics without a lecture (user, 2026-11-20: "for all topics/classes")
Same 3-part format, built on the existing 15-item lists and their solutions PDFs (items 1–5, 6–10,
11–15; traps closing part 3): R2b bonds, R2c forecasting, R5b trade credit, R6 liquidity, R8
governance and activism, R8b executive pay, R9 M&A, R10 macro → 24 prompts
`NotebookLM/audio/<list slug without "lista-">-exercises-part{1,2,3}.md`. Sources copied as
`Lista_<RN> - <title>.md` and `Resolucao_<RN> - <title>.pdf`. Four agents, two topics each.

## 3. Work split and wrap-up
Seven parallel agents, one per class, each owning only its own files. Then (main loop):
`NotebookLM/README.md` rows, `Map/lectures-index.md` pointers, `.agent/notes/topic-coverage.md`
outcome line, final verification run, commit.
