"""Numeric checks for Listas/lista-article-debt-structure-solutions.tex.

Run: python -I Listas/lista-article-debt-structure-solutions_check.py  -> PASS <n> checks
Printed numbers are rounded to 2 decimals (4 where the PDF shows 4), hence the tolerances.
Rates are checked in percent.
"""
from math import sqrt
from statistics import NormalDist

N = 0


def chk(label, got, want, tol=5e-3):
    """Assert |got - want| <= tol (absolute); count the check."""
    global N
    assert abs(got - want) <= tol, f"{label}: got {got!r}, want {want!r} (tol {tol})"
    N += 1


def solve(f, lo=1e-6, hi=0.5):
    """Root of f on [lo, hi] by bisection (f changes sign once there)."""
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if f(lo) * f(mid) <= 0 else (mid, hi)
    return (lo + hi) / 2


def price(y, n, c, face=100):
    return sum(c / (1 + y) ** t for t in range(1, n + 1)) + face / (1 + y) ** n


# ---- Ex 2: Berk 15.1-15.2 ----
chk("2 loan net", 200_000 * 0.98, 196_000)
chk("2 gross-up", 200_000 / 0.98, 204_081.63)
chk("2 bond net (m)", 100 * 0.97, 97.0)

# ---- Ex 5: Berk 20.9-20.11 ----
chk("5 fee EAR %", 100 * (1.08 / 0.99 - 1), 9.09)
chk("5 comp bal EAR %", 100 * (1.03 / 0.95 - 1), 8.42)
chk("5 comp bal = .08/.95", 1.03 / 0.95 - 1, 0.08 / 0.95, 1e-12)
chk("5 10a %", 100 * ((1 + 0.06 / 12) ** 12 - 1), 6.17)
chk("5 10b %", 100 * 60 / 900, 6.67)
chk("5 10c %", 100 * (1060 / 990 - 1), 7.07)
chk("5 11 %", 100 * (1.04 ** 4 - 1), 16.99)

# ---- Ex 6: Berk 20.12-20.15 ----
chk("6 12 ratio", 1e6 / 985_000, 1.015228, 5e-7)
chk("6 12 EAR %", 100 * ((1e6 / 985_000) ** 4 - 1), 6.23)
chk("6 13 ratio", 1e6 / 973_710, 1.027, 5e-4)
chk("6 13 EAR %", 100 * ((1e6 / 973_710) ** 2 - 1), 5.47)
chk("6 prime EAR %", 100 * (1.02 ** 4 - 1), 8.24)
chk("6 14 T bank int", 985_000 * 0.02, 19_700)
chk("6 14 T CP int", 1e6 - 985_000, 15_000)
chk("6 14 T saving", 985_000 * 0.02 - 15_000, 4_700)
chk("6 14 M bank int", 973_710 * (1.02 ** 2 - 1), 39_337.88)
chk("6 14 M CP int", 1e6 - 973_710, 26_290)
chk("6 14 M saving", 973_710 * (1.02 ** 2 - 1) - 26_290, 13_047.88)
chk("6 14 alt T", 1e6 * 0.02 - 15_000, 5_000)
chk("6 14 alt M", 1e6 * (1.02 ** 2 - 1) - 26_290, 14_110)
chk("6 15 ratio", 6e6 / 5_870_850, 1.022, 5e-4)
chk("6 15 EAR %", 100 * ((6e6 / 5_870_850) ** 3 - 1), 6.75)

# ---- Ex 7: Berk 15.4-15.5 ----
chk("7 GE YTM %", 100 * solve(lambda y: price(y, 10, 6) - 102), 5.73)
chk("7 GE YTC %", 100 * (106 / 102 - 1), 3.92)
calls = {k: 100 * solve(lambda y, k=k: price(y, k, 6) - 102) for k in range(1, 10)}
chk("7 GE YTC yr2 %", calls[2], 4.93)
chk("7 GE YTC yr5 %", calls[5], 5.53)
chk("7 GE YTC yr9 %", calls[9], 5.71)
chk("7 GE YTW = earliest call", min(calls.values()), calls[1], 1e-9)
r6 = solve(lambda r: price(r, 6, 2.5) - 99)
r4 = solve(lambda r: price(r, 4, 2.5) - 99)
r5 = solve(lambda r: price(r, 5, 2.5) - 99)
chk("7 Boeing semi YTM %", 100 * r6, 2.6827, 5e-5)
chk("7 Boeing YTM %", 200 * r6, 5.37)
chk("7 Boeing semi YTC %", 100 * r4, 2.7675, 5e-5)
chk("7 Boeing YTC %", 200 * r4, 5.54)
chk("7 Boeing YTC 2.5y %", 200 * r5, 5.43)
assert r6 < r5 < r4; N += 1  # YTW is the YTM for a discount bond

# ---- Ex 9: original, maturity ----
eq_no = 0.5 * (120 - 80); chk("9a equity no inv", eq_no, 20)
chk("9a debt no inv", 0.5 * 80 + 0.5 * 40, 60)
eq_gain = 0.5 * ((150 - 80) - 40) + 0.5 * (max(70 - 80, 0) - 0); chk("9a equity gain", eq_gain, 15)
debt_gain = 0.5 * 0 + 0.5 * (70 - 40); chk("9a debt gain", debt_gain, 15)
chk("9a NPV", 30 - 20, 10)


def face(target, hi, lo):
    """Face F of new debt with 0.5 min(F,hi) + 0.5 min(F,lo) = target."""
    return solve(lambda F: 0.5 * min(F, hi) + 0.5 * min(F, lo) - target, 0, 200)


chk("9b F2 invest", face(60, 150, 70), 60, 1e-6)
chk("9b F2 no invest", face(60, 120, 40), 80, 1e-6)
chk("9b equity invest net", 0.5 * (150 - 60) + 0.5 * (70 - 60) - 20, 30)
chk("9b equity no invest", 0.5 * (120 - 80), 20)
chk("9c threshold q", (90 - 80) / 40, 0.25)
chk("9d H cost", 40 * 0.05, 2)
chk("9d M cost", 40 * 0.35, 14)

# ---- Ex 10: original, measurement ----
def hhi(shares):
    return (sum(s * s for s in shares) - 1 / 7) / (1 - 1 / 7)


chk("10 A", hhi([1]), 1)
chk("10 B", hhi([0.5, 0.5]), 0.4167, 5e-5)
chk("10 C ss", 0.9 ** 2 + 0.1 ** 2, 0.82, 1e-12)
chk("10 C", hhi([0.9, 0.1]), 0.79, 1e-9)
chk("10 D ss", 7 * (1 / 7) ** 2, 0.1429, 5e-5)
chk("10 D", hhi([1 / 7] * 7), 0, 1e-12)
chk("10 E ss", 0.36 + 0.09 + 0.01, 0.46, 1e-12)
chk("10 E", hhi([0.6, 0.3, 0.1]), 0.37, 1e-9)
for k in range(1, 8):
    chk(f"10b k={k}", hhi([1 / k] * k), (7 - k) / (6 * k), 1e-12)
chk("10b k=3", (7 - 3) / 18, 0.2222, 5e-5)
chk("10c min ss", 0.81 + 0.01 / 6, 0.81167, 5e-6)
chk("10c min HHI", hhi([0.9] + [0.1 / 6] * 6), 0.7803, 5e-5)
chk("10c sup HHI", hhi([0.9, 0.1]), 0.79, 1e-9)
means = [0.008, 0.200, 0.243, 0.375, 0.056, 0.087, 0.032]
chk("10d sum", sum(means), 1.001, 1e-9)
chk("10d SS", sum(m * m for m in means), 0.2515, 5e-5)
chk("10d HHI of means", hhi(means), 0.1267, 5e-5)
spec = [2279, 4158, 4740, 1712, 695, 7815, 3524]
non = [1614, 2181, 1543, 1975]
chk("10e spec n", sum(spec), 24_923, 0)
chk("10e non n", sum(non), 7_313, 0)
chk("10e total", sum(spec) + sum(non), 32_236, 0)
chk("10e spec %", 100 * sum(spec) / 32_236, 77.31)
chk("10e non %", 100 * sum(non) / 32_236, 22.69)
R, U = 12_331, 19_905
chk("10f weights", R + U, 32_236, 0)
chk("10f rated %", 100 * R / 32_236, 38.25)
comb = lambda a, b: (a * R + b * U) / (R + U)
chk("10f 10%", comb(1.674, 1.465), 1.545, 5e-4)
chk("10f 70%", comb(0.684, 0.775), 0.7402, 5e-5)
chk("10f 90%", comb(0.414, 0.594), 0.5251, 5e-5)
chk("10f 90% ~ Excl90 mean", comb(0.414, 0.594), 0.525, 5e-4)
chk("10f 99%", comb(0.201, 0.456), 0.3585, 5e-5)
chk("10g HHI chg", 0.746 - 0.714, 0.032, 1e-9)
chk("10g HHI %", 100 * (0.746 / 0.714 - 1), 4.48)
chk("10g Excl90 chg", 0.535 - 0.485, 0.05, 1e-9)
chk("10g lev chg", 0.308 - 0.246, 0.062, 1e-9)
chk("10g lev %", 100 * (0.308 / 0.246 - 1), 25.20)
chk("10g TL chg", 0.329 - 0.168, 0.161, 1e-9)
chk("10g TL factor", 0.329 / 0.168, 1.96)
chk("10g SUB chg", 0.011 - 0.113, -0.102, 1e-9)
chk("10g SUB %", 100 * (0.011 / 0.113 - 1), -90.27)
chk("10h A", 0.027 + 0.015, 0.042, 1e-9)
chk("10h BBB", 0.065 + 0.019, 0.084, 1e-9)
chk("10h BB", 0.248 + 0.132, 0.380, 1e-9)
chk("10h B", 0.271 + 0.121, 0.392, 1e-9)

# ---- Ex 11: original, Table 6 ----
nd = NormalDist()
z = nd.inv_cdf(0.525); chk("11 z", z, 0.0627, 5e-5)
phi = nd.pdf(z); chk("11 phi", phi, 0.3982, 5e-5)
ame = 0.072 * (1 - 0.3585); chk("11b uncensored", 1 - 0.3585, 0.6415, 1e-9)
chk("11b AME", ame, 0.0462, 5e-5)
chk("11b AME / rise", ame / 0.032, 1.44)
chk("11b coef / rise", 0.072 / 0.032, 2.25, 1e-9)
chk("11c unrated", 0.3982 * 0.191, 0.0761, 5e-5)
chk("11c unrated pts", 100 * 0.3982 * 0.191, 7.61)
chk("11c tang pts", 100 * 0.3982 * -0.588 * 0.10, -2.34)
chk("11c cfvol pts", 100 * 0.3982 * 3.332 * 0.01, 1.33)
chk("11d delta HHI", (-0.030 + 0.017) / 0.072, -0.1806, 5e-5)
chk("11d delta Excl90", (-0.077 + 0.043) / 0.191, -0.1780, 5e-5)

# ---- Ex 12: original, model ----
def cost(n, s, k, lam, m):
    return s * (1 - k) / n + (lam + m) * (n - 1)


def best(s, k, lam, m):
    return min(range(1, 8), key=lambda n: cost(n, s, k, lam, m))


base = (8, 0.5, 0.5, 0.5)
chk("12c C1", cost(1, *base), 4)
chk("12c C2", cost(2, *base), 3)
chk("12c C3", cost(3, *base), 3.3333, 5e-5)
chk("12c n*", sqrt(8 * 0.5 / 1), 2)
chk("12c best n", best(*base), 2, 0)
chk("12c HHI", hhi([0.5, 0.5]), 0.4167, 5e-5)
chk("12c(i) C1", cost(1, 8, 0.875, 0.5, 0.5), 1)
chk("12c(i) C2", cost(2, 8, 0.875, 0.5, 0.5), 1.5)
chk("12c(i) best", best(8, 0.875, 0.5, 0.5), 1, 0)
chk("12c(ii) C2", cost(2, 8, 0.5, 2, 0.5), 4.5)
chk("12c(ii) best", best(8, 0.5, 2, 0.5), 1, 0)
chk("12c(ii) n*", sqrt(8 * 0.5 / 2.5), 1.2649, 5e-5)
dSS = lambda s, k, lam, m: 0.5 * sqrt((lam + m) / s) * (1 - k) ** -1.5
dn = lambda s, k, lam, m: -0.5 * sqrt(s / ((lam + m) * (1 - k)))
cross = lambda s, k, lam, m: 0.25 * (s * (lam + m)) ** -0.5 * (1 - k) ** -1.5
chk("12d dSS lam=.5", dSS(*base), 0.5, 1e-9)
chk("12d dSS lam=2", dSS(8, 0.5, 2, 0.5), 0.7906, 5e-5)
chk("12d cross lam=.5", cross(*base), 0.25, 1e-9)
chk("12d dn lam=.5", dn(*base), -2, 1e-9)
chk("12d dn lam=2", dn(8, 0.5, 2, 0.5), -1.2649, 5e-5)
# numerical derivatives agree with the closed forms
h = 1e-6
SS = lambda s, k, lam, m: sqrt((lam + m) / (s * (1 - k)))
chk("12d dSS numeric", (SS(8, 0.5 + h, 0.5, 0.5) - SS(8, 0.5 - h, 0.5, 0.5)) / (2 * h), dSS(*base), 1e-6)
chk("12d cross numeric", (dSS(8, 0.5, 0.5 + h, 0.5) - dSS(8, 0.5, 0.5 - h, 0.5)) / (2 * h), cross(*base), 1e-6)

print(f"PASS {N} checks")
