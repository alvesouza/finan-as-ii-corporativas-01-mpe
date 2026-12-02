"""Numeric checks for Listas/lista-article-private-public-equity-solutions.tex.

Run: python -I Listas/lista-article-private-public-equity-solutions_check.py  -> PASS <n> checks
Printed numbers are rounded to 2 decimals (4 where the PDF shows 4), hence the tolerances.
Money in millions of dollars unless noted.
"""
N = 0


def chk(label, got, want, tol=5e-3):
    """Assert |got - want| <= tol (absolute); count the check."""
    global N
    assert abs(got - want) <= tol, f"{label}: got {got!r}, want {want!r} (tol {tol})"
    N += 1


# ---- Ex 1: Berk 14.1 ----
price = 1.0 / 0.8; chk("1 price", price, 1.25)
chk("1 post-money", (5 + 0.8) * price, 7.25)
chk("1 pre-money", 5 * price, 6.25)
chk("1 founder %", 100 * 5 / 5.8, 86.21)

# ---- Ex 2: Higgins 9.12 ----
p2 = 5 / 0.4; chk("2 price", p2, 12.5)
chk("2 pre", 1.6 * p2, 20.0)
chk("2 post", 2.0 * p2, 25.0)

# ---- Ex 3: Berk 14.11-12 ----
chk("3 initial return %", 100 * (19 / 14 - 1), 35.71)
chk("3 money left on table", (19 - 14) * 10, 50.0)
chk("3 spread cost", 0.07 * 14 * 10, 9.8)
chk("3 net proceeds", 0.93 * 14 * 10, 130.2)

# ---- Ex 5: Berk 14.4-6 ----
pre_shares = 5 + 1 + 0.5
chk("5 pre-money D", pre_shares * 4, 26.0)
chk("5 post-money D", (pre_shares + 0.5) * 4, 28.0)
chk("5 B %", 100 * 1 / 7, 14.29)
chk("5 C %", 100 * 0.5 / 7, 7.14)
chk("5 D %", 100 * 0.5 / 7, 7.14)
chk("5 founder %", 100 * 5 / 7, 71.43)
chk("5 founder paid per share", 0.1 / 5, 0.02, 1e-9)

# ---- Ex 6: Berk 14.15-17 ----
chk("6 primary raise", 2 * 20, 40.0)
chk("6 primary own %", 100 * 7 / 14, 50.0)
chk("6 secondary own %", 100 * 5 / 12, 41.67)
chk("6 max secondary (m shares)", 7 - 0.5 * 12, 1.0)

# ---- Ex 7: Berk 14.9 ----
sh7 = 0.5 + 1 + 2 + 6.5; chk("7 shares after IPO", sh7, 10.0)
eps = 7.5 / sh7; chk("7 EPS", eps, 0.75)
p7 = 20 * eps; chk("7 IPO price", p7, 15.0)
chk("7 founder %", 100 * 0.5 / sh7, 5.0)
chk("7 IPO proceeds", 6.5 * p7, 97.5)
chk("7 VC multiple on cost", p7 / 3.5, 4.29)
chk("7 founder stake value", 0.5 * p7, 7.5)

# ---- Ex 8: Ross CQ 15.5-15.7 ----
frac_offered = 6.5 / (6.5 + 32); chk("8 fraction offered %", 100 * frac_offered, 16.88)
left = 0.54 * 6.5 / (1.54 * 38.5); chk("8 transfer / post-IPO value %", 100 * left, 5.92)
chk("8 pharma + directors share of pre-IPO %", 100 * 22 / 32, 68.75)

# ---- Ex 9: Berk 14.19 ----
na = 100 / (50 * 0.95); chk("9a shares (m)", na, 2.1053, 5e-5)
nb = 100 / (49 * 0.95); chk("9b shares (m)", nb, 2.1482, 5e-5)
chk("9b net per share", 49 * 0.95, 46.55)
chk("9c dilution % (b)", 100 * nb / (10 + nb), 17.68)
chk("9c dilution % (a)", 100 * na / (10 + na), 17.39)

# ---- Ex 10: original, regulation ----
chk("10 Ana net worth ex-home", 1.5 - 0.8, 0.7)
chk("10 f holders counted", 1800 - 150, 1650, 0)
chk("10 f nonaccredited counted", 600 - 150, 450, 0)


# ---- Ex 11: original, preferred terms ----
def vc_nonpart(x, pref):
    return max(min(pref, x), 0.25 * x)


def vc_part(x):
    return min(10, x) + 0.25 * max(x - 10, 0)


for x, a, b, c in [(5, 5, 5, 5), (20, 10, 12.5, 20), (120, 30, 37.5, 30)]:
    chk(f"11 (i) X={x}", vc_nonpart(x, 10), a)
    chk(f"11 (ii) X={x}", vc_part(x), b)
    chk(f"11 (iii) X={x}", vc_nonpart(x, 20), c)
chk("11 conversion (i)", 10 / 0.25, 40.0)
chk("11 conversion (iii)", 20 / 0.25, 80.0)
xs = [5, 20, 60]
evc = sum(vc_nonpart(x, 10) for x in xs) / 3; chk("11c E[VC]", evc, 10.0)
ef = sum(x - vc_nonpart(x, 10) for x in xs) / 3; chk("11c E[founders]", ef, 18.33)
ex = sum(xs) / 3; chk("11c E[X]", ex, 28.33)
chk("11c pref per 1%", evc / 25, 0.40)
chk("11c common per 1%", ef / 75, 0.2444, 5e-5)
chk("11c headline / fair - 1 %", 100 * (40 / ex - 1), 41.18)
chk("11d founders gain at X=20, (ii)->(i)", 12.5 - 10, 2.5)
chk("11d founders gain at X=20, (iii)->(i)", 20 - 10, 10.0)

# ---- Ex 12: original, new equilibrium ----
fa02, fa19 = 1 - 0.46, 1 - 0.30
chk("12a founder 2002", fa02, 0.54)
chk("12a founder 2019", fa19, 0.70)
chk("12a ratio", fa19 / fa02, 1.2963, 5e-5)
chk("12a more equity %", 100 * (fa19 / fa02 - 1), 29.63)
chk("12a fall in stake sold %", 100 * (0.46 - 0.30) / 0.46, 34.78)
fc02, fc19 = fa02 * (1 - 0.33), fa19 * (1 - 0.22)
chk("12b founder after C 2002", fc02, 0.3618, 5e-5)
chk("12b founder after C 2019", fc19, 0.546, 5e-5)
chk("12b ratio", fc19 / fc02, 1.5091, 5e-5)
chk("12c Series A %", 100 * (34.1 / 10.3 - 1), 231.07)
chk("12c Series C %", 100 * (145.4 / 44 - 1), 230.45)
chk("12d late 2002", 0.497 * 28.9, 14.36)
chk("12d late 2019", 0.68 * 118.2, 80.38)
chk("12d large rounds multiple", 189 / 6, 31.5)
chk("12d private 2019 / public 2019", 118.2 / 90.7, 1.30)

# ---- Ex 13: original, disclosure model ----
C, r, pi, lam, F = 10, 0.08, 0.04, 0.5, 10


def phistar(C, r, pi, lam, F):
    return (1 - r / (r + pi) - r * F / C) / lam


chk("13 V_priv", C / (r + pi), 83.33)
chk("13 phi*", phistar(C, r, pi, lam, F), 0.5067, 5e-5)
chk("13 V_pub at phi*", C * (1 - lam * phistar(C, r, pi, lam, F)) / r - F, 83.33)
chk("13 phi* pi=2%", phistar(C, r, 0.02, lam, F), 0.24, 5e-5)
chk("13 phi* F=5", phistar(C, r, pi, lam, 5), 0.5867, 5e-5)
chk("13 dphi*/dpi", (r / (r + pi) ** 2) / lam, 11.11)

# ---- Ex 14: Higgins 9.14 ----
V6 = 12 * 20; chk("14 value at 6", V6, 240.0)
f1 = 6 * 1.6 ** 6 / V6; chk("14 f1 %", 100 * f1, 41.94)
f2 = 8 * 1.4 ** 4 / V6; chk("14 f2 %", 100 * f2, 12.81)
f3 = 12 * 1.3 ** 2 / V6; chk("14 f3 %", 100 * f3, 8.45)
ret = 1 - f2 - f3 - 0.15; chk("14 retention %", 100 * ret, 63.74)
s1 = f1 / ret; chk("14a s1 %", 100 * s1, 65.80)
x = s1 / (1 - s1); chk("14b shares (m)", x, 1.9238, 5e-5)
p14 = 6 / x; chk("14c price", p14, 3.12)
chk("14d pre", 1 * p14, 3.12)
chk("14d post", (1 + x) * p14, 9.12)
chk("14 PV of 240 at 60%", 240 / 1.6 ** 6, 14.31)
chk("14 founders at 6 %", 100 * (1 - f1 - f2 - f3 - 0.15), 21.80)

# ---- Ex 16: Tirole 9.2, numerical illustration of (ii) ----
pH, dp, R = 0.8, 0.3, 10.0


def auction(cA, cP):
    P = R / (1 + cP * dp / (cA * pH))
    s = cA / (dp * P)
    return P, s


P, s = auction(1.0, 0.5)
chk("16 P (cA=1, cP=.5)", P, 8.42)
chk("16 s", s, 0.3958, 5e-5)
chk("16 speculator IC binds", pH * s * (R - P), 0.5)
chk("16 VC IC binds", dp * s * P, 1.0)
chk("16 identity", (R - P) / P, (0.5 / 1.0) * dp / pH, 1e-9)
P2, _ = auction(0.6, 0.5)
chk("16 P (cA=.6)", P2, 7.62)
assert P2 < pH * R and 0.6 / 0.5 < dp / (1 - pH)          # derived condition correctly fails
assert 0.6 / 0.5 >= (1 - pH) / (pH * dp)                     # printed condition wrongly passes
N += 2

print(f"PASS {N} checks")
