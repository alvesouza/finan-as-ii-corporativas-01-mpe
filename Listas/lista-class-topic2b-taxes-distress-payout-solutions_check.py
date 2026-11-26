"""Numeric checks for Listas/lista-class-topic2b-taxes-distress-payout-solutions.tex.

Run: python -I Listas/lista-class-topic2b-taxes-distress-payout-solutions_check.py  -> PASS <n> checks
Tolerance: absolute, stated per call (default 1e-6; 0.005 for amounts printed to the cent,
5e-5 for rates printed to 4-5 decimals).
"""

N = 0


def chk(label, got, want, tol=1e-6):
    """Assert |got - want| <= tol (absolute); count the check."""
    global N
    assert abs(got - want) <= tol, f"{label}: got {got!r}, want {want!r} (tol {tol})"
    N += 1


# ---- Ex 1: Higgins 6.13 ----
D, rD, tau = 5_000_000, 0.06, 0.35
chk("1 interest", rD * D, 300_000)
chk("1 pretax income (m)", 10 / (1 - tau), 15.38, 0.005)
chk("1 ITS", tau * rD * D, 105_000)
chk("1 PV permanent", tau * D, 1_750_000)

# ---- Ex 2: Berk 17.6 ----
P0 = 1000 / 20
chk("2 P0", P0, 50)
chk("2 Q", 100 / P0, 2)
chk("2 E1", 1000 - 100, 900)
chk("2 N1", 20 - 2, 18)
chk("2 P1", 900 / 18, 50)
chk("2 dividend per share", 100 / 20, 5)
chk("2 ex-div price", 50 - 5, 45)
chk("2 wrong P (900/20)", 900 / 20, 45)

# ---- Ex 3: Higgins 6.6, slides' trade-off model, own numbers (r_f = 0, tau = 0.3) ----
t3 = 0.3


def gain3(K, a, b, C):
    """Value gain V(K) - V_U for X ~ U[a, b] in the slides' static trade-off model."""
    H = min(max((K - a) / (b - a), 0), 1)
    lo = min(max(K, a), b)
    shield = (lo ** 2 - a ** 2) / (2 * (b - a)) + K * (1 - H) if K > a else K
    return t3 * shield - C * H


chk("3 K* mature", 120 - 6 / t3, 100)
chk("3 C/tau", 6 / t3, 20)
chk("3 integral 80..100", (100 ** 2 - 80 ** 2) / 80, 45)
chk("3 K(1-H)", 100 * (120 - 100) / 40, 50)
chk("3 shield value", t3 * (45 + 50), 28.5)
chk("3 expected cost", 6 * (100 - 80) / 40, 3)
chk("3 gain K*", gain3(100, 80, 120, 6), 25.5)
chk("3 gain K=80", gain3(80, 80, 120, 6), 24)
chk("3 integral 80..120", (120 ** 2 - 80 ** 2) / 80, 100)
chk("3 gain K=120", gain3(120, 80, 120, 6), 24)
assert max(gain3(k / 10, 80, 120, 6) for k in range(0, 1201)) <= 25.5 + 1e-9; N += 1
chk("3 growth term1", t3 * (50 ** 2 / 400 + 50 * 150 / 200), 13.125)
chk("3 growth cost", 60 * 50 / 200, 15)
chk("3 growth gain K=50", gain3(50, 0, 200, 60), -1.875)
assert max(gain3(k, 0, 200, 60) for k in range(0, 201)) <= 1e-12; N += 1  # K* = 0

# ---- Ex 4: Berk 17.10 ----
def sell4(tg): return 50 - tg * (50 - 40)
def div4(td): return 40 + 10 * (1 - td)
chk("4a sell", sell4(0.15), 48.5)
chk("4a tax on gain", 0.15 * 10, 1.5)
chk("4a div", div4(0.15), 48.5)
chk("4a after-tax dividend", 10 * 0.85, 8.5)
chk("4b sell", sell4(0.20), 48)
chk("4b div", div4(0.40), 46)
chk("4b diff", sell4(0.20) - div4(0.40), 2)

# ---- Ex 5: Ross 16.17 ----
EBIT, RU, RD, TC = 14_000, 0.16, 0.09, 0.34
VU = EBIT * (1 - TC) / RU
chk("5 EBIT(1-T)", EBIT * (1 - TC), 9_240)
chk("5 VU", VU, 57_750)
V50 = VU / (1 - TC * 0.5)
chk("5 denom 50", 1 - TC * 0.5, 0.83)
chk("5 V50", V50, 69_578.31, 0.005)
chk("5 D50", V50 / 2, 34_789.16, 0.005)
RE50 = RU + (RU - RD) * 1 * (1 - TC)
chk("5 RE50", RE50, 0.2062)
chk("5 RE50 increment", (RU - RD) * (1 - TC), 0.0462)
W50 = 0.5 * RE50 + 0.5 * RD * (1 - TC)
chk("5 WACC50 parts", 0.5 * RE50, 0.1031); chk("5 WACC50 debt part", 0.5 * RD * (1 - TC), 0.0297)
chk("5 WACC50", W50, 0.1328)
chk("5 V50 via WACC", 9_240 / W50, V50, 1e-6)
V100 = VU / (1 - TC)
chk("5 V100", V100, 87_500)
chk("5 WACC100", RU * (1 - TC), 0.1056)
chk("5 V100 via WACC", 9_240 / 0.1056, 87_500, 1e-6)
chk("5 interest100", RD * V100, 7_875)
chk("5 equity CF100", (EBIT - RD * V100) * (1 - TC), 4_042.5)
chk("5 ratio 50 (+20.5%)", round(V50 / VU - 1, 3), 0.205)
chk("5 ratio 100 (+51.5%)", round(V100 / VU - 1, 3), 0.515)
chk("5 wrong D=0.5VU", VU + TC * 0.5 * VU, 67_567.5)

# ---- Ex 6: G&T 14.14 ----
TE, TD, TC6, D6, r6 = 0.14, 0.28, 0.34, 100, 0.10
chk("6 interest", r6 * D6, 10)
lost = 10 * (1 - TC6) * (1 - TE)
chk("6 equity lost", lost, 5.676)
chk("6 (1-Tc)(1-Te)", (1 - TC6) * (1 - TE), 0.5676)
recv = 10 * (1 - TD)
chk("6 debt received", recv, 7.2)
chk("6 yearly gain", recv - lost, 1.524)
chk("6 disc rate", r6 * (1 - TD), 0.072)
chk("6 PV", (recv - lost) / 0.072, 21.1667, 5e-5)
Tg = 1 - (1 - TC6) * (1 - TE) / (1 - TD)
chk("6 ratio", (1 - TC6) * (1 - TE) / (1 - TD), 0.78833, 5e-6)
chk("6 Tg", Tg, 0.21167, 5e-6)
chk("6 TgD", Tg * D6, 21.17, 0.005)
chk("6 TcD", TC6 * D6, 34)
chk("6 equity value drop", lost / 0.072, 78.83, 0.005)
chk("6 net gain", 100 - lost / 0.072, Tg * D6, 1e-9)
assert 1 - (1 - TD) / ((1 - TC6) * (1 - TE)) < 0; N += 1  # upside-down formula is negative

# ---- Ex 7: Ross 16.20, Exemplo 16.4 check and CMPC identity ----
chk("7 ex16.4 increment", 0.10 * (500 / 170) * 0.66, 0.19412, 5e-6)
chk("7 ex16.4 RE", 0.20 + 0.10 * (500 / 170) * 0.66, 0.3941, 5e-5)
E7, D7, RU7, RD7, T7 = 170, 500, 0.20, 0.10, 0.34
RE7 = RU7 + (RU7 - RD7) * D7 / E7 * (1 - T7)
V7 = E7 + D7
chk("7 CMPC identity", E7 / V7 * RE7 + D7 / V7 * RD7 * (1 - T7), RU7 * (1 - T7 * D7 / V7))
# MM II from cash flows: EBIT chosen so that VU = V - T*D
VU7 = V7 - T7 * D7
EBIT7 = RU7 * VU7 / (1 - T7)
chk("7 RE from cash flow", (EBIT7 - RD7 * D7) * (1 - T7) / E7, RE7)

# ---- Ex 8: G&T 15.6 ----
rin = 0.08 * (1 - 0.40)
chk("8 r_in", rin, 0.048)
for t, out in ((0, 0.08), (0.25, 0.06), (0.40, 0.048)):
    chk(f"8 r_out {t}", 0.08 * (1 - t), out)
pay = {t: (1 - t) * (1 + 0.08 * (1 - t)) * 1e6 for t in (0, 0.25, 0.40)}
ret = {t: (1 - t) * (1 + rin) * 1e6 for t in (0, 0.25, 0.40)}
for t, p, r, d in ((0, 1_080_000, 1_048_000, -32_000), (0.25, 795_000, 786_000, -9_000),
                   (0.40, 628_800, 628_800, 0)):
    chk(f"8 pay {t}", pay[t], p, 1e-6); chk(f"8 retain {t}", ret[t], r, 1e-6)
    chk(f"8 diff {t}", ret[t] - pay[t], d, 1e-6)
rp = 0.07 * (1 - 0.30 * 0.40)
chk("8 corp tax on pref", 0.07 * 0.30 * 0.40, 0.0084)
chk("8 r_in pref", rp, 0.0616)
chk("8 0.3*40%", 0.30 * 0.40, 0.12)
pref = {t: (1 - t) * (1 + rp) * 1e6 for t in (0, 0.25, 0.40)}
for t, v, d in ((0, 1_061_600, -18_400), (0.25, 796_200, 1_200), (0.40, 636_960, 8_160)):
    chk(f"8 pref {t}", pref[t], v, 1e-6); chk(f"8 pref diff {t}", pref[t] - pay[t], d, 1e-6)
for t in (0, 0.25, 0.40):  # individuals' own preferred is worse than T-bonds
    assert 0.07 * (1 - t) < 0.08 * (1 - t) or t == 1; N += 1

# ---- Ex 9: Amaro 2.2.7 #2 illustration ----
r0, rb = 0.06, 0.08
chk("9 1-tc", r0 / rb, 0.75)
tc = 1 - r0 / rb
chk("9 tc", tc, 0.25)
chk("9 top-rate debt cost", rb * (1 - 0.35), 0.052)
assert rb * (1 - 0.35) < r0; N += 1
chk("9 p", tc / 0.35, 5 / 7)
chk("9 p approx", round(5 / 7, 3), 0.714)

# ---- Ex 10: Amaro 4.1.7 #5 numerical check ----
rho, Bt, X, I, V1 = 0.10, 200, 100, 60, 500
for label, Dv, Bn, mp in (("A", 40, 220, 0), ("B", 90, 270, 0), ("C", 90, 220, 50)):
    chk(f"10 {label} sources=uses", mp + Bn, I - (X - Dv) + (1 + rho) * Bt)
    bracket = Dv + (V1 - Bn - mp) + (1 + rho) * Bt
    chk(f"10 {label} bracket", bracket, 540)
    chk(f"10 {label} Vt", bracket / (1 + rho), 490.91, 0.005)
    chk(f"10 {label} equity", bracket / (1 + rho) - Bt, 290.91, 0.005)
chk("10 rollover", (1 + rho) * Bt, 220)
chk("10 (4.4)", (X - I + V1) / (1 + rho), 540 / 1.1)
chk("10 debt value", (1 + rho) * Bt / (1 + rho), Bt)

print(f"PASS {N} checks")
