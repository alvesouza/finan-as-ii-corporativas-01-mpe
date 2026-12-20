# Advanced companion decks (2026-12-20)

User request: new slide decks for more detailed classes and advanced concepts, covering the
taught decks and the ementário topics never lectured. Decisions (user, 2026-12-20): Beamer PDF ·
"detail + graduate extensions" · constructed worked examples · real book exercises (verbatim,
source line) · update `Map/study-guide.md` · commit (no push).
The deck spec is shared with `economia-das-organizacoes-e-dos-incentivos-01-mpe/.agent/plans/advanced-decks.md`
(section "Deck spec"); exercise blocks follow `rules/exercise-lists.md` (source line, full statement, verbatim).

## Files

`Aula/advanced/advdeck.sty` (shared style) · `Aula/advanced/<deck>.tex` → `.pdf` · checks
`Aula/advanced/checks/<deck>_check.py` (run with `python -I`).

| Deck | Professor's slides | Main sources |
|---|---|---|
| topic1-advanced | `Aula/Topic1.pdf` (text `Aula/markitdown/Topic1.txt`) | Higgins; Ross Cap. 1–3; Tirole Intro, Ch. 1–2 |
| topic2a-advanced | `Aula/Topic2A.pdf` | Ross Cap. 5–10, 13.7, 14.4; Higgins Ch. 7–9; Amaro de Matos Ch. 1; Tirole §2.2 |
| topic2b-advanced | `Aula/Topic2B.pdf` | Amaro de Matos Ch. 2, §4.1; Ross Cap. 16–17; Higgins Ch. 6 |
| topic3-advanced | `Aula/Topic_3.pdf` | Tirole Ch. 6–7; Amaro de Matos §3.2, §4.2, Ch. 6 |
| topic4a-advanced | `Aula/Topic4_A.pdf` | Tirole Ch. 3 (§3.1–3.2, 3.6), Ch. 4 |
| topic4b-advanced | `Aula/Topic4_B.pdf` | Tirole §3.3–3.4, Ch. 4; Amaro de Matos §3.1 |
| topic5-advanced | `Aula/Topic_5.pdf` | Tirole §3.8 (nonverifiable income), termination, sovereign debt |
| extra-liquidity-advanced | not lectured | Tirole Ch. 5 (+15 links); Amaro de Matos §5.2; Ross Cap. 18–19 |
| extra-governance-activism-advanced | not lectured | Tirole Ch. 1, Ch. 8–10; Amaro de Matos §5.1, §8.1.2, §8.2.4 |
| extra-mergers-acquisitions-advanced | not lectured | Tirole Ch. 11, Ch. 14; Amaro de Matos Ch. 7–8; Higgins Ch. 9 |
| extra-macro-advanced | not lectured | Tirole Ch. 13, Ch. 15 (Ch. 16 optional) |

Never-lectured decks open with a frame saying the topic is on the ementário but was not taught,
so the deck is self-study and not a summary of class content.

## Deck spec

Same as the sibling plan: 30–45 frames; *Where this sits* · Detailed layer · Graduate layer
(`\gradtag`, `\scopetag`) · constructed examples · 3–5 real exercises verbatim with source line ·
takeaways and readings; numbers asserted in `_check.py`; clean `latexmk` build, Type 1 fonts;
English; agents do not edit the study guide or commit.
