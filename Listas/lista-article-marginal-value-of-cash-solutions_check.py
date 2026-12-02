"""Numeric checks for Listas/lista-article-marginal-value-of-cash-solutions.tex.

Run: python -I Listas/lista-article-marginal-value-of-cash-solutions_check.py  -> PASS <n> checks
Printed numbers are rounded (2-4 decimals), hence the tolerances. Exercises 9-10 also re-solve the
article's ODE (Eqs. 21-25) with scipy and compare it with the tables printed in the statements.
"""
import math

from scipy.integrate import solve_ivp
from scipy.optimize import brentq

N = 0


def chk(label, got, want, tol=5e-3):
    """Assert |got - want| <= tol (absolute); count the check."""
    global N
    assert abs(got - want) <= tol, f"{label}: got {got!r}, want {want!r} (tol {tol})"
    N += 1


# ---- Ex 1: Ross CQ 19.4 (chapter opening numbers) ----
chk("1 cash/price", 24.02 / 7, 3.43)
chk("1 Ford shares (bn)", 45.5 / 24.02, 1.894, 5e-4)

# ---- Ex 2: Ross CQ 19.11 (early-payment discount, 2/10 net 30) ----
chk("2 EAR 2/10 net 30 %", 100 * ((1 + 2 / 98) ** (365 / 20) - 1), 44.59)

# ---- Ex 4: Berk 20.1 ----
NI = [10, 12, 15, 25, 30, 18]; DEP = [2, 3, 3, 4, 5, 4]; CX = [1, 0, 0, 1, 0, 0]
AR = [2, 3, 4, 5, 7, 10, 6]; INV = [3, 2, 4, 5, 5, 4, 2]; AP = [2] * 7
nwc = [a + i - p for a, i, p in zip(AR, INV, AP)]
assert nwc == [3, 3, 6, 8, 10, 12, 6]; N += 1
assert max(nwc) == nwc[5]; N += 1
fcf = [NI[t] + DEP[t] - CX[t] - (nwc[t + 1] - nwc[t]) for t in range(6)]
assert fcf == [11, 12, 16, 26, 33, 28]; N += 1
assert [nwc[t + 1] - nwc[t] for t in range(6)] == [0, 3, 2, 2, 2, -6]; N += 1

# ---- Ex 4: Berk 20.2 (Q1 of next year assumed = 20,000) ----
S = [20, 50, 10, 50, 20]                      # $000, last = next year's Q1
inv = [0.2 * S[q + 1] for q in range(4)]; ap = [0.1 * S[q + 1] for q in range(4)]
ar = [0.2 * S[q] for q in range(4)]
nwc2 = [a + i - p for a, i, p in zip(ar, inv, ap)]
for q, want in enumerate([9, 11, 7, 12]):
    chk(f"4 NWC Q{q+1}", nwc2[q], want, 1e-9)
d = [nwc2[0] - 2] + [nwc2[q] - nwc2[q - 1] for q in range(1, 4)]
for q, want in enumerate([7, 2, -4, 5]):
    chk(f"4 dNWC Q{q+1}", d[q], want, 1e-9)
need = [d[q] - 0.2 * S[q] for q in range(4)]
for q, want in enumerate([3, -8, -6, -5]):
    chk(f"4 need Q{q+1}", need[q], want, 1e-9)

# ---- Ex 5: Berk 20.18 ----
chg = [-926, 439, 634, 634]
cash = [1000]
for c in chg:
    cash.append(cash[-1] + c)
assert cash[1:] == [74, 513, 1147, 1781]; N += 1
loan = 1000 - 926 - 500; chk("5 loan", -loan, 426, 1e-9)
rep = 426 * 1.025; chk("5 repayment", rep, 436.65)
chk("5 interest", rep - 426, 10.65)
e2 = 500 + 439 - rep; chk("5 Q2 end cash", e2, 502.35)
chk("5 Q3 end cash", e2 + 634, 1136.35)
chk("5 Q4 end cash", e2 + 2 * 634, 1770.35)
chk("5 Q3 surplus", e2 + 634 - 500, 636.35)
chk("5 Q4 surplus", e2 + 2 * 634 - 500, 1270.35)

# ---- Ex 6: G&T 22.8 ----
F0 = 20 * 1.1; F1 = 21 * 1.1
chk("6 F0", F0, 22.0); chk("6 F1", F1, 23.1)
chk("6 forward PV change", (F1 - F0) / 1.1, 1.0)
h = 1 / 1.1; chk("6 tailed futures", h, 0.9091, 5e-5)
chk("6 margin cash", h * (F1 - F0), 1.0)
chk("6 untailed cash", F1 - F0, 1.1)
chk("6 contracts 5000", 5000 * h, 4545.45)
chk("6 cash 5000", 5000 * h * (F1 - F0), 5000.0)

# ---- Ex 7: G&T 22.1 (with Example 21.3), $ million, no discounting ----
chk("7 forward fraction", (11 + 6) / 24, 17 / 24, 1e-12)
n = (11 + 6) / 20; chk("7 puts per year (m bbl)", n, 0.85, 1e-12)
prem = n * (2 + 3 + 3.5); chk("7 premium", prem, 7.225, 1e-9)
chk("7 all-puts premium", 2 + 3 + 3.5, 8.5, 1e-12)


def surplus_fwd(P):  # 17/24 sold forward at 24, rest at spot, minus extraction and obligations
    return 17 + (7 / 24) * P - 6 - 11


def surplus_put(P):  # puts on 0.85m bbl, all oil sold at max(P, 20) on hedged part
    return 0.85 * max(P, 20) + 0.15 * P - 6 - 11


chk("7 fwd surplus P=30", surplus_fwd(30), 8.75)
chk("7 fwd 3y P=30", 3 * surplus_fwd(30), 26.25)
chk("7 put 3y P=30", 3 * surplus_put(30) - prem, 31.775)
chk("7 fwd 3y P=35", 3 * surplus_fwd(35), 30.625)
chk("7 put 3y P=35", 3 * surplus_put(35) - prem, 46.775)
chk("7 full fwd 3y", 3 * (18 - 11), 21.0)
chk("7 put breakeven", 17 + (35 + prem) / 3, 31.075)
chk("7 fwd breakeven", 35 * 24 / 21, 40.0)
chk("7 put floor P=0", surplus_put(0), 0.0, 1e-12)
chk("7 n_t yr1", 17 / 18, 0.9444, 5e-5)
chk("7 n_t yr3", 17 / 16.5, 1.0303, 5e-5)

# ---- Ex 8: static model ----
al, t1, t2 = 0.7, 0.09, 0.04
IFB = al ** (1 / (1 - al)); chk("8 IFB", IFB, 0.3046, 5e-5)
VFB = (1 - al) * al ** (al / (1 - al)); chk("8 VFB", VFB, 0.1305, 5e-5)
chk("8 VFB = f-I", IFB ** al - IFB, VFB, 1e-12)
wh = (al / (1 + t1)) ** (1 / (1 - al)); chk("8 w-hat", wh, 0.2285, 5e-5)
w = 0.10
foc = lambda I: al * I ** (al - 1) - (1 + t1 + t2 * (I - w))
dfoc = lambda I: al * (al - 1) * I ** (al - 2) - t2
I1 = 0.23 - foc(0.23) / dfoc(0.23); chk("8 Newton 1", I1, 0.22498, 5e-6)
I2 = I1 - foc(I1) / dfoc(I1); chk("8 Newton 2", I2, 0.2250, 5e-5)
chk("8 RHS(0.23)", 1 + t1 + t2 * (0.23 - w), 1.0952, 5e-5)
chk("8 step1", 0.00732 / 1.4590, 0.0050, 5e-5)
chk("8 foc(0.23)", foc(0.23), -0.00732, 5e-6)
chk("8 dfoc(0.23)", dfoc(0.23), -1.4590, 5e-5)
chk("8 f'(0.23)", al * 0.23 ** (al - 1), 1.0879, 5e-5)
chk("8 foc(I1)", foc(I1), 0.000103, 5e-7)
chk("8 dfoc(I1)", dfoc(I1), -1.5003, 5e-5)
Is = brentq(foc, 0.1, IFB); chk("8 I*", Is, I2, 1e-6)
e = Is - w; chk("8 e*", e, 0.1250, 5e-5)
Pw = 1 + t1 + t2 * e; chk("8 Pw", Pw, 1.0950, 5e-5)
chk("8 f'(I*)", al * Is ** (al - 1), Pw, 1e-9)
V = Is ** al - Is - t1 * e - t2 * e * e / 2; chk("8 V*", V, 0.1154, 5e-5)
Vno = w ** al - w; chk("8 V no ext", Vno, 0.0995, 5e-5)
chk("8 access value", V - Vno, 0.0159, 5e-5)
chk("8 Vw(0.25)", al * 0.25 ** (al - 1) - 1, 0.0610, 5e-5)
chk("8 Vw(w-hat)", al * wh ** (al - 1) - 1, t1, 1e-12)
Iw = t2 / (t2 - al * (al - 1) * Is ** (al - 2)); chk("8 Iw", Iw, 0.0267, 5e-5)
tc, ti, te = 0.34, 0.40, 0.20
tb = lambda m: ((1 - ti) - m * (1 - tc)) / (1 - ti)
chk("8 tax Miller", tb(1 - te), 0.12, 1e-9)
chk("8 tax m=.88", tb(0.88), 0.032, 1e-9)
chk("8 tax m=1", tb(1.0), -0.10, 1e-9)
chk("8 breakeven m", (1 - ti) / (1 - tc), 0.9091, 5e-5)
chk("8 breakeven Pw", (1 - ti) / (1 - tc) / (1 - te), 1.1364, 5e-5)

# ---- Ex 9-10: the article's dynamic model, BCW (2011) parameters ----
r, dl, mu, sg, th, lam, ell = 0.06, 0.1007, 0.18, 0.09, 1.5, 0.01, 0.9
iFB = r + dl - math.sqrt((r + dl) ** 2 - 2 * (mu - r - dl) / th); qFB = 1 + th * iFB
chk("10 r+d", r + dl, 0.1607, 1e-9)
chk("10 disc", (r + dl) ** 2 - 2 * (mu - r - dl) / th, 0.0000912, 5e-8)
chk("10 sqrt", math.sqrt((r + dl) ** 2 - 2 * (mu - r - dl) / th), 0.00955, 5e-6)
chk("10 (r+d)^2", (r + dl) ** 2, 0.025824, 5e-7)
chk("10 2(mu-r-d)/th", 2 * (mu - r - dl) / th, 0.025733, 5e-7)
chk("10 iFB", iFB, 0.1512, 5e-5); chk("10 qFB", qFB, 1.2267, 5e-5)
chk("10 qFB = Gordon", (mu - iFB - th * iFB ** 2 / 2) / (r + dl - iFB), qFB, 1e-9)


def pbar(wb):
    """p at the payout boundary: Eq. 22 with p'=1, p''=0 and Eq. 21."""
    f = lambda q: (r * (q + wb) - ((q - 1) / th - dl) * q - (r - lam) * wb - mu
                   + (q - 1) / th + th * ((q - 1) / th) ** 2 / 2)
    return brentq(f, 0.5, qFB + 1e-9) + wb


def rhs(w, y):
    p, dp = y
    i = (p / dp - w - 1) / th
    mw = (r - lam) * w + mu - i - th * i * i / 2 - w * (i - dl)
    return [dp, (r * p - (i - dl) * p - mw * dp) * 2 / sg ** 2]


def path(wb):
    return solve_ivp(rhs, [wb, 0], [pbar(wb), 1.0], rtol=1e-11, atol=1e-12, dense_output=True)


wbSF = brentq(lambda x: path(x).y[0, -1] - ell, 0.15, 0.25, xtol=1e-12); sol = path(wbSF)
chk("9 SF wbar", wbSF, 0.2218, 5e-5)
T = {0: (0.9, 30.3749, -3668.32), 0.02: (1.1396, 3.8097, -289.873), 0.05: (1.1998, 1.3196, -15.651),
     0.10: (1.2567, 1.0526, -1.5979), 0.15: (1.3080, 1.0107, -0.3884),
     0.20: (1.3582, 1.0007, -0.0664), 0.2218: (1.3800, 1.0, 0.0)}
for w, (p, dp, ddp) in T.items():   # printed table = ODE solution
    y = sol.sol(min(w, wbSF))
    chk(f"10 table p({w})", y[0], p, 6e-5)
    chk(f"10 table p'({w})", y[1], dp, 2e-4 if w == 0 else 6e-5)
    chk(f"10 table p''({w})", rhs(min(w, wbSF), y)[1], ddp, 2e-2 if w == 0 else 6e-4)

phi, gam = 0.01, 0.06


def gapEQ(wb):
    s_ = path(wb)
    m = brentq(lambda w: s_.sol(w)[1] - (1 + gam), 1e-6, wb - 1e-6)
    return s_.sol(0)[0] - (s_.sol(m)[0] - phi - (1 + gam) * m)


wbEQ = brentq(gapEQ, 0.14, 0.20, xtol=1e-12); sE = path(wbEQ)
mEQ = brentq(lambda w: sE.sol(w)[1] - (1 + gam), 1e-6, wbEQ - 1e-6)
chk("9 EQ wbar", wbEQ, 0.1926, 5e-5); chk("9 EQ m", mEQ, 0.0626, 5e-5)
chk("9 EQ p(wbar)", pbar(wbEQ), 1.3563, 5e-5); chk("9 SF p(wbar)", pbar(wbSF), 1.3800, 5e-5)
chk("9 EQ p(m)", sE.sol(mEQ)[0], 1.2245, 5e-5)
chk("9 EQ p(0)", sE.sol(0)[0], 1.1480, 5e-5); chk("9 EQ p'(0)", sE.sol(0)[1], 1.6900, 5e-5)

# ---- Ex 9 printed numbers (from the rounded table) ----
chk("9b i SF", (1.38 - 0.2218 - 1) / th, 0.1055, 5e-5)
chk("9b qa SF", 1.38 - 0.2218, 1.1582, 1e-9)
chk("9b i EQ", (1.3563 - 0.1926 - 1) / th, 0.1091, 5e-5)
chk("9b qa EQ", 1.3563 - 0.1926, 1.1637, 1e-9)
chk("9c Eq25", 1.2245 - 0.01 - 1.06 * 0.0626, 1.1481, 5e-5)
chk("9d net", 0.0626 * 100, 6.26, 1e-9); chk("9d prop", 0.06 * 6.26, 0.3756, 1e-9)
chk("9d costs", 1 + 0.3756, 1.3756, 1e-9); chk("9d gross", 6.26 + 1.3756, 7.6356, 1e-9)
chk("9d share %", 100 * 1.3756 / 7.6356, 18.02)
chk("9e i0 SF", (0.9 / 30.3749 - 1) / th, -0.6469, 5e-5)
chk("9e i0 EQ", (1.148 / 1.69 - 1) / th, -0.2138, 5e-5)

# ---- Ex 10 printed numbers ----
for w, ip, qa, qm, qmp in [(0, -0.6469, 0.9000, 0.9000, 0.0296), (0.05, -0.0939, 1.1498, 1.1338, 0.8592),
                           (0.10, 0.0626, 1.1567, 1.1514, 1.0939), (0.2218, 0.1055, 1.1582, 1.1582, 1.1582)]:
    p, dp, _ = T[w]
    chk(f"10c i({w})", (p / dp - w - 1) / th, ip, 5e-5)
    chk(f"10c qa({w})", p - w, qa, 5e-5)
    chk(f"10c qm({w})", p - w * dp, qm, 5e-5)
    chk(f"10c qm/p'({w})", (p - w * dp) / dp, qmp, 5e-5)
chk("10c p/p'(.05)", 1.1998 / 1.3196, 0.9092, 5e-5)
chk("10e p'(.02)", T[0.02][1], 3.81, 5e-3)
p, dp, ddp = T[0.10]; w = 0.10; i = (p / dp - w - 1) / th
mw = (r - lam) * w + mu - i - th * i * i / 2 - w * (i - dl)
chk("10d lhs", r * p, 0.0754, 5e-5)
chk("10d (i-d)p", (i - dl) * p, -0.0479, 5e-5)
chk("10d mu_w", mw, 0.1233, 5e-5)
chk("10d g(i)", th * i * i / 2, 0.00294, 5e-6)
chk("10d mu_w p'", mw * dp, 0.1298, 5e-5)
chk("10d diffusion", sg ** 2 / 2 * ddp, -0.0065, 5e-5)
chk("10d rhs", (i - dl) * p + mw * dp + sg ** 2 / 2 * ddp, 0.0754, 5e-5)
for w, ra in [(0.02, 76.09), (0.10, 1.52), (0.20, 0.07)]:
    chk(f"10e RA({w})", -T[w][2] / T[w][1], ra)
B = {w: qFB * T[w][1] / T[w][0] for w in T}
for w, want in [(0.05, 1.3492), (0.10, 1.0275), (0.15, 0.9479), (0.2218, 0.8889)]:
    chk(f"10f beta({w})", B[w], want, 5e-5)
est1 = 1.38 / (1.38 + 0.05 - 0.2218) * B[0.2218]; chk("10g est .05", est1, 1.0153, 5e-5)
chk("10g err1 %", 100 * (est1 / B[0.05] - 1), -24.75)
est2 = 1.1998 / (1.1998 + 0.2218 - 0.05) * B[0.05]; chk("10g est wbar", est2, 1.1802, 5e-5)
chk("10g err2 %", 100 * (est2 / B[0.2218] - 1), 32.77)
chk("10f Eq31 denom", 1.1582 + 0.2218, 1.38, 1e-9)

# ---- Ex 11: closed-form fixed-scale model ----
r, mt, sg = 0.05, 0.06, 0.10


def cf(s, wb):
    """Roots, coefficients, p and p' of r p = mt p' + s^2/2 p'' with p'(wb)=1, p''(wb)=0."""
    D = math.sqrt(mt * mt + 2 * r * s * s)
    bp, bm = (-mt + D) / s ** 2, (-mt - D) / s ** 2
    a = bm / (bp * (bm - bp)); b = -a * bp ** 2 / bm ** 2
    p = lambda w: a * math.exp(bp * (w - wb)) + b * math.exp(bm * (w - wb))
    dp = lambda w: a * bp * math.exp(bp * (w - wb)) + b * bm * math.exp(bm * (w - wb))
    return bp, bm, a, b, p, dp


bp, bm, a, b, p, dp = cf(sg, 0.2)
chk("11 beta+", bp, 0.7823, 5e-5); chk("11 beta-", bm, -12.7823, 5e-5)
chk("11 sqrt", math.sqrt(mt * mt + 2 * r * sg * sg), 0.067823, 5e-7)
chk("11 a", a, 1.2045, 5e-5); chk("11 b", b, -0.004512, 5e-7)
chk("11 a+b", a + b, mt / r, 1e-12)
G = lambda wb, s=sg: cf(s, wb)[4](0)
chk("11 G(.15)", G(0.15), 1.0404, 5e-5); chk("11 G(.20)", G(0.20), 0.9719, 5e-5)
lin = 0.15 + 0.05 * (G(0.15) - 1) / (G(0.15) - G(0.20)); chk("11 interp", lin, 0.1795, 5e-5)
chk("11 G15-1", G(0.15) - 1, 0.0404, 5e-5)
chk("11 G15-G20 (rounded G)", 1.0404 - 0.9719, 0.0685, 1e-9); chk("11 G15-G20", G(0.15) - G(0.20), 0.0685, 1e-4)
wb = brentq(lambda x: G(x) - 1, 0.1, 0.25); chk("11 wbar", wb, 0.1809, 5e-5)
bp, bm, a, b, p, dp = cf(sg, 0.1809)
chk("11 p(0)", p(0), 1.0000, 5e-5)
chk("11 p'(0)", dp(0), 1.4004, 5e-5); chk("11 p'(wb/2)", dp(0.09045), 1.0612, 5e-5)
chk("11 p(wb/2)", p(0.09045), 1.1079, 5e-5)
chk("11 beta(0)", 1.2 * dp(0) / p(0), 1.6804, 5e-5)
chk("11 beta(wb/2)", 1.2 * dp(0.09045) / p(0.09045), 1.1495, 5e-5)
chk("11 beta(wb)", 1.2 * dp(0.1809) / p(0.1809), 1.0, 1e-9)
est = 1.2 / (1.2 - 0.1809); chk("11 textbook", est, 1.1775, 5e-5)
chk("11 textbook err %", 100 * (est / (1.2 * dp(0) / p(0)) - 1), -29.93)
chk("11 qa(wb)", 1.2 - 0.1809, 1.0191, 1e-9)
chk("11 G sigma .12", G(0.1809, 0.12), 1.0085, 5e-5)
chk("11 wbar sigma .12", brentq(lambda x: G(x, 0.12) - 1, 0.1, 0.4), 0.1879, 5e-5)
bp12, bm12, *_ = cf(0.12, 0.2); chk("11 beta+ .12", bp12, 0.7630, 5e-4); chk("11 beta- .12", bm12, -9.0963, 5e-4)
assert all(cf(sg, 0.1809)[5](x / 100) > 1 for x in range(18)); N += 1   # p' > 1 below wbar

print(f"PASS {N} checks")
