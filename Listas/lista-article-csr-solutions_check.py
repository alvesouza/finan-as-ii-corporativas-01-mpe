"""Numeric checks for Listas/lista-article-csr-solutions.tex.

Run: python -I Listas/lista-article-csr-solutions_check.py  -> PASS <n> checks
Printed numbers are rounded (2-4 decimals as in the PDF), hence the tolerances.
Rates in percent unless noted; money in millions of dollars unless noted.
"""
import math

N = 0


def chk(label, got, want, tol=5e-3):
    """Assert |got - want| <= tol (absolute); count the check."""
    global N
    assert abs(got - want) <= tol, f"{label}: got {got!r}, want {want!r} (tol {tol})"
    N += 1


# ---- Ex 6: original, Figure 3 tally ----
t1 = [-3.5, -0.1, -0.7, -1.4, -2.3, -6.8, -1.5, -4.4, -1.4, 4.8,      # stocks (range: first end)
      -0.07, -0.06, -0.02, -0.06, -0.13, 0.0]                          # bonds and banks
t2 = [-1.3, -5.9, -4.7, -3.6, -4.4, -2.45, -3.8, 3.6, 1.8, 0.3]
t3 = ["Yes"] * 10
t4 = ["Yes", "Yes", "Yes", "Yes", "Unclear", "Yes", "Yes", "Yes"]
t5 = ["Yes"] * 5 + ["Unclear", "Unclear", "No"]
t6 = ["No", "Unclear", "Yes", "Yes"]
s = [sum(x < 0 for x in t1), sum(x < 0 for x in t2), t3.count("Yes"), t4.count("Yes"),
     t5.count("Yes"), sum(v != "Yes" for v in t6)]
n = [len(t1), len(t2), len(t3), len(t4), len(t5), len(t6)]
for lab, si, ni, want in zip(["cost", "portfolio", "ownership", "surveys", "agency", "proposals"],
                             s, n, [87.5, 70, 100, 87.5, 62.5, 50]):
    chk(f"6 {lab} %", 100 * si / ni, want)
chk("6 supporting", sum(s), 45, 0)
chk("6 papers", sum(n), 56, 0)
chk("6 total %", 100 * sum(s) / sum(n), 80.36)
chk("6 Figure 3 total truncated", math.floor(1000 * sum(s) / sum(n)) / 10, 80.3, 1e-9)
assert 62.5 * 4 / 100 != int(62.5 * 4 / 100)          # 62.5% cannot come from 4 papers
N += 1
sd = math.sqrt(56 * 0.25); chk("6 sd", sd, 3.74)
chk("6 mean", 56 * 0.5, 28, 0)
chk("6 z", (45 - 28) / sd, 4.54)

# ---- Ex 8: G&T 17.9 ----
npv = lambda r: 50 - 70 / (1 + r) ** 3
chk("8 1.16^3", 1.16 ** 3, 1.5609, 5e-5)
chk("8 PV at 16%", 70 / 1.16 ** 3, 44.85)
chk("8 NPV 16%", npv(0.16), 5.15)
chk("8 1.11^3", 1.11 ** 3, 1.3676, 5e-5)
chk("8 PV at 11%", 70 / 1.11 ** 3, 51.18)
chk("8 NPV 11%", npv(0.11), -1.18)
chk("8 PV at 10%", 70 / 1.10 ** 3, 52.59)
chk("8 NPV 10%", npv(0.10), -2.59)
be = 1.4 ** (1 / 3) - 1; chk("8 break-even %", 100 * be, 11.87)
chk("8 NPV at break-even", npv(be), 0, 1e-9)

# ---- Ex 9: original, WACC greenium ----
bonds = sorted([(-0.07 - 0.18) / 2, -0.06, -0.02, -0.06, -0.13, 0.0])
chk("9 Goss-Roberts midpoint", (-0.07 - 0.18) / 2, -0.125, 1e-9)
chk("9 median bond", (bonds[2] + bonds[3]) / 2, -0.06, 1e-9)
for gr in (-0.07, -0.18):
    b = sorted([gr, -0.06, -0.02, -0.06, -0.13, 0.0]); chk(f"9 median with {gr}", (b[2] + b[3]) / 2, -0.06, 1e-9)
kd = 0.5 * (1 - 0.35); chk("9 debt coefficient", kd, 0.325, 1e-9)
dterm = kd * -0.06; chk("9 debt term", dterm, -0.0195, 1e-9)
wacc = lambda de: 0.5 * de + dterm
for de, want in [(-0.7, -0.3695), (-1.4, -0.7195), (-2.3, -1.1695), (-4.5, -2.2695),
                 (-4.4, -2.2195), (4.8, 2.3805), (6.5, 3.2305)]:
    chk(f"9 WACC for {de}", wacc(de), want, 5e-5)
em = 2 * (-1.41 - dterm); chk("9 equity premium mean", em, -2.781, 5e-5)
chk("9 equity premium median", 2 * (-1.19 - dterm), -2.341, 5e-5)
chk("9 debt share of mean %", 100 * 0.0195 / 1.41, 1.38)
chk("9 (e)(i) equity part", 0.5 * em, -1.3905, 5e-5)
chk("9 (e)(i) debt part", 0.5 * 0.79 * -0.06, -0.0237, 5e-5)
chk("9 (e)(i)", 0.5 * em + 0.5 * 0.79 * -0.06, -1.4142, 5e-5)
chk("9 (e)(ii) equity part", 2 / 3 * em, -1.854, 5e-4)
chk("9 (e)(ii) debt part", 1 / 3 * 0.65 * -0.06, -0.013, 5e-4)
chk("9 (e)(ii)", 2 / 3 * em + 1 / 3 * 0.65 * -0.06, -1.867, 5e-4)
save = 0.0002 * 500; chk("9 annual saving", save, 0.1, 1e-12)
ann = (1 - 1.04 ** -10) / 0.04; chk("9 annuity factor", ann, 8.1109, 5e-5)
chk("9 PV saving", save * ann, 0.811, 5e-4)
chk("9 PV % of issue", 100 * save * ann / 500, 0.16)

# ---- Ex 10: original, RDD tables ----
t8 = [(0.0004, 0.0028), (-0.0021, 0.0052), (0.0049, 0.0088), (-0.0016, 0.0084),
      (0.0031, 0.0100), (-0.0226, 0.0134), (0.0796, 0.0498), (0.3113, 0.2454)]
t9 = [(-0.0922, 0.0405), (-0.1180, 0.0709), (-0.0676, 0.1053), (-0.1604, 0.1490),
      (-0.1130, 0.1984), (-1.522, 0.6549), (-1.484, 0.4649), (-1.340, 0.4588)]
w8 = [0.143, -0.404, 0.557, -0.190, 0.310, -1.687, 1.598, 1.269]
w9 = [-2.277, -1.664, -0.642, -1.077, -0.570, -2.324, -3.192, -2.921]
stars = lambda t: sum(abs(t) > c for c in (1.645, 1.960, 2.576))
for i, ((b, se), w) in enumerate(zip(t8, w8)):
    chk(f"10 t8 ({i+1})", b / se, w, 5e-4)
for i, ((b, se), w) in enumerate(zip(t9, w9)):
    chk(f"10 t9 ({i+1})", b / se, w, 5e-4)
assert [stars(b / se) for b, se in t8] == [0, 0, 0, 0, 0, 1, 0, 0]
assert [stars(b / se) for b, se in t9] == [2, 1, 0, 0, 0, 2, 3, 3]
N += 2
for (b, se), lo, hi in [(t8[1], -0.0123, 0.0081), (t8[5], -0.0489, 0.0037)]:
    chk("10 CI lo", b - 1.96 * se, lo, 5e-5)
    chk("10 CI hi", b + 1.96 * se, hi, 5e-5)
chk("10 MDE t8", 2.80 * 0.0052, 0.0146, 5e-5)
chk("10 MDE t9", 2.80 * 0.0709, 0.199, 5e-4)
chk("10 share near cutoff t8 %", 100 * 166 / 2320, 7.16)
chk("10 share near cutoff t9 %", 100 * 1203 / 4869, 24.71)
chk("10 governance share %", 100 * 8072 / 13343, 60.50)
chk("10 SRI share %", 100 * 5271 / 13343, 39.50)
chk("10 proposals add up", 8072 + 5271, 13343, 0)
chk("10 passes ratio", 71 / 17, 4.18)
sd_esg = 1.5 / 0.77; chk("10 sd ESG", sd_esg, 1.948, 5e-4)
chk("10 col (6) in sd", -1.522 / sd_esg, -0.781, 5e-4)

# ---- Ex 11: original, equilibrium wedge ----
rU, q = 0.07, 2.0
A = q * rU; chk("11 A", A, 0.14, 1e-12)
m = 0.0119 * q; chk("11 m median", m, 0.0238, 1e-12)
rS = rU - m / q; chk("11 rS %", 100 * rS, 5.81, 1e-9)
chk("11 A-m", A - m, 0.1162, 1e-12)
chk("11 qS", (A - m) / rS, 2.0, 1e-9)
chk("11 wedge = -m/q %", 100 * (rS - rU), -100 * m / q, 1e-12)
chk("11 yield S = rS", (A - m) / q, rS, 1e-12)
m_mean = 0.0141 * q; chk("11 m mean", m_mean, 0.0282, 1e-12)
chk("11 rS mean %", 100 * (rU - 0.0141), 5.59, 1e-9)
chk("11 alpha*m median %", 100 * 0.05 * m, 0.119, 1e-9)
chk("11 alpha*m mean %", 100 * 0.05 * m_mean, 0.141, 1e-9)
m_need = 0.0004 / 0.05; chk("11 m needed", m_need, 0.008, 1e-12)
chk("11 wedge needed %", -100 * m_need / q, -0.40, 1e-9)
chk("11 cash-flow ratio", (A - m) / A, 0.83, 1e-9)
chk("11 discount ratio", rS / rU, 0.83, 1e-9)
cf = math.log((A - m) / A); dr = -math.log(rS / rU)
chk("11 cash-flow log", cf, -0.1863, 5e-5)
chk("11 discount log", dr, 0.1863, 5e-5)
chk("11 sum", cf + dr, 0, 1e-12)
qS2 = (A - m) / 0.055; chk("11 qS'", qS2, 2.1127, 5e-5)
chk("11 news return %", 100 * (qS2 / q - 1), 5.64)
chk("11 sacrifice $", (rU - rS) * 1e6, 11900, 1e-6)
chk("11 mitigation per $ of value $", m / q * 1e6, 11900, 1e-6)
assert sum(x < 0 for x in t1) == 14
N += 1

print(f"PASS {N} checks")
