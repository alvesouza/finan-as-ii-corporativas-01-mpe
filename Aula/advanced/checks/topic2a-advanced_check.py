"""Check every number printed in Aula/advanced/topic2a-advanced.tex.

Run: python -I Aula/advanced/checks/topic2a-advanced_check.py
Prints "PASS <n> checks" or stops at the first failing assert.
Each check(value, printed, tol): |value - printed| <= tol (half a unit of the last printed digit).
"""

n = 0


def check(value, printed, tol=0.0):
    """Assert that `value` (computed from the data) matches the number printed in the deck."""
    global n
    assert abs(value - printed) <= tol + 1e-12, (value, printed, tol)
    n += 1


def npv(r, cfs):
    """NPV of cfs[0..T] at rate r (cfs[0] at t = 0)."""
    return sum(c / (1 + r) ** t for t, c in enumerate(cfs))


def root(f, lo, hi):
    """Bisection root of f on [lo, hi]."""
    assert f(lo) * f(hi) < 0
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


# ---- House example (slides 12-15) ------------------------------------------
p = 0.8
rm = p * 0.10 + (1 - p) * (-0.05)
check(rm, 0.07, 1e-12)
check(p * (1 - p) * 0.15**2, 0.0036, 1e-12)
for D, up, dn, rE, bE in [(20, 89.6, 74.6, 0.0825, 1.25), (50, 59, 44, 0.12, 2.0)]:
    E = 100 - D
    check(110 - D * 1.02, up, 1e-9)
    check(95 - D * 1.02, dn, 1e-9)
    r_up, r_dn = up / E - 1, dn / E - 1
    check(p * r_up + (1 - p) * r_dn, rE, 1e-12)
    check(0.07 + D / E * (0.07 - 0.02), rE, 1e-12)
    check((r_up - r_dn) / (0.10 - (-0.05)), bE, 1e-12)     # two-state beta
check(74.6 / 80 - 1, -0.0675, 1e-12)
check(0.02 + 1.25 * 0.05, 0.0825, 1e-12)

# ---- Comparables (slides 22-23) -----------------------------------------------
bA = [0.75 * 0.096 / 0.1, 1.0 * 7.7 / 10, 1.08 * 0.79 / 1.0]
check(bA[0], 0.72, 0.005)
check(bA[1], 0.77, 0.005)
check(bA[2], 0.85, 0.005)
avg = sum(bA) / 3
check(avg, 0.78, 0.005)
check(100 * (0.04 + avg * (0.124 - 0.04)), 10.56, 0.005)
avgE = (0.75 + 1.0 + 1.08) / 3
check(100 * (0.04 + avgE * 0.084), 11.92, 0.005)

# ---- Inflation consistency ------------------------------------------------------
rn = 1.05 * 1.03 - 1
check(100 * rn, 8.15, 0.005)
pv_real = 100 / 1.05 + 100 / 1.05**2
pv_nom = 103 / (1 + rn) + 100 * 1.03**2 / (1 + rn) ** 2
check(pv_real, 185.94, 0.005)
check(pv_nom, 185.94, 0.005)
check(100 * 1.03**2, 106.09, 1e-9)

# ---- Terminal value sensitivity --------------------------------------------------
for g, tv in [(0.02, 1428.57), (0.03, 1666.67), (0.04, 2000.00)]:
    check(100 / (0.09 - g), tv, 0.005)
check(100 * (1666.67 / 1428.57 - 1), 16.7, 0.05)
check(100 * (2000 / 1666.67 - 1), 20.0, 0.05)
check(1 / (0.09 - 0.03), 16.67, 0.005)
# value-driver formula: TV = NOPAT (1 - g/RONIC) / (WACC - g), NOPAT_{T+1} = 100
check(0.03 / 0.12, 0.25, 1e-12)
check(100 * (1 - 0.25) / 0.06, 1250, 1e-9)
check(100 * (1 - 0.03 / 0.09) / 0.06, 1111.11, 0.005)
check(100 / 0.09, 1111.11, 0.005)
check(100 * (1 - 0.03 / 0.07) / 0.06, 952.38, 0.005)

# ---- NPV and shareholder wealth (slides 32-36) ---------------------------------
check(-15 + 22 / 1.1, 5, 1e-9)
check((0.5 * 100 + 0.5 * 10) / 1.1, 50, 1e-9)
check((0.5 * 122 + 0.5 * 32) / 1.1, 70, 1e-9)
check(70 - 50 - 15, 5, 1e-9)
check(15 / 70 * 70, 15, 1e-9)
check((1 - 15 / 70) * 70, 55, 1e-9)
check(15 * 1.1, 16.5, 1e-9)
check((0.5 * (122 - 16.5) + 0.5 * (32 - 16.5)) / 1.1, 55, 1e-9)

# ---- IRR pitfalls (slide 38) and constructed multiple IRR -------------------
check(-1000 + 1500 / 1.1, 363.6, 0.05)
check(-10 + 14.3 / 1.1, 3, 1e-9)
check(-1000 + 1210 / 1.1, 100, 1e-9)
check(100 * (14.3 / 10 - 1), 43, 1e-9)
check(100 * (1210 / 1000 - 1), 21, 1e-9)
cf = [-100, 230, -132]
check(npv(0.10, cf), 0, 1e-9)
check(npv(0.20, cf), 0, 1e-9)
check(npv(0.15, cf), 0.19, 0.005)
check(npv(0.05, cf), -0.68, 0.005)
check(npv(0.25, cf), -0.48, 0.005)

# ---- State prices: stock-bond economy of slides 52-54 -----------------------
# stock price 2 pays (slump 1.9, boom 2.4); bond price 1 pays 1.05.
cc1 = 2 * 2 - 3.8 / 1.05          # boom claim
cc2 = 4.8 / 1.05 - 2 * 2          # slump claim
check(cc1, 0.381, 0.0005)
check(cc2, 0.571, 0.0005)
check(2 * 2.4 - 3.8, 1, 1e-12)
check(2 * 1.9 - 3.8, 0, 1e-12)
check(cc1 + cc2, 1 / 1.05, 1e-12)
check(cc1 * 1.05, 0.4, 1e-12)
check(cc2 * 1.05, 0.6, 1e-12)
check(2.4 * cc1 + 1.9 * cc2, 2, 1e-12)

# ---- Entrepreneur economy (slides 55-81) ---------------------------------------
p1 = 1 / 2.8                       # boom
p2 = 1 / 1.05 - 1 / 2.8            # slump
check(p1, 0.357, 0.0005)
check(p2, 0.595, 0.0005)
A = 3.15 * p1 + 1.05 * p2
check(A, 1.75, 1e-12)
check(2.1 * p1, 0.75, 1e-12)
check(1 / A, 4 / 7, 1e-12)
check(3 / 7 * A, 0.75, 1e-12)
check(2.1 / 1.75 - 1, 0.20, 1e-12)
check(1.05 / 0.75 - 1, 0.40, 1e-12)
check(0.5 * 2.1, 1.05, 1e-12)
check(0.225 / 1.2, 0.19, 0.005)
check(0.5 * 1.05 - 1 < 0, 1)
check(0.5 * 2.8 / 1 - 1, 0.40, 1e-12)
check(p1 * 1.05, 0.375, 1e-12)
check(p2 * 1.05, 0.625, 1e-12)
# SDF m_s = psi_s / prob_s
check(p1 / 0.5, 0.714, 0.0005)
check(p2 / 0.5, 1.190, 0.0005)
# MM II with D = 0.4 and 0.5
for D, E, rE, slump, boom in [(0.4, 1.35, 0.244, 0.63, 2.73), (0.5, 1.25, 0.26, 0.525, 2.625)]:
    check(A - D, E, 1e-12)
    check(1.05 - 1.05 * D, slump, 1e-12)
    check(3.15 - 1.05 * D, boom, 1e-12)
    check((0.5 * slump + 0.5 * boom) / E - 1, rE, 0.0005)
    check(0.20 + D / E * 0.15, rE, 0.0005)
wrong_E = 1.575 / 1.244
check(wrong_E, 1.27, 0.005)
check(wrong_E + 0.5, 1.77, 0.005)

# ---- Risky-debt put-call parity, rD vs yield ------------------------------------
F, pdef, C, D = 110, 0.1, 60, 90
check(100 * (F / D - 1), 22.2, 0.05)
check(100 * (((1 - pdef) * F + pdef * C) / D - 1), 16.7, 0.05)

# ---- Real option to abandon (entrepreneur economy) -------------------------------
abandon = 3.15 * p1 + 1.5 * p2
check(abandon, 2.018, 0.0005)
put = (1.5 - 1.05) * p2
check(put, 0.268, 0.0005)
check(abandon - A, put, 1e-12)
check(100 * ((0.5 * 0.45) / put - 1), -16.0, 0.05)
check(0.5 * 0.45, 0.225, 1e-12)
# option to expand: at t = 1 pay 1 to scale boom payoff by 50% (only exercised in boom)
expand = max(0.5 * 3.15 - 1, 0) * p1 + max(0.5 * 1.05 - 1, 0) * p2
check(0.5 * 3.15 - 1, 0.575, 1e-12)
check(expand, 0.205, 0.0005)

# ---- WACC vs APV vs FTE, constant leverage (Harris-Pringle) ----------------------
FCF, rU, rD, tau, L = 100, 0.10, 0.05, 0.25, 0.30
wacc = rU - tau * rD * L
check(100 * wacc, 9.625, 1e-9)
V = FCF / wacc
check(V, 1038.96, 0.005)
VU = FCF / rU
check(VU, 1000, 1e-9)
check(VU / (1 - tau * rD * L / rU), V, 1e-9)
check(tau * rD * L / rU, 0.0375, 1e-12)
check(V - VU, 38.96, 0.005)
rE = rU + L / (1 - L) * (rU - rD)
check(100 * rE, 12.14, 0.005)
Dv = L * V
check(Dv, 311.69, 0.005)
FCFE = FCF - (1 - tau) * rD * Dv
check(FCFE, 88.31, 0.005)
check(FCFE / rE, (1 - L) * V, 1e-9)
check((1 - L) * V, 727.27, 0.005)
check(100 * ((1 - L) * rE + L * rD * (1 - tau)), 9.625, 1e-9)
# Miles-Ezzell (annual rebalancing)
me = rU - tau * rD * L * (1 + rU) / (1 + rD)
check(100 * me, 9.607, 0.0005)

# ---- Real exercise: PS1 Ex. 2 ---------------------------------------------------
tau1 = 2625 / 7500
check(tau1, 0.35, 1e-12)
ebit = 30000 - 18000 - 1000 - 2500
check(ebit, 8500)
check(ebit * (1 - tau1), 5525, 1e-9)
fcf = ebit * (1 - tau1) + 2500
check(fcf, 8025, 1e-9)
cfs = [-35000] + [fcf] * 9 + [fcf + 10000]
a14 = (1 - 1.14**-10) / 0.14
check(a14, 5.2161, 0.00005)
check(fcf * a14, 41859.33, 0.005)
check(10000 * 1.14**-10, 2697.44, 0.005)
check(npv(0.14, cfs), 9556.77, 0.005)
check(root(lambda r: npv(r, cfs), 0.01, 1.0), 0.202, 0.0005)
check(30000 - 18000 - 2000 - 2500, 7500)
check(-25000 - 10000, -35000)

# ---- Real exercise: PS2 Ex. 1 ----------------------------------------------------
psb = 1.05 / 2.5
pss = 0.92 - psb
check(pss, 0.50, 1e-12)
check(psb, 0.42, 1e-12)
X = (0.5, 3.0)


def call(K):
    return max(X[0] - K, 0) * pss + max(X[1] - K, 0) * psb


def put_(K):
    return max(K - X[0], 0) * pss + max(K - X[1], 0) * psb


check(call(1), 0.84, 1e-12)
check(call(1.5), 0.63, 1e-12)
check(put_(1), 0.25, 1e-12)
check(put_(1.5), 0.50, 1e-12)
A2 = 0.5 * pss + 3 * psb
check(A2, 1.51, 1e-12)
check(call(1) + 0.92 - put_(1), 1.51, 1e-12)
check(call(1.5) + 1.5 * 0.92 - put_(1.5), 1.51, 1e-12)
EX = 1.75
check(100 * (EX / A2 - 1), 15.89, 0.005)


def face(D):
    return D / 0.92 if D <= 0.46 else (D - 0.5 * pss) / psb


def rets(D):
    F = face(D)
    ED = 0.5 * min(0.5, F) + 0.5 * min(3.0, F)
    E = A2 - D
    return F, ED / D - 1, (EX - ED) / E - 1, E


F1, rD1, rE1, E1 = rets(1.0)
check(F1, 1.7857, 0.00005)
check(100 * rD1, 14.29, 0.005)
check(100 * rE1, 19.05, 0.005)
check(E1, 0.51, 1e-12)
check(0.5 * pss, 0.25, 1e-12)
check(0.5 * 0.92, 0.46, 1e-12)
check(100 * (1 / 0.92 - 1), 8.70, 0.005)
F, rD_, rE_, E_ = rets(0.2)
check(F, 0.2174, 0.00005)
check(100 * rE_, 16.99, 0.005)
check(E_, 1.31, 1e-12)
F, rD_, rE_, E_ = rets(0.46)
check(100 * rE_, 19.05, 0.005)
for i in range(1, 101):
    Fi, rDi, rEi, Ei = rets(i / 100)
    assert abs((i / 100) / A2 * rDi + Ei / A2 * rEi - (EX / A2 - 1)) < 1e-12
    n += 1
Ff, _, _, Ef = rets(1.1)
check(Ff, 2.0238, 0.00005)
check(Ef, 0.41, 1e-12)
check(Ef + 0.1, 0.51, 1e-12)
check(1.1 + Ef, 1.51, 1e-12)
check(A2 - 1, 0.51, 1e-12)

# ---- Real exercise: PS2 Ex. 4 (Yerba) --------------------------------------------
check(1.2 / 0.6, 2.0, 1e-12)
check(0.125 + 0.4 / 0.6 * (0.125 - 0.05), 0.175, 1e-12)
mrp = (0.125 - 0.05) / 1.2
check(100 * mrp, 6.25, 1e-9)
check(0.05 + 2.0 * mrp, 0.175, 1e-12)
P = 1.5 * 14
check(P, 21, 1e-12)
eps = (1.5 - 0.05 * 0.4 * P) / 0.6
check(0.05 * 0.4 * 21, 0.42, 1e-12)
check(eps, 1.80, 1e-12)
check(P / eps, 11.67, 0.005)
check(100 * eps / P, 8.57, 0.005)
check(100 * 1.5 / 21, 7.14, 0.005)
check(100 * (eps / 1.5 - 1), 20.0, 1e-9)

# ---- Real exercise: Higgins 9.11 (Torino) ------------------------------------------
w = 0.11
pv = sum(c / (1 + w) ** t for t, c in zip(range(1, 5), [-52, 76, 92, 112]))
check(pv, 155.88, 0.005)
d4 = 1.11**4
check(d4, 1.5181, 0.00005)
tva = 200 * 0.6 / w
check(tva, 1090.91, 0.005)
check(tva / d4, 718.62, 0.005)
fa = pv + tva / d4
check(fa, 874.50, 0.005)
check((fa - 250) / 40, 15.61, 0.005)
fcf26 = 200 * 1.05 * 0.6 - 30 - 15
check(fcf26, 81, 1e-9)
tvc = fcf26 / (w - 0.05)
check(tvc, 1350, 1e-9)
check(tvc / d4, 889.29, 0.005)
fc = pv + tvc / d4
check(fc, 1045.17, 0.005)
check((fc - 250) / 40, 19.88, 0.005)
ni25 = (200 - 25) * 0.6
check(ni25, 105, 1e-9)
tvd = 12 * ni25 + 250
check(tvd, 1510, 1e-9)
check(tvd / d4, 994.68, 0.005)
fd = pv + tvd / d4
check(fd, 1150.57, 0.005)
check((fd - 250) / 40, 22.51, 0.005)
check(100 * (tva / d4) / fa, 82.2, 0.05)
check(100 * (tvd / d4) / fd, 86.5, 0.05)

# ---- Real exercise: Amaro de Matos 1.1.8 #9 ----------------------------------------
r = 0.2
eps_ = 10 - r
check(eps_, 9.8, 1e-12)
W = 100 + 48.46 / (1 + r) + (10 - r) ** 2 / (2 * (1 + r))
check(48.46 / 1.2, 40.3833, 0.00005)
check(9.8**2 / 2, 48.02, 1e-9)
check(48.02 / 1.2, 40.0167, 0.00005)
check(W, 180.4, 1e-9)
xA, xB = 2 / 3 * W, 1 / 3 * W
check(xA, 120.27, 0.005)
check(xB, 60.13, 0.005)
check(xA + xB + 2 * eps_, 200, 1e-9)
check(100 - xA - eps_, -30.07, 0.005)
check(11 * 9.8 - 9.8**2 / 2, 59.78, 1e-9)
check(2 * 48.46 + 2 * 59.78, 216.48, 1e-9)
check(1 / 3 * 1.2 * W + 2 / 3 * 1.2 * W, 216.48, 1e-9)
check(1 / 3 * 1.2 * W, 72.16, 1e-9)
check(1.5 * 120.1667, 180.25, 0.005)            # the book's printed x^A implies W = 180.25
check(120.1667 + 60.0833 + 19.6, 199.85, 0.0001)

print(f"PASS {n} checks")
