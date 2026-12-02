"""Numeric checks for Listas/lista-article-two-tales-of-debt-solutions.tex.

Run: python -I Listas/lista-article-two-tales-of-debt-solutions_check.py  -> PASS <n> checks
Printed numbers are rounded to 2 decimals (4 where the PDF shows 4), hence the tolerances.
Money in millions of dollars unless noted.
"""
from datetime import date

N = 0


def chk(label, got, want, tol=5e-3):
    """Assert |got - want| <= tol (absolute); count the check."""
    global N
    assert abs(got - want) <= tol, f"{label}: got {got!r}, want {want!r} (tol {tol})"
    N += 1


# ---- Ex 1: G&T 2.7, 2.9 (dollars) ----
resets = [(date(1999, 3, 4), date(1999, 9, 4), 0.09, 47500, 48555.56),
          (date(1999, 9, 4), date(2000, 3, 4), 0.0875, 46250, 46763.89),
          (date(2000, 3, 4), date(2000, 9, 4), 0.09125, 48125, 49194.44)]
for d0, d1, libor, half, act in resets:
    r = libor + 0.005
    chk(f"1 half-year {d1}", 1e6 * r / 2, half)
    chk(f"1 act/360 {d1}", 1e6 * r * (d1 - d0).days / 360, act)
chk("1 days 1", (date(1999, 9, 4) - date(1999, 3, 4)).days, 184, 0)
chk("1 days 2", (date(2000, 3, 4) - date(1999, 9, 4)).days, 182, 0)
chk("1 days 3", (date(2000, 9, 4) - date(2000, 3, 4)).days, 184, 0)
chk("1 G&T 2.9 rate %", 6 + 0.5, 6.5)

# ---- Ex 5: Higgins 6.7 ----
ebit = 42 / 0.7 + 10; chk("5 EBIT", ebit, 70.0)
chk("5 EBT before new financing", 42 / 0.7, 60.0)
int_d = 10 + 0.04 * 50; chk("5 interest debt", int_d, 12.0)
chk("5a TIE debt", ebit / int_d, 5.83)
chk("5b grossed-up principal debt", 20 / 0.7, 28.57)
chk("5b TBC debt", ebit / (int_d + 20 / 0.7), 1.73)
chk("5c EPS debt", (ebit - int_d) * 0.7 / 20, 2.03)
chk("5d TIE equity", ebit / 10, 7.0)
chk("5d grossed-up principal equity", 15 / 0.7, 21.43)
chk("5d TBC equity", ebit / (10 + 15 / 0.7), 2.23)
chk("5d EPS equity", (ebit - 10) * 0.7 / 22, 1.91)
chk("5d proceeds", 2 * 25, 50.0)
chk("5 EBIT can fall TIE debt %", 100 * (1 - int_d / ebit), 82.86)
chk("5 EBIT can fall TBC debt %", 100 * (1 - (int_d + 20 / 0.7) / ebit), 42.04)
chk("5 EBIT can fall TIE equity %", 100 * (1 - 10 / ebit), 85.71)
chk("5 EBIT can fall TBC equity %", 100 * (1 - (10 + 15 / 0.7) / ebit), 55.10)
cross = (12 * 22 - 10 * 20) / 2; chk("5 crossover EBIT", cross, 32.0)
chk("5 EPS at crossover", (cross - 12) * 0.7 / 20, (cross - 10) * 0.7 / 22, 1e-12)

# ---- Ex 6: Tirole 9.6, numerical illustration ----
pH, pL, b9, B9, c9, RS, RF = .8, .5, .3, 1.2, .15, 10, 2
dp = pH - pL
RSm = c9 / dp; chk("6 RSm", RSm, 0.5)
chk("6 RSb", b9 / dp, 1.0)
chk("6 monitor rent", pH * RSm - c9, 0.25)
chk("6 pledgeable monitored", pH * (RS - (b9 + c9) / dp) + (1 - pH) * RF, 7.2)
chk("6 pledgeable unmonitored", pH * (RS - B9 / dp) + (1 - pH) * RF, 5.2)
chk("6 (b+c)/dp", (b9 + c9) / dp, 1.5)
chk("6 B/dp", B9 / dp, 4.0)
for RFm in (0.0, 0.3, 1.0):  # rent rises one for one with the failure payment
    chk(f"6 rent RFm={RFm}", pH * (RFm + c9 / dp) + (1 - pH) * RFm - c9, RFm + 0.25)

# ---- Ex 7: original, borrowing base vs earnings-based limits ----
def bbase(ppe, inv, rec, s=1.0):
    return s * (0.30 * ppe + 0.45 * inv + 0.65 * rec)


firms = {"C": (400, 150, 100, 90), "S": (40, 0, 60, 120), "T": (30, 20, 10, -5)}
chk("7a BB Castwell", bbase(*firms["C"][:3]), 252.5)
chk("7a BB Codeline", bbase(*firms["S"][:3]), 51.0)
chk("7a BB Castwell PPE part", 0.3 * 400, 120.0)
chk("7a BB Castwell inv part", 0.45 * 150, 67.5)
chk("7a BB Castwell rec part", 0.65 * 100, 65.0)
chk("7a BB Codeline PPE part", 0.3 * 40, 12.0)
chk("7a BB Codeline rec part", 0.65 * 60, 39.0)
for k, lev, icr in [("C", 360, 500), ("S", 480, 666.67)]:
    e = firms[k][3]
    chk(f"7b lev {k}", 4 * e, lev)
    chk(f"7b icr {k}", e / (3 * 0.06), icr)
chk("7b Castwell CF part", 360 - 252.5, 107.5)
chk("7b Codeline CF part", 480 - 51, 429.0)
chk("7c BB Castwell", bbase(*firms["C"][:3], 0.8), 202.0)
chk("7c BB Codeline", bbase(*firms["S"][:3], 0.8), 40.8)
chk("7c Castwell CF part", 360 - 202, 158.0)
chk("7c Codeline CF part", 480 - 40.8, 439.2)
chk("7c advance PPE", 0.8 * 0.30, 0.24)
chk("7c advance inv", 0.8 * 0.45, 0.36)
chk("7c advance rec", 0.8 * 0.65, 0.52)
chk("7d EBITDA Castwell", 0.75 * 90, 67.5)
chk("7d EBITDA Codeline", 0.75 * 120, 90.0)
chk("7d lev Castwell", 4 * 67.5, 270.0)
chk("7d lev Codeline", 4 * 90, 360.0)
chk("7d icr Castwell", 67.5 / 0.18, 375.0)
chk("7d icr Codeline", 90 / 0.18, 500.0)
chk("7d Castwell ratio before", 300 / 90, 3.33)
chk("7d Castwell ratio after", 300 / 67.5, 4.44)
chk("7d Castwell coverage after", 67.5 / (0.06 * 300), 3.75)
chk("7d Castwell excess debt", 300 - 270, 30.0)
chk("7e icr Castwell 9%", 90 / 0.27, 333.33)
chk("7e icr Codeline 9%", 120 / 0.27, 444.44)
chk("7e fall %", 100 * (1 - (90 / 0.27) / 360), 7.41)
chk("7e threshold rate %", 100 / 12, 8.33)
chk("7f BB Tinytool", bbase(*firms["T"][:3]), 24.5)
chk("7f BB Tinytool shock", bbase(*firms["T"][:3], 0.8), 19.6)
chk("7f fall Tinytool", 24.5 - 19.6, 4.9)


# ---- Ex 8: original, Chapter 11 vs Chapter 7 ----
def ch11(abl, lv, tl, bonds, gcv):
    a_sec = min(abl, lv); a_def = abl - a_sec
    tl_sec = min(tl, gcv - a_sec); tl_def = tl - tl_sec
    rest = gcv - a_sec - tl_sec
    k = min(1.0, rest / (bonds + a_def + tl_def))
    return a_sec + k * a_def, tl_sec + k * tl_def, k * bonds, k


abl_, tl_, b_ = 120, 300, 200
a, t, b, k = ch11(120, 100, 300, 200, 450)
chk("8a TL collateral", 450 - 100, 350.0)
chk("8a residual", 450 - 100 - 300, 50.0)
chk("8a unsecured pool", 200 + 20, 220.0)
chk("8a k %", 100 * k, 22.73)
chk("8a ABL deficiency payoff", k * 20, 4.55)
chk("8a ABL payoff", a, 104.55)
chk("8a bonds payoff", b, 45.45)
chk("8a ABL rec %", 100 * a / abl_, 87.12)
chk("8a TL rec %", 100 * t / tl_, 100.0)
chk("8a bonds rec %", 100 * b / b_, 22.73)
chk("8a total", a + t + b, 450.0)
# Chapter 7: ABL takes its collateral, blanket lien takes the other 120, nothing left
chk("8b ABL rec %", 100 * 100 / 120, 83.33)
chk("8b TL rec %", 100 * 120 / 300, 40.0)
chk("8b TL deficiency", 300 - 120, 180.0)
chk("8b total", 100 + 120, 220.0)
chk("8b GCV - LV", 450 - 220, 230.0)
chk("8c value %", 100 * (140 + 20) / 220, 72.73)
chk("8c number %", 100 * 13 / 31, 41.94)
a, t, b, k = ch11(120, 70, 300, 200, 450)
chk("8d residual", 450 - 70 - 300, 80.0)
chk("8d pool", 200 + 50, 250.0)
chk("8d k %", 100 * k, 32.0)
chk("8d ABL payoff", a, 86.0)
chk("8d ABL rec %", 100 * a / abl_, 71.67)
chk("8d bonds payoff", b, 64.0)
chk("8d TL rec %", 100 * t / tl_, 100.0)
a, t, b, k = ch11(120, 100, 300, 200, 380)
chk("8e TL collateral", 380 - 100, 280.0)
chk("8e ABL rec %", 100 * a / abl_, 83.33)
chk("8e TL rec %", 100 * t / tl_, 93.33)
chk("8e bonds rec %", 100 * b / b_, 0.0)
chk("8e TL deficiency", 300 - 280, 20.0)

# ---- Ex 9: original, reading the evidence ----
for lab, beta, se, t in [("ABL", .114, .020, 5.70), ("UCF", -.029, .020, -1.45), ("SCF", -.011, .017, -0.65),
                         ("Total", .092, .026, 3.54), ("Large", -.009, .034, -0.26), ("Small", .163, .033, 4.94)]:
    chk(f"9a t {lab}", beta / se, t)
chk("9a CI large lo", -.009 - 1.96 * .034, -0.0756, 5e-5)
chk("9a CI large hi", -.009 + 1.96 * .034, 0.0576, 5e-5)
chk("9a CI small lo", .163 - 1.96 * .033, 0.0983, 5e-5)
chk("9a CI small hi", .163 + 1.96 * .033, 0.2277, 5e-5)
se_d = (.033 ** 2 + .034 ** 2) ** 0.5
chk("9a diff", .163 - (-.009), 0.172, 1e-9)
chk("9a se diff", se_d, 0.0474, 5e-5)
chk("9a z diff", .172 / se_d, 3.63)
chk("9b small $10m", .163 * 10, 1.63)
chk("9b large $10m", -.009 * 10, -0.09)
chk("9c sum of types", .114 - .029 - .011, 0.074, 1e-9)
chk("9c gap", .092 - 0.074, 0.018, 1e-9)
chk("9d ABL +0.10 LV pp", 53.860 * 0.10, 5.39)
chk("9d UCF +0.20 GCV pp", 33.438 * 0.20, 6.69)
chk("9d t ABL LV", 53.860 / 19.773, 2.72)
chk("9d t UCF LV", 2.547 / 30.578, 0.08)
chk("9d t UCF GCV", 33.438 / 3.274, 10.21)
chk("9e bp", (45 - 20) * 1, 25.0)
chk("9e $ per year (million)", 100 * 25 / 10000, 0.25)
chk("9f aggregate slope", 0.9 * (-.009) + 0.1 * .163, 0.0082, 5e-5)
chk("9f ratio to small %", 100 * 0.0082 / .163, 5.03)


# ---- Ex 10: original, pledgeable-income model ----
def model(A, r0, l, q, tau):
    P = (1 - q) * r0 + q * l * tau
    I = A / (1 - P); D = P * I; abl = l * tau * I
    return P, I, D, abl, D - abl


chk("10c q small", .163 / .30, 0.54)
chk("10c q large", -.009 / .30, -0.03)
chk("10c q large hi (CI)", (-.009 + 1.96 * .034) / .30, 0.19)
cases = {(0, .2): (0.50, 20.0, 10.0, 1.2, 8.8), (0, .6): (0.50, 20.0, 10.0, 3.6, 6.4),
         (.5, .2): (0.28, 13.89, 3.89, 0.83, 3.06), (.5, .6): (0.34, 15.15, 5.15, 2.73, 2.42)}
for (q, tau), want in cases.items():
    for lab, g, w in zip("P I D ABL CF".split(), model(10, .5, .3, q, tau), want):
        chk(f"10d {lab} q={q} tau={tau}", g, w)
chk("10d large tangible assets", 0.2 * 20, 4.0)
chk("10d large debt / tangible", 10 / 4, 2.5)
chk("10d small slope", (0.34 - 0.28) / 0.4, 0.15)
base_S = model(10, .5, .3, .5, .6)[1]
base_L = model(10, .5, .3, 0, .6)[1]
chk("10e(i) small I", model(10, .5, .24, .5, .6)[1], 14.75)
chk("10e(i) small P", model(10, .5, .24, .5, .6)[0], 0.322, 5e-4)
chk("10e(i) small %", 100 * (model(10, .5, .24, .5, .6)[1] / base_S - 1), -2.65)
chk("10e(i) large %", 100 * (model(10, .5, .24, 0, .6)[1] / base_L - 1), 0.0)
chk("10e(ii) small I", model(10, .4, .3, .5, .6)[1], 14.08)
chk("10e(ii) small P", model(10, .4, .3, .5, .6)[0], 0.29)
chk("10e(ii) small %", 100 * (model(10, .4, .3, .5, .6)[1] / base_S - 1), -7.04)
chk("10e(ii) large I", model(10, .4, .3, 0, .6)[1], 16.67)
chk("10e(ii) large %", 100 * (model(10, .4, .3, 0, .6)[1] / base_L - 1), -16.67)
for tau, I_new, pct in [(.2, 16.39, 18.03), (.6, 17.24, 13.79)]:
    chk(f"10f I tau={tau}", model(10, .5, .3, .25, tau)[1], I_new)
    chk(f"10f % tau={tau}", 100 * (model(10, .5, .3, .25, tau)[1] / model(10, .5, .3, .5, tau)[1] - 1), pct)
chk("10f P tau=.2", model(10, .5, .3, .25, .2)[0], 0.39)
chk("10f P tau=.6", model(10, .5, .3, .25, .6)[0], 0.42)

# ---- Ex 11: Tirole 4.1, numerical illustration ----
pH, pL, B, R, c, A, xi, I = .8, .5, .9, 10, .5, 2, .5, 7
dp = pH - pL
chk("11 dp", dp, 0.3)
chk("11 B/dp", B / dp, 3.0)
chk("11 pL B/dp >= c", pL * B / dp, 1.5)
chk("11 (i) pledgeable", pH * (R - B / dp) + A, 7.6)
chk("11 (i) Ub", pH * R - I + A - c, 2.5)
Rb = B / dp + xi * c - A; chk("11 (ii) Rb", Rb, 1.25)
pl2 = pH * (R - Rb) + (1 - pH) * (1 - xi) * A; chk("11 (ii) pledgeable", pl2, 7.2)
chk("11 (ii) maintain if no signal (work)", pH / (pH + (1 - pH) * (1 - xi)) * (Rb + A), 2.89)
chk("11 (ii) maintain if no signal (shirk)", pL / (pL + (1 - pL) * (1 - xi)) * (Rb + A), 2.17)
chk("11 (iii) no pledge", pH * (R - B / dp), 5.6)
chk("11 (iii) LHS", pH * xi * c, 0.2)
chk("11 (iii) RHS", (pH + (1 - pH) * (1 - xi)) * A, 1.8)
chk("11 (iii) A threshold", pH * xi * c / (pH + (1 - pH) * (1 - xi)), 0.22)
chk("11 (ii) cost of signal", pH * xi * c, 0.2)
chk("11 (ii) expected asset to lenders", (1 - pH) * (1 - xi) * A, 0.2)
chk("11 (ii) loss vs (i)", 7.6 - 7.2, 0.4)

# ---- Ex 12: Tirole 4.2, numerical illustration ----
pH, pL = .9, .3; dp = pH - pL
Ra, Ba, Rb_, Bb = 1.6, .5, 1.2, .12
r1a, r1b = pH * Ra, pH * Rb_
r0a, r0b = pH * (Ra - Ba / dp), pH * (Rb_ - Bb / dp)
chk("12 rho1a", r1a, 1.44); chk("12 rho0a", r0a, 0.69)
chk("12 rho1b", r1b, 1.08); chk("12 rho0b", r0b, 0.90)
chk("12 (3.8) a", pL * Ra + Ba, 0.98); chk("12 (3.8) b", pL * Rb_ + Bb, 0.48)
Ua, Ub_ = (r1a - 1) / (1 - r0a), (r1b - 1) / (1 - r0b)
chk("12 (i) Ua/A", Ua, 1.42); chk("12 (i) Ub/A", Ub_, 0.80)
chk("12 (i) B/N a", Ba / (r1a - 1), 1.14); chk("12 (i) B/N b", Bb / (r1b - 1), 1.50)
y = pH ** 2 / (pH ** 2 - pL ** 2); chk("12 y", y, 1.125, 1e-9)
chk("12 pH/dp", pH / dp, 1.5)
rta, rtb = r1a - y * Ba, r1b - y * Bb
chk("12 rho0 tilde a", rta, 0.8775, 5e-5); chk("12 rho0 tilde b", rtb, 0.945, 5e-5)
chk("12 LP ratio a", (r1a - 1) / (1 - rta), 3.59); chk("12 LP ratio b", (r1b - 1) / (1 - rtb), 1.45)
ratio = pH * Bb / (pL * Ba); chk("12 Ia/Ib", ratio, 0.72)
chk("12 Ib/Ia", 1 / ratio, 1.39)


def solve(ib_per_ia, A=1.0):
    """Max NPV for a given mix Ib = m*Ia; R2 is the smallest reward meeting the three ICs."""
    m = ib_per_ia
    R2 = max((Ba + Bb * m) / ((pH + pL) * dp), Ba / (pH * dp), Bb * m / (pH * dp))
    gap = (r1a - 1) + (r1b - 1) * m - pH ** 2 * R2
    Ia = A / -gap
    return (r1a - 1) * Ia + (r1b - 1) * m * Ia, Ia, m * Ia, R2 * Ia


npv, Ia, Ib, R2 = solve(1 / ratio)
chk("12 Ia", Ia, 5.03); chk("12 Ib", Ib, 6.98); chk("12 NPV", npv, 2.77)
chk("12 R2", R2, 4.66)
chk("12 agency cost per Ia", pH * Ba / dp, 0.75)
chk("12 IC both binds", (pH + pL) * dp * R2, Ba * Ia + Bb * Ib, 1e-9)
chk("12 IC alpha binds", pH * dp * R2, Ba * Ia, 1e-9)
assert pH * dp * R2 >= Bb * Ib; N += 1                     # IC on beta slack
grid = [i / 1000 for i in range(1, 30000)]
best = max(grid, key=lambda m: solve(m)[0])
chk("12 grid optimum Ib/Ia", best, 1.389, 2e-3)
npv_b, Ia_b, Ib_b, _ = solve(pH * Ba / (pL * Bb))
chk("12 other kink Ib/Ia", pH * Ba / (pL * Bb), 12.5)
chk("12 other kink NPV", npv_b, 1.78)
# the book's ranking with rho0 tilde can never reverse (1): same sign for any y > 0
for yy in (1.0, y, pH / dp, 3.0):  # y large enough that 1 - rho0 tilde > 0 for both
    assert ((r1a - 1) / (yy * Ba - (r1a - 1)) > (r1b - 1) / (yy * Bb - (r1b - 1))) == (Ba / (r1a - 1) < Bb / (r1b - 1))
    N += 1

print(f"PASS {N} checks")
