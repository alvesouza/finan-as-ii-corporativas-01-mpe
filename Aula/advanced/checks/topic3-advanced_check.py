"""Numeric checks for Aula/advanced/topic3-advanced.tex.

Every number printed in the deck is recomputed here. Run: python -I <this file>.
"""
from math import isclose, sqrt


def close(a, b, tol=5e-3):
    """True when a and b agree to an absolute tolerance (deck numbers are rounded)."""
    return isclose(a, b, abs_tol=tol)


# --- Lemons model, slides 21-27 ------------------------------------------------
R, I, p = 50.0, 30.0, 0.8


def pool(alpha, q):
    """Pooling outcome: (m, Ru or None, U_good, U_bad) with r = 0."""
    m = alpha * p + (1 - alpha) * q
    if m * R < I:
        return m, None, 0.0, 0.0
    Ru = I / m
    return m, Ru, p * (R - Ru), q * (R - Ru)


# symmetric information
assert close(I / p, 37.5) and close(I / p / I - 1, 0.25)
assert close(I / 0.7, 42.857) and close(I / 0.7 / I - 1, 0.42857, 1e-4)
assert close(p * R - I, 10) and close(0.7 * R - I, 5)
assert close(0.5 * p * R + 0.5 * 0.7 * R, 37.5)
# q = 0.7, alpha = 0.5
m, Ru, UG, UB = pool(0.5, 0.7)
assert close(m, 0.75) and close(Ru, 40) and close(Ru / I - 1, 0.3333, 1e-4)
assert close(UG, 8) and close(UB, 7)
chi = 0.5 * (p - 0.7) / p
assert close(chi, 0.0625) and close(chi / (1 - chi) * I, 2) and close((p * R - I) - 2, UG)
# q = 0.5, alpha = 0.5
m, Ru, UG, UB = pool(0.5, 0.5)
assert close(m, 0.65) and close(Ru, 46.15) and close(Ru / I - 1, 0.538, 1e-3)
assert close(UG, 3.08) and close(UB, 1.92)
assert close(0.5 * p * R + 0.5 * 0.5 * R, 32.5) and close(0.5 * p * R + 0.5 * I, 35)
assert close(0.5 * R - I, -5)
# alpha = 0.2, q = 0.5
m, Ru, _, _ = pool(0.2, 0.5)
assert close(m, 0.56) and Ru is None
assert close(0.2 * p * R + 0.8 * I, 32)
alpha_star = (I / R - 0.5) / (p - 0.5)
assert close(alpha_star, 1 / 3, 1e-9)
assert (I / R - 0.7) / (p - 0.7) < 0          # q = 0.7: lending for every alpha
# Tirole's form of alpha*
assert close(alpha_star * (p * R - I) + (1 - alpha_star) * (0.5 * R - I), 0, 1e-9)

# --- Credit bureau, slides 28-37 -------------------------------------------------
acc = 0.9


def bureau(alpha, q):
    """Posterior success probabilities and P(xG) for a symmetric signal of accuracy acc."""
    PxG = alpha * acc + (1 - alpha) * (1 - acc)
    mG = (alpha * acc * p + (1 - alpha) * (1 - acc) * q) / PxG
    mB = (alpha * (1 - acc) * p + (1 - alpha) * acc * q) / (1 - PxG)
    return PxG, mG, mB


PxG, mG, mB = bureau(0.5, 0.7)
assert close(PxG, 0.5) and close(mG, 0.79) and close(mB, 0.71)
RG, RB = I / mG, I / mB
assert close(RG, 37.97) and close(RG / I - 1, 0.2658, 1e-4)
assert close(RB, 42.25) and close(RB / I - 1, 0.4085, 1e-4)
uG = acc * p * (R - RG) + (1 - acc) * p * (R - RB)
uB = (1 - acc) * 0.7 * (R - RG) + acc * 0.7 * (R - RB)
assert close(p * (R - RG), 9.62) and close(p * (R - RB), 6.20)
assert close(uG, 9.28) and close(uB, 5.72)
assert close(PxG * mG * R + (1 - PxG) * mB * R, 37.5)
PxG, mG, mB = bureau(0.5, 0.5)
assert close(mG, 0.77) and close(mB, 0.53) and mB * R < I
assert close(I / mG / I - 1, 0.2987, 1e-4)
assert close(PxG * mG * R + (1 - PxG) * I, 34.25)
# with alpha = 0.3 the signal is not uninformative about P(xG)
assert close(bureau(0.3, 0.7)[0], 0.34)

# --- Pecking order with RS/RF (constructed) ------------------------------------
RS, RF, Ip, pg, qb, a = 60.0, 20.0, 40.0, 0.8, 0.55, 0.5
m = a * pg + (1 - a) * qb
assert close(m, 0.675)
npv_g = pg * RS + (1 - pg) * RF - Ip
assert close(npv_g, 12) and close(qb * RS + (1 - qb) * RF - Ip, 2)
assert m * RS + (1 - m) * RF > Ip
# debt
RuS = RF + (Ip - RF) / m
assert close(RuS, 49.63)
assert close(m * RuS + (1 - m) * RF, Ip, 1e-9)
disc_debt = (pg - m) * (RuS - RF)
assert close(disc_debt, 3.704) and close(npv_g - disc_debt, 8.296)
# direct utility check
assert close(pg * (RS - RuS) + (1 - pg) * 0, npv_g - disc_debt, 1e-9)
# equity (proportional share s)
s = Ip / (m * RS + (1 - m) * RF)
assert close(s, 0.8511, 1e-4)
disc_eq = (pg - m) * s * (RS - RF)
assert close(s * (RS - RF), 34.04) and close(disc_eq, 4.255) and close(npv_g - disc_eq, 7.745)
assert close(pg * (1 - s) * RS + (1 - pg) * (1 - s) * RF, npv_g - disc_eq, 1e-9)

# --- Stiglitz-Weiss numbers (slide 55) ---------------------------------------
pL, XL, pH, XH, alpha, Isw = 0.9, 100.0, 0.6, 150.0, 0.5, 85.0
Rbar = pL * XL
assert close(Rbar, pH * XH)
r_star = Rbar / (pL * Isw) - 1
r_max = Rbar / (pH * Isw) - 1
assert close(r_star, 0.1765, 1e-4) and close(r_max, 0.7647, 1e-4)
msw = alpha * pL + (1 - alpha) * pH
assert close(msw, 0.75)
assert close(msw * (1 + r_star), 0.8824, 1e-4)
assert close(pH * (1 + r_star), 0.7059, 1e-4)
assert close(pH * (1 + r_max), 1.0588, 1e-4)
assert close(1 / pH - 1, 0.6667, 1e-4)
assert msw * (1 + r_star) < 1                    # pooled region never breaks even
assert close(Rbar - Isw, 5)

# --- Costly collateral (constructed: R=50, I=30, p=0.8, q=0.7, delta=0.5) ------
q, delta = 0.7, 0.5
CG = I * (p - q) / (p * (1 - q) - delta * q * (1 - p))
RuG = I * ((1 - q) - delta * (1 - p)) / (p * (1 - q) - delta * q * (1 - p))
assert close(CG, 17.647) and close(RuG, 35.294)
assert close(CG, I / (1 + q * (1 - p) * (1 - delta) / (p - q)), 1e-9)
assert close(p * RuG + (1 - p) * delta * CG, I, 1e-9)                 # break-even
assert close(q * RuG + (1 - q) * CG, I, 1e-9)                         # no-mimicking binds
sig_cost = (1 - p) * (1 - delta) * CG
assert close(sig_cost, 1.765)
assert close(p * (R - RuG) - (1 - p) * CG, p * R - I - sig_cost, 1e-9)
m_hat = p / (1 + sig_cost / I)
alpha_hat = (m_hat - q) / (p - q)
assert close(m_hat, 0.7556, 1e-4) and close(alpha_hat, 0.5556, 1e-4)
assert sig_cost < 2                                                    # alpha = 0.5: signal pays

# --- Leland-Pyle (constructed) ------------------------------------------------
th1, th2, rs2 = 0.05, 0.15, 2.0                      # rs2 = rho * sigma^2
k = 2 * (th2 - th1) / rs2
at = (-k + sqrt(k * k + 4 * k)) / 2
assert close(k, 0.1) and close(at, 0.2702, 1e-4)
assert close(at ** 2 / (1 - at), k, 1e-12)
cost = rs2 * at ** 2 / 2
assert close(cost, 0.0730, 1e-4)
assert close(th2 * (1 - at) + at * th1 - cost, th1, 1e-12)            # bad type indifferent
assert th2 - cost > th1                                                # good prefers own allocation
alpha_bar = sqrt(2 * (th2 - th1) / rs2)
assert close(alpha_bar, 0.3162, 1e-4) and alpha_bar > at
# pooling with lambda = 0.5: price 0.10, good type keeps 0.10 > 0.077
assert close(0.5 * th1 + 0.5 * th2, 0.10) and (th2 - 0.10) <= rs2 / 2
assert close(th2 - cost, 0.0770, 1e-4)

# --- Rock (constructed) -------------------------------------------------------
VG, VB, a, lam = 120.0, 80.0, 0.5, 0.2
Vhat = a * VG + (1 - a) * VB
P0 = (Vhat - lam * a * VG) / (1 - lam * a)
assert close(Vhat, 100) and close(P0, 97.78)
assert close(a * (1 - lam) * (VG - P0) + (1 - a) * (VB - P0), 0, 1e-9)
assert close(Vhat / P0 - 1, 0.0227, 1e-4)
P0_more = (Vhat - 0.4 * a * VG) / (1 - 0.4 * a)
assert close(P0_more, 95.0) and P0_more < P0

# --- Tirole Application 2 (constructed) ---------------------------------------
pT, qT, aT, tau, RT = 0.6, 0.3, 0.5, 0.2, 100.0
mT = aT * pT + (1 - aT) * qT
assert close(mT, 0.45)
thr = (pT + tau) / (mT + tau)
assert close(thr * 10, 12.31) and close(thr * 18, 22.15)
assert tau * RT >= thr * 10 and tau * RT < thr * 18
chi_t = (1 - aT) * (pT - qT) / (pT + tau)
assert close(chi_t, 0.1875) and close(chi_t / (1 - chi_t), 0.2308, 1e-4)
assert close(chi_t / (1 - chi_t) * 10, 2.31) and close(chi_t / (1 - chi_t) * 18, 4.15)
V0 = aT * pT * RT + (1 - aT) * ((qT + tau) * RT - 18)
V1 = (qT + tau) * RT - 18
assert close(V0, 46) and close(V1, 32) and close(V1 / V0 - 1, -0.3043, 1e-4)
assert (qT + tau) * RT - 18 > qT * RT                                   # bad type issues

# --- Ross (1977) (constructed) -------------------------------------------------
g0, g1, L, c, t = 1.0, 1.0, 50.0, 100.0, 150.0
B = g0 / (4 * g1 * L) * (t ** 2 - c ** 2)
assert close(B, 62.5) and B < t
assert close(sqrt(4 * g1 * L / g0 * B + c ** 2), t, 1e-9)

# --- Real exercise: G&T 19.6 ---------------------------------------------------
n = 100 / 6.0
assert close(n, 16.67)
assert close(1120 / (100 + n), 9.60) and close(1000 / 100, 10.0)
assert close(n / (100 + n), 1 / 7, 1e-9) and close(1120 / 7, 160)
assert close(1000 * 100 / (100 * 120), 8.33)
n2 = 100 / 6.2
assert close(1120 / (100 + n2), 9.64)

print("topic3-advanced: all checks passed")
