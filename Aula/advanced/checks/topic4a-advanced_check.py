"""Assert every number printed in Aula/advanced/topic4a-advanced.tex.

Run: python -I Aula/advanced/checks/topic4a-advanced_check.py
Prints "PASS <n> checks" or stops at the first failing assert.
"""
n = 0


def check(value, printed, tol=1e-9):
    """Assert |value - printed| <= tol (tol = half a unit of the last printed digit)."""
    global n
    assert abs(value - printed) <= tol, (value, printed, tol)
    n += 1


# ---- Constructed example 1: fixed investment -----------------------------
I, R, pH, pL, B = 100, 150, 0.8, 0.5, 15
dp = pH - pL
check(dp, 0.3)
check(pH * R - I, 20)                       # (A1) NPV
check(pL * R + B - I, -10)                  # (A2)
check((dp * R) - B, 30)                     # efficiency gain of a_H
check(B / dp, 50)                           # min stake
check(R - B / dp, 100)                      # max pledge on success
P = pH * (R - B / dp)
check(P, 80)                                # expected pledgeable income
check(pH * B / dp, 40)                      # agency rent (nonpledgeable)
Abar = I - P
check(Abar, 20)
check(pH * B / dp - (pH * R - I), 20)
A = 30
Ru = (I - A) / pH
check(Ru, 87.5)
check(R - Ru, 62.5)
check(Ru / (I - A) - 1, 0.25)
check(1 / pH - 1, 0.25)
check(pH * (R - Ru) - A, 20)                # borrower gets NPV
A = 10
Ru = (I - A) / pH
check(Ru, 112.5)
check(R - Ru, 37.5)
check(pL * Ru - (I - A), -33.75)            # lender under shirking
check(pL * (R - Ru) + B - A, 23.75)         # borrower shirking payoff (net of A)
check(pH * (R - Ru) - A, 20)                # ... beats behaving
check(-33.75 + 23.75, pL * R + B - I)       # sum = NPV under shirking = -10
check(pH / dp, 8 / 3)                       # dAbar/dB
check(pH / dp, 2.667, 5e-4)
# B up by 3 -> Abar up by 8
check((pH * (B + 3) / dp - (pH * R - I)) - Abar, 8)
# collateral reading: same cutoff
Ru_c = (I - (1 - pH) * Abar) / pH            # lender gets pH Ru + (1-pH) A = I
check(Ru_c, 120)
check(R - Ru_c, 30)                          # Rf at A = Abar ...
check(B / dp - Abar, 30)                     # ... equals B/dp - A (IC with collateral)

# ---- Constructed example 2: R_S / R_F ------------------------------------
I, RS, RF, pH, pL, B = 100, 140, 20, 0.8, 0.5, 9
dp = pH - pL
check(B / dp, 30)
check(pH * RS + (1 - pH) * RF - I, 16)
check(pL * RS + (1 - pL) * RF + B - I, -11)
P_debt = pH * (RS - B / dp) + (1 - pH) * RF
check(P_debt, 92)
check(I - P_debt, 8)
keep = B / (dp * (RS - RF))
check(keep, 0.25)
V = pH * RS + (1 - pH) * RF
check(V, 116)
P_eq = (1 - keep) * V
check(P_eq, 87)
check(I - P_eq, 13)
check(B * RF / (dp * (RS - RF)), 5)
check((I - P_eq) - (I - P_debt), 5)
check(keep * RF, 5)                          # entrepreneur's failure payoff under equity
# first-best debt face at A = 20
A = 20
D = RF + (I - A - RF) / pH
check(D, 95)
check(pH * D + (1 - pH) * RF, 80)
check(RS - D, 45)
# A = 10: debt works, equity does not
A = 10
D = RF + (I - A - RF) / pH
check(D, 107.5)
check(RS - B / dp, 110)
alpha = (I - A) / V
check(alpha, 0.7759, 5e-5)
assert alpha > 1 - keep
n += 1
# soft debt: forgiveness s on failure raises Abar_debt by s
s = 5
check((I - (P_debt - s)) - (I - P_debt), 5)
check(I - (P_debt - s), 13)

# ---- Constructed example 3: variable investment ---------------------------
pH, pL, Rv, Bv = 0.8, 0.5, 1.5, 0.15
dp = pH - pL
rho1 = pH * Rv
rho0 = pH * (Rv - Bv / dp)
check(rho1, 1.2)
check(Bv / dp, 0.5)
check(rho0, 0.8)
check(pL * Rv + Bv, 0.9)
k = 1 / (1 - rho0)
check(k, 5)
check(rho0 / (1 - rho0), 4)
A = 10
check(k * A, 50)
check(k * A - A, 40)
check((rho1 - 1) * k * A, 10)
v = (rho1 - rho0) / (1 - rho0)
check(v, 2)
check(v * A, 20)
check(pH * Bv / dp / (1 - rho0), 2)          # Tirole (3.15)
check(k ** 2 * pH / dp, 66.67, 5e-3)        # |dk/dB|
rho0b = pH * (Rv - 0.18 / dp)
check(rho0b, 0.72)
check(1 / (1 - rho0b), 3.571, 5e-4)
# salvage RF per unit
RFv = 0.1
check(1 / (1 - (rho0 + RFv)), 10)
check(rho1 + RFv, 1.3)
# monitoring (Tirole Ex. 3.8): c = 0.02 cuts b to 0.09
c, b = 0.02, 0.09
kc = 1 / (1 - rho0 + c + (pH / dp) * (b - Bv))
check((pH / dp) * (b - Bv), -0.16)
check(1 - rho0 + c + (pH / dp) * (b - Bv), 0.06)
check(kc, 16.67, 5e-3)
check((rho1 - 1 - c) * kc, 3.0)
check((rho1 - 1) * k, 1.0)
check(c / dp, 1 / 15)                        # monitor stake per unit, R_m / I
check(pH * c / dp - c, 0.03333, 5e-6)        # monitor's contribution per unit I_m / I

# ---- PS4 Exercise 1 --------------------------------------------------------
I, R, pH, pL, B = 53, 60, 0.9, 0.8, 4
dp = pH - pL
check(pH * R - I, 1)
check(pL * R + B - I, -1)
check(pH * R, 54)
check(pL * R + B, 52)
check(I / pH, 58.89, 5e-3)
check(B / dp, 40)
check(R - B / dp, 20)
check(pH * (R - B / dp), 18)
check(I - pH * (R - B / dp), 35)
check(35 / 53, 0.6604, 5e-5)
check(1 / pH - 1, 0.1111, 5e-5)
check(pL * R - I, -5)
C = 2
check(B / dp - C, 38)
check(R - (B / dp - C), 22)
check(pH * 22, 19.8)
check(I - 19.8, 33.2)
check((1 - pH) * C, 0.2)
check(1 - (1 - pH) * C, 0.8)
check(0.8 * (35 - 33.2), 1.44)
check(0.2 * (I - 35), 3.6)
check(1.44 - 3.6, -2.16)
dp1 = 1 - pL
check(B / dp1 - C, 18)
check(R - (B / dp1 - C), 42)
check(I - 42, 11)
check(I - (R - B / dp1), 13)
b, c = 2, 1
check(b / dp, 20)
check(R - b / dp, 40)
check(pH * (R - b / dp), 36)
check(I + c - 36, 18)
check(pH * R - I - c, 0)

# ---- PS4 Exercise 2 --------------------------------------------------------
I, RS, RF, B = 53, 60, 10, 2
check(pH * RS + (1 - pH) * RF - I, 2)
check(pL * RS + (1 - pL) * RF + B - I, -1)
check(B / dp, 20)
check(pH * (RS - B / dp) + (1 - pH) * RF, 37)
check(I - 37, 16)
keep = B / (dp * (RS - RF))
check(keep, 0.4)
check((1 - keep) * (pH * RS + (1 - pH) * RF), 33)
check(I - 33, 20)
check(keep * RF, 4)
# (d) subsistence w0: debt Abar = 16 + w0 ; equity Abar = 53 - 55 min(0.6, 1 - w0/10)
for w0, a_debt, a_eq in ((0, 16, 20), (4, 20, 20), (6, 22, 31)):
    check(I - (37 - w0), a_debt)
    check(I - 55 * min(0.6, 1 - w0 / 10), a_eq)

# ---- Tirole Ex. 3.18 sanity (debt implementation) --------------------------
# with CE2 numbers: D solves pH D + (1-pH) RF = I - A, RF < D < RS
I, RS, RF, pH = 100, 140, 20, 0.8
A = 15
D = RF + (I - A - RF) / pH
check(D, 101.25)
assert RF < D < RS
n += 1

print(f"PASS {n} checks")
