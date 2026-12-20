"""Numeric checks for Aula/advanced/extra-macro-advanced.tex (Tirole Ch. 13, 14.3, 15).

Every number printed in the deck (constructed examples and the solutions of the real
exercises 13.1, 15.3, 15.4) is recomputed here. Empirical estimates quoted from papers
(Khwaja-Mian 2008, Chodorow-Reich 2014) are citations, not computations, and are not checked.
Run: python -I Aula/advanced/checks/extra-macro-advanced_check.py  -> PASS <n> checks
"""
import math

from scipy.optimize import brentq

N = 0


def chk(label, got, want, tol=5e-4):
    """Assert |got - want| <= tol; count the check (default tol matches 3-4 printed decimals)."""
    global N
    assert abs(got - want) <= tol, f"{label}: got {got!r}, want {want!r}"
    N += 1


def ok(label, cond):
    """Assert a condition (assumption of a model, sign of an effect); count the check."""
    global N
    assert cond, label
    N += 1


# ---- 1. Fixed-investment building block: I=1, pH=0.8, pL=0.4, R=1.5, B=0.25 ----------------
I, pH, pL, R, B = 1.0, 0.8, 0.4, 1.5, 0.25
dp = pH - pL
P = pH * (R - B / dp)                       # pledgeable income
chk("B/dp", B / dp, 0.625)
chk("P", P, 0.7)
chk("Abar", I - P, 0.3)
chk("NPV", pH * R - I, 0.2)
ok("shirking NPV < 0", pL * R + B < I)

# ---- 2. Balance-sheet channel: A ~ U[0,1], S(r) = 1.5 r --------------------------------------
s = 1.5


def bs_eq(top):
    """A ~ U[0, top]: S(r) + Ae = [1 - G(A*)] I with A* = I - P/(1+r). Returns r, A*, share."""
    f = lambda r: s * r + top / 2 - (top - (I - P / (1 + r))) / top * I
    r = brentq(f, 0, 2)
    a_star = I - P / (1 + r)
    return r, a_star, (top - a_star) / top


r0, a0, sh0 = bs_eq(1.0)
chk("r0 closed form", r0, (-2 + math.sqrt(4 + 1.2)) / 3, 1e-9)
chk("r0", r0, 0.0935)
chk("A*0", a0, 0.360)
chk("share0", sh0, 0.640)
ok("NPV positive at r0", pH * R >= (1 + r0) * I)
r1, a1, sh1 = bs_eq(0.9)                     # capital squeeze: every A scaled by 0.9
chk("r1", r1, 0.0981)
chk("A*1", a1, 0.3625)
chk("share1", sh1, 0.597)
sh1_pe = (0.9 - a0) / 0.9                    # same squeeze at the old rate (partial equilibrium)
chk("share PE", sh1_pe, 0.600)
ok("GE amplifies the squeeze here", sh1 < sh1_pe < sh0)
ok("rate rises (greater-needs effect dominates)", r1 > r0)
chk("Ae fall", 0.5 - 0.45, 0.05, 1e-9)

# Variable investment multiplier at r = 0.05 with rho0 = 0.7
chk("multiplier", 1 / (1 - 0.7 / 1.05), 3.0, 1e-9)

# ---- 3. Adverse selection collapse: pL=0, H uniform on [0,1], pH=0.8, R=2, I-A=0.6 ----------
pha, Ra, need = 0.8, 2.0, 0.6
inv = lambda Rb: pha ** 2 * Rb * (Ra - Rb) if pha * Rb <= 1 else pha * (Ra - Rb)
chk("max investor income", inv(1.0), 0.64)
roots = [1 - math.sqrt(1 - 1.05 * need / 0.64), 1 + math.sqrt(1 - 1.05 * need / 0.64)]
chk("Rb hat", roots[0], 0.875)
chk("Rb star", roots[1], 1.125)
for x in roots:
    chk("root solves breakeven", inv(x), 1.05 * need, 1e-9)
    ok("formula valid (pH Rb <= 1)", pha * x <= 1)
chk("collapse rate", 0.64 / need - 1, 0.0667)
ok("no Rb works at r=0.07", max(inv(k / 1000 * Ra) for k in range(1001)) < 1.07 * need)

# ---- 4. Lending channel (Holmstrom-Tirole 1997), gamma = 1, A ~ U[0,1], b=0.1, c=0.04 --------
b, c, gam = 0.1, 0.04, 1.0
Abar_g = I - P / gam
chk("Abar(gamma)", Abar_g, 0.3)
Pu = pH * (R - (b + c) / dp)                 # pledgeable to uninformed when monitored
chk("Pu", Pu, 0.92)
Im = lambda chi: pH * c / (dp * chi)
Alow = lambda chi: I - Im(chi) - Pu / gam
chi_min = pH * gam / pL
chk("chi min", chi_min, 2.0)
chk("Im(2)", Im(2), 0.04)
chk("Alow(2)", Alow(2), 0.04)
demand = lambda chi: (Abar_g - Alow(chi)) * Im(chi)
chk("demand at chi_min", demand(2), 0.0104)
cbar = pH * (B - b) / dp
chk("cbar", cbar, 0.3)
ok("c < cbar", c < cbar)


def chi_eq(Km):
    return chi_min if Km >= demand(chi_min) else brentq(lambda x: demand(x) - Km, chi_min, 1e3)


chiA, chiB = chi_eq(0.008), chi_eq(0.005)
chk("chi(Km=.008)", chiA, 2.518, 2e-3)
chk("Alow(.008)", Alow(chiA), 0.0482)
chk("chi(Km=.005)", chiB, 3.852, 2e-3)
chk("Alow(.005)", Alow(chiB), 0.0592)
ok("credit crunch raises chi and cutoff", chiB > chiA and Alow(chiB) > Alow(chiA))
chk("funded share .008", 1 - Alow(chiA), 0.9518)
chk("funded share .005", 1 - Alow(chiB), 0.9408)
for x in (chiA, chiB):
    ok("13.8 entrepreneur prefers monitored finance", (pH * R - (x - gam) * Im(x)) / gam >= I)
    ok("monitor earns rent", (x - gam) * Im(x) > c - 1e-12)

# Variable-investment GE comparative statics (Tirole p. 483): S(gamma) = sig*(gamma - 1)
rho_u, alpha = 0.6, 0.1                      # per-unit pledgeable to uninformed; pH c / dp


def ge(Kb, Km, sig):
    g = brentq(lambda g: rho_u * (Kb + Km + sig * (g - 1)) - g * sig * (g - 1), 1 + 1e-9, 50)
    K = Kb + Km + sig * (g - 1)
    chi = alpha * K / Km
    Ku = sig * (g - 1)
    return g, chi, Km / (Km + Ku), Kb / K


base = ge(1.0, 0.1, 2.0)
crunch, coll, sav = ge(1.0, 0.09, 2.0), ge(0.9, 0.1, 2.0), ge(1.0, 0.1, 1.8)
for lab, got, want in (("base", base, (1.408, 1.917, 0.109, 0.522)),
                       ("crunch", crunch, (1.406, 2.113, 0.100, 0.526)),
                       ("collateral", coll, (1.383, 1.766, 0.115, 0.510)),
                       ("savings", sav, (1.438, 1.888, 0.113, 0.530))):
    for gv, wv in zip(got, want):
        chk("GE table " + lab, gv, wv)
ok("crunch: g down, chi up, rm down, rb up",
   crunch[0] < base[0] and crunch[1] > base[1] and crunch[2] < base[2] and crunch[3] > base[3])
ok("collateral squeeze: g down, chi down, rm up, rb down",
   coll[0] < base[0] and coll[1] < base[1] and coll[2] > base[2] and coll[3] < base[3])
ok("savings squeeze: g up, chi down, rm up, rb up",
   sav[0] > base[0] and sav[1] < base[1] and sav[2] > base[2] and sav[3] > base[3])
ok("chi > gamma at base", base[1] > base[0])

# ---- 5. Warm-glow lineages: Ahat=0.1, a=0.5, R=1.4, I=1, pH=1, pL=0.2, B=0.64 ---------------
Ah, a, Rw, pLw, Bw = 0.1, 0.5, 1.4, 0.2, 0.64
dpw = 1 - pLw
Abw = I - (Rw - Bw / dpw)
chk("Bw/dp", Bw / dpw, 0.8)
chk("Abar warm glow", Abw, 0.4)
ok("pHR > I > pL R + B", Rw > I > pLw * Rw + Bw)
chk("poor fixed point", Ah / (1 - a), 0.2)
chk("rich fixed point", (Ah + a * (Rw - I)) / (1 - a), 0.6)
ok("Assumption 13.1", (Ah + a * (Rw - I)) / (1 - a) > Abw > Ah / (1 - a))
step = lambda A_: Ah + a * A_ if A_ < Abw else Ah + a * (Rw - I + A_)
pathm, pathp = [0.38], [0.42]
for _ in range(3):
    pathm.append(step(pathm[-1]))
    pathp.append(step(pathp[-1]))
for got, want in zip(pathm, [0.38, 0.29, 0.245, 0.2225]):
    chk("poor path", got, want, 1e-9)
for got, want in zip(pathp, [0.42, 0.51, 0.555, 0.5775]):
    chk("rich path", got, want, 1e-9)

# ---- 6. Financial accelerator (variable investment, pH = 1) ---------------------------------
rr, rho1, rho0, aa, Ah2, eps = 0.05, 1.3, 0.7, 0.4, 0.1, -0.05
k = 1 / (1 - rho0 / (1 + rr))
m = aa * (rho1 - rho0) * k
chk("k", k, 3.0, 1e-9)
chk("m", m, 0.72, 1e-9)
ok("13.2 assumption a(rho1-rho0) < 1 - rho0/(1+r)", aa * (rho1 - rho0) < 1 - rho0 / (1 + rr))
chk("A_inf", Ah2 / (1 - m), 0.357)
chk("I_inf", k * Ah2 / (1 - m), 1.071)
chk("impact on I", k * eps, -0.15, 1e-9)
chk("I response t+1", k * m * eps, -0.108, 1e-9)
chk("I response t+2", k * m ** 2 * eps, -0.0778)
chk("cumulative I loss", k * eps / (1 - m), -0.536)
chk("half-life", math.log(0.5) / math.log(m), 2.11, 5e-3)

# Banerjee-Newman steady state (13.12): L = (1+r) Ahat / (1 - w r - rho0) solves L((1+w)-rho0) = (1+r)(wL+Ahat)
for (w_, r_, A_, rho_) in ((0.2, 0.05, 0.1, 0.6), (0.5, 0.1, 0.3, 0.4)):
    L_ = (1 + r_) * A_ / (1 - w_ * r_ - rho_)
    chk("13.12 labour = investment", L_ * ((1 + w_) - rho_), (1 + r_) * (w_ * L_ + A_), 1e-12)

# ---- 7. Kiyotaki-Moore steady state: beta=.8, rho1=1.1, rho0=.5, lam=1, stock 1, DR=1.2-18r -----
beta, r1k, lam = 0.8, 1.1, 1.0
DR = lambda r: 1.2 - 18 * r


def km_ss(r0k):
    """Steady state of (14.13) and (14.15). Returns p, r, I, k."""
    p_of_r = lambda r: beta * (r1k - r0k) * r / (1 + lam * r - r0k - beta * (r1k - r0k))
    F = lambda r: DR(r) - (1 - lam * p_of_r(r) / (beta * (r1k - r0k)))
    grid = [1e-6 + j * 1e-5 for j in range(10000)]
    assert sum(F(x) * F(y) < 0 for x, y in zip(grid, grid[1:])) == 1, "unique steady state"
    r = brentq(F, 1e-9, (r1k - 1) / lam)
    p = p_of_r(r)
    kk = p / (beta * (r1k - r0k))
    return p, r, kk, kk


p_s, r_s, I_s, k_s = km_ss(0.5)
ok("existence: rho0 + beta(rho1-rho0) <= 1", 0.5 + beta * (r1k - 0.5) <= 1)
chk("KM r*", r_s, 0.0510)
chk("KM p*", p_s, 0.345)
chk("KM I*", I_s, 0.718)
ok("(14.16) rho1 >= 1 + lam r", r1k >= 1 + lam * r_s)
ok("(14.17) k > 0", 1 + lam * r_s - 0.5 > 0)
ok("(14.18) p <= pbar", p_s <= beta * (r1k - 0.5) / lam)
chk("k formula (14.11) = (14.14)", (p_s + r_s) / (1 + lam * r_s - 0.5), k_s, 1e-9)
p_n, r_n, I_n, _ = km_ss(0.48)               # pledgeability shock
I_pe = (p_s + r_s) / (1 + lam * r_s - 0.48)  # same shock, p and r held fixed
chk("KM I PE", I_pe, 0.693)
chk("KM I new ss", I_n, 0.668)
chk("KM p new ss", p_n, 0.331)
chk("KM r new ss", r_n, 0.0482)
amp = (I_s - I_n) / (I_s - I_pe)
chk("KM amplification", amp, 2.02, 0.01)
ok("amplification > 1", amp > 1)

# ---- 8. Aggregate liquidity: A=1, lambda=.2, rhoL=.3, rho0=.8, rhoH=1.2, rho1=2 --------------
A, l, rL, r0l, rH, r1l = 1.0, 0.2, 0.3, 0.8, 1.2, 2.0
rbar = (1 - l) * rL + l * rH
chk("rbar", rbar, 0.48, 1e-9)
ok("(15.1)", rL < r0l < rH < r1l)
ok("(15.2)", (1 - l) * (rH - rL) < 1)
chk("(15.2) lhs", (1 - l) * (rH - rL), 0.72, 1e-9)
ok("rho1 > 1 + rbar", r1l > 1 + rbar)
Ie = A / (1 + rbar - r0l)
chk("I efficient", Ie, 1.471)
gross = (1 - l) * (r0l - rL) * Ie
needl = l * (rH - r0l) * Ie
chk("gross inside liquidity", gross, 0.588)
chk("net refinancing need", needl, 0.118)
chk("difference = I - A", gross - needl, Ie - A, 1e-9)
chk("I - A", Ie - A, 0.471)
cx = lambda x: (1 + (1 - l) * rL + l * rH * x) / (1 - l + l * x)
chk("c(0)", cx(0), 1.55, 1e-9)
chk("c(1)", cx(1), 1.48, 1e-9)
ok("index fails: rhoH + rbar > 2 rho0", rH + rbar > 2 * r0l)
chk("index value", (r0l - rbar) * Ie, 0.471)
chk("distressed need per firm", (rH - r0l) * Ie, 0.588)
# perfectly correlated shocks
ok("(1-l) rho1 > 1 + (1-l) rhoL", (1 - l) * r1l > 1 + (1 - l) * rL)
qbar = 1 + (1 - (1 - l) * (rH - rL)) * l / ((1 - l) * (rH - r0l))
chk("qbar", qbar, 1.175, 1e-9)
cq = lambda x, q: (1 + (1 - l) * rL + l * rH * x + (q - 1) * (rH - r0l) * x) / (1 - l + l * x)
ok("dc/dx = 0 at qbar", abs(cq(1, qbar) - cq(0, qbar)) < 1e-12)
Lbar = (rH - r0l) * A / (1 + rbar - r0l)
chk("Lbar", Lbar, 0.588)
I_low = A / (cq(1, qbar) - r0l)
chk("I at qbar, x=1", I_low, 1.3333)
Llow = (rH - r0l) * I_low
chk("Lunderbar", Llow, 0.5333)
I_x = lambda LS: (A - ((qbar - 1) + l) * LS) / (1 + (1 - l) * rL - (1 - l) * r0l)
chk("I(LS=0)", I_x(0), 1.6667)
chk("I(LS=.3)", I_x(0.3), 1.4792)
chk("x(LS=.3)", 0.3 / ((rH - r0l) * I_x(0.3)), 0.507)
chk("I continuous at Lunderbar", I_x(Llow), I_low, 1e-9)
q_mid = 1 + (A / (0.56 / (rH - r0l)) - (1 + rbar - r0l)) / (rH - r0l)
chk("I(LS=.56)", 0.56 / (rH - r0l), 1.4, 1e-9)
chk("q(LS=.56)", q_mid, 1.0857)
chk("mH", 1 + (q_mid - 1) / l, 1.4286)
Ub = lambda q: (r1l - cq(1, q)) / (cq(1, q) - r0l) * A
chk("Ub(q=1)", Ub(1), 0.765)
chk("Ub(q=1.0857)", Ub(q_mid), 0.680)
chk("Ub(qbar)", Ub(qbar), 0.600)
ok("Ub at x=0 equals Ub at qbar", abs((r1l * (1 - l) - cq(0, qbar) * (1 - l)) /
                                       ((cq(0, qbar) - r0l) * (1 - l)) * A - Ub(qbar)) < 1e-9)
chk("public liquidity gain", Ub(1) / Ub(qbar) - 1, 0.275)
chk("inside liquidity / need", gross / needl, 5.0, 1e-9)
# firm price under LAPM at the mid point
yL, yH = (r0l - rL) * Ie, -(rH - r0l) * Ie
qfirm = ((1 - l) * yL + l * yH * (1 + (q_mid - 1) / l)) / ((1 - l) * yL + l * yH)
chk("q_firm", qfirm, 0.893)

# ---- 9. Real exercise 13.1 (solution example, as in R10 solutions) --------------------------
def e131(Bx, s2=2.0):
    Px = 0.8 * (1.5 - Bx / 0.4)
    r = brentq(lambda r: (s2 * r + 0.5) * (1 + r) - Px, 0, 5)
    return r, 1 - Px / (1 + r), Px / (1 + r)


ra, Aa, fa = e131(0.3)
rb, Ab, fb = e131(0.2)
chk("13.1 r B=.3", ra, 0.0388)
chk("13.1 A* B=.3", Aa, 0.422)
chk("13.1 share B=.3", fa, 0.578)
chk("13.1 r B=.2", rb, 0.1103)
chk("13.1 A* B=.2", Ab, 0.279)
chk("13.1 share B=.2", fb, 0.721)
ok("13.1 r rises when B falls", rb > ra)

# ---- 10. Real exercise 15.3: lambda=.3, rhoL=.2, rho0=.6, rhoH=1, A=1 -----------------------
l3, rL3, r03, rH3 = 0.3, 0.2, 0.6, 1.0
rb3 = (1 - l3) * rL3 + l3 * rH3
I3 = 1 / (1 + rb3 - r03)
th = (I3 - 1) / ((I3 - 1) + (rH3 - r03) * I3)
chk("15.3 rbar", rb3, 0.44, 1e-9)
chk("15.3 I", I3, 1.1905)
chk("15.3 theta*", th, 2 / 7, 1e-9)
chk("15.3 theta* dec", th, 0.2857)
sup = (1 - th) * (1 - l3) * (r03 - rL3) * I3
nd = (th + (1 - th) * l3) * (rH3 - r03) * I3
chk("15.3 supply=need", sup, nd, 1e-9)
chk("15.3 supply", sup, 0.2381)
ok("15.3 (15.2)", (1 - l3) * (rH3 - rL3) < 1)

# ---- 11. Real exercise 15.4: lambda=.5, rhoL=.2, rho0=.6, rhoH=1, rho1=2, A=1 ----------------
l4, rL4, r04, rH4, r14 = 0.5, 0.2, 0.6, 1.0, 2.0
rb4 = (1 - l4) * rL4 + l4 * rH4
ok("15.4 assumption (1-l) rho1 < 1 + (1-l) rhoL", (1 - l4) * r14 < 1 + (1 - l4) * rL4)
qq = 1 + (r14 - 1 - rb4) / (rH4 - r04)
chk("15.4 qbarbar", qq, 2.0, 1e-9)
Lund = (rH4 - r04) / (r14 - r04)
Lov = (rH4 - r04) / (1 + rb4 - r04)
chk("15.4 Lunderbar", Lund, 0.2857)
chk("15.4 Lbar", Lov, 0.4, 1e-9)
chk("15.4 Ibar", 1 / (r14 - r04), 0.7143)
chk("15.4 I(LS=.2)", 0.2 / (rH4 - r04), 0.5, 1e-9)
chk("15.4 I(LS=.35)", 0.35 / (rH4 - r04), 0.875, 1e-9)
q35 = 1 + (1 / 0.875 - (1 + rb4 - r04)) / (rH4 - r04)
chk("15.4 q(LS=.35)", q35, 1.3571)
chk("15.4 I(LS>=.4)", 1 / (1 + rb4 - r04), 1.0, 1e-9)

print(f"PASS {N} checks")
