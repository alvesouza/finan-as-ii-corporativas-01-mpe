"""Numeric checks for Listas/lista-class-topic2a-valuation-npv-mm-solutions.tex.

Run: python -I -X utf8 Listas/lista-class-topic2a-valuation-npv-mm-solutions_check.py  -> PASS <n> checks
Every number printed in the solutions is asserted here (to the precision printed).
"""
from fractions import Fraction as Fr

import numpy as np
from scipy.optimize import fsolve

N = 0


def chk(label, got, want, tol=1e-6):
    """Assert |got - want| <= tol (absolute); count the check."""
    global N
    assert abs(got - want) <= tol, f"{label}: got {got!r}, want {want!r} (tol {tol})"
    N += 1


# ---- Ex 1: Berk 3.8, almonds for walnuts ----
alm, wal = 1000 * 100, 800 * 110
chk("1 almonds value", alm, 100_000)
chk("1 walnuts value", wal, 88_000)
chk("1 loss", alm - wal, 12_000)
chk("1 walnuts bought at market", alm / 110, 909.09, 0.005)
chk("1 extra walnuts", alm / 110 - 800, 109.09, 0.005)

# ---- Ex 4: Higgins 6.8, broker's leverage pitch ----
cost, payoff, D, rD = 100, 106, 90, 0.04
E = cost - D
repay = D * (1 + rD)
chk("4 equity", E, 10)
chk("4 repay", repay, 93.6)
chk("4 expected payoff to equity", payoff - repay, 12.4)
rE = (payoff - repay) / E - 1
chk("4 expected equity return", rE, 0.24)
chk("4 MM II r_E", 0.06 + D / E * (0.06 - rD), 0.24)
chk("4 D/E", D / E, 9)
bad = 0.9 * payoff  # payoff 10% below expectation
chk("4 bad payoff", bad, 95.4)
chk("4 unlevered return if bad", bad / cost - 1, -0.046)
chk("4 levered return if bad", (bad - repay) / E - 1, -0.82)
chk("4 V/E multiplier", cost / E, 10)

# ---- Ex 5: G&T 13.14, SL Inc. ----
rf, mrp, bA = 0.05, 0.08, 1.0
rA = rf + bA * mrp
chk("5 r_A", rA, 0.13)
DE = 5
wD, wE = DE / (1 + DE), 1 / (1 + DE)
chk("5 wD", wD, 5 / 6)
chk("5 wE", wE, 1 / 6)
bE0 = (1 + DE) * bA
chk("5 beta_E no tax", bE0, 6)
rE0 = rf + bE0 * mrp
chk("5 r_E no tax", rE0, 0.53)
chk("5 r_E MM II", rA + DE * (rA - rf), 0.53)
chk("5 WACC no tax", wE * rE0 + wD * rf, 0.13)
chk("5 wE rE no tax", wE * rE0, 0.088333, 5e-7)
chk("5 wD rD no tax", wD * rf, 0.041667, 5e-7)
Tc = 0.30
bE1 = (1 + (1 - Tc) * DE) * bA
chk("5 beta_E tax", bE1, 4.5)
rE1 = rf + bE1 * mrp
chk("5 r_E tax", rE1, 0.41)
w1 = wE * rE1 + wD * (1 - Tc) * rf
chk("5 wE rE tax", wE * rE1, 0.068333, 5e-7)
chk("5 wD (1-T) rD tax", wD * (1 - Tc) * rf, 0.029167, 5e-7)
chk("5 WACC tax", w1, 0.0975)
chk("5 WACC tax shortcut", rA * (1 - Tc * wD), 0.0975)
chk("5 1 - Tc wD", 1 - Tc * wD, 0.75)

# ---- Ex 6: Ross 9.24, multiple IRRs ----
cf = [-1512, 8586, -18210, 17100, -6000]
roots = [Fr(5, 4), Fr(4, 3), Fr(10, 7), Fr(5, 3)]
poly = np.poly1d([-1512, 8586, -18210, 17100, -6000])  # in x = 1 + r
for x in roots:
    chk(f"6 root {x}", sum(Fr(c) * x ** (4 - t) for t, c in enumerate(cf)), 0, 0)
chk("6 product of roots", float(np.prod([float(x) for x in roots])), 6000 / 1512, 1e-12)
chk("6 sum of roots", float(sum(roots)), 8586 / 1512, 1e-12)
chk("6 1512 * prod", 1512 * roots[0] * roots[1] * roots[2] * roots[3], 6000, 0)
chk("6 IRR 1", float(roots[0] - 1), 0.25)
chk("6 IRR 2", float(roots[1] - 1), 0.3333, 5e-5)
chk("6 IRR 3", float(roots[2] - 1), 0.4286, 5e-5)
chk("6 IRR 4", float(roots[3] - 1), 0.6667, 5e-5)
npv = lambda r: sum(c / (1 + r) ** t for t, c in enumerate(cf))  # noqa: E731
chk("6 NPV 0", npv(0), -36)
chk("6 NPV 10%", npv(0.10), -6.73, 0.005)
chk("6 NPV 20%", npv(0.20), -0.52, 0.005)
chk("6 NPV 30%", npv(0.30), 0.042, 0.0005)
chk("6 NPV 40%", npv(0.40), -0.030, 0.0005)
chk("6 NPV 50%", npv(0.50), 0.148, 0.0005)
chk("6 NPV 70%", npv(0.70), -0.270, 0.0005)
chk("6 NPV 100%", npv(1.00), -9.0)
# signs of the profile on each interval
for r, s in [(0.2, -1), (0.3, 1), (0.4, -1), (0.5, 1), (0.6, 1), (0.8, -1)]:
    assert np.sign(npv(r)) == s, ("6 sign", r)
    N += 1

# ---- Ex 7: Amaro 1.2.6 #6, two-asset market ----
def psi(R, D, U):
    return (U - R) / (R * (U - D)), (R - D) / (R * (U - D))


R, Dd, U = 1.05, 1.9 / 2, 2.4 / 2
p1, p2 = psi(R, Dd, U)
chk("7 D", Dd, 0.95)
chk("7 U", U, 1.2)
chk("7 psi1 (slump)", p1, 0.571, 5e-4)
chk("7 psi2 (boom)", p2, 0.381, 5e-4)
chk("7 R(U-D)", R * (U - Dd), 0.2625)
chk("7 riskless priced", R * (p1 + p2), 1)
chk("7 risky priced", Dd * p1 + U * p2, 1)
chk("7 stock priced (2 shares)", 1.9 * p1 + 2.4 * p2, 2)
# arbitrage when U <= R: R = 1.05, D = 0.9, U = 1.0
chk("7 arb payoff state 1", 1.05 - 0.9, 0.15)
chk("7 arb payoff state 2", 1.05 - 1.0, 0.05)
a1, a2 = psi(1.05, 0.9, 1.0)
assert a1 < 0 < a2
N += 1

# ---- Ex 8: Amaro 2.1.5 #2, illustration (own numbers) ----
ps = np.array([0.4, 0.5])
Vj = np.array([3.0, 1.0])
Vu = ps @ Vj
chk("8 Vu", Vu, 1.7)
F = 2.0
Bj = np.minimum(F, Vj)
Sj = np.maximum(0, Vj - F)
chk("8 B", ps @ Bj, 1.3)
chk("8 S fair", ps @ Sj, 0.4)
chk("8 Vl fair", ps @ Bj + ps @ Sj, 1.7)
# case Vl > Vu: S_l priced at 0.5
Sl, B = 0.5, 1.3
Vl = Sl + B
chk("8 Vl", Vl, 1.8)
al = 0.1
cash = al * Sl + al * B
chk("8 alpha Sl", al * Sl, 0.05)
chk("8 alpha B", al * B, 0.13)
chk("8 cash to buy u", cash, 0.18)
frac_u = cash / Vu
chk("8 fraction of u", frac_u, 0.105882, 5e-7)
new = frac_u * Vj - al * Bj
old = al * (Vj - Bj)
chk("8 new payoff s1", new[0], 0.117647, 5e-7)
chk("8 new payoff s2", new[1], 0.005882, 5e-7)
chk("8 old payoff s1", old[0], 0.1)
chk("8 old payoff s2", old[1], 0.0)
gain = new - old
chk("8 gain s1", gain[0], 0.017647, 5e-7)
chk("8 gain s2", gain[1], 0.005882, 5e-7)
chk("8 gain formula s1", al * (Vl / Vu - 1) * Vj[0], gain[0], 1e-12)
chk("8 gain formula s2", al * (Vl / Vu - 1) * Vj[1], gain[1], 1e-12)
chk("8 frac u payoff s1", frac_u * Vj[0], 0.317647, 5e-7)
chk("8 frac u payoff s2", frac_u * Vj[1], 0.105882, 5e-7)
# case Vl < Vu: S_l priced at 0.3
Vl2 = 0.3 + 1.3
chk("8 Vl2", Vl2, 1.6)
chk("8 alpha Su", al * Vu, 0.17)
fl = al * Vu / Vl2
chk("8 fraction of l", fl, 0.10625)
chk("8 new2 s1", fl * Vj[0], 0.31875)
chk("8 new2 s2", fl * Vj[1], 0.10625)
chk("8 gain2 s1", fl * Vj[0] - al * Vj[0], 0.01875)
chk("8 gain2 s2", fl * Vj[1] - al * Vj[1], 0.00625)
chk("8 gain2 formula", al * (Vu / Vl2 - 1), 0.00625)

# ---- Ex 9: Amaro 1.1.8 #9, Fisher separation ----
def W(r):
    return 100 + 48.46 / (1 + r) + (10 - r) ** 2 / (2 * (1 + r))


r = 0.2
e = 10 - r
chk("9 e*", e, 9.8)
chk("9 PV future endowment", 48.46 / 1.2, 40.383333, 5e-7)
npv9 = (10 - r) ** 2 / (2 * (1 + r))
chk("9 NPV", npv9, 40.016667, 5e-7)
chk("9 NPV integral", ((10 - r) * e - e ** 2 / 2) / (1 + r), npv9, 1e-12)
chk("9 (10-r)^2/2", (10 - r) ** 2 / 2, 48.02)
chk("9 W", W(r), 180.4)
xA, xB = 2 / 3 * W(r), 1 / 3 * W(r)
chk("9 xA", xA, 120.266667, 5e-7)
chk("9 xB", xB, 60.133333, 5e-7)
yA, yB = (1 + r) * W(r) / 3, 2 * (1 + r) * W(r) / 3
chk("9 yA", yA, 72.16)
chk("9 yB", yB, 144.32)
chk("9 date-0 clearing", xA + xB + 2 * e, 200)
out = 11 * e - e ** 2 / 2
chk("9 output per agent", out, 59.78)
chk("9 date-1 resources", 2 * 48.46 + 2 * out, 216.48)
chk("9 date-1 clearing", yA + yB, 216.48)
chk("9 A borrows", 100 - xA - e, -30.066667, 5e-7)
chk("9 B lends", 100 - xB - e, 30.066667, 5e-7)
chk("9 clearing eq rhs", 180 + 2 * r, 180.4)
f = lambda r: W(r) + 2 * (10 - r) - 200  # noqa: E731
assert f(0.1) > 0 > f(0.3)
N += 1
chk("9 f(0.1)", f(0.1), 8.40, 0.005)
chk("9 f(0.3)", f(0.3), -7.13, 0.005)
grid = np.linspace(0, 5, 2001)
assert np.all(np.diff([f(g) for g in grid]) < 0)  # strictly decreasing: unique root
N += 1
chk("9 book xA+xB+2e", 120 + 1 / 6 + 60 + 1 / 12 + 19.6, 199.85)
chk("9 book W", 1.5 * (120 + 1 / 6), 180.25)

# ---- Ex 10: Amaro 1.2.6 #7 ----
pay1 = np.array([101.0, 101, 101])
pay2 = np.array([60.0, 120, 95])


def foc(th, Y):
    t1, t2 = th
    x = 5 - 100 * t1 - 85 * t2
    y = Y + pay1 * t1 + pay2 * t2
    ux, uy = 0.5 * x ** -0.5, (1 / 3) * 0.5 * y ** -0.5
    return [-100 * ux + uy @ pay1, -85 * ux + uy @ pay2]


res = {}
for name, Y in [("A", np.array([1.0, 1, 1])), ("B", np.array([2.0, 1, 2]))]:
    th = fsolve(foc, [0, 0], args=(Y,), xtol=1e-13)
    x = 5 - 100 * th[0] - 85 * th[1]
    y = Y + pay1 * th[0] + pay2 * th[1]
    ps_ = (1 / 3) * x ** 0.5 / y ** 0.5
    res[name] = (th, x, y, ps_)
    chk(f"10 {name} riskless priced", 101 * ps_.sum(), 100, 1e-8)
    chk(f"10 {name} project priced", pay2 @ ps_, 85, 1e-8)

thA, xA10, yA10, psA = res["A"]
thB, xB10, yB10, psB = res["B"]
for lab, got, want in [("thA1", thA[0], -0.026754), ("thA2", thA[1], 0.056179),
                       ("thB1", thB[0], -0.046304), ("thB2", thB[1], 0.075044),
                       ("xA", xA10, 2.900238), ("xB", xB10, 3.251737),
                       ("yA1", yA10[0], 1.668542), ("yA2", yA10[1], 5.039261), ("yA3", yA10[2], 3.634795),
                       ("yB1", yB10[0], 1.825871), ("yB2", yB10[1], 5.328482), ("yB3", yB10[2], 4.452394),
                       ("psA1", psA[0], 0.439468), ("psA2", psA[1], 0.252879), ("psA3", psA[2], 0.297753),
                       ("psB1", psB[0], 0.444837), ("psB2", psB[1], 0.260396), ("psB3", psB[2], 0.284865)]:
    chk("10 " + lab, got, want, 5e-7)
chk("10 sum psi", 1 / 1.01, 0.990099, 5e-7)
chk("10 A borrows", 100 * thA[0], -2.6754, 5e-5)
chk("10 A buys project", 85 * thA[1], 4.7752, 5e-5)
chk("10 B borrows", 100 * thB[0], -4.6304, 5e-5)
chk("10 B buys project", 85 * thB[1], 6.3787, 5e-5)
# (c) complete market
G = np.array([[101.0, 101, 101], [60, 120, 95], [50, 70, 30]])
Vv = np.array([100, 85, 38.02])
psc = np.linalg.solve(G, Vv)
chk("10c det", np.linalg.det(G), -191900, 1e-6)
chk("10c psi1", psc[0], 0.300159, 5e-7)
chk("10c psi2", psc[1], 0.057846, 5e-7)
chk("10c psi3", psc[2], 0.632094, 5e-7)
chk("10c sum", psc.sum(), 0.990099, 5e-7)
assert np.all(psc > 0)
N += 1
# the third asset is not priced by either agent's old state prices
chk("10c A's value of new project", np.array([50, 70, 30]) @ psA, 48.61, 0.005)
chk("10c B's value of new project", np.array([50, 70, 30]) @ psB, 49.02, 0.005)

print(f"PASS {N} checks")
