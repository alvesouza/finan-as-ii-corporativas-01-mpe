"""Check every number printed in PS4-solutions.tex and PS4-solutions-short.tex.

Run: python -I Listas/PS4-solutions_check.py
Prints "PASS <n> checks" or stops at the first failing assert. It also (re)writes
Listas/PS4-solutions-table.tex (table of 3(b)) and Listas/PS4-ex3-default.pgf, the figure of Exercise 3(b) that PS4-solutions.tex includes with \\input
(pgf, so its labels are typeset by LaTeX in the document fonts: Type 1, copyable).
Tolerance: |computed - printed| <= half a unit in the last printed digit
(passed explicitly to each check as `tol`).
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

n = 0


def check(value, printed, tol):
    """Assert that `value` rounds to the number printed in the solutions.

    value   -- number computed here from the statement's data.
    printed -- number as displayed in the .tex.
    tol     -- half a unit of the last printed digit.
    """
    global n
    assert abs(value - printed) <= tol, (value, printed, tol)
    n += 1


# Exercise 1: Holmstrom-Tirole, R = 60 or 0.
I, R, pH, pL, B = 53, 60, 0.9, 0.8, 4
dp = pH - pL
check(pH * R - I, 1, 1e-9)                    # (a) NPV high effort
check(pL * R + B - I, -1, 1e-9)               # (a) surplus low effort
check(pH * R, 54, 1e-9)                       # (b) grant, high effort
check(pL * R + B, 52, 1e-9)                   # (b) grant, low effort
check(dp * R, 6, 1e-9)
check((I - 0) / pH, 58.89, 5e-3)              # (c) A = 0
check(B / dp, 40, 1e-9)                       # (d) min Rf
Ru_max = R - B / dp
check(Ru_max, 20, 1e-9)
PI = pH * Ru_max
check(PI, 18, 1e-9)
Abar = I - PI                                 # (e)
check(Abar, 35, 1e-9)
check(pH * B / dp - (pH * R - I), 35, 1e-9)
check(Abar / I, 0.6604, 5e-5)                 # share excluded, A ~ U[0, 53]
check(1 / pH - 1, 0.1111, 5e-5)               # (f) interest rate
check(pL * R - I, -5, 1e-9)                   # (g) lender profit at Ru = 60, A = 0 under eL
# (h) penalty C = 2 in default
C = 2
check(B / dp - C, 38, 1e-9)
check(R - (B / dp - C), 22, 1e-9)
PI_h = pH * (R - (B / dp - C))
check(PI_h, 19.8, 1e-9)
check(I - PI_h, 33.2, 1e-9)
check((I - PI_h) / I, 0.6264, 5e-5)
check((1 - pH) * C, 0.2, 1e-9)                # expected penalty per borrower
check(1 - (1 - pH) * C, 0.8, 1e-9)            # net gain of a newly financed borrower
gain = 0.8 * (Abar - (I - PI_h))              # uniform density 1/53, mass written as length
loss = 0.2 * (I - Abar)
check(Abar - (I - PI_h), 1.8, 1e-9)
check(gain, 1.44, 1e-9)
check(I - Abar, 18, 1e-9)
check(loss, 3.6, 1e-9)
check(gain - loss, -2.16, 1e-9)
check((gain - loss) / I, -0.0408, 5e-5)
# (h) with pH = 1
dp1 = 1 - pL
check(dp1, 0.2, 1e-12)
check(B / dp1, 20, 1e-9)
check(B / dp1 - C, 18, 1e-9)
check(R - B / dp1, 40, 1e-9)
check(R - (B / dp1 - C), 42, 1e-9)
check(I - (R - B / dp1), 13, 1e-9)
check(I - (R - (B / dp1 - C)), 11, 1e-9)
check(R - I, 7, 1e-9)
# (i) monitoring b = 2 at cost c = 1
b, c = 2, 1
check(b / dp, 20, 1e-9)
check(R - b / dp, 40, 1e-9)
PI_m = pH * (R - b / dp)
check(PI_m, 36, 1e-9)
A_mon = I + c - PI_m
check(A_mon, 18, 1e-9)
check(A_mon / I, 0.3396, 5e-5)
check(pH * R - I - c, 0, 1e-9)               # monitored entrepreneur's net payoff
check((I + c - A_mon) / pH, 40, 1e-9)        # Ru at A = 18

# Exercise 2: RS = 60, RF = 10, B = 2.
RS, RF, B2 = 60, 10, 2
check(pH * RS + (1 - pH) * RF - I, 2, 1e-9)
check(pL * RS + (1 - pL) * RF + B2 - I, -1, 1e-9)
check(I - RF, 43, 1e-9)
check(B2 / dp, 20, 1e-9)
check(RS - B2 / dp, 40, 1e-9)
PI_d = pH * (RS - B2 / dp) + (1 - pH) * RF
check(PI_d, 37, 1e-9)
check(I - PI_d, 16, 1e-9)
check(pH * B2 / dp - (pH * (RS - RF) + RF - I), 16, 1e-9)
keep = B2 / (dp * (RS - RF))                 # min share kept under equity
check(keep, 0.4, 1e-12)
check(1 - keep, 0.6, 1e-12)
check(pH * RS + (1 - pH) * RF, 55, 1e-9)
PI_e = (1 - keep) * 55
check(PI_e, 33, 1e-9)
check(I - PI_e, 20, 1e-9)
check(B2 * RF / (dp * (RS - RF)) + 16, 20, 1e-9)
check(keep * RF, 4, 1e-9)                    # entrepreneur's failure payoff under equity
check(keep * RS, 24, 1e-9)
check(keep * 55, 22, 1e-9)                   # entrepreneur stake, equity
check(pH * B2 / dp, 18, 1e-9)               # entrepreneur stake, debt
# (d) subsistence w0: exempt debt PI = 37 - w0; equity PI = 55 * min(0.6, 1 - w0/10)
for w0 in (0, 2, 4, 6, 8, 10):
    pi_x = PI_d - w0
    pi_eq = 55 * min(0.6, 1 - w0 / 10)
    assert pi_x >= pi_eq - 1e-9 and (abs(pi_x - pi_eq) < 1e-9) == (w0 == 4), w0
    n += 1
check(55 - 5.5 * 4, 33, 1e-9)
check(I - 55 * (1 - 6 / 10), 31, 1e-9)       # equity Abar at w0 = 6 ...
check(5.5 * 6 - 2, 31, 1e-9)                 # ... = 5.5 w0 - 2
check(16 + 6, 22, 1e-9)
# minimum-wealth gap equity - debt: 4 - w0 up to 4, then 4.5 (w0 - 4): closes at 4 and reopens
for w0 in (0, 2, 4, 6, 8, 10):
    gap = (I - 55 * min(0.6, 1 - w0 / 10)) - (16 + w0)
    check(gap, 4 - w0 if w0 <= 4 else 4.5 * (w0 - 4), 1e-9)
check((5.5 * 6 - 2) - (16 + 6), 9, 1e-9)
# (d) expanded: exempt-debt terms, per-unit costs of w0, the side-by-side table
check(55 - (pH * 20 + 4), 33, 1e-9)          # PI = 55 - stake, stake = 18 + w0 at w0 = 4
check(RS - (20 + 4), 36, 1e-9)               # face value D = 40 - w0 at w0 = 4
check(pH * 36, 32.4, 1e-9)
check((1 - pH) * (RF - 4), 0.6, 1e-9)
check(pH * 36 + (1 - pH) * (RF - 4), 33, 1e-9)
check(pH * 1 + (1 - pH) * 1, 1, 1e-12)       # debt: +1 in both states per unit of w0
check(0.1 * 55, 5.5, 1e-12)                  # equity: +0.1 share per unit of w0
check(0.1 * RS, 6, 1e-12)
for w0 in (6, 8, 10):                        # equity incentive gap 5 w0 > 20 once the floor binds
    check((w0 / 10) * (RS - RF), 5 * w0, 1e-9)
    assert 5 * w0 > 20
    n += 1
table = {0: (16, 20, 4), 2: (18, 20, 2), 4: (20, 20, 0), 6: (22, 31, 9), 8: (24, 42, 18), 10: (26, 53, 27)}
for w0, (a_debt, a_eq, adv) in table.items():
    check(I - (PI_d - w0), a_debt, 1e-9)
    check(I - 55 * min(0.6, 1 - w0 / 10), a_eq, 1e-9)
    check(a_eq - a_debt, adv, 1e-9)
check(55 * min(0.6, 1 - 10 / 10), 0, 1e-9)   # w0 = 10: equity raises nothing (s = 0)
check(PI_d - 10, 27, 1e-9)                   # ... exempt debt still raises 27
check(RF - 10, 0, 1e-9)                      # ... creditors paid only on success

# Exercise 3: pi(e) = sqrt(e), success pays 3, c(e) = e.
rows = []
for k in range(1, 21):
    r = k / 100
    e = ((2 - r) / 2) ** 2
    pd = 1 - e ** 0.5
    check(pd, r / 2, 1e-12)
    # FOC really is a maximum on a fine grid
    u = lambda x: x ** 0.5 * (3 - (1 + r)) - x  # noqa: E731
    assert all(u(e) >= u(j / 10000) - 1e-12 for j in range(10001))
    n += 1
    rows.append((k, e, pd))
check(rows[0][1], 0.9900, 5e-5)
check(rows[-1][1], 0.8100, 5e-5)
check(rows[0][2], 0.005, 1e-12)
check(rows[-1][2], 0.10, 1e-12)

# Table and figure of 3(b).
here = Path(__file__).resolve().parent
(here / "PS4-solutions-table.tex").write_text(
    "".join(f"  {k}\\% & {e:.4f} & {1 - pd:.4f} & {100 * pd:.1f}\\% \\\\\n" for k, e, pd in rows),
    encoding="utf-8")
fig, ax = plt.subplots(figsize=(3.0, 2.8))   # inches; \input at natural size
ax.plot([k for k, _, _ in rows], [100 * p for _, _, p in rows], "o-", color="#1f4e79", ms=4)
ax.set_xlabel(r"Interest rate $r$ (\%)")
ax.set_ylabel(r"Default probability (\%)")
ax.set_xticks(range(0, 21, 2))
ax.set_xlim(0, 21)
ax.set_ylim(0, 11)
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(here / "PS4-ex3-default.pgf")
# Same figure with Portuguese axis labels, for PS4-solutions-ptbr.tex.
ax.set_xlabel(r"Taxa de juros $r$ (\%)")
ax.set_ylabel(r"Probabilidade de default (\%)")
fig.savefig(here / "PS4-ex3-default-ptbr.pgf")

print(f"PASS {n} checks")
