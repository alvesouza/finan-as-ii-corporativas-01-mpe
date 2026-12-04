# Book errata and solution-vs-book disagreements (verified 2026-12-04)

Each entry: what the book prints, what is correct, the evidence, and where the fix lives. Statements in
the lists stay verbatim; the correction is a `*Note on the statement / book's answer key (ours …)*`
paragraph at the end of the block's context sub-block, plus the worked solution.

## Grinblatt & Titman 13.12 (Unitron), p. 493 — rounding artifact
- Book: the existing debt gains \$636,000. Exact: \$642,500 (0.6425 million).
- Cause: only the down-state payoff of the old debt changes (71.5 → 72.9135); the book rounded it to
  72.9, and ½(72.9 − 71.5)/1.1 = 0.63636. Verified in `lista-class-topic4b-…-solutions_check.py`.
- Fix: class-topic4b #8 (list note + solution answer), exam-review #22, explainer Q22.

## Tirole Exercise 7.3, pp. 323–324 — statement typo
- Book: "liquidation occurs iff there is no demand (hence, with probability x)". Correct: 1 − x.
- Evidence: demand has probability x; Figure 7.16 puts 1 − x on liquidation; answer key p. 602 uses
  (1 − x) everywhere.
- Fix: r7 #17, topic4 #14 (list notes + `\assume` in both solution files), exam-review #23, explainer Q23.

## Tirole Exercise 5.1, answer key p. 591 — two errors
- (ii) The ξ equation prints (1−ξ)(Δp)p_H B/Δp; correct (1−ξ)p_H·p_H B/Δp. The extra period-1 reward
  R_b¹ = B/Δp − (1−ξ)M is paid with probability p_H. As printed it misses condition (i) at ξ = 0 by p_L M.
  The book's caveat "as long as p_L is not too large" comes from the misprint.
- (iv) "Behaviorally equivalent" is false with exactly Ā after success: Δp(1−ξ)M = (1−ξ)p_H B < B.
  The equivalent payout is A^S = Ā + (B/Δp)(1 − p_H + ξp_H).
- Verified in `lista-r6-…-solutions_check.py` (book formula with p_H in place of Δp equals ours).
- Fix: r6 #6 (list note + solution "Book answer" paragraph), exam-review #27, explainer Q27.

## PS4 Exercise 2(d) — our own wording error (not the book)
- The old text said debt's advantage "shrinks and vanishes at w0 = 4". The minimum-wealth gap is
  4 − w0 for w0 ≤ 4 and 4.5(w0 − 4) above it: it closes at 4 and reopens (9 at w0 = 6).
- Fix: `PS4-solutions.tex`, `PS4-solutions-short.tex`, check script, explainer Q17.

## Tooling gotcha
- `tools/splice_solutions.py` also rewrites the `%% BEGIN-STATEMENT n` markers in R4–R7 to the
  source file's numbering. Do not re-run it for a one-line fix; edit both copies by hand.
