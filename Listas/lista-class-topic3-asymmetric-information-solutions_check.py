"""Numeric checks for Listas/lista-class-topic3-asymmetric-information-solutions.tex.

Run: python -I Listas/lista-class-topic3-asymmetric-information-solutions_check.py  -> PASS <n> checks
Printed numbers are rounded to 2 decimals (4 where the PDF shows 4), hence the tolerances.
"""
import math

N = 0


def chk(label, got, want, tol=5e-3):
    """Assert |got - want| <= tol (absolute); count the check."""
    global N
    assert abs(got - want) <= tol, f"{label}: got {got!r}, want {want!r} (tol {tol})"
    N += 1


# ---- Ex 1: Higgins 5.7 ----
P = 75
PI = P * (1 - 0.08); chk("1 issue price", PI, 69.00)
sp = 0.07 * PI; chk("1 spread", sp, 4.83)
PN = PI - sp; chk("1 net/share", PN, 64.17)
n = 500 / PN; chk("1 shares (m)", n, 7.7918, 5e-5)
chk("1 gross", PI * n, 537.63)
chk("1 bank revenue", sp * n, 37.63)
chk("1 gross - net", PI * n - 500, 37.63)
chk("1 underpricing transfer", (P - PI) * n, 46.75)
chk("1 all-in cost", sp * n + (P - PI) * n, 84.39)
chk("1 all-in % of 500", 100 * (sp * n + (P - PI) * n) / 500, 16.88)
chk("1 wrong: 500/69 shares", 500 / 69, 7.25)
chk("1 wrong: net if 500/69 sold", (500 / 69) * PN, 465, 0.5)
chk("1 wrong: 75(1-.15)", 75 * 0.85, 63.75)
chk("1 wrong: spread on 75", 0.07 * 75, 5.25)

# ---- Ex 2: slides' credit-bureau numbers ----
p, q, a = 0.8, 0.7, 0.5
m = a * p + (1 - a) * q; chk("2 m", m, 0.75)
chk("2 pooled rate %", 100 * (1 / m - 1), 33.33)
pG = a * 0.9 / (a * 0.9 + (1 - a) * 0.1); chk("2 P(G|xG)", pG, 0.9)
mG = pG * p + (1 - pG) * q; chk("2 m_xG", mG, 0.79)
pB = a * 0.1 / (a * 0.1 + (1 - a) * 0.9); chk("2 P(G|xB)", pB, 0.1)
mB = pB * p + (1 - pB) * q; chk("2 m_xB", mB, 0.71)
chk("2 rate xG %", 100 * (1 / mG - 1), 26.58)
chk("2 rate xB %", 100 * (1 / mB - 1), 40.85)

# ---- Ex 3: G&T 19.15 illustration ----
P0, V, tau = 50, 56, 1
P1 = V - tau; chk("3 P1", P1, 55)
chk("3 return %", 100 * (P1 / P0 - 1), 10)
chk("3 news %", 100 * (V / P0 - 1), 12)
chk("3 tax cost %", 100 * tau / P0, 2)

# ---- Ex 4: Ross CQ 15.9 ----
rP = 10000 / 8400 - 1; chk("4 his return %", 100 * rP, 19.05)
chk("4 partial fill avg", 1400 / 5, 280)
chk("4 full-fill portfolio", 22000 * 1.80, 39600)
chk("4 missed issues avg %", (22 * 80 - 12 * 19.05) / 10, 153.14)
chk("4 invested", 7000 + 1400, 8400)

# ---- Ex 5: Rock with best effort ----
VG, VB, al, lam = 120, 80, 0.5, 0.3
Vh = al * VG + (1 - al) * VB; chk("5 Vhat", Vh, 100)
P0r = (Vh - lam * al * VG) / (1 - lam * al); chk("5 P0", P0r, 96.47)
chk("5 numerator", Vh - lam * al * VG, 82)
chk("5 denominator", 1 - lam * al, 0.85)
chk("5 underpricing", Vh - P0r, 3.53)
chk("5 underpricing %", 100 * (Vh - P0r) / P0r, 3.66)
gain = al * (1 - lam) * (VG - P0r); loss = (1 - al) * (VB - P0r)
chk("5 gain good", gain, 8.24); chk("5 loss bad", loss, -8.24); chk("5 break-even", gain + loss, 0, 1e-9)

# ---- Ex 6: G&T 19.9 ----
mg, an, cost = [400, 500, 600], [300, 400, 500], [100, 150, 200]
def C(beliefs, D, pr=(1 / 3, 1 / 3, 1 / 3)):
    return sum(pi * c for pi, x, c in zip(pr, beliefs, cost) if D > x)
rows = {350: (0, 33.33, 200.00), 450: (33.33, 83.33, 166.67), 550: (83.33, 150.00, 116.67), 650: (150.00, 150.00, 50.00)}
for D, (cm, ca, g) in rows.items():
    chk(f"6 Cm {D}", C(mg, D), cm); chk(f"6 Ca {D}", C(an, D), ca); chk(f"6 gain {D}", 200 - C(mg, D), g)
mimic = {350: 83.33, 450: 41.67, 550: -16.67}
for D, v in mimic.items():
    chk(f"6 mimic {D}", 0.5 * (200 - C(mg, D)) - 0.5 * C(an, D), v)
chk("6 optimist 550", 0.5 * (200 - C(mg, 550)) - 0.5 * C(mg, 550), 16.67)
chk("6 optimist 650", 0.5 * (200 - C(mg, 650)) - 0.5 * C(mg, 650), -50.00)
assert 0.5 * (200 - C(mg, 500)) - 0.5 * C(an, 500) > 0; N += 1      # D = 500 exactly: still mimicked
assert C(mg, 400) == 0 and C(mg, 401) > 0; N += 1                    # part (i): costless up to 400
for pr in [(0.2, 0.5, 0.3), (0.6, 0.1, 0.3), (0.1, 0.8, 0.1)]:       # Step 5 general probabilities
    chk(f"6 general mimic {pr}", 0.5 * (200 - C(mg, 550, pr)) - 0.5 * C(an, 550, pr), -50 * pr[1], 1e-9)
    chk(f"6 general 450 {pr}", 0.5 * (200 - C(mg, 450, pr)) - 0.5 * C(an, 450, pr), 100 - 100 * pr[0] - 75 * pr[1], 1e-9)

# ---- Ex 7: G&T 19.10 ----
def ex7(F, cash_used):
    VL = 100 - cash_used + F + 200 + 300 - F; VH = VL + 100
    s = F / (0.5 * VL + 0.5 * VH)
    return VL, VH, s, (1 - s) * VL, (1 - s) * VH, (1 - F / VL) * VH, (1 - F / VH) * VL, VL - F, VH - F
VL, VH, s, poolL, poolH, H_as_low, L_as_high, dL, dH = ex7(200, 0)
chk("7 VL", VL, 600); chk("7 VH", VH, 700); chk("7 s pooled", s, 0.3077, 5e-5)
chk("7 pooled L", poolL, 415.38); chk("7 pooled H", poolH, 484.62)
chk("7 as low: L", (1 - 200 / VL) * VL, 400); chk("7 as low: H", H_as_low, 466.67)
chk("7 as high: H", (1 - 200 / VH) * VH, 500); chk("7 as high: L", L_as_high, 428.57)
chk("7 debt L", dL, 400); chk("7 debt H", dH, 500)
chk("7 cross-subsidy", dH - poolH, 15.38); chk("7 low gain", poolL - dL, 15.38)
chk("7 pre-announcement", 0.5 * 400 + 0.5 * 500, 450)
chk("7 no project L", 100 + 200, 300); chk("7 no project H", 100 + 300, 400)
VLb, VHb, sb, poolLb, poolHb, H_as_lowb, _, dLb, dHb = ex7(100, 100)
chk("7b VL", VLb, 500); chk("7b VH", VHb, 600); chk("7b s", sb, 100 / 550, 1e-12)
chk("7b pooled L", poolLb, 409.09); chk("7b pooled H", poolHb, 490.91)
chk("7b H priced low", H_as_lowb, 480); chk("7b debt", dLb + dHb, 900)
chk("7b cross-subsidy", dHb - poolHb, 9.09)

# ---- Ex 8: Miller-Rock with ln I ----
r, k = 0.10, 0.30
Ist = 1 / (1 + r); chk("8 I*", Ist, 0.9091, 5e-5)
chk("8 floor g0", (1 - k) / (1 + r), 0.6364, 5e-5)
def I_closed(dD): return Ist - (k / (1 + r)) * (1 - math.exp(-(1 + r) * dD / k))
chk("8 exp term", math.exp(-1.1 * 0.5 / 0.3), 0.1599, 5e-5)
chk("8 k/(1+r)", k / (1 + r), 0.2727, 5e-5)
chk("8 I(0.5)", I_closed(0.5), 0.6800, 5e-5)
chk("8 X'(0.5)", (1 - (1 + r) * I_closed(0.5)) / k, 0.8401, 5e-5)
def rk4(g, dD, steps=20000):
    f = lambda I: ((1 - k) - (1 + r + k * g) * I) / (k * (1 + g * I))
    I, h = Ist, dD / steps
    for _ in range(steps):
        k1 = f(I); k2 = f(I + h / 2 * k1); k3 = f(I + h / 2 * k2); k4 = f(I + h * k3)
        I += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return I
chk("8 RK4 = closed form (g=0)", rk4(0, 0.5), I_closed(0.5), 1e-9)
def D_implicit(I, g):   # (c3e8-gen): D - D* as a function of I
    a_, b_ = 1 - k, 1 + r + k * g
    return -k * g / b_ * (I - Ist) - k * (b_ + g * a_) / b_**2 * math.log((a_ - b_ * I) / (a_ - b_ * Ist))
Ig = rk4(0.5, 0.5); chk("8 I(0.5) g=.5", Ig, 0.6363, 5e-5)
chk("8 implicit formula matches RK4", D_implicit(Ig, 0.5), 0.5, 1e-7)
chk("8 floor g=.5", (1 - k) / (1 + r + k * 0.5), 0.56)
chk("8 a-bI* = -k(1+gI*)", (1 - k) - (1 + r + k * 0.5) * Ist, -k * (1 + 0.5 * Ist), 1e-12)

# ---- Ex 9: slides' Leland-Pyle CARA illustration ----
at = (math.sqrt(5) - 1) / 2; chk("9 alpha tilde", at, 0.6180, 5e-5)
chk("9 alpha^2/(1-alpha)", at**2 / (1 - at), 2 * 1 / (2 * 1), 1e-12)
chk("9 info cost", 2 * at**2 * 1 / 2, 0.3820, 5e-5)

# ---- Ex 10: Tirole 6.4 with log utility ----
p, q, R = 0.8, 0.5, 100
chk("10 weak monotonic profit", p * (R - q * R) + (1 - p) * (-q * R), (p - q) * R, 1e-12)
RS = (100 + math.sqrt(7500)) / 2; RF = 400 - 4 * RS
chk("10 RS", RS, 93.30); chk("10 RF", RF, 26.79); chk("10 4RS", 4 * RS, 373.21)
chk("10 break-even", p * RS + (1 - p) * RF, p * R, 1e-9)
chk("10 bad IC binds", q * math.log(RS) + (1 - q) * math.log(RF), math.log(q * R), 1e-9)
chk("10 RS-RF", RS - RF, 66.51)
kap = (p - q) * q * R / (p * (1 - p) * (RS - RF)); chk("10 kappa", kap, 1.4096, 5e-5)
ast = kap / (1 + kap); chk("10 alpha*", ast, 0.5850, 5e-5)
Dlt = RS * (1 - q) / (1 - p) - RF * q / p; chk("10 Delta", Dlt, 216.51)
nu = ((1 - q) / (1 - p) - q / p) / Dlt; mu = (RS - RF) / Dlt
chk("10 (p-q)/(p(1-p))", (p - q) / (p * (1 - p)), 1.875, 1e-12)
chk("10 nu tilde", nu, 0.00866, 5e-6); chk("10 mu", mu, 0.3072, 5e-5)
chk("10 KKT uS", nu * RS + mu * q / p, 1, 1e-12); chk("10 KKT uF", nu * RF + mu * (1 - q) / (1 - p), 1, 1e-12)
chk("10 kappa = nu/(mu U'(qR))", nu / (mu * (1 / (q * R))), kap, 1e-9)
# Program II solved directly: both constraints bind; V(Rhat) for small Rhat vs V(0), either side of alpha*
def V(alpha, Rh):
    ub = math.log(q * R) + Rh
    L = math.exp(ub) - q * R
    need = (1 - alpha) * L / alpha          # required investor profit on the good type
    # on the bad IC line: uF = (ub - q uS)/(1-q); find uS (> uF branch) with p e^uS + (1-p) e^uF = pR - need
    f = lambda uS: p * math.exp(uS) + (1 - p) * math.exp((ub - q * uS) / (1 - q)) - (p * R - need)
    lo, hi = ub, math.log(R / p * 2)        # f(lo) < 0 (full insurance at ub is cheap), f(hi) > 0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    uS = (lo + hi) / 2; uF = (ub - q * uS) / (1 - q)
    return p * uS + (1 - p) * uF
chk("10 V(0) = U_b(S)", V(0.5, 0), p * math.log(RS) + (1 - p) * math.log(RF), 1e-9)
h = 1e-5
assert V(ast - 0.05, h) < V(ast - 0.05, 0); N += 1   # alpha < alpha*: rent hurts the good type
assert V(ast + 0.05, h) > V(ast + 0.05, 0); N += 1   # alpha > alpha*: rent helps -> not interim efficient
chk("10 V'(0) at alpha*", (V(ast, h) - V(ast, 0)) / h, 0, 1e-4)
assert p * math.log(RS) + (1 - p) * math.log(RF) > math.log(q * R); N += 1   # U_b(S) > U(qR)

print(f"PASS {N} checks")
