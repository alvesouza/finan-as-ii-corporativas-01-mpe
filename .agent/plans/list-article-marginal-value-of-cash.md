# Plan — exercise list for Bolton, Chen & Wang (2024), "The Marginal Value of Cash"

Files (only these): `Listas/lista-article-marginal-value-of-cash.md`, `.pdf`,
`Listas/lista-article-marginal-value-of-cash-solutions.tex`, `-solutions.pdf`, `-solutions_check.py`.
Template: the Ewens & Farre-Mensa list (same md layout, same tex preamble/macros, same check style).

## Exercises (11, easy -> really hard)

Real (pool verified unused in Listas/*.md Source lines and Simulados/mock*.tex srclines):
1. Ross CQ 19.4, p. 690 (PDF 714) + context: chapter opening p. 661 (PDF 685) — motives for big cash piles.
2. Ross CQ 19.11–19.12, p. 690 (PDF 714) — paying suppliers faster / repaying debt with excess cash.
3. G&T 21.4, p. 771 (PDF 784) — easier hedging and capital structure.
4. Berk 20.1–20.2, p. 612 (PDF 643) — forecasting short-term financing needs.
5. Berk 20.18, pp. 614–615 (PDF 645–646) + context §20.1 "Positive Cash Flow Shocks" (p. 594, PDF 625) and §20.6 (p. 609, PDF 640).
6. G&T 22.8, p. 815 (PDF 828) — forwards vs futures, cash changing hands (margin = liquidity drain, article Eq. 2).
7. G&T 22.1, p. 814 (PDF 827) + context Example 21.3, p. 749 (PDF 762) — puts vs forwards to avoid distress and fund exploration.

Original (user approved 2026-12-02), built on the article's equations:
8. Static model (§2, Eqs. 4–9, Fig. 4 parameters, fn. 6) + net tax benefit of debt (Eq. 3).
9. Boundaries of the dynamic model: payout (Eqs. 17–18, 24), equity issuance (Eq. 25), credit line (Eqs. 26–27); numbers from solving the BCW (2011) baseline.
10. Reading a solved self-financing model: homogeneity (Eqs. 19–23), investment, average/marginal q, conditional beta (Eqs. 28–31), textbook unlevering error (Eq. 30), precautionary risk aversion (§3.2.4).
11. Closed-form fixed-scale self-financing firm (simplification of Eq. 19: I = δK, cash earns nothing): solve p(w), p'(w), payout boundary, beta.

Numbers for 9–10 from a numerical solution of Eqs. 21–25 (shooting, scipy) with BCW (2011) parameters
r = 6%, δ = 10.07%, μ = 18%, σ = 9%, θ = 1.5, λ = 1%, ℓ = 0.9 (reproduces the article's i^FB = 15.1%,
p(0) = 0.9 and a divestment of more than 60% at w = 0). The check script re-solves the ODE.

## Checks
check_lists.py (0 failures), statements_into_solutions.py, pdflatex x2 in scratchpad (no "!", no Overfull),
pdffonts Type 1 / uni yes, list_pdf.py, check script PASS, two rendered pages.
