"""Numeric checks for Listas/lista-article-secured-debt-solutions.tex.

Run: python -I Listas/lista-article-secured-debt-solutions_check.py  -> PASS <n> checks
Printed numbers are rounded to 2 decimals (3-4 where the PDF shows more), hence the tolerances.
Money in millions of dollars unless noted; spreads in basis points (bp).
"""
from math import sqrt

N = 0


def chk(label, got, want, tol=5e-3):
    """Assert |got - want| <= tol (absolute); count the check."""
    global N
    assert abs(got - want) <= tol, f"{label}: got {got!r}, want {want!r} (tol {tol})"
    N += 1


# ---- Ex 1: Berk 20.16-20.17 ----
m16 = (5e6 * 0.09 / 12 + 5000) / 5e6
chk("1 interest for the month", 5e6 * 0.09 / 12, 37500, 1e-6)
chk("1 monthly rate %", 100 * m16, 0.85, 1e-9)
chk("1 EAR 20.16 %", 100 * ((1 + m16) ** 12 - 1), 10.69)
chk("1 EAR without fee %", 100 * ((1 + 0.0075) ** 12 - 1), 9.38)
chk("1 net proceeds 20.17", 500000 * (1 - 0.01), 495000, 1e-6)
chk("1 EAR 20.17 %", 100 * (550000 / 495000 - 1), 11.11)

# ---- Ex 2: G&T 2.4, values read off the figure (about 20 years) ----
for lab, cum, ann in [("B", 0.42, 2.69), ("Ba", 0.29, 1.70), ("Baa", 0.14, 0.75), ("Aaa", 0.015, 0.08)]:
    chk(f"2 annualized {lab} %", 100 * (1 - (1 - cum) ** (1 / 20)), ann)
chk("2 B / Baa", 0.42 / 0.14, 3.0, 1e-9)

# ---- Ex 3: Higgins 6.1, Table 6.4 ----
chk("3 IT / utilities TIE", 12.7 / 2.7, 4.70)
chk("3 utilities - IT debt/assets (pp)", 40.1 - 26.1, 14.0, 1e-9)

# ---- Ex 5: Ross CQ 16.4, Tabela 16.7 ----
for lab, dv, de in [("air", 56.30, 128.83), ("cable", 61.84, 162.05), ("util", 49.40, 97.63),
                    ("pharma", 6.76, 7.25), ("comp", 5.31, 5.61)]:
    chk(f"5 D/E implied {lab}", 100 * dv / (100 - dv), de)


# ---- Ex 6: original, pricing and selection ----
def spread(pi, phi):
    """Break-even spread (decimal) on a one-period loan: (1-pi)(1+s) + pi*phi = 1."""
    return pi * (1 - phi) / (1 - pi)


bp = 1e4
sIGU, sIGS = bp * spread(0.005, 0.4), bp * spread(0.005, 0.8)
sHYU, sHYS = bp * spread(0.05, 0.4), bp * spread(0.05, 0.8)
chk("6a IG unsecured", sIGU, 30.15)
chk("6a IG secured", sIGS, 10.05)
chk("6a IG premium", sIGU - sIGS, 20.10)
chk("6a HY unsecured", sHYU, 315.79)
chk("6a HY secured", sHYS, 105.26)
chk("6a HY premium", sHYU - sHYS, 210.53)
chk("6a break-even identity", (1 - 0.05) * (1 + sHYS / bp) + 0.05 * 0.8, 1.0, 1e-12)
chk("6b L=60", bp * spread(0.05, 0.60), 210.53)
chk("6b L=90", bp * spread(0.05, 0.90), 52.63)
chk("6b ds/dL bp per $1", -bp * 0.05 / (0.95 * 100), -5.26)
chk("6c naive beta", sHYS - sIGU, 75.11)
chk("6e col1-col2 bp", 100.764 - 57.892, 42.872, 1e-9)
chk("6e col1-col2 %", 100 * (100.764 - 57.892) / 100.764, 42.55)
x55 = 0.0055 / 0.4; chk("6f pi for 55bp %", 100 * x55 / (1 + x55), 1.3564, 5e-5)
x2 = 0.0002 / 0.4; chk("6f pi for 2bp %", 100 * x2 / (1 + x2), 0.05, 5e-4)
chk("6f premium/HY loss rate check", bp * spread(x55 / (1 + x55), 0.4) - bp * spread(x55 / (1 + x55), 0.8), 55.0)

# ---- Ex 7: original, redeployability and debt capacity ----
I8, R8, pH8, dp8, B8, x8 = 100, 150, 0.8, 0.4, 30, 0.8
rho = pH8 * (R8 - B8 / dp8); chk("7a pledgeable viable", rho, 60.0, 1e-9)
for lab, P, cap, abar, npv in [("N", 80, 64, 36, 12), ("W", 30, 54, 46, 2)]:
    c = x8 * rho + (1 - x8) * P
    chk(f"7a capacity {lab}", c, cap, 1e-9)
    chk(f"7a LTV {lab}", c / I8, cap / 100, 1e-9)
    chk(f"7a Abar {lab}", I8 - c, abar, 1e-9)
    chk(f"7a NPV {lab}", x8 * pH8 * R8 + (1 - x8) * P - I8, npv, 1e-9)
    chk(f"7c dAbar/d(1-x) {lab}", rho - P, 60 - P, 1e-9)
chk("7a viable expected payoff", pH8 * R8, 120.0, 1e-9)
chk("7a agency rent", pH8 * B8 / dp8, 60.0, 1e-9)
chk("7b dAbar/dP", -(1 - x8), -0.2, 1e-12)
t1 = (6 * 9 * 40 + 4 * 11.5 * 5) / (6 * 9 + 4 * 11.5); chk("7d tranche 1", t1, 23.9)
t2 = (2 * 9 * 40 + 8 * 11.5 * 5) / (2 * 9 + 8 * 11.5); chk("7d tranche 2", t2, 10.73)
chk("7d tranche 2 value", 2 * 9 + 8 * 11.5, 110.0, 1e-9)
chk("7e LTV pp low", 0.14 * 60, 8.4, 1e-9)
chk("7e LTV pp high", 0.21 * 60, 12.6, 1e-9)
chk("7e mean spread a", 58.0 / 0.292, 198.63)
chk("7e mean spread b", 64.2 / 0.323, 198.76)

# ---- Ex 8: original, secured lender power ----
L9, VH, VL, S9, U9 = 60, 150, 30, 60, 50
EV = 0.5 * VH + 0.5 * VL; chk("8a going concern", EV, 90.0, 1e-9)
sec_wait = 0.5 * min(S9, VH) + 0.5 * min(S9, VL); chk("8b secured waits", sec_wait, 45.0, 1e-9)
chk("8b deadweight", EV - L9, 30.0, 1e-9)
uns_wait = 0.5 * min(U9, VH - S9) + 0.5 * max(min(U9, VL - S9), 0); chk("8c unsecured wait", uns_wait, 25.0, 1e-9)
eq_wait = 0.5 * max(VH - S9 - U9, 0); chk("8c equity wait", eq_wait, 20.0, 1e-9)
chk("8c adds up", sec_wait + uns_wait + eq_wait, EV, 1e-9)
Fmin = (60 - 0.5 * VL) / 0.5; chk("8d F min", Fmin, 90.0, 1e-9)
chk("8d lender at Fmin", 0.5 * Fmin + 0.5 * VL, 60.0, 1e-9)
chk("8d unsecured at Fmin", 0.5 * min(U9, VH - Fmin), 25.0, 1e-9)
chk("8d equity at Fmin", 0.5 * (VH - Fmin - U9), 5.0, 1e-9)
chk("8d lender at Fmax", 0.5 * 150 + 0.5 * VL, 90.0, 1e-9)
chk("8e expected deadweight", 0.2 * 0.5 * 30, 3.0, 1e-9)
chk("8e interest saving", 0.025 * 60, 1.5, 1e-9)
chk("8e break-even saving pp", 100 * 3 / 60, 5.0, 1e-9)

# ---- Ex 9: original, collateral slack ----
q, G, D, T = 0.2, 15, 100, 5
chk("9a value of slack", q * G, 3.0, 1e-9)
dstar = q * G / (D * T); chk("9a threshold bp", bp * dstar, 60.0, 1e-9)
prem = {"A": 2, "BBB": 2 + 0, "BB": 2 + 92, "B": 2 + 92 + 21, "CCC": 2 + 92 + 21 + 131}
for k, v in [("BB", 94), ("B", 115), ("CCC", 246)]:
    chk(f"9b premium {k}", prem[k], v, 0)
chk("9b BBB saving", 2 / bp * D * T, 0.1, 1e-12)
chk("9b BB saving", 94 / bp * D * T, 4.7, 1e-12)
chk("9b B saving", 115 / bp * D * T, 5.75, 1e-12)
chk("9b CCC saving", 246 / bp * D * T, 12.3, 1e-12)
chk("9b HY primary saving", 55 / bp * D * T, 2.75, 1e-12)
chk("9b HY secondary saving", 129 / bp * D * T, 6.45, 1e-12)
GA, sec0, coll0, uns0 = 1000, 150, 250, 300
chk("9e unencumbered before %", 100 * (GA - coll0) / GA, 75.0, 1e-9)
chk("9e secured/GA before %", 100 * sec0 / GA, 15.0, 1e-9)
coll1 = coll0 + 100 / 0.6; sec1, uns1 = sec0 + 100, uns0 - 100
chk("9e new collateral", 100 / 0.6, 166.67)
chk("9e unencumbered after %", 100 * (GA - coll1) / GA, 58.33)
chk("9e secured/GA after %", 100 * sec1 / GA, 25.0, 1e-9)


def unsecured_recovery(coll, sec, uns, rate=0.4):
    """Unsecured recovery when every asset sells at `rate`; secured shortfall joins the unsecured pool."""
    short = max(sec - rate * coll, 0)
    return rate * (GA - coll) / (uns + short), short


r0, sh0 = unsecured_recovery(coll0, sec0, uns0)
r1, sh1 = unsecured_recovery(coll1, sec1, uns1)
chk("9e shortfall before", sh0, 50.0, 1e-9)
chk("9e recovery before %", 100 * r0, 85.71)
chk("9e shortfall after", sh1, 83.33)
chk("9e pool after", 0.4 * (GA - coll1), 233.33)
chk("9e recovery after %", 100 * r1, 82.35)


# ---- Ex 10: Tirole 4.16, numerical illustration ----
def equilibrium(z, beta, x=0.8, rho0=0.6, A=1.0):
    """Investment I solving I[1 - x rho0 - (1-x) z P((1-x) z I)] = A with P(J) = 1 - beta J."""
    a2 = (1 - x) ** 2 * z ** 2 * beta          # I^2 coefficient
    a1 = 1 - x * rho0 - (1 - x) * z
    I = (-a1 + sqrt(a1 ** 2 + 4 * a2 * A)) / (2 * a2)
    J = (1 - x) * z * I
    return I, J, 1 - beta * J


def welfare(z, beta, rho1, x=0.8):
    I, J, P = equilibrium(z, beta)
    Ub = (x * rho1 + (1 - x) * z * P - 1) * I
    Sn = beta * J ** 2 / 2                     # buyers' net surplus under linear demand
    return Ub, Sn


I1, J1, P1 = equilibrium(1, 2)
chk("10 I z=1", I1, 2.062)
chk("10 J z=1", J1, 0.4124, 5e-5)
chk("10 P z=1", P1, 0.1752, 5e-5)
chk("10 elasticity z=1", 2 * J1 / P1, 4.71)
chk("10 stability slope", (1 - 0.8) ** 2 * I1 ** 2 * (-2) / 1.0, -0.34)
chk("10 stability lhs", 0.8 * 0.6 + 2 * 0.2 * P1, 0.55, 5e-3)
I5, J5, P5 = equilibrium(0.5, 2)
chk("10 I z=.5", I5, 2.159)
chk("10 P z=.5", P5, 0.5682, 5e-5)
for rho1, ub1, ub5, w1, w5 in [(1.5, 0.4847, 0.5545, 0.6548, 0.6011), (2.5, 2.1343, 2.2817, 2.3044, 2.3283)]:
    a, s1 = welfare(1, 2, rho1)
    b, s5 = welfare(0.5, 2, rho1)
    chk(f"10 Ub z=1 rho1={rho1}", a, ub1, 5e-4)
    chk(f"10 Ub z=.5 rho1={rho1}", b, ub5, 5e-4)
    chk(f"10 W z=1 rho1={rho1}", a + s1, w1, 5e-4)
    chk(f"10 W z=.5 rho1={rho1}", b + s5, w5, 5e-4)
chk("10 Sn z=1", welfare(1, 2, 1.5)[1], 0.1701, 5e-4)
chk("10 Sn z=.5", welfare(0.5, 2, 1.5)[1], 0.0466, 5e-4)
Ii1, Ji1, Pi1 = equilibrium(1, 0.5)
Ii5, _, _ = equilibrium(0.5, 0.5)
chk("10 inelastic I z=1", Ii1, 2.677)
chk("10 inelastic elasticity", 0.5 * Ji1 / Pi1, 0.37, 5e-3)
chk("10 inelastic I z=.5", Ii5, 2.317)
# local comparative static: [A - J^2 P'] dI = (1-x) I^2 [P + J P'] dz, finite-difference check
h = 1e-6
dIdz = (equilibrium(1, 2)[0] - equilibrium(1 - h, 2)[0]) / h
chk("10 dI/dz formula", dIdz, (0.2 * I1 ** 2 * (P1 - 2 * J1)) / (1 + 2 * J1 ** 2), 1e-4)
assert dIdz < 0
N += 1

print(f"PASS {N} checks")
