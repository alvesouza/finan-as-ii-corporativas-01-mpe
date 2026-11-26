"""Numeric checks for Listas/lista-class-topic4a-moral-hazard-rationing-solutions.tex.

Every number printed in the solutions is asserted here (examples are ours; the book exercises are symbolic).
Run: python -I -X utf8 Listas/lista-class-topic4a-moral-hazard-rationing-solutions_check.py  -> PASS <n> checks
"""
import math

N = 0


def chk(label, got, want, tol=1e-6):
    """Assert |got - want| <= tol (absolute); count the check."""
    global N
    assert abs(got - want) <= tol, f"{label}: got {got!r}, want {want!r} (tol {tol})"
    N += 1


# ---- Ex 1-2: Amaro de Matos 3.1.5 #1, #2. Example U(x, F) = x + 6 sqrt(F), Vbar = 100 ----
Vbar = 100.0
def F_star(a):  # FOC: -a + 3/sqrt(F) = 0
    return (3 / a) ** 2
def V(a):
    return Vbar - F_star(a)
for a, F, v in [(1, 9, 91), (0.75, 16, 84), (0.6, 25, 75), (0.5, 36, 64)]:
    chk(f"1 F*({a})", F_star(a), F)
    chk(f"1 V({a})", V(a), v)
    chk(f"1 FOC({a})", -a + 3 / math.sqrt(F), 0)
chk("1 dV/da at 0.5", 18 / 0.5 ** 3, 144)
chk("1 dV/da numeric", (V(0.5 + 1e-6) - V(0.5 - 1e-6)) / 2e-6, 144, 1e-3)
# Ex 2: sell 40%, alpha = 0.6
a2 = 0.6
chk("2 G_F at F*=9 equals (1-a)U1", -a2 * 1 + 3 / math.sqrt(9), (1 - a2) * 1)
chk("2 pays (1-a)V0", (1 - a2) * V(a2), 30)
chk("2 naive (1-a)V*", (1 - a2) * V(1), 36.4)
chk("2 overpayment", (1 - a2) * (V(1) - V(a2)), 6.4)
chk("2 utility no sale", V(1) + 6 * math.sqrt(9), 109)
chk("2 utility after sale", (1 - a2) * V(a2) + a2 * V(a2) + 6 * math.sqrt(F_star(a2)), 105)
chk("2 stake value", a2 * V(a2), 45)
chk("2 perk utility", 6 * math.sqrt(25), 30)
chk("2 residual loss", 109 - 105, 4)
chk("2 value drop", V(1) - V(a2), 16)
chk("2 extra perk utility", 30 - 18, 12)

# ---- Ex 3: Tirole 3.19 ----
pH, R, B, dp, A = 0.8, 1.5, 0.3, 0.4, 10.0
r1, r0 = pH * R, pH * (R - B / dp)
chk("3 rho1", r1, 1.2); chk("3 rho0", r0, 0.6)
chk("3 I", A / (1 - r0), 25); chk("3 Ub", (r1 - 1) * A / (1 - r0), 5)
for s, t, pl, out in [(0, 0, 0.6, 1.0), (0.2, 1 / 6, 0.4, 0.8), (0.3, 0.25, 0.3, 0.7)]:
    chk(f"3 budget s={s}", pH * t * R, s)
    chk(f"3 pledgeable/unit s={s}", pH * ((1 - t) * R - B / dp), pl)
    I3 = A / ((1 - s) - pl)
    chk(f"3 I s={s}", I3, 25)
    chk(f"3 outlay/unit s={s}", 1 - s, out)
    Rl = ((1 - s) * I3 - A) / pH
    Rb = (1 - t) * R * I3 - Rl
    chk(f"3 IC binds s={s}", dp * Rb, B * I3)
    chk(f"3 Ub s={s}", pH * Rb - A, 5)
chk("3 unbalanced I", A / (0.8 - 0.6), 50)
chk("3 unbalanced cost", 0.2 * 50, 10)

# ---- Ex 4: Tirole 4.3 ----
x, pH4, pL4, B4, R4, P4, I4 = 0.8, 0.75, 0.5, 3.0, 40.0, 20.0, 25.0
dp4 = pH4 - pL4
chk("4 B/dp", B4 / dp4, 12)
chk("4 NPV", x * pH4 * R4 + (1 - x) * P4 - I4, 3)
chk("4 (4.6) lhs", x * (pH4 * R4 - I4), 4); chk("4 (4.6) rhs", (1 - x) * (I4 - P4), 1)
P_full = x * pH4 * (R4 - B4 / dp4) + (1 - x) * P4
chk("4 pledgeable full", P_full, 20.8); chk("4 Abar full", I4 - P_full, 4.2)
P_keep = x * pH4 * (R4 - B4 / dp4)
chk("4 pledgeable keep", P_keep, 16.8); chk("4 Abar keep", I4 - P_keep, 8.2)
chk("4 distress part", (1 - x) * P4, 4)
chk("4 exchange rate", (1 - x) / (x * pH4), 1 / 3)
A4 = 6.0
RlS = (I4 - A4 - (1 - x) * P4) / (x * pH4)
chk("4 RlS", RlS, 25); chk("4 RbS", R4 - RlS, 15)
chk("4 Ub", x * pH4 * (R4 - RlS) - A4, 3)  # x pH RbS - A
chk("4 xpH RbS", x * pH4 * (R4 - RlS), 9)
chk("4 keep: max from success", x * pH4 * (R4 - B4 / dp4), 16.8)
chk("4 xpH", x * pH4, 0.6)
chk("4 investors need", I4 - A4, 19)
# brute force: max pledgeable over a grid of (RbS, RbF, rd) with IC
best = max(x * (pH4 * (R4 - s) - (1 - pH4) * f) + (1 - x) * (P4 - d)
           for s in [i / 4 for i in range(0, 161)] for f in [0, 1, 2] for d in [0, 5, 20]
           if dp4 * (s - f) >= B4 - 1e-12)
chk("4 grid max pledgeable", best, 20.8)

# ---- Ex 5: Tirole 3.16 ----
r1, r0, A = 1.6, 0.6, 10.0
chk("5 rho0 from pH,R,B/dp", 0.8 * (2 - 1.25), 0.6); chk("5 rho1", 0.8 * 2, 1.6)
phi = lambda c: (r1 - c) / (c - r0) * A
x5 = 0.8
chk("5 1/x", 1 / x5, 1.25)
chk("5 Ub risky", phi(1 / x5), 5.384615, 1e-6)
chk("5 Ub risky alt", (x5 * r1 - 1) / (1 - x5 * r0) * A, 5.384615, 1e-6)
chk("5 I risky", A / (1 - x5 * r0), 19.230769, 1e-6)
chk("5 x rho0", x5 * r0, 0.48)
chk("5 Ub safe 1.2", phi(1.2), 6.666667, 1e-6); chk("5 I safe 1.2", A / (1.2 - r0), 16.666667, 1e-6)
chk("5 Ub safe 1.3", phi(1.3), 4.285714, 1e-6)
chk("5 xX 1.2", x5 * 1.2, 0.96); chk("5 xX 1.3", x5 * 1.3, 1.04)
chk("5 completed risky", x5 * A / (1 - x5 * r0), 15.384615, 1e-6)
chk("5 x>1/rho1", 1 / r1, 0.625)
chk("5 NPV/completed risky", r1 - 1 / x5, 0.35); chk("5 mult risky", 1 / x5 - r0, 0.65)
chk("5 NPV/completed safe", r1 - 1.2, 0.4); chk("5 mult safe", 1.2 - r0, 0.6)
chk("5 safe 1.3 parts", (r1 - 1.3), 0.3); chk("5 safe 1.3 denom", 1.3 - r0, 0.7)

# ---- Ex 6: Tirole 4.12 ----
I6, R6, L6, pH6, pL6, B6, c6 = 100.0, 120.0, 40.0, 0.8, 0.5, 6.0, 2.0
dp6 = pH6 - pL6
chk("6 B/dp", B6 / dp6, 20); chk("6 c/(1-pH)", c6 / (1 - pH6), 10)
chk("6 expected income", pH6 * R6 + (1 - pH6) * L6, 104)
chk("6 NPV", pH6 * R6 + (1 - pH6) * L6 - I6 - c6, 2)
Rhat = c6 / (1 - pH6); Rb6 = B6 / dp6 + Rhat
chk("6 Rhat", Rhat, 10); chk("6 Rb", Rb6, 30)
NP = pH6 * Rb6 + (1 - pH6) * Rhat
chk("6 nonpledgeable", NP, 26); chk("6 nonpledgeable formula", pH6 * B6 / dp6 + c6 / (1 - pH6), 26)
chk("6 pH B/dp", pH6 * B6 / dp6, 16)
chk("6 pledgeable", 104 - NP, 78); chk("6 Amin", I6 - (104 - NP), 22)
chk("6 IC1", dp6 * (Rb6 - Rhat), B6); chk("6 IC2", (1 - pH6) * Rhat, c6)
chk("6 IC3 lhs", dp6 * Rb6 + (1 - pH6) * Rhat, 11); chk("6 IC3 rhs", B6 + c6, 8)
NPd = pH6 * B6 / dp6 + c6
chk("6 nonpledgeable delegated", NPd, 18); chk("6 Amin delegated", I6 - (104 - NPd), 14)
chk("6 gain", NP - NPd, 8); chk("6 gain formula", pH6 * c6 / (1 - pH6), 8)
chk("6 entrepreneur rent", NP - c6, 24)
# brute force min of pH Rb + (1-pH) Rhat over grid satisfying IC1, IC2
gm = min(pH6 * rb + (1 - pH6) * rh for rb in [i / 2 for i in range(0, 121)] for rh in [i / 2 for i in range(0, 61)]
         if dp6 * (rb - rh) >= B6 - 1e-12 and (1 - pH6) * rh >= c6 - 1e-12)
chk("6 grid min", gm, 26)

# ---- Ex 7: Tirole 3.9, B(I) = 0.3 I + 0.4 sqrt(I) ----
pH7, dp7, R7, b7 = 0.8, 0.4, 1.5, 0.3
r1_7, r0_7 = pH7 * R7, pH7 * (R7 - b7 / dp7)
chk("7 rho1", r1_7, 1.2); chk("7 rho0", r0_7, 0.6); chk("7 pH/dp", pH7 / dp7, 2)
Bf = lambda I: 0.3 * I + 0.4 * math.sqrt(I)
Bp = lambda I: 0.3 + 0.2 / math.sqrt(I)
for y, A7, I7, beff, v, dIdA, Ub in [(4, 9.6, 16, 0.7, 1.4, 2.0, 3.2), (5, 14.0, 25, 0.68, 1.4166667, 2.0833333, 5.0)]:
    chk(f"7 A({y})", 0.4 * y * y + 0.8 * y, A7)
    chk(f"7 breakeven({y})", pH7 * (R7 * I7 - Bf(I7) / dp7), I7 - A7)
    chk(f"7 pH B'/dp({y})", pH7 * Bp(I7) / dp7, beff)
    chk(f"7 v gross({y})", beff / (1 - r1_7 + beff), v, 1e-6)
    chk(f"7 dI/dA({y})", 1 / (1 - r1_7 + beff), dIdA, 1e-6)
    chk(f"7 v net({y})", (r1_7 - 1) / (1 - r1_7 + beff), v - 1, 1e-6)
    chk(f"7 book form({y})", 1 / (beff / (r1_7 - 1) - 1), v - 1, 1e-6)
    chk(f"7 Ub({y})", (r1_7 - 1) * I7, Ub)
    eps = 1e-6  # numeric dI/dA from I(A): sqrt(I) = (-0.8 + sqrt(0.64 + 1.6 A)) / 0.8
    Ifun = lambda a: ((-0.8 + math.sqrt(0.64 + 1.6 * a)) / 0.8) ** 2
    chk(f"7 I(A)({y})", Ifun(A7), I7, 1e-9)
    chk(f"7 numeric dI/dA({y})", (Ifun(A7 + eps) - Ifun(A7 - eps)) / (2 * eps), dIdA, 1e-5)
chk("7 1-rho1+beff y4", 1 - r1_7 + 0.7, 0.5); chk("7 1-rho1+beff y5", 1 - r1_7 + 0.68, 0.48)
chk("7 dA/dy y4", 0.8 * 4 + 0.8, 4); chk("7 dA/dy y5", 0.8 * 5 + 0.8, 4.8)
chk("7 linear I(9.6)", 9.6 / (1 - r0_7), 24); chk("7 linear I(14)", 14 / (1 - r0_7), 35)
chk("7 linear v", (pH7 * b7 / dp7) / (1 - r0_7), 1.5); chk("7 linear pH B/dp", pH7 * b7 / dp7, 0.6)
chk("7 book form 0.7/0.2", 0.7 / 0.2, 3.5)

# ---- Ex 8: Tirole 4.6 ----
pH8, pL8, B8, R8, I8, lam = 0.8, 0.4, 3.0, 20.0, 15.0, 0.25
dp8 = pH8 - pL8
chk("8 B/dp", B8 / dp8, 7.5)
Rcal, Rb8 = B8 / dp8, B8 / ((1 - lam) * dp8)
chk("8 Rcal", Rcal, 7.5); chk("8 Rb", Rb8, 10)
chk("8 date0 IC lhs", (1 - lam) * dp8 * Rb8 + lam * dp8 * Rcal, 3.75); chk("8 (1+l)B", (1 + lam) * B8, 3.75)
chk("8 date0 IC parts", (1 - lam) * dp8 * Rb8, 3); chk("8 date0 IC part2", lam * dp8 * Rcal, 0.75)
NP8 = (1 - lam) * pH8 * Rb8 + lam * pH8 * Rcal
chk("8 nonpledgeable", NP8, 7.5); chk("8 nonpledgeable formula", (1 + lam) * pH8 * B8 / dp8, 7.5)
chk("8 NP parts", (1 - lam) * pH8 * Rb8, 6); chk("8 NP part2", lam * pH8 * Rcal, 1.5)
alt = (1 - lam) * pH8 * (B8 / dp8) + lam * pH8 * (2 * B8 / dp8)
chk("8 alt split", alt, 7.5); chk("8 alt Rcal", 2 * B8 / dp8, 15)
chk("8 alt parts", (1 - lam) * pH8 * 7.5, 4.5); chk("8 alt part2", lam * pH8 * 15, 3)
chk("8 alt IC", (1 - lam) * dp8 * 7.5 + lam * dp8 * 15, 3.75)
chk("8 income", (1 - lam) * pH8 * R8 + lam * pH8 * 2 * R8, (1 + lam) * pH8 * R8)
chk("8 income value", (1 + lam) * pH8 * R8, 20)
chk("8 pledgeable", (1 + lam) * pH8 * (R8 - B8 / dp8), 12.5); chk("8 Abar", I8 - 12.5, 2.5)
chk("8 pledgeable lam0", pH8 * (R8 - B8 / dp8), 10); chk("8 Abar lam0", I8 - 10, 5)
chk("8 NPV", (1 + lam) * pH8 * R8 - I8, 5); chk("8 NPV lam0", pH8 * R8 - I8, 1)
chk("8 naive NP", pH8 * B8 / dp8, 6); chk("8 naive error", lam * pH8 * B8 / dp8, 1.5)
# brute force: minimise nonpledgeable over a grid under both ICs, including the double deviation
best8 = min((1 - lam) * pH8 * rb + lam * pH8 * rc
            for rb in [i / 4 for i in range(0, 81)] for rc in [i / 4 for i in range(0, 161)]
            if dp8 * rc >= B8 - 1e-12
            and (1 - lam) * pH8 * rb + lam * pH8 * rc >= B8 + (1 - lam) * pL8 * rb + lam * (pL8 * rc + B8) - 1e-12)
chk("8 grid min", best8, 7.5)
# shirk at date 0 then work at date 1 is dominated: pL*Rcal < pL*Rcal + B
chk("8 shirk-shirk gain", (pL8 * Rcal + B8) - pL8 * Rcal, B8)

# ---- Ex 9: Tirole 3.12 ----
pH9, pL9, B9, R9, I9, A9 = 0.5, 0.25, 2.0, 20.0, 10.0, 6.0
dp9 = pH9 - pL9
chk("9 B/dp", B9 / dp9, 8)
for qS, qF in [(0.8, 1.2), (1.2, 0.8)]:
    chk(f"9 riskfree qS={qS}", pH9 * qS + (1 - pH9) * qF, 1)
for qS, cap, Abar in [(0.8, 4.8, 5.2), (1.2, 7.2, 2.8), (1.0, 6.0, 4.0)]:
    chk(f"9 cap qS={qS}", qS * pH9 * (R9 - B9 / dp9), cap)
    chk(f"9 Abar qS={qS}", I9 - cap, Abar)
# procyclical
qS, qF = 0.8, 1.2
W = qS * pH9 * R9 - (I9 - A9)
chk("9 pro W", W, 4); chk("9 pro RbS", W / (qS * pH9), 10); chk("9 pro Ub", pH9 * W / (qS * pH9), 5)
chk("9 pro Ub formula", pH9 * R9 - (I9 - A9) / qS, 5)
chk("9 pro coeff", (1 - pH9) * (1 - qF / qS), -0.25)
chk("9 pro investors", qS * pH9 * (R9 - 10), I9 - A9)
chk("9 qS pH R pro", qS * pH9 * R9, 8)
# countercyclical
qS, qF = 1.2, 0.8
W = qS * pH9 * R9 - (I9 - A9)
chk("9 cc W", W, 8); chk("9 qS pH R cc", qS * pH9 * R9, 12)
RbF = qS * pH9 * (R9 - B9 / dp9) - (I9 - A9); RbS = RbF + B9 / dp9
chk("9 cc RbF", RbF, 3.2); chk("9 cc RbS", RbS, 11.2)
chk("9 cc investors", qS * pH9 * (R9 - RbS) - qF * (1 - pH9) * RbF, 4)
chk("9 cc inv parts", qS * pH9 * (R9 - RbS), 5.28); chk("9 cc inv part2", qF * (1 - pH9) * RbF, 1.28)
chk("9 cc IC", dp9 * (RbS - RbF), B9)
chk("9 cc Ub", pH9 * RbS + (1 - pH9) * RbF, 7.2); chk("9 cc Ub formula", RbF + pH9 * B9 / dp9, 7.2)
chk("9 cc Ub parts", pH9 * RbS, 5.6); chk("9 cc Ub part2", (1 - pH9) * RbF, 1.6)
chk("9 cc maxpun RbS", W / (qS * pH9), 13.333333, 1e-6); chk("9 cc maxpun Ub", pH9 * W / (qS * pH9), 6.666667, 1e-6)
chk("9 cc coeff", (1 - pH9) * (1 - qF / qS), 1 / 6)
chk("9 pH B/dp", pH9 * B9 / dp9, 4)
# brute force over (RbS, RbF) grid for both cases
for qS, qF, want in [(0.8, 1.2, 5.0), (1.2, 0.8, 7.2)]:
    best9 = max(pH9 * s + (1 - pH9) * f
                for s in [i / 20 for i in range(0, 401)] for f in [i / 20 for i in range(0, 201)]
                if dp9 * (s - f) >= B9 - 1e-12 and qS * pH9 * (R9 - s) - qF * (1 - pH9) * f >= I9 - A9 - 1e-12)
    chk(f"9 grid qS={qS}", best9, want, 1e-9)

# ---- Ex 10: Tirole 3.4 ----
pH10, pL10, B10, M, D, I10, c0 = 0.5, 0.25, 2.0, 20.0, 14.0, 10.0, 1.0
dp10 = pH10 - pL10
chk("10 B/dp", B10 / dp10, 8)
P = lambda xx: pH10 * (xx * pH10 * D + (1 - xx * pH10) * M - B10 / dp10)
chk("10 P(0)", P(0), 6); chk("10 P(1)", P(1), 4.5)
chk("10 assumption", pH10 * (M - B10 / dp10), 6)
chk("10 Aunder", I10 - P(0), 4); chk("10 Abar", I10 - P(1), 5.5)
chk("10 expected success revenue x=1", pH10 * D + (1 - pH10) * M, 17)
chk("10 bracket x=1", pH10 * D + (1 - pH10) * M - B10 / dp10, 9)
chk("10 iii need", I10 - 5.0, 5)
chk("10 iv", pH10 * (M - B10 / dp10) - c0, 5); chk("10 iv Amin", I10 - 5, 5)
chk("10 v", pH10 * D - c0, 6); chk("10 v Amin", I10 - 6, 4)
chk("10 M - B/dp", M - B10 / dp10, 12)
chk("10 v investors", pH10 * (D - c0) + (1 - pH10) * (-c0), 6)
chk("10 iv investors", pH10 * (M - c0 - B10 / dp10) + (1 - pH10) * (-c0), 5)
chk("10 iv RbS", c0 + B10 / dp10, 9)
chk("10 benchmark gain", (pH10 * D - c0) - (pH10 * (M - B10 / dp10) - c0), 1)
chk("10 gain decomposition", pH10 * B10 / dp10 - pH10 * (M - D), 1)
chk("10 pH B/dp", pH10 * B10 / dp10, 4); chk("10 pH(M-D)", pH10 * (M - D), 3)

print(f"PASS {N} checks")
