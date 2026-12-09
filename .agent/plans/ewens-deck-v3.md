# Plan: v3 of the Ewens & Farre-Mensa deck

Input: `Artigos/apresentação/Apresentacao_Ewens_FarreMensa_v2.tex` (26 frames). Output:
`Apresentacao_Ewens_FarreMensa_v3.tex/.pdf` in the same folder. v2 stays untouched.
Deck language stays Portuguese (established for v2); chat in English.

## Changes (user request, 2026-12-03)
1. Conclusions slide: drop the closing "E no Brasil? O que falta para o estágio avançado?" line.
2. Replace the "Conexões com o curso" slide with a table of how the paper uses the literature it
   reviews: article | what it shows | how the paper uses it (with § of the paper). Four slides,
   in the paper's order (§2.3.1–2.3.3; §2.3.4–2.4; §3.1–3.2.1; §3.2.2–3.3).
   Scope: every article cited on the deck, plus the uncredited sources of numbers shown on the deck
   (Ewens & Malenko, Ewens & Farre-Mensa 2020, Gustafson & Iliev, Ewens-Xiao-Xu, Gahng-Ritter-Zhang,
   Lindsey & Stein, Chen & Ewens, Andonov & Rauh, Harris et al., Ewens-Nanda-Rhodes-Kropf, Ritter,
   Billett et al., Akhigbe & Whyte, Robinson & Sensoy, Phalippou et al.).
3. Roteiro item 6 renamed to match. Gray `\aula{}` tags on other slides are kept.
4. References: add the 16 new works, full entries from the paper's Literature Cited; split into 3 slides.

## Source
Every row re-read from the paper text this session (pp. 275–288).

## Checks
pdflatex twice, no errors, no overfull boxes; pdffonts Type 1 only; render the new slides and look.

## Revision (same day): one slide
User asked to reduce the literature table to a single slide. The four frames became one table
grouped by paper section: Bloco (§) | Artigos | Uso no paper. All 34 works stay in it, so the
references slides are unchanged. Deck: 27 slides.
