# Plan: exercise list on Benmelech (2024), The Benefits and Costs of Secured Debt

Caller's brief (2026-12-02): one list, ~10–12 exercises, easy -> really hard, real book exercises
first; reserved pool Tirole 4.16, Berk 20.16–20.17, G&T 2.4 plus other unused collateral /
bankruptcy items; 2–4 original exercises (user approved 2026-12-02) for article content no book
covers. Template: `Listas/lista-article-private-public-equity*`.

## Files (Listas/)
- `lista-article-secured-debt.md` -> `.pdf` via `python -I tools/list_pdf.py`
- `lista-article-secured-debt-solutions.tex/.pdf`; statements spliced with
  `python -I tools/statements_into_solutions.py`
- `lista-article-secured-debt-solutions_check.py` -> PASS n checks

## Exercises (none cited by any Listas/*.md Source line or Simulados/mock* srcline; checked)
Tier 1: 1 Berk 20.16–20.17 (p. 614, PDF 645) · 2 G&T 2.4 (p. 66, PDF 80; figure values read off
the plot) · 3 Higgins 6.1 + Table 6.4 (p. 230, PDF 251; answer p. 413) · 4 Higgins 6.5 (p. 230,
PDF 251; answer pp. 413–414) · 5 Ross CQ 16.8 (pp. 575–576, PDF 599–600).
Tier 2: 6 Ross CQ 16.4 + Tabela 16.7 (p. 575, PDF 599) · 7 Original: pricing secured debt and the
selection bias (Prediction 1, Fig. 2, Eq. 1, Table 1) · 8 Original: redeployability and debt
capacity (Prediction 2, Tirole §4.3.1 threshold, aircraft redeployability index) · 9 Original:
secured lender power and inefficient liquidation (§4.1, §3.1.3).
Tier 3: 10 Original: collateral slack and contingent use (§1, §4.3, §5) · 11 Tirole 4.16 +
§4.3.1 and §3.4 context (pp. 194–195, PDF 207–208; answer pp. 590–591, PDF 603–604).

Article pages: printed = PDF + 324.

Update: Ross CQ 16.8 dropped (the Two Tales list cites CQ 16.7–16.8); list renumbered to 10
(originals are 6–9, Tirole 4.16 is 10). Higgins 6.1/6.5 stay here per the orchestrator.

## Checks
check_lists.py; statements_into_solutions.py; pdflatex x2 in scratchpad, no errors / overfull;
pdffonts Type 1 + uni; list_pdf.py; _check.py PASS; look at 2 rendered pages.
Flags to verify: Tirole 4.16(iii) intermediate line (buyer-surplus term) vs derivation.
