# Plan: detailed report on Ewens & Farre-Mensa (2022), "Private or Public Equity?" (2026-11-26)

User request: "create a detail report for the private and public equity paper, analyze possible
approaches and quantitative views to present it". Context: the syllabus grades a research-paper
presentation at 10% (`Aula/markitdown/syllabus.txt`, l. 20–23); the article is
`Artigos/Private or Public Equity.pdf` (ARFE 14:271–93, 23 pp.).

## Deliverables (in `Artigos/`)
1. `private-public-equity-report.tex` → `.pdf` (pdflatex ×2, lmodern + cmap, pdffonts Type 1).
2. `private-public-equity-report_numbers.py` — single source for every derived number: holds the
   paper's Table 1 values (read from the page images, pp. 282–283) and the text's figures, computes
   the derived metrics, asserts them (incl. that they reproduce the paper's own claims: "30% more
   equity", "31-fold", "factor of 3.5/7.8", "5.8 times", "+84%", "+231%/+230%"), and draws the
   figures to `Artigos/figures-ppe/*.pdf` (palette validated: #257de0, #f47230, #00b894; direct
   labels, one axis per chart).

## Report structure
1. The paper in one page (question, data, framework, claims, what it is not: a survey, no causal test).
2. Section-by-section summary with every number, page-cited.
3. Facts table (Table 1 condensed) + consistency checks (text vs table: unicorns "2012" typo,
   50% vs 49.7%, 20% vs 19.9%, $14.2bn vs 49.7% × $28.9bn).
4. Links to the course (Topics 2A cost of capital/diversification, 2B issuance costs, 3 asymmetric
   information/two audiences/Rock, 4A–4B agency, Stein short-termism, control rights; Topic 5;
   R8 activism, R9 M&A exits) — only to course material.
5. Five presentation approaches, compared (audience fit, quant depth, risk), with a recommendation.
6. Quantitative views, each with formula, numbers and the chart: growth/CAGR and private÷public
   ratio; dilution and founder control; supply vs demand (price and quantity both up → supply shift);
   IPO cost stack; private discount → implied cost-of-equity gap (Gordon); PME and fee wedge;
   pension reach-for-yield; a toy listing-decision inequality.
7. Critical assessment (identification, data, measurement) and likely Q&A with answers.
8. Suggested slide deck (12 slides, timing) and speaker notes skeleton.
Illustrative parameters (not from the paper) are labelled as such.

## Checks
`python -I Artigos/private-public-equity-report_numbers.py` → PASS; every number in the .tex appears
in the script; render and look at every figure and 3–4 report pages; pdffonts.
Scope guard: no facts from outside the paper and the course bibliography; post-2022 developments
appear only as open questions without numbers.
