"""Check every number printed in Aula/advanced/topic1-advanced.tex.

Run: python -I Aula/advanced/checks/topic1-advanced_check.py
Prints "PASS <n> checks" or stops at the first failing assert.
Each check(value, printed, tol): |value - printed| <= tol (half a unit of the last printed digit).
"""

n = 0


def check(value, printed, tol=0.0):
    """Assert that `value` (computed from the data) matches the number printed in the deck."""
    global n
    assert abs(value - printed) <= tol + 1e-12, (value, printed, tol)
    n += 1


# ---- Starbucks (slides 24-25, USD millions) --------------------------------
check(29968 - 37872, -7904)

# ---- GPA balance sheet (slide 21, BRL millions) ----------------------------
check(8711 + 686 + 6536 + 1708, 17641)
check(17641 + 35654, 53295)
check(36488 + 16807, 53295)
check(17641 - 18483, -842)
check(17641 / 18483, 0.95, 0.005)
check((17641 - 6536) / 18483, 0.60, 0.005)
check(11424 / 18483, 0.62, 0.005)

# ---- Constructed: debt-financed buyback --------------------------------------
V = 150 + 40                       # market value of the firm before (equity 150, debt 40)
check(60 - 80, -20)                # book equity after buying back 80
check(40 + 80, 120)                # book debt after
check(V - 120, 70)                 # market equity after (MM, no taxes)
check(120 / 70, 1.71, 0.005)       # market D/E after
check(40 / 150, 0.27, 0.005)       # market D/E before

# ---- GM income statement (slide 39, USD millions) ----------------------------
check(108673 + 13812, 122485)
check(97539 + 11274, 108813)
check(122485 - 108813, 13672)
check(13672 - 7038, 6634)
check(6634 + 2559, 9193)
check(9193 - 1098, 8095)
check(8095 - 1774, 6321)
check(100 * 13672 / 122485, 11.2, 0.05)
check(100 * 6634 / 122485, 5.4, 0.05)
check(100 * 6321 / 122485, 5.2, 0.05)
check(9193 / 1098, 8.4, 0.05)
check(100 * 1774 / 8095, 21.9, 0.05)
check(9193 + 12815, 22008)         # EBITDA with D&A from the cash-flow statement

# ---- Constructed: matching principle ----------------------------------------
cash_exp = [40 - 100, 40, 40, 40, 40]
matched = [40 - 20] * 5
check(sum(cash_exp), 100)
check(sum(matched), 100)

# ---- Constructed: operating leverage ------------------------------------------
def ebit(S, vc, FC):
    return S * (1 - vc) - FC


check(ebit(1000, 0.6, 300), 100)
check(1000 * 0.4 / ebit(1000, 0.6, 300), 4)
check(ebit(900, 0.6, 300), 60)
check(100 * (ebit(900, 0.6, 300) / 100 - 1), -40)
check(ebit(1000, 0.8, 100), 100)
check(1000 * 0.2 / ebit(1000, 0.8, 100), 2)
check(ebit(900, 0.8, 100), 80)

# ---- DuPont table (slide 48, Higgins) ------------------------------------------
check(21.60 * 0.54 * 1.27, 14.8, 0.05)
check(18.6 * 0.04 * 11.44, 8.5, 0.05)
check(10.3 * 0.65 * 2.36, 15.8, 0.05)    # slide prints 15.90%: rounding of inputs
check(9.7 * 0.87 * 1.7, 14.3, 0.05)      # slide prints 14.40%

# ---- ROIC example (slide 50, Higgins) ------------------------------------------
ebit_ = 120
for D, E, NI, roe, roa in [(900, 100, 18, 18.0, 1.8), (0, 1000, 72, 7.2, 7.2)]:
    ni = (ebit_ - 0.10 * D) * (1 - 0.40)
    check(ni, NI, 1e-9)
    check(100 * ni / E, roe, 1e-9)
    check(100 * ni / (D + E), roa, 1e-9)
    check(100 * ebit_ * 0.6 / (D + E), 7.2, 1e-9)
# Leverage decomposition: ROE = ROIC + (ROIC - rD(1-t)) D/E
check(7.2 + (7.2 - 10 * 0.6) * 9, 18.0, 1e-9)
check(10 * 0.6, 6.0)

# ---- Constructed: cash conversion cycle -------------------------------------
check(45 + 60 - 50, 55)

# ---- Constructed: P/E from the Gordon model -----------------------------------
def pe(b, roe, r):
    return (1 - b) / (r - b * roe)


check(0.4 * 0.15, 0.06, 1e-12)
check(pe(0.4, 0.15, 0.10), 15.0, 1e-9)
check(pe(0.4, 0.10, 0.10), 10.0, 1e-9)
check(pe(0.7, 0.10, 0.10), 10.0, 1e-9)
check(pe(0.4, 0.08, 0.10), 8.82, 0.005)

# ---- GM cash-flow statement (slide 58) ------------------------------------------
cfo = 6321 + 12815 - 1341 + 42 - 104 - 1063
check(cfo, 16670)
cfi = -5300 - 16204 + 11941 - 12263
check(cfi, -21826)
cff = 277 + 78527 - 72663 + 492 - 669 - 412
check(cff, 5552)
check(cfo + cfi + cff - 222, 174)
check(22943 + 174, 23117)
check(cfo - 5300, 11370)                # CFO minus capex ("FCFE before net borrowing")

# ---- Constructed: one-year three-statement firm ---------------------------------
S, COGS, SGA, DEP = 1000, 600, 150, 50
EBIT = S - COGS - SGA - DEP
check(EBIT, 200)
INT, tau = 20, 0.30
EBT = EBIT - INT
check(EBT, 180)
TAX = tau * EBT
check(TAX, 54, 1e-9)
NI = EBT - TAX
check(NI, 126, 1e-9)
CAPEX, dAR, dINV, dAP = 80, 20, 10, 5
dNWC = dAR + dINV - dAP
check(dNWC, 25)
NETBOR, DIV = 30, 60
CFO = NI + DEP - dNWC
check(CFO, 151, 1e-9)
check(CFO - CAPEX + NETBOR - DIV, 41, 1e-9)        # change in cash
FCF = EBIT * (1 - tau) + DEP - CAPEX - dNWC
check(FCF, 85, 1e-9)
check(EBIT * (1 - tau), 140, 1e-9)
check(INT * (1 - tau), 14, 1e-9)
FCFE = FCF - INT * (1 - tau) + NETBOR
check(FCFE, 101, 1e-9)
check(CFO - CAPEX + NETBOR, FCFE, 1e-9)
check(FCFE - DIV, 41, 1e-9)
check(INT - NETBOR, -10)                             # cash to creditors
check(FCF + tau * INT, 91, 1e-9)                     # capital cash flow
check((INT - NETBOR) + FCFE, 91, 1e-9)
check(tau * EBIT, 60, 1e-9)
check(tau * INT, 6, 1e-9)

# ---- Constructed: residual income vs dividend discount -------------------------
r, roe, payout = 0.10, 0.15, 0.60
B = [100.0]
NIs, divs = [], []
for t in range(3):
    ni = roe * B[-1]
    d = payout * ni
    NIs.append(ni)
    divs.append(d)
    B.append(B[-1] + ni - d)
check(NIs[0], 15, 1e-9)
check(divs[0], 9, 1e-9)
check(B[1], 106, 1e-9)
check(NIs[1], 15.9, 1e-9)
check(B[2], 112.36, 1e-9)
check(NIs[2], 16.854, 1e-9)
check(B[3], 119.1016, 1e-9)
cf = [divs[0], divs[1], divs[2] + B[3]]
check(cf[1], 9.54, 1e-9)
check(cf[2], 129.214, 0.0005)
ddm = sum(c / (1 + r) ** (t + 1) for t, c in enumerate(cf))
RI = [NIs[t] - r * B[t] for t in range(3)]
check(RI[0], 5, 1e-9)
check(RI[1], 5.3, 1e-9)
check(RI[2], 5.618, 1e-9)
rim = B[0] + sum(x / (1 + r) ** (t + 1) for t, x in enumerate(RI))
check(ddm, 113.15, 0.005)
check(rim, 113.15, 0.005)
check(abs(ddm - rim), 0, 1e-9)

# ---- Real exercise: Berk 2.30 ---------------------------------------------------
check(5 - 2, 3)          # earnings, $ million
check(5 - 1, 4)          # receivables

# ---- Real exercise: Higgins 1.9 ------------------------------------------------
check(500000 + 130000 - 150000, 480000)

# ---- Real exercise: Higgins 2.7 ------------------------------------------------
for ebit7, D7, E7, roe7, roa7, roic7 in [(450, 290, 910, 33.1, 25.1, 26.3),
                                          (470, 1490, 370, 69.2, 13.8, 17.7)]:
    ni7 = (ebit7 - 0.07 * D7) * 0.7
    check(100 * ni7 / E7, roe7, 0.05)
    check(100 * ni7 / (D7 + E7), roa7, 0.05)
    check(100 * ebit7 * 0.7 / (D7 + E7), roic7, 0.05)
check((450 - 0.07 * 290) * 0.7, 300.79, 0.005)
check((470 - 0.07 * 1490) * 0.7, 255.99, 0.005)
check(0.07 * 290, 20.3, 1e-9)
check(0.07 * 1490, 104.3, 1e-9)
check(0.07 * 0.7 * 100, 4.9, 1e-9)                   # after-tax cost of debt, %
check(1490 / 370, 4.03, 0.005)
check(290 / 910, 0.32, 0.005)

# ---- PS1 Ex. 1(b): deferred-tax example ----------------------------------------
check(50 * 0.7 + 50, 85, 1e-9)
check(85 / 1.1 + 85 / 1.1**2, 147.52, 0.005)
check(100 / 1.1 + 70 / 1.1**2, 148.76, 0.005)
check(15 / 1.1 - 15 / 1.1**2, 1.24, 0.005)

# ---- Tirole stylized facts quoted (Table 2.2, p. 96; Jensen-Murphy p. 25) -------
check(66.9 + 23.1 + 9.7 + 0.8, 100.5, 1e-9)   # US: retentions+loans+bonds+shares (rest: trade credit etc.)
check(3.25 / 1000 * 100, 0.325, 1e-12)

# ---- Extra printed values ------------------------------------------------------
check(16670 / 6321, 2.6, 0.05)                     # GM CFO / NI
for x, pr in [(9 / 1.1, 8.18), (9.54 / 1.1**2, 7.88), (129.214 / 1.1**3, 97.08),
              (5 / 1.1, 4.55), (5.3 / 1.1**2, 4.38), (5.618 / 1.1**3, 4.22)]:
    check(x, pr, 0.005)
check(10.1124 + 119.1016, 129.214, 1e-9)
check(0.6 * 16.854, 10.1124, 1e-9)
check((0.6) / (0.10 - 0.4 * 0.08), 8.82, 0.005)
check(0.10 - 0.4 * 0.08, 0.068, 1e-12)
check(1 + 4 - 2, 3)                                # Berk 2.30 balance-sheet check
check(3 - 4 + 2, 1)                                # Berk 2.30 CFO
check(0.3 / (0.10 - 0.7 * 0.10), 10.0, 1e-9)

print(f"PASS {n} checks")
