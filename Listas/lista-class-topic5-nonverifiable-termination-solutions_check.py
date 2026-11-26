"""Numeric checks for Listas/lista-class-topic5-nonverifiable-termination-solutions.tex.

Every number printed in the solutions is asserted here (absolute tolerance 1e-6 unless stated).
Run: python -I -X utf8 Listas/lista-class-topic5-nonverifiable-termination-solutions_check.py  -> PASS <n> checks
"""
from fractions import Fraction as Fr
from math import sqrt

N = 0


def chk(label, got, want, tol=1e-6):
    """Assert |got - want| <= tol (absolute) and count the check; label names the printed number."""
    global N
    assert abs(float(got) - float(want)) <= tol, f"{label}: got {got!r}, want {want!r}"
    N += 1


# ---- Ex 1: Ross 16, Q8 -- illustrative threat-of-reorganization numbers ----
V, D, V_court, D_court = 100, 90, 92, 75
chk("1 equity if pays", V - D, 10)
chk("1 equity in court", V_court - D_court, 17)
chk("1 deadweight cost", V - V_court, 8)
offer = 76
chk("1 equity after settlement", V - offer, 24)
chk("1 concession", D - offer, 14)
assert V_court - D_court > V - D          # threat credible
assert offer > D_court                     # creditors accept
N += 2

# ---- Ex 2: Amaro 5.1.6 #1 -- affine representation ----
t0, t1 = Fr(1, 10), Fr(4, 10)              # t(s,0), t(s,1)
ts, tps = t1 - t0, t0
chk("2 t_s", ts, 0.3)
chk("2 t'_s", tps, 0.1)
y = Fr(7, 10)
chk("2 E[t] direct", y * t1 + (1 - y) * t0, 0.31)
chk("2 E[t] affine", ts * y + tps, 0.31)

# ---- Example E (entrepreneur control; ex 3 and 5) ----
ygg, ygb, ybb, ybg = Fr(9, 10), Fr(5, 10), Fr(6, 10), Fr(3, 10)
lgg, lgb, lbb, lbg = Fr(2, 10), Fr(1, 10), Fr(1, 10), Fr(3, 10)
q, bg, bb = Fr(1, 2), Fr(8, 10), Fr(2, 10)
assert ygg + lgg > ygb + lgb and ybb + lbb > ybg + lbg and lbb < lbg
N += 1
that = (lbg - lbb) / (ybb - ybg)
chk("E t_hat", that, Fr(2, 3))
chk("E NPV", q * ygg + (1 - q) * ybb, 0.75)

chk("3 total theta_g a_g", ygg + lgg, 1.1)
chk("3 total theta_g a_b", ygb + lgb, 0.6)
chk("3 total theta_b a_b", ybb + lbb, 0.7)
chk("3 total theta_b a_g", ybg + lbg, 0.6)
# Ex 3 (a): t_s = 1.2 vs 1 vs 0 in theta_b
chk("3a inv payoff t=1.2", (1 - Fr(12, 10)) * ybb, -0.12)
chk("3a inv payoff t=1", (1 - 1) * ybb, 0)
chk("3a inv payoff t=0 (a_g chosen)", ybg, 0.3)
# Ex 3 (b): fixed fee 0.05 lowers investor payoff one for one
pi2 = q * ygg + (1 - q) * ybg
chk("3b pi2", pi2, 0.6)
chk("3b pi2 with t'=0.05", pi2 - Fr(5, 100), 0.55)

# ---- Ex 4: Prop 5.1.3, comonotone monetary returns (same y's as Example E), K = 0.5 ----
K4 = Fr(1, 2)
E4 = q * ygg + (1 - q) * ybb
tbar = 1 - K4 / E4
chk("4 tbar", tbar, Fr(1, 3))
chk("4 theta_g a_g", (1 - tbar) * ygg, 0.6)
chk("4 theta_g a_b", (1 - tbar) * ygb, Fr(1, 3))
chk("4 theta_b a_b", (1 - tbar) * ybb, 0.4)
chk("4 theta_b a_g", (1 - tbar) * ybg, 0.2)
chk("4 expected", q * (1 - tbar) * ygg + (1 - q) * (1 - tbar) * ybb, 0.5)

# ---- Ex 5: pi_1..pi_3 (Example E) and pi_4 (Example I) ----
pi1 = q * (1 - that) * ygg + (1 - q) * (1 - that) * ybb
pi3 = q * (bg * ygg + (1 - bg) * ygg * (1 - that)) + (1 - q) * (bb * ybg + (1 - bb) * ybb * (1 - that))
chk("5 pi1", pi1, 0.25)
chk("5 pi2", pi2, 0.6)
chk("5 pi3 theta_g part", bg * ygg + (1 - bg) * ygg * (1 - that), 0.78)
chk("5 pi3 theta_b part", bb * ybg + (1 - bb) * ybb * (1 - that), 0.22)
chk("5 pi3", pi3, 0.5)
# entrepreneur choices behind pi3 (s = 0, t = t_hat)
chk("5 E theta_g a_g s=0", that * ygg + lgg, 0.8)
chk("5 E theta_g a_b s=0", that * ygb + lgb, Fr(13, 30))
chk("5 E theta_b a_b s=0", that * ybb + lbb, 0.5)
chk("5 E theta_b a_g s=0", that * ybg + lbg, 0.5)
# Example I (investor control, y^g_g < y^g_b)
Iygg, Iygb, Iybb, Iybg = Fr(6, 10), Fr(8, 10), Fr(6, 10), Fr(3, 10)
Ilgg, Ilgb, Ilbb, Ilbg = Fr(5, 10), Fr(1, 10), Fr(1, 10), Fr(1, 10)
assert Iygg + Ilgg > Iygb + Ilgb and Iybb + Ilbb > Iybg + Ilbg
N += 1
pi4 = (q * Iygb + (1 - q) * Iybb) * Iygg / Iygb
chk("5 pi4", pi4, 0.525)
chk("5 pi4 ratio", Iygg / Iygb, 0.75)
chk("5 pi4 bracket", q * Iygb + (1 - q) * Iybb, 0.7)
chk("5 key-typo value", Iygg / Iygb * (q * Iygg + (1 - q) * Iybb), 0.45)

# ---- Ex 6: Prop 5.1.4 with Example I ----
def that_s(t):
    """Largest renegotiated share t_hat_s that still makes the investor pick a_g in theta_g."""
    return 1 - (1 - t) * Iygb / Iygg

def inv_payoff(t):
    """Investor's expected payoff under investor control with share t (renegotiation if feasible)."""
    return q * (1 - t) * Iygb + (1 - q) * (1 - t) * Iybb

chk("6 t_min", 1 - Iygg / Iygb, 0.25)
chk("6 t_hat_s at t=0.1", that_s(Fr(1, 10)), -0.2)
chk("6 payoff t=0.1 (inefficient)", inv_payoff(Fr(1, 10)), 0.63)
chk("6 t_hat_s at t=0.25", that_s(Fr(1, 4)), 0)
chk("6 theta_g investor t=0.25", (1 - Fr(1, 4)) * Iygb, 0.6)
chk("6 theta_b investor t=0.25", (1 - Fr(1, 4)) * Iybb, 0.45)
chk("6 payoff t=0.25", inv_payoff(Fr(1, 4)), 0.525)
chk("6 t_hat_s at t=0.4", that_s(Fr(4, 10)), 0.2)
chk("6 theta_g investor t=0.4", (1 - Fr(4, 10)) * Iygb, 0.48)
chk("6 theta_b investor t=0.4", (1 - Fr(4, 10)) * Iybb, 0.36)
chk("6 payoff t=0.4", inv_payoff(Fr(4, 10)), 0.42)
chk("6 E after reneg", that_s(Fr(1, 4)) * Iygg + Ilgg, 0.5)
chk("6 E without reneg", Fr(1, 4) * Iygb + Ilgb, 0.3)
chk("6 total a_g", Iygg + Ilgg, 1.1)
chk("6 total a_b", Iygb + Ilgb, 0.9)
chk("6 surplus gain theta_g", (Iygg + Ilgg) - (Iygb + Ilgb), 0.2)

# ---- Ex 7: Tirole 10.1 illustration ----
p1H, p1L, r, L7, pH, pL, R7, B7, B0 = 0.9, 0.5, 2.0, 3.0, 0.8, 0.4, 10.0, 1.6, 1.2
dp = pH - pL
chk("7 B/dp", B7 / dp, 4)
Rb = 5.0
IA = p1H * r + (1 - p1H) * L7 + p1H * pH * (R7 - Rb)
chk("7 I-A", IA, 5.7)
chk("7 pH(R-Rb*)", pH * (R7 - Rb), 4)
chk("7 date-1 IC lhs", (p1H - p1L) * pH * Rb, 1.6)
chk("7 pH(R-B/dp)", pH * (R7 - B7 / dp), 4.8)
chk("7 d upper L/pH", L7 / pH, 3.75)
d = 1.5
chk("7 debt continue", pH * d, 1.2)
chk("7 debt liquidate", min(L7, d), 1.5)
chk("7 E gross payoff", p1H * pH * Rb, 3.6)
chk("7 bonus needed w/o termination", B0 / (p1H - p1L), 3)
chk("7 p1H r", p1H * r, 1.8)
chk("7 (1-p1H)L", (1 - p1H) * L7, 0.3)
chk("7 p1H pH (R-Rb)", p1H * pH * (R7 - Rb), 3.6)
# (iii) Rb* = B/dp = 4
Rb3 = B7 / dp
IA3 = p1H * r + (1 - p1H) * L7 + p1H * pH * (R7 - Rb3)
chk("7iii I-A", IA3, 6.42)
chk("7iii p1H pH (R-Rb)", p1H * pH * (R7 - Rb3), 4.32)
chk("7iii IC lhs", (p1H - p1L) * pH * Rb3, 1.28)
rb = 0.5
chk("7iii pledgeable with bonus", IA3 - p1H * rb, 5.97)
chk("7iii bonus cost", p1H * rb, 0.45)
chk("7iii bonus incentive", (p1H - p1L) * rb, 0.2)
dRb = rb / pH
chk("7iii deferred dRb", dRb, 0.625)
chk("7iii deferred incentive", (p1H - p1L) * pH * dRb, 0.2)
chk("7iii deferred cost", p1H * pH * dRb, 0.45)

# ---- Ex 8: Tirole 4.11 illustration, s ~ U[0,1] ----
R8, BD, L8, IA8 = 10.0, 4.0, 3.0, 3.7
def pledge(s):
    """Investors' expected income: int_s^1 x (R - B/dp) dx + s L, uniform density."""
    return (R8 - BD) * (1 - s * s) / 2 + s * L8

def value(s):
    """Expected gross value: int_s^1 x R dx + s L."""
    return R8 * (1 - s * s) / 2 + s * L8

chk("8 s_FB", L8 / R8, 0.3)
chk("8 s_max pledge", L8 / (R8 - BD), 0.5)
chk("8 max pledge", pledge(0.5), 3.75)
chk("8 pledge at FB", pledge(0.3), 3.63)
s8 = (3 - sqrt(0.6)) / 6
chk("8 s*", s8, 0.370901, 1e-6)
chk("8 breakeven", pledge(s8), IA8)
chk("8 disc", 9 - 4 * 3 * 0.7, 0.6)
chk("8 s*R", s8 * R8, 3.709006, 1e-6)
chk("8 s*(R-B/dp)", s8 * (R8 - BD), 2.225403, 1e-6)
mu8 = (s8 * R8 - L8) / (L8 - s8 * (R8 - BD))
chk("8 mu", mu8, 0.915322, 1e-6)
chk("8 formula", (1 + mu8) * L8 / (R8 + mu8 * (R8 - BD)), s8)
chk("8 value s*", value(s8), 5.424866, 1e-6)
chk("8 value FB", value(0.3), 5.45)
chk("8 loss", value(0.3) - value(s8), 0.025134, 1e-6)
# (iii)
s1, s2, IA8b = 0.4, 0.8, 4.0
chk("8iii s2(R-B/dp)", s2 * (R8 - BD), 4.8)
Rbs = R8 - IA8b / s2
chk("8iii Rb*", Rbs, 5)
chk("8iii s2 Rb*", s2 * Rbs, 4)
chk("8iii s1(R-B/dp)", s1 * (R8 - BD), 2.4)
s1b = 0.6
chk("8iii s1'(R-B/dp)", s1b * (R8 - BD), 3.6)
chk("8iii rent after reneg", s1b * BD, 2.4)
chk("8iii B0 bound with reneg", s2 * Rbs - s1b * BD, 1.6)

# ---- Ex 9: Tirole 5.3 illustration: g = 1, g~ = 3(1-L)^2 on [0,1], mu = nu = 1 ----
rho1, rho0 = 1.5, 0.9
def ell(x):
    """Likelihood ratio 1 - g~/g for g = 1, g~ = 3(1-x)^2."""
    return 1 - 3 * (1 - x) ** 2

def rho9(x, mu=1.0, nu=1.0):
    """Commitment threshold rho*(L) of Exercise 5.3."""
    return -x + (rho1 + mu * rho0 + nu * (rho1 - rho0) * ell(x)) / (1 + mu)

chk("9 E[ell]", sum(ell((k + 0.5) / 20000) for k in range(20000)) / 20000, 0, 1e-6)
chk("9 ell(0)", ell(0), -2)
chk("9 ell(1)", ell(1), 1)
chk("9 rho*(0)", rho9(0), 0.6)
chk("9 rho*(1)", rho9(1), 0.5)
chk("9 rho1-1", rho1 - 1, 0.5)
L0 = 1 - sqrt(2 / 3)
chk("9 L0", L0, 0.183503, 1e-6)
chk("9 rho*(L0)", rho9(L0), 0.716497, 1e-6)
chk("9 rho0-L0", rho0 - L0, 0.716497, 1e-6)
chk("9 slope(0)", -1 + 0.3 * 6 * (1 - 0), 0.8)
chk("9 slope(1)", -1 + 0.3 * 6 * (1 - 1), -1)
chk("9 const", (rho1 + rho0) / 2, 1.2)
chk("9 coef", (rho1 - rho0) / 2, 0.3)
chk("9 -1/nu", -1 / 1.0, -1)

# ---- Ex 10: Tirole 5.4 illustration: same densities on R_L in [0,1], mu = nu = 1.5 ----
mu10 = nu10 = 1.5
c10 = (rho1 + mu10 * rho0) / (1 + mu10)
k10 = nu10 * (rho1 - rho0) / (1 + mu10)
chk("10 const", c10, 1.14)
chk("10 coef", k10, 0.36)
chk("10 top", c10 + k10 * ell(1), rho1)
chk("10 -1/nu", -1 / nu10, -2 / 3)
RL0 = 1 - sqrt(5 / 9)
chk("10 threshold", RL0, 0.254644, 1e-6)
chk("10 boundary", c10 + k10 * ell(RL0), rho0)
chk("10 at 0", c10 + k10 * ell(0), 0.42)

print(f"PASS {N} checks")
