# Plan — exercise list for Kermani & Ma, "Two Tales of Debt" (ARFE 2026)

Files (only these): `Listas/lista-article-two-tales-of-debt.md` (+ `.pdf`),
`Listas/lista-article-two-tales-of-debt-solutions.tex` (+ `.pdf`), `...-solutions_check.py`.
Template: `Listas/lista-article-private-public-equity*` (same intro, tables, tiers, preamble, macros).

Article pages: printed = PDF + 138 (§2 p. 142, §2.1.2 p. 143, §2.2 p. 144, §3 p. 145, §3.1.4 p. 147,
Table 1 p. 148, §4 / Figure 1 p. 149, §4.2 p. 150, §4.3 p. 151, Table 2 p. 152, §5.1.2 p. 153, §6 p. 154).

Exercises (unused verified against Listas/*.md Source lines and Simulados/mock*-statements.tex srclines):
1. G&T 2.7 + 2.9 (p. 66, PDF 80) — floating-rate bank loans, LIBOR + spread. Easy.
2. Higgins 6.4 (p. 230) — distress costs without bankruptcy. Easy. [6.1, 6.5 and Ross CQ 16.8 dropped: used by the Secured Debt list]
3. Higgins 6.9 (p. 231; ans. pp. 414–415) + Figure 6.2 context. Easy.
4. Ross CQ 16.7 (p. 575) + Ross bankruptcy context. Easy.
5. Higgins 6.7 (p. 230; ans. p. 414) + coverage-ratio definitions (Ch. 2 p. 50) — TIE, burden. Exam.
6. Tirole 9.6 (p. 381, PDF 394; ans. p. 609) + §9.2.1 context. Exam.
7. Original — borrowing base vs earnings-based limits; asset-price, earnings and rate shocks.
8. Original — Chapter 11 vs Chapter 7 waterfall: ABL collateral component, blanket lien, deficiency.
9. Original — reading Tables 1–2, interest-rate and lease facts (t-stats, magnitudes).
10. Original (really hard) — model: pledgeable income (1-q)ρ0 + qℓτ, slopes by firm type, shocks.
11. Tirole 4.1 (p. 188, PDF 201; ans. pp. 582–583) + §4.3.4 context. Really hard.
12. Tirole 4.2 (p. 188; ans. pp. 583–584) + §3.4 / §4.2.1 context. Really hard. Book's ρ̃0 ranking
    argument cannot hold together with (1): flag, give a correct mechanism and a numerical example.

Checks: check_lists.py, statements_into_solutions.py, pdflatex x2 (scratchpad), pdffonts,
list_pdf.py, the _check.py (PASS), two rendered pages via pdftoppm.
