# Plan: exercise list on Ewens & Farre-Mensa (2022), private vs public equity

User choices (2026-12-02): all four real-exercise pools (Berk Ch. 14, Higgins Ch. 9/5, Ross Cap. 15 +
G&T, Tirole 9.2 + Amaro Ch. 6); about 15 exercises; original exercises for the three uncovered topics
(disclosure / two audiences, private-market regulation, new equilibrium + contract terms); project
format (statements .md + PDF, solutions .tex/.pdf, _check.py).

## Files (Listas/)
- `lista-article-private-public-equity.md` -> `.pdf` via `python -I tools/list_pdf.py`
- `lista-article-private-public-equity-solutions.tex/.pdf`; statements spliced with
  `python -I tools/statements_into_solutions.py`
- `lista-article-private-public-equity-solutions_check.py` -> PASS n checks

## Exercises (easy -> really hard); none used in other lists/mocks (checked Source lines)
1 Berk 14.1 (p. 434, PDF 465) · 2 Higgins 9.12 (p. 383, PDF 404) · 3 Berk 14.11-12 (p. 436, PDF 467)
· 4 G&T 1.5 (p. 27, PDF 41) · 5 Berk 14.4-6 (p. 435, PDF 466) · 6 Berk 14.15-17 (p. 437, PDF 468)
· 7 Berk 14.9 (p. 436, PDF 467) · 8 Ross CQ 15.5-15.7 (p. 536, PDF 560) · 9 Berk 14.19 (p. 437, PDF 468)
· 10 Original: private-market regulation · 11 Original: preferred-stock terms (waterfall)
· 12 Original: new equilibrium (Table 1 arithmetic + supply/demand) · 13 Original: disclosure model
· 14 Higgins 9.14 (p. 384, PDF 405) · 15 Amaro 6.1.4 #2 + §6.1.1-6.1.2 context (p. 160, PDF 178)
· 16 Tirole 9.2 (pp. 379-380, PDF 392-393; answer pp. 607-608).

## Checks
check_lists.py on the Source lines; solutions pdflatex x2, no errors; pdffonts Type 1 + uni;
_check.py PASS. Flag: Tirole's printed answer for the last condition of 9.2(ii) differs from the
derivation (c_A/c_P >= Δp/(1-p_H)).
