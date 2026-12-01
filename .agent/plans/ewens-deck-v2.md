# Plan: v2 of the Ewens & Farre-Mensa deck

Input: `Artigos/apresentação/Apresentacao_Ewens_FarreMensa.tex` (v1, 23 frames) and the review
(`Apresentacao_Ewens_FarreMensa_review_notes.tex`). Output: `Apresentacao_Ewens_FarreMensa_v2.tex/.pdf`
in the same folder. v1 stays untouched.

Style kept from v1: Portuguese (the user asked to keep the writing style), short bullet phrases,
bold labels, gray `\aula{...}` tags for course links, same theme, colors and preamble.

## Changes (review -> v2)
- Preamble: `babel` brazilian, `cmap`, pgfplots comma decimals (`1000 sep={}` on year axes).
- Roteiro: periods fixed, sections for the new slides, legend for the gray tags.
- Facts: averages labeled, 2002->2019 footer, "30% mais equity", board, IPO age/capital (Panel G).
- Question: the paper's three forces before the message.
- Slides 5-11: review rewrites (semipublic definition, 506(b)/(c), UK spread, two audiences + Dow &
  Gorton, Holmström & Tirole, SEO 4.5%, evidence column).
- Public market: softened conclusion + economies of scope. Private regulation: full table.
- NEW "Oferta no estágio inicial" after the institutional slide.
- Privado substitui público: stacked early/late bars + IPO+SEO line, legend below, Figure 1a facts.
- Contratos: Series C line, 30% computation, 2014 column for cumulative dividends.
- Supply/demand diagram: why both curves shift; columns 0.48 + 0.48; y label clear of O0.
- Three forces restated; tag fixed to [direitos de controle].
- NEW "Conexões com o curso" before the conclusions.
- Conclusions: 6 open questions + question to the class. Critique: 2002 base year, selected sample.
- References: every work cited on the slides, full titles from the paper's Literature Cited.

## Numbers
From Table 1 (pp. 282-283), re-read this session: late = share x total for the stacked bars
(14.4/21.2/44.4/80.4), Series A valuation 34.1/10.3 = +231%, founder 0.70/0.54 = 1.30.

## Checks
pdflatex twice, no errors, no overfull boxes; pdffonts Type 1 only; look at every slide image.
