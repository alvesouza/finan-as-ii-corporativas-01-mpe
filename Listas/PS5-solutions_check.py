"""Check every number printed in PS5-solutions.tex and PS5-solutions-short.tex.

Run: python -I Listas/PS5-solutions_check.py
Prints "PASS <n> checks" or stops at the first failing assert.
Tolerance: |computed - printed| <= half a unit in the last printed digit
(passed explicitly to each check as `tol`). Question 3's symbolic results are
checked numerically at sample parameters (beta, K, E) and by brute-force grids.
"""
from math import sqrt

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


# Exercise 1: debt face value 80 due in one year, cash 20, r_f = 15%.
rf, F, cash = 0.15, 80.0, 20.0
projects = {                      # list of (probability, payoff one year from now)
    "X": [(0.05, 160.0), (0.95, 0.0)],
    "Y": [(1.0, 30.0)],
    "Z": [(0.05, 140.0), (0.95, 50.0)],
    "none": [(1.0, cash * (1 + rf))],
}


def pv(lottery, claim):
    """Present value at r_f of `claim(payoff)` under the project's lottery."""
    return sum(p * claim(x) for p, x in lottery) / (1 + rf)


debt = lambda x: min(x, F)
equity = lambda x: max(x - F, 0.0)
ident = lambda x: x

check(cash * (1 + rf), 23.0, 1e-12)
check(sum(p * x for p, x in projects["X"]), 8.0, 1e-12)
check(sum(p * x for p, x in projects["Z"]), 54.5, 1e-12)
check(pv(projects["X"], ident), 6.9565, 5e-5)
check(pv(projects["Y"], ident), 26.087, 5e-4)
check(pv(projects["Z"], ident), 47.391, 5e-4)
check(pv(projects["X"], ident) - 20, -13.043, 5e-4)
check(pv(projects["Y"], ident) - 20, 6.087, 5e-4)
check(pv(projects["Z"], ident) - 20, 27.391, 5e-4)
values = {"none": (20.0, 0.0), "X": (3.478, 3.478), "Y": (26.087, 0.0), "Z": (44.783, 2.609)}
for k, (d, e) in values.items():
    check(pv(projects[k], debt), d, 5e-4)
    check(pv(projects[k], equity), e, 5e-4)
check(pv(projects["X"], debt) + pv(projects["X"], equity), 6.957, 5e-4)
check(pv(projects["Z"], debt) + pv(projects["Z"], equity), 47.391, 5e-4)
# Shareholders' ranking: X with Y; Z with Y.
assert max(["none", "X", "Y"], key=lambda k: pv(projects[k], equity)) == "X"
assert max(["none", "Z", "Y"], key=lambda k: pv(projects[k], equity)) == "Z"
check(pv(projects["X"], debt) - 20, -16.522, 5e-4)       # bondholders' loss with X
check(pv(projects["Z"], debt) - 20, 24.783, 5e-4)        # bondholders' gain with Z

# Exercise 2: CF at t=2 is 200 or 100 (prob 1/2), debt face 150, r_f = 0.
Fd = 150.0


def ev(states, claim):
    """Expected value of `claim` over two equally likely states."""
    return 0.5 * claim(states[0]) + 0.5 * claim(states[1])


D2 = lambda x: min(x, Fd)
E2 = lambda x: max(x - Fd, 0.0)
base, A, B, idle = (200.0, 100.0), (240.0, 140.0), (250.0, 50.0), (230.0, 130.0)
check(ev(base, ident), 150, 1e-12)
check(ev(base, D2), 125, 1e-12)
check(ev(base, E2), 25, 1e-12)
check(ev(A, D2), 145, 1e-12); check(ev(A, E2), 45, 1e-12)
check(ev(B, D2), 100, 1e-12); check(ev(B, E2), 50, 1e-12)
check(ev(idle, D2), 140, 1e-12); check(ev(idle, E2), 40, 1e-12)
check(ev(A, ident) - 30 - ev(base, ident), 10, 1e-12)    # NPV of A
check(ev(B, ident) - 30 - ev(base, ident), -30, 1e-12)   # NPV of B
check(ev(A, E2) - ev(base, E2), 20, 1e-12)
check(ev(B, E2) - ev(base, E2), 25, 1e-12)
check(ev(base, E2) + 30, 55, 1e-12)                      # pay the 30 out
check(ev(A, D2) - ev(base, D2), 20, 1e-12)
check(ev(B, D2) - ev(base, D2), -25, 1e-12)

# (c),(d): new senior debt with face S = 30 (riskless: min CF after investment >= 30).
S = 30.0
assert min(A + B) >= S
jun = lambda x: min(x - S, Fd)                            # old (junior) debt
eq_s = lambda x: max(x - S - Fd, 0.0)
check(ev(A, jun), 130, 1e-12); check(ev(A, eq_s), 30, 1e-12)
check(ev(B, jun), 85, 1e-12); check(ev(B, eq_s), 35, 1e-12)
check(ev(A, jun) - ev(base, D2), 5, 1e-12)
check(ev(A, eq_s) - ev(base, E2), 5, 1e-12)
check(0.5 * ev(A, jun) + 0.5 * ev(B, jun), 107.5, 1e-12)
check(0.5 * ev(A, eq_s) + 0.5 * ev(B, eq_s), 32.5, 1e-12)

# Question 3: max C1 + beta*C2, X = 2*theta*sqrt(I). Sample parameters with beta < K.
beta, K, E = 0.6, 0.9, 5.0
theta = 0.8
I_fb = beta**2 * theta**2
grid = [i * 1e-5 for i in range(0, 100001)]               # I in [0, 1]
best = max(grid, key=lambda I: E - I + beta * 2 * theta * sqrt(I))
check(best, I_fb, 1e-5)
check(E - I_fb + beta * 2 * theta * sqrt(I_fb), E + beta**2 * theta**2, 1e-12)
check(2 * theta * sqrt(I_fb), 2 * beta * theta**2, 1e-12)
# (b) invest-and-repay beats default iff beta*theta^2 >= K, i.e. theta >= sqrt(K/beta).
for th in [0.5, 1.0, 1.2, 1.3, 1.5, 2.0]:
    repay = E + beta**2 * th**2 - beta * K
    assert (repay >= E) == (th >= sqrt(K / beta))
check(sqrt(K / beta), 1.224745, 5e-7)
assert sqrt(K / beta) > 1                                 # (c): never invests on [0, 1]
# (d) bank revenue R(K') = K'(1 - sqrt(K'/beta)); max at K' = 4 beta / 9.
rev = lambda k: k * (1 - sqrt(k / beta))
kgrid = [i * beta * 1e-5 for i in range(0, 100001)]
kstar = max(kgrid, key=rev)
check(kstar, 4 * beta / 9, beta * 1e-5)
check(rev(4 * beta / 9), 4 * beta / 27, 1e-12)
check(sqrt((4 * beta / 9) / beta), 2 / 3, 1e-12)
check(4 / 27, 0.148148, 5e-7)
# (e) indexation K(theta) = beta*theta^2: E[beta*theta^2] = beta/3 for theta ~ U[0,1].
m = 200000
check(sum(beta * ((i + 0.5) / m) ** 2 for i in range(m)) / m, beta / 3, 1e-9)
check(1 / 3, 0.333333, 5e-7)
check(1 / 3 / (4 / 27), 2.25, 1e-12)
# Country's expected payoff under (d): E + int_{2/3}^1 (beta^2 th^2 - beta*4beta/9) dth.
cty = sum(beta**2 * th**2 - beta * 4 * beta / 9
          for th in ((i + 0.5) / m for i in range(m)) if th >= 2 / 3) / m
check(cty, beta**2 * (19 / 81 - 4 / 27), 1e-6)
check(19 / 81 - 4 / 27, 7 / 81, 1e-12)

# Shared indexation K(theta) = lam*beta*theta^2: bank lam*beta/3 > 4beta/27 iff lam > 4/9;
# country (1-lam)*beta^2/3 >= 7beta^2/81 iff lam <= 20/27.
check(4 / 9, 0.444, 5e-4)
check(20 / 27, 0.741, 5e-4)
for lam in [0.5, 0.6, 0.7]:
    assert lam * beta / 3 > 4 * beta / 27 and (1 - lam) * beta**2 / 3 > 7 * beta**2 / 81

print(f"PASS {n} checks")
