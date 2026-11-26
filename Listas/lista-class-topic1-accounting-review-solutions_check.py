"""Numeric checks for Listas/lista-class-topic1-accounting-review-solutions.tex.

Run: python -I Listas/lista-class-topic1-accounting-review-solutions_check.py  -> PASS <n> checks
Tolerance: exact for integer arithmetic; printed rounding (0.005 for 2-decimal ratios, 0.0005 for
percentages printed with one decimal as fractions) otherwise.
"""
N = 0


def chk(label, got, want, tol=1e-9):
    """Assert |got - want| <= tol (absolute); count the check."""
    global N
    assert abs(got - want) <= tol, f"{label}: got {got!r}, want {want!r} (tol {tol})"
    N += 1


R2, P1 = 0.005, 0.0005  # 2-decimal ratio; percentage printed with one decimal (as a fraction)

# ---- Ex 1: Ross 2.17 ----
F = 7300
chk("1a E", max(8400 - F, 0), 1100)
chk("1a D", min(8400, F), 7300)
chk("1b E", max(6700 - F, 0), 0)
chk("1b D", min(6700, F), 6700)
chk("1b shortfall", F - 6700, 600)
chk("1b A-F", 6700 - F, -600)

# ---- Ex 2: Berk 2.9 ----
CA, CL, INV, CASH = 18.75, 6.99, 0.25, 7.12
chk("2a CR", CA / CL, 2.68, R2)
chk("2b CA-Inv", CA - INV, 18.50)
chk("2b QR", (CA - INV) / CL, 2.65, R2)
chk("2c Apple gap", INV / CL, 0.04, R2)
chk("2c Dell gap", 1.30 - 1.25, 0.05)
chk("2c QR ratio", round((CA - INV) / CL, 2) / 1.25, 2.12, R2)
chk("2c cash ratio", CASH / CL, 1.02, R2)

# ---- Ex 3: Berk 2.30 ----
chk("3 rev", 1 + 4, 5)
chk("3 earn", 5 - 2, 3)
chk("3 dA", 4 - 2 + 1, 3)

# ---- Ex 4: Higgins 1.9 ----
chk("4 cash", 500_000 + 130_000 - 150_000, 480_000)
chk("4 wrong", 480_000 + 25_000, 505_000)

# ---- Ex 5: Higgins 2.1 (own illustration) ----
TA, E = 100, 50
def ni(q): return 110 * q - 60 * q - 30
chk("5 base NI", 100 - 60 - 30, 10)
chk("5 base ROE", (10 / 100) * (100 / 100) * (TA / E), 0.20)
chk("5 q*", 40 / 50, 0.8)
chk("5 NI(0.8)", ni(0.8), 10, 1e-9)
chk("5 S(.75)", 110 * 0.75, 82.5)
chk("5 NI(.75)", ni(0.75), 7.5)
chk("5 m(.75)", ni(0.75) / 82.5, 0.0909, 0.00005)
chk("5 t(.75)", 82.5 / TA, 0.825)
chk("5 ROE(.75)", ni(0.75) / E, 0.15)
chk("5 S(.95)", 110 * 0.95, 104.5)
chk("5 NI(.95)", ni(0.95), 17.5, 1e-9)
chk("5 m(.95)", ni(0.95) / 104.5, 0.1675, 0.00005)
chk("5 t(.95)", 104.5 / TA, 1.045)
chk("5 ROE(.95)", ni(0.95) / E, 0.35, 1e-9)
chk("5 m(.8)", 10 / 88, 0.1136, 0.00005)
chk("5 S(.8)", 110 * 0.8, 88, 1e-9)
chk("5 ROE(.8)", ni(0.8) / E, 0.20, 1e-9)

# ---- Ex 6: Ross 2.19-2.20 ----
ebit = 730_000 - 580_000 - 105_000 - 135_000
chk("6 EBIT", ebit, -90_000)
chk("6 EBT", ebit - 75_000, -165_000)
ocf = ebit + 135_000 - 0
chk("6 OCF", ocf, 45_000)
chk("6 reconcile", -165_000 + 135_000 + 75_000, 45_000)
chk("6 NI+Dep", -165_000 + 135_000, -30_000)
chk("6 CFS", 25_000 - 0, 25_000)
chk("6 CFC", ocf - 25_000, 20_000)
chk("6 NB", 75_000 - 20_000, 55_000)
chk("6 tax credit", 0.34 * 165_000, 56_100)

# ---- Ex 7: Berk 2.29 (Heinz) ----
cols = {  # Oct-08, Jul-08, Apr-08, Jan-08
    "ni": (276_710, 228_964, 194_062, 218_532),
    "dep": (69_997, 75_733, 74_570, 73_173),
    "adj": (14_359, -13_142, 48_826, -47_993),
    "ar": (-38_869, -53_218, 100_732, -84_711),
    "liab": (82_816, -111_577, 201_725, 39_949),
    "inv": (-195_186, -114_121, 85_028, 57_681),
    "oth": (17_675, -26_574, 12_692, -2_097),
    "cfo": (227_502, -13_935, 717_635, 254_534),
    "capex": (-82_584, -41_634, -100_109, -69_170),
    "cfi": (-196_952, -35_437, -251_331, -96_848),
    "div": (-131_483, -131_333, -119_452, -121_404),
    "stock": (78_774, 1_210, -76_807, -79_288),
    "nb": (515_709, 114_766, -283_696, 64_885),
    "ofin": (-282, 2_000, -46_234, 39_763),
    "cff": (462_718, -13_357, -526_189, -96_044),
    "fx": (-119_960, -610, 32_807, 6_890),
    "dcash": (373_308, -63_339, -27_078, 68_532),
}
S = {k: sum(v) for k, v in cols.items()}
for i in range(4):  # column-by-column: the book's subtotals add up
    chk(f"7 CFO col {i}", sum(cols[k][i] for k in ("ni", "dep", "adj", "ar", "liab", "inv", "oth")), cols["cfo"][i])
    chk(f"7 CFF col {i}", sum(cols[k][i] for k in ("div", "stock", "nb", "ofin")), cols["cff"][i])
chk("7 sumNI", S["ni"], 918_268)
chk("7 sumCFO", S["cfo"], 1_185_736)
chk("7 dep", S["dep"], 293_473)
chk("7 adj", S["adj"], 2_050)
chk("7 ar", S["ar"], -76_066)
chk("7 liab", S["liab"], 212_913)
chk("7 inv", S["inv"], -166_598)
chk("7 oth", S["oth"], 1_696)
chk("7 CFI", S["cfi"], -580_568)
chk("7 frac inv", -S["cfi"] / S["cfo"], 0.4896, 0.00005)
chk("7 frac inv pct", -S["cfi"] / S["cfo"], 0.490, P1)
chk("7 capex", S["capex"], -293_497)
chk("7 capex frac", -S["capex"] / S["cfo"], 0.248, P1)
chk("7 CFF", S["cff"], -172_872)
chk("7 frac fin", -S["cff"] / S["cfo"], 0.1458, 0.00005)
chk("7 frac fin pct", -S["cff"] / S["cfo"], 0.146, P1)
chk("7 div", S["div"], -503_672)
chk("7 stock", S["stock"], -76_111)
chk("7 nb", S["nb"], 411_664)
chk("7 ofin", S["ofin"], -4_753)
chk("7 payout", -(S["div"] + S["stock"]), 579_783)
chk("7 fx", S["fx"], -80_873)
chk("7 dcash", S["cfo"] + S["cfi"] + S["cff"] + S["fx"], 351_423)
chk("7 dcash col", S["dcash"], 351_423)
chk("7 CFO/NI", S["cfo"] / S["ni"] - 1, 0.29, 0.005)
chk("7 div frac", -S["div"] / S["cfo"], 0.425, P1)

# ---- Ex 8: Berk 2.32 (Clorox), Sep-04 -> Dec-04 ----
chk("8 dE", -457_000 - 1_644_000, -2_101_000)
chk("8 dLTD", 2_124_000 - 474_000, 1_650_000)
chk("8 dSTD", 2_000 - 173_000, -171_000)
chk("8 dAP", 1_467_000 - 922_000, 545_000)
chk("8 dOL", 574_000 - 559_000, 15_000)
chk("8 dTL", 4_167_000 - 2_128_000, 2_039_000)
chk("8 dTL parts", 1_650_000 - 171_000 + 545_000 + 15_000, 2_039_000)
chk("8 dTA", 3_710_000 - 3_772_000, -62_000)
chk("8 identity", 2_039_000 - 2_101_000, -62_000)
chk("8 D Mar05", 410_000 + 2_381_000, 2_791_000)
chk("8 D/E Mar05", 2_791_000 / -346_000, -8.07, R2)
chk("8 D Sep04", 173_000 + 474_000, 647_000)
chk("8 D/E Sep04", 647_000 / 1_644_000, 0.39, R2)
chk("8 D Dec04", 2_000 + 2_124_000, 2_126_000)
chk("8 dD", 2_126_000 - 647_000, 1_479_000)
chk("8 dE Q1-05", -346_000 - (-457_000), 111_000)
chk("8 dE Q3-04", 1_644_000 - 1_540_000, 104_000)
for col, (ta, tl, eq) in {"Mar05": (3_756_000, 4_102_000, -346_000), "Dec04": (3_710_000, 4_167_000, -457_000),
                          "Sep04": (3_772_000, 2_128_000, 1_644_000), "Jun04": (3_834_000, 2_294_000, 1_540_000)}.items():
    chk(f"8 A=L+E {col}", tl + eq, ta)

# ---- Ex 9: Higgins 2.10 ----
A9, L9, EBIT9, I9, P9, t9 = 500, 200, 120, 28, 24, 0.40
div9 = 0.30 * 20
chk("9 E", A9 - L9, 300)
chk("9 L/E", L9 / (A9 - L9), 0.667, P1)
chk("9 TIE", EBIT9 / I9, 4.29, R2)
chk("9 grossP", P9 / (1 - t9), 40, 1e-9)
chk("9 TBC", EBIT9 / (I9 + P9 / (1 - t9)), 1.76, R2)
chk("9 div", div9, 6, 1e-9)
chk("9 grossDiv", div9 / (1 - t9), 10, 1e-9)
chk("9 b-i", (EBIT9 - I9) / EBIT9, 0.767, P1)
chk("9 b-ii", (EBIT9 - (I9 + 40)) / EBIT9, 0.433, P1)
chk("9 b-iii", (EBIT9 - 78) / EBIT9, 0.350, P1)
chk("9 check iii NI", (78 - I9) * (1 - t9), P9 + div9, 1e-9)
chk("9 check iii tax", (78 - I9) * t9, 20, 1e-9)
chk("9 no grossup", EBIT9 / (I9 + P9), 2.31, R2)

# ---- Ex 10: Ross R 2.1 (Mara) ----
t10 = 0.34
chk("10 A08", 2205 + 7344, 9549)
chk("10 L08", 1003 + 3106, 4109)
chk("10 E08", 9549 - 4109, 5440)
chk("10 A09", 2429 + 7650, 10079)
chk("10 L09", 1255 + 2085, 3340)
chk("10 E09", 10079 - 3340, 6739)
ebit10 = 4507 - 2633 - 952
chk("10 EBIT", ebit10, 922)
chk("10 EBT", ebit10 - 196, 726)
chk("10 tax exact", t10 * 726, 246.84, 1e-9)
tax10 = round(t10 * 726)
chk("10 tax", tax10, 247)
chk("10 NI", 726 - tax10, 479)
chk("10 RE", 479 - 250, 229)
ocf10 = ebit10 + 952 - tax10
chk("10 OCF", ocf10, 1627)
capex10 = 7650 - 7344 + 952
chk("10 capex", capex10, 1258)
chk("10 dNFA", 7650 - 7344, 306)
chk("10 NWC08", 2205 - 1003, 1202)
chk("10 NWC09", 2429 - 1255, 1174)
dnwc = 1174 - 1202
chk("10 dNWC", dnwc, -28)
cfa = ocf10 - capex10 - dnwc
chk("10 CFA", cfa, 397)
nb10 = 2085 - 3106
chk("10 NB", nb10, -1021)
cfc = 196 - nb10
chk("10 CFC", cfc, 1217)
chk("10 dE", 6739 - 5440, 1299)
neweq = 1299 - 229
chk("10 new equity", neweq, 1070)
cfs = 250 - neweq
chk("10 CFS", cfs, -820)
chk("10 identity", cfc + cfs, cfa)
nopat = ebit10 * (1 - t10)
chk("10 NOPAT", nopat, 608.52, 1e-9)
fcf = nopat + 952 - capex10 - dnwc
chk("10 FCF", fcf, 330.52, 1e-9)
chk("10 gap", cfa - fcf, 66.48, 1e-9)
chk("10 rounding", tax10 - t10 * 726, 0.16, 1e-9)
chk("10 gap=shield-rounding", 66.64 - 0.16, 66.48, 1e-9)
chk("10 shield", t10 * 196, 66.64, 1e-9)
chk("10 at interest", 196 * (1 - t10), 129.36, 1e-9)
fcfe = fcf - 196 * (1 - t10) + nb10
chk("10 FCFE", fcfe, -819.84, 1e-9)
chk("10 FCFE~CFS", fcfe, cfs, 0.5)
chk("10 third of LTD repaid", 1021 / 3106, 1 / 3, 0.01)

print(f"PASS {N} checks")
