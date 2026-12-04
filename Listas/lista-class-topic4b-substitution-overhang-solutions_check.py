"""Numeric checks for Listas/lista-class-topic4b-substitution-overhang-solutions.tex.

Run: python -I -X utf8 Listas/lista-class-topic4b-substitution-overhang-solutions_check.py  -> PASS <n> checks
Every number printed in the solutions is asserted here (absolute tolerance stated per check).
"""
from math import erf, exp, log, sqrt

N = 0


def chk(label, got, want, tol=1e-9):
    """Assert |got - want| <= tol (absolute); count the check."""
    global N
    assert abs(got - want) <= tol, f"{label}: got {got!r}, want {want!r} (tol {tol})"
    N += 1


def E(V, F): return max(V - F, 0)      # equity = call on V with strike F
def D(V, F): return min(V, F)          # debt = min(V, F)
def put(V, F): return max(F - V, 0)


# ---- Ex 1: Berk 21.14-21.15, slide 22-23 numbers (A = 500/200, prob .5, F = 300, r = 0) ----
hi, lo, F1 = 500, 200, 300
chk("1 A", .5 * hi + .5 * lo, 350)
chk("1 put", .5 * put(hi, F1) + .5 * put(lo, F1), 50)
chk("1 D = F - P", F1 - 50, 250)
chk("1 D direct", .5 * D(hi, F1) + .5 * D(lo, F1), 250)
chk("1 E = A - F + P", 350 - F1 + 50, 100)
chk("1 E call", .5 * E(hi, F1) + .5 * E(lo, F1), 100)

# ---- Ex 2: G&T 16.8 ----
A_, B_ = (120, 90), (140, 60)
chk("2 EV A", .5 * sum(A_), 105); chk("2 EV B", .5 * sum(B_), 100)
chk("2 NPV A", 105 - 100, 5); chk("2 NPV B", 100 - 100, 0)
chk("2 E_A(85)", .5 * E(120, 85) + .5 * E(90, 85), 20)
chk("2 E_B(85)", .5 * E(140, 85) + .5 * E(60, 85), 27.5)
chk("2 D_A(85)", .5 * D(120, 85) + .5 * D(90, 85), 85)
chk("2 D_B(85)", .5 * D(140, 85) + .5 * D(60, 85), 72.5)
chk("2 transfer", 85 - 72.5, 12.5)
chk("2 equity gain from switching", 27.5 - 20, 7.5)
chk("2 transfer - NPV loss", 12.5 - 5, 7.5)
chk("2 equity outlay if bond priced at 72.5", 100 - 72.5, 27.5)
chk("2 equity NPV, rational pricing", 27.5 - 27.5, 0)
chk("2 equity outlay if committed to A", 100 - 85, 15)
chk("2 equity NPV, commitment", 20 - 15, 5)

# ---- Ex 3: Berk 15.3 ----
cash, rec, inv, cl = 10, 8, 5, 19
chk("3 current assets", cash + rec + inv, 23)
chk("3 quick assets", 23 - inv, 18)
chk("3 quick ratio", 18 / cl, 0.947, 5e-4)
chk("3 max D from ratio", 18 - 1.0 * cl, -1)
chk("3 shortfall", cl - 18, 1)
chk("3 max dividend", max(0, min(70, 18 - cl)), 0)

# ---- Ex 4: Ross CQ 16.9 (Continental), slide 22-30 numbers ----
chk("4 E no project", .5 * E(500, 300) + .5 * E(200, 300), 100)
chk("4 D no project", .5 * D(500, 300) + .5 * D(200, 300), 250)
chk("4 E reneg + invest", .5 * E(600, 280) + .5 * E(300, 280), 170)
chk("4 E net", 170 - 60, 110)
chk("4 D reneg + invest", .5 * D(600, 280) + .5 * D(300, 280), 280)
chk("4 joint gain", (110 - 100) + (280 - 250), 40)
chk("4 E reneg no invest", .5 * E(500, 280) + .5 * E(200, 280), 110)
chk("4 D reneg no invest", .5 * D(500, 280) + .5 * D(200, 280), 240)
chk("4 pure transfer", (110 - 100) + (240 - 250), 0)

# ---- Ex 5: Amaro 3.1.5 #10, slide overhang firm + 60 cash ----
def vals(h, l, F=300): return .5 * E(h, F) + .5 * E(l, F), .5 * D(h, F) + .5 * D(l, F)
chk("5 dividend: E", 60 + vals(500, 200)[0], 160); chk("5 dividend: D", vals(500, 200)[1], 250)
chk("5 invest: E", vals(600, 300)[0], 150); chk("5 invest: D", vals(600, 300)[1], 300)
chk("5 hold: E", vals(560, 260)[0], 130); chk("5 hold: D", vals(560, 260)[1], 280)
chk("5 total dividend", 160 + 250, 410); chk("5 total invest", 150 + 300, 450)
chk("5 total hold", 130 + 280, 410)
chk("5 gamble EV", .5 * 110, 55); chk("5 gamble NPV", 55 - 60, -5)
chk("5 gamble: E", vals(610, 200)[0], 155); chk("5 gamble: D", vals(610, 200)[1], 250)
chk("5 total gamble", 155 + 250, 405)
chk("5 D loss from dividend vs invest", 300 - 250, 50)

# ---- Ex 6: G&T 16.9 (per $100) ----
chk("6 PV at 8%", 110 / 1.08, 101.85, 5e-3)
chk("6 NPV at 8%", 110 / 1.08 - 100, 1.85, 5e-3)
chk("6 promised at 12%", 100 * 1.12, 112)
chk("6 shortfall", 110 - 112, -2)
chk("6 rate", 0.08 + 0.04, 0.12)

# ---- Ex 7: G&T 17.12 ($ million) ----
E0, D0 = 2 * 3, 0.60 * 50
chk("7 E0", E0, 6); chk("7 D0", D0, 30); chk("7 V0", E0 + D0, 36)
D1 = 1.2 * D0
chk("7 D1", D1, 36); chk("7 dD", D1 - D0, 6)
for G, old in ((0, 0), (6, 6)):
    V1 = E0 + D0 + 10 + G
    chk(f"7 V1 G={G}", V1, 46 + G)
    chk(f"7 E1 G={G}", V1 - D1, 10 + G)
    chk(f"7 old equity G={G}", V1 - D1 - 10, old)
chk("7 breakeven G", D1 - D0, 6)
chk("7 price at G=6", 6 / 2, 3)
chk("7 new shares at G=6 (m)", 10 / 3, 3.333, 5e-4)
chk("7 fraction to new at G=0", 10 / (10 + 0), 1)

# ---- Ex 8: G&T 13.12 / Example 13.17 ($ million) ----
up, dn, Fold, r = 110, 71.5, 77, 0.10
chk("8 V0", (.5 * up + .5 * dn) / 1.1, 82.5)
chk("8 Dold0", (.5 * Fold + .5 * dn) / 1.1, 67.5)
chk("8 E0", (.5 * (up - Fold)) / 1.1, 15)
cf = 31.62; up1, dn1 = up + cf, dn + cf
chk("8 up1", up1, 141.62); chk("8 dn1", dn1, 103.12)
chk("8 V1", (.5 * up1 + .5 * dn1) / 1.1, 111.2455, 5e-5)
chk("8 NPV", cf / 1.1 - 28.23, 0.5155, 5e-5)
chk("8 V1 - new debt", (.5 * up1 + .5 * dn1) / 1.1 - 28.23, 83.0155, 5e-5)
target = 28.23 * 1.1
chk("8 target", target, 31.053, 1e-9)
# quadratic: .5F^2 + (.5*77 + .5*103.12 - target)F - target*77 = 0
a, b, c = .5, .5 * 77 + .5 * dn1 - target, -target * 77
chk("8 b", b, 59.007, 1e-9); chk("8 c", c, -2391.081, 1e-9)
Fn = (-b + sqrt(b * b - 4 * a * c)) / (2 * a)
chk("8 F", Fn, 31.8995, 5e-5)
chk("8 check F", (.5 * Fn + .5 * Fn / (Fn + Fold) * dn1) / 1.1, 28.23, 1e-9)
chk("8 total face", Fold + Fn, 108.8995, 5e-5)
share_old = Fold / (Fold + Fn)
chk("8 old share", share_old, 0.70707, 5e-6)
chk("8 old payoff down", share_old * dn1, 72.9135, 5e-5)
Dold1 = (.5 * Fold + .5 * share_old * dn1) / 1.1
chk("8 Dold1", Dold1, 68.1425, 5e-5)
chk("8 gain", Dold1 - 67.5, 0.6425, 5e-5)
E1 = .5 * (up1 - Fold - Fn) / 1.1
chk("8 E1", E1, 14.8730, 5e-5)
chk("8 equity loss", 15 - E1, 0.1270, 5e-5)
chk("8 decomposition", (cf / 1.1 - 28.23) + (15 - E1), Dold1 - 67.5, 1e-9)
chk("8 identity V1", Dold1 + E1 + 28.23, (.5 * up1 + .5 * dn1) / 1.1, 1e-9)
chk("8 yield", Fn / 28.23 - 1, 0.13, 5e-4)
chk("8 book gap", 0.6425 - 0.636, 0.0065, 1e-12)
# the book's 636,000: down-state payoff rounded to 72.9 before discounting
chk("8 book figure from 72.9", .5 * (72.9 - 71.5) / 1.1, 0.63636, 5e-6)
chk("8 down-state gain", .5 * (share_old * dn1 - 71.5) / 1.1, Dold1 - 67.5, 1e-9)
# with the book's rounded F = 31.90
chk("8 Dold1 at F=31.90", (.5 * 77 + .5 * 77 / 108.9 * 103.12) / 1.1 - 67.5, 0.6423, 5e-5)

# ---- Ex 9: Amaro 3.1.5 #8 ----
# discrete check on slide numbers
def Bk(K): return .5 * min(500, K) + .5 * min(200, K)
chk("9 B(300)", Bk(300), 250); chk("9 dB/dF", (Bk(301) - Bk(299)) / 2, 0.5)
chk("9 elasticity", 0.5 * 300 / 250, 0.6)
Ncdf = lambda z: 0.5 * (1 + erf(z / sqrt(2)))
S, K, s, rr, T = 100, 80, 0.4, 0.05, 1
d1 = (log(S / K) + (rr + s * s / 2) * T) / (s * sqrt(T)); d2 = d1 - s * sqrt(T)
chk("9 d1", d1, 0.8829, 5e-5); chk("9 d2", d2, 0.4829, 5e-5)
chk("9 N(d1)", Ncdf(d1), 0.8113, 5e-5); chk("9 N(d2)", Ncdf(d2), 0.6854, 5e-5)
C = S * Ncdf(d1) - K * exp(-rr * T) * Ncdf(d2)
chk("9 C", C, 28.976, 5e-4); chk("9 B", S - C, 71.024, 5e-4)
chk("9 PV(F)", K * exp(-rr * T), 76.098, 5e-4)
chk("9 dB/dF", exp(-rr * T) * Ncdf(d2), 0.6520, 5e-5)
chk("9 elasticity BS", exp(-rr * T) * Ncdf(d2) * K / (S - C), 0.7344, 5e-5)
chk("9 S N(-d1)", S * (1 - Ncdf(d1)), 18.866, 5e-4)
chk("9 decomposition B", S * (1 - Ncdf(d1)) + K * exp(-rr * T) * Ncdf(d2), S - C, 1e-9)
def Bbs(KK):
    a1 = (log(S / KK) + (rr + s * s / 2) * T) / (s * sqrt(T)); a2 = a1 - s * sqrt(T)
    return S - (S * Ncdf(a1) - KK * exp(-rr * T) * Ncdf(a2))
chk("9 B(88)", Bbs(88), 75.901, 5e-4)
chk("9 % change B", Bbs(88) / Bbs(80) - 1, 0.0687, 5e-5)

# ---- Ex 10: Tirole 4.15, illustrative numbers ----
x, pS, pR, dp, R, Bp, LS, LR, I = .5, .6, .8, .2, 10, 1, 3, 1, 4
chk("10 equal NPV", (1 - x) * LS + x * pS * R, (1 - x) * LR + x * pR * R)
chk("10 gross value", (1 - x) * LS + x * pS * R, 4.5)
chk("10 NPV", 4.5 - I, 0.5)
chk("10 B/dp", Bp / dp, 5)
PS = x * pS * (R - Bp / dp) + (1 - x) * LS; PR = x * pR * (R - Bp / dp) + (1 - x) * LR
chk("10 PS", PS, 3.0); chk("10 PR", PR, 2.5)
chk("10 PS-PR", PS - PR, x * (pR - pS) * Bp / dp)
chk("10 PS-PR value", PS - PR, 0.5)
chk("10 A_s", I - PS, 1.0); chk("10 Abar", I - PR, 1.5)
rb = x * (pR - pS) * (Bp / dp) / (1 - x)
chk("10 r_b", rb, 1.0)
chk("10 P with r_b", PS - (1 - x) * rb, PR)
chk("10 ent payoff risky", x * pR * Bp / dp, 2.0)
chk("10 ent payoff safe", x * pS * Bp / dp, 1.5)
chk("10 ent payoff safe + rb", x * pS * Bp / dp + (1 - x) * rb, 2.0)
chk("10 pR>pS from equal NPV", (pR - pS) * x * R, (1 - x) * (LS - LR))
chk("10 L<pR", LR < pR * R, 1); chk("10 L<pS", LS < pS * R, 1)

print(f"PASS {N} checks")
