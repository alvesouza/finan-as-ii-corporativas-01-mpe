# Plan: LaTeX version of the Ewens & Farre-Mensa deck review

## Source
The review in `Artigos/apresentação/Apresentacao_Ewens_FarreMensa_review.pdf` was built by
`annotate_deck_full.py` from `notes_full_pt.py` (NOTES = anchor/problem/rewrite/include per slide,
REFS = article pages), both only in an earlier session's scratchpad.

## Deliverables (in `Artigos/apresentação/`)
1. `Apresentacao_Ewens_FarreMensa_review_notes.tex/.pdf`: one page per slide with the slide image
   (`\includegraphics[page=n]` of the deck PDF), the frame title from the deck .tex, then PROBLEMA /
   COMO REESCREVER / O QUE INCLUIR / ONDE ESTÁ NO ARTIGO. The text is the review verbatim (Portuguese,
   existing content, not translated). Separate name so the annotated `_review.pdf` is not overwritten.
2. `review_src/notes_full_pt.py` + `review_src/annotate_deck_full.py`: copied out of the scratchpad so
   the annotated PDF can be rebuilt.

## Method
One-off generator (scratchpad) converts NOTES/REFS into the .tex: escape LaTeX specials (US$ -> US\$),
show the LaTeX snippets the review tells the authors to paste as `\texttt`, "- " lines -> itemize,
"a | b | c" rows (slide 13) -> table, Unicode arrows/symbols -> math. After that the .tex is the source.

## Checks
pdflatex runs with no errors; 23 slide sections; `pdffonts` shows Type 1 only, uni = yes; spot-check
the pages for slides 1, 13, 17 and 23 visually.
