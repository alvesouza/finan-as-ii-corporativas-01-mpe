"""Assert every number printed in Aula/advanced/topic4b-advanced.tex.

Run: python -I Aula/advanced/checks/topic4b-advanced_check.py
Prints "PASS <n> checks" or stops at the first failing assert.
"""
from math import sqrt

n = 0


def check(value, printed, tol=1e-9):
    """Assert |value - printed| <= tol (tol = half a unit of the last printed digit)."""
    global n
    assert abs(value - printed) <= tol, (value, printed, tol)
    n += 1


def ev(lottery, f=lambda x: x):
    """Expected value of f(payoff) over a list of (prob, payoff)."""
    return sum(p * f(x) for p, x in lottery)


# ---- Slides example: three projects, r_f = 20%, debt face 120 --------------
probs = (0.2, 0.6, 0.2)
P = {1: (110, 130, 150), 2: (60, 90, 240), 3: (120, 122, 125)}
K, rf = 120, 0.2
lot = {j: list(zip(probs, x)) for j, x in P.items()}
for j, (e, v, npv, eq, d, put) in {1: (130, 108.33, 8.33, 10, 98.33, 1.667),
                                   2: (114, 95, -5, 20, 75, 25),
                                   3: (122.2, 101.83, 1.83, 1.83, 100, 0)}.items():
    check(ev(lot[j]), e, 5e-3)
    check(ev(lot[j]) / (1 + rf), v, 5e-3)
    check(ev(lot[j]) / (1 + rf) - 100, npv, 5e-3)
    check(ev(lot[j], lambda x: max(x - K, 0)) / (1 + rf), eq, 5e-3)
    check(ev(lot[j], lambda x: min(x, K)) / (1 + rf), d, 5e-3)
    check(ev(lot[j], lambda x: max(K - x, 0)) / (1 + rf), put, 5e-4)
    # E = V - PV(K) + put
    check(ev(lot[j]) / (1 + rf) - K / (1 + rf) + ev(lot[j], lambda x: max(K - x, 0)) / (1 + rf),
          ev(lot[j], lambda x: max(x - K, 0)) / (1 + rf))
check(ev(lot[1], lambda x: max(x - K, 0)), 12)
check(ev(lot[2], lambda x: max(x - K, 0)), 24)
check(95 - 108.33, -13.33, 5e-3)
check(25 - 1.667, 23.33, 5e-3)
# alternative P2 (80,100,240): face 220
alt = list(zip(probs, (80, 100, 240)))
check(ev(alt), 124)
check(ev(alt) / 1.2, 103.33, 5e-3)
F = (120 - 0.2 * 80 - 0.6 * 100) / 0.2
check(F, 220)
check(ev(alt, lambda x: min(x, F)) / 1.2, 100)
check(ev(alt, lambda x: max(x - F, 0)) / 1.2, 3.33, 5e-3)
check(F / 100 - 1, 1.2)
check(100 / (130 / 1.2), 0.923, 5e-4)
# any face lenders accept under P1 still makes equity pick P2
F1 = (120 - 0.2 * 110) / 0.8
check(F1, 122.5)
check(ev(lot[1], lambda x: max(x - F1, 0)), 10)
check(ev(lot[2], lambda x: max(x - F1, 0)), 23.5)

# ---- Constructed: critical leverage for risk shifting ------------------------
S, q, H = 100, 0.5, 180
Kstar = (S - q * H) / (1 - q)
check(Kstar, 20)
for Kx in (10, 19.9):
    assert q * max(H - Kx, 0) < S - Kx
    n += 1
for Kx in (20.1, 50, 90):
    assert q * max(H - Kx, 0) > max(S - Kx, 0)
    n += 1
check(q * H - S, -10)

# ---- Slides example: debt overhang -----------------------------------------
st = (500, 200)
Fd = 300
D0 = 0.5 * sum(min(x, Fd) for x in st)
E0 = 0.5 * sum(max(x - Fd, 0) for x in st)
check(D0, 250); check(E0, 100)
st1 = tuple(x + 100 for x in st)
D1 = 0.5 * sum(min(x, Fd) for x in st1)
E1 = 0.5 * sum(max(x - Fd, 0) for x in st1)
check(D1, 300); check(E1, 150)
check(E1 - E0, 50); check(D1 - D0, 50)
check((D1 - D0) / 100, 0.5)
# renegotiation F = 280 (conditional) and range
D2 = 0.5 * sum(min(x, 280) for x in st1)
E2 = 0.5 * sum(max(x - 280, 0) for x in st1)
check(D2, 280); check(E2, 170); check(E2 - 60, 110)
lo, hi = D0, 450 - 60 - E0
check(lo, 250); check(hi, 290)
check(hi - lo, 40)
# unconditional renegotiation, no investment
check(0.5 * sum(min(x, 280) for x in st), 240)
check(0.5 * sum(max(x - 280, 0) for x in st), 110)
# new money: senior 60
old = 0.5 * sum(min(x - 60, Fd) for x in st1)
eq = 0.5 * sum(max(x - 60 - Fd, 0) for x in st1)
check(old, 270); check(eq, 120); check(old - D0, 20); check(eq - E0, 20)
# junior J with PV 60
J = 60 / 0.5
check(J, 120)
check(0.5 * max(600 - Fd - J, 0), 90)
# new equity
check(60 / 150, 0.4)
check(0.6 * 150, 90)
# holdout
check(280 / 300, 0.9333, 5e-5)
phi = (300 - 290) / 20
check(phi, 0.5)

# ---- Constructed: Tirole 3.3 overhang -----------------------------------------
I, pH, pL, B, R, D = 100, 0.8, 0.2, 30, 200, 50
dp = pH - pL
check(B / dp, 50)
check(pL * R + B - I, -30)
check(pH * R - I, 60)
Pl = pH * (R - B / dp)
check(Pl, 120)
Abar = I - Pl
check(Abar, -20)
check(Abar + pH * D, 20)
check(pH * (R - B / dp - D), 80)
d = -Abar / pH
check(d, 25)
check(pH * (R - B / dp - d), 100)
check(pH * d, 20)
check(pH * B / dp, 40)
check(pH * B / dp + pH * d, 60)

# ---- Constructed: default as insurance -----------------------------------------
A, Dd, E, sig = 1.0, 4.0, 1.0, 0.2
Ystar = Dd - A + (sqrt(A + E) - sig) ** 2
check(Ystar, 4.4743, 5e-5)
check(Ystar / 10, 0.4474, 5e-5)
check((Dd - A) / 10, 0.3)
check(Ystar / 10 - 0.3, 0.1474, 5e-5)
dpdE = 0.1 * (0.5 / sqrt(A + E)) / (0.5 / sqrt(A + Ystar - Dd))
check(dpdE, 0.0859, 5e-5)
Y2 = Dd - A + (sqrt(A + 1.5) - sig) ** 2
check(Y2, 4.9075, 5e-5)
check(Y2 / 10, 0.4908, 5e-5)
check(sqrt(A + E) - sig, 1.2142, 5e-5)

# ---- Constructed: soft debt (Topic 4A example 2 numbers) ---------------------------
I, RS, RF, pH, pL, B = 100, 140, 20, 0.8, 0.5, 9
dp = pH - pL
Pd = pH * (RS - B / dp) + (1 - pH) * RF
check(I - Pd, 8)
check(I - (Pd - 5), 13)

# ---- PS5 Exercise 1 -----------------------------------------------------------------
rf, Fx = 0.15, 80.0
pv = lambda lt, f: ev(lt, f) / (1 + rf)
X = [(0.05, 160.0), (0.95, 0.0)]
Y = [(1.0, 30.0)]
Z = [(0.05, 140.0), (0.95, 50.0)]
none = [(1.0, 23.0)]
check(20 * 1.15, 23)
check(pv(X, lambda x: x) - 20, -13.043, 5e-4)
check(pv(Y, lambda x: x) - 20, 6.087, 5e-4)
check(pv(Z, lambda x: x) - 20, 27.391, 5e-4)
debt = lambda x: min(x, Fx)
eqty = lambda x: max(x - Fx, 0)
for lt, dv, evv in ((none, 20, 0), (X, 3.478, 3.478), (Y, 26.087, 0), (Z, 44.783, 2.609)):
    check(pv(lt, debt), dv, 5e-4)
    check(pv(lt, eqty), evv, 5e-4)
check(ev(X), 8); check(ev(Z), 54.5)

# ---- PS5 Exercise 2 -----------------------------------------------------------------
F2 = 150
e2 = lambda st: 0.5 * sum(max(x - F2, 0) for x in st)
d2 = lambda st: 0.5 * sum(min(x, F2) for x in st)
base, pa, pb, idle = (200, 100), (240, 140), (250, 50), (230, 130)
check(d2(base), 125); check(e2(base), 25)
check(e2(idle), 40); check(e2(pa), 45); check(e2(pb), 50)
check(d2(idle), 140); check(d2(pa), 145); check(d2(pb), 100)
check(190 - 30 - 150, 10); check(150 - 30 - 150, -30)
check(e2(pa) - e2(base), 20); check(e2(pb) - e2(base), 25)
check(e2(base) + 30, 55)
jun = lambda st: 0.5 * sum(min(x - 30, F2) for x in st)
eqs = lambda st: 0.5 * sum(max(x - 30 - F2, 0) for x in st)
check(jun(pa), 130); check(eqs(pa), 30)
check(jun(pb), 85); check(eqs(pb), 35)
check(0.5 * jun(pa) + 0.5 * jun(pb), 107.5)

# ---- PS4 Exercise 3 -----------------------------------------------------------------
for r in (0.01, 0.05, 0.10, 0.20):
    e = (1 - r / 2) ** 2
    grid = max((i / 100000 for i in range(100001)), key=lambda x: sqrt(x) * (2 - r) - x)
    check(grid, e, 2e-5)
    check(1 - sqrt(e), r / 2, 1e-12)
check(0.01 / 2, 0.005); check(0.20 / 2, 0.10)
rev = lambda r: (1 - r / 2) * (1 + r)
check(max((i / 10000 for i in range(20001)), key=rev), 0.5)
check(rev(0.5), 1.125)
check((1 - 0.1) ** 2, 0.81)

# ---- Tirole 4.15 constructed illustration ---------------------------------------
x, R, Bd, psH, prH, Ls, Lr = 0.5, 100, 20, 0.6, 0.8, 40, 20
check((1 - x) * Ls + x * psH * R, (1 - x) * Lr + x * prH * R)
check((1 - x) * Ls + x * psH * R, 50)
Ps = x * psH * (R - Bd) + (1 - x) * Ls
Pr = x * prH * (R - Bd) + (1 - x) * Lr
check(Ps, 44); check(Pr, 42)
check(Ps - Pr, x * (prH - psH) * Bd)
check(Ps - Pr, 2)
check(x * prH * Bd, 8); check(x * psH * Bd, 6)

print(f"PASS {n} checks")
