"""Numeric checks for Aula/advanced/topic2b-advanced.tex.

Every number printed in the deck is recomputed here. Run: python -I <this file>.
"""
from math import isclose


def close(a, b, tol=5e-3):
    """True when a and b agree to an absolute tolerance (deck numbers are rounded)."""
    return isclose(a, b, abs_tol=tol)


# --- Interest tax shield from the income statement (slides 2-3) -----------------
ebit, interest, tau = 1850.0, 350.0, 0.35
tax_l = (ebit - interest) * tau
tax_u = ebit * tau
assert close(tax_l, 525) and close(tax_u, 647.5)
assert close(tax_u - tax_l, 122.5) and close(interest * tau, 122.5)
payout_l = (ebit - interest - tax_l) + interest      # net income + interest
payout_u = ebit - tax_u
assert close(payout_l, 1325) and close(payout_u, 1202.5)

# --- Repurchase example (slides 14-15) ------------------------------------------
VU, D, tau = 600.0, 500.0, 0.40
VL = VU + tau * D
assert close(VL, 800)
P = VL / 1000                                         # price at announcement, before buyback
N = D / P
assert close(P, 0.8) and close(N, 625) and close(P * (1000 - N), 300)
assert close((P - 0.6) * 1000, 200)

# --- WACC with constant debt and growth (constructed) ---------------------------
FCF1, rU, g, tau, Dc = 10.0, 0.10, 0.03, 0.30, 50.0
VU = FCF1 / (rU - g)
VL0 = VU + tau * Dc
d0 = Dc / VL0
r_period0 = rU * (1 - tau * d0)                       # one-period WACC at date 0
r_gordon = rU - (rU - g) * tau * d0                   # constant rate valid in Gordon at date 0
assert close(VU, 142.857) and close(VL0, 157.857) and close(d0, 0.31674, 1e-4)
assert close(r_period0, 0.090498, 1e-5) and close(r_gordon, 0.093348, 1e-5)
assert close(FCF1 / (r_gordon - g), VL0)
assert FCF1 / (r_period0 - g) > VL0 + 7               # plugging the one-period rate overvalues
assert close(FCF1 / (r_period0 - g), 165.30, 0.01)
# The period-by-period WACC (with d_t falling as V grows) reproduces VL0 exactly.
T = 4000
V = [0.0] * (T + 1)
V[T] = (FCF1 * (1 + g) ** T) / (rU - g) + tau * Dc    # terminal value at T (APV)
for t in range(T - 1, -1, -1):
    Vt_guess = (FCF1 * (1 + g) ** t) / (rU - g) + tau * Dc
    w = rU * (1 - tau * Dc / Vt_guess)
    V[t] = (FCF1 * (1 + g) ** t + V[t + 1]) / (1 + w)
assert close(V[0], VL0, 1e-6)

# --- Three closed forms for V_ITS (slide 13), constructed numbers ---------------
FCF1, rU, rD, g, tau, Dg = 7500.0, 0.12, 0.05, 0.04, 0.40, 25000.0
cont = tau * rD * Dg / (rU - g)
annual = cont * (1 + rU) / (1 + rD)
assert close(cont, 6250) and close(annual, 6666.67, 0.01)

# --- APV vs WACC example (slides 28-31) ------------------------------------------
rE = rU + (rU - rD) * (25 / 75)                       # 14.333%
assert close(rE, 0.143333, 1e-5)
rW = 0.75 * rE + 0.25 * rD * (1 - tau)
assert close(rW, 0.115, 1e-9)
VL = FCF1 / (rW - g)
assert close(VL, 100000) and close(VL - 60000, 40000)
assert close(0.75 * rE + 0.25 * rD, 0.12, 1e-9)
VU = FCF1 / (rU - g)
assert close(VU, 93750) and close(VU + cont, VL)
# Slide rounding: r_E = 14.33% gives 11.4975% and 11.9975%
assert close(0.75 * 0.1433 + 0.25 * 0.05 * 0.6, 0.114975, 1e-9)

# --- APV with a fixed 60,000 loan repaid in five years (slide 32) --------------
its = 60000 * 0.05 * 0.40
assert close(its, 1200)
pv = sum(its / 1.05 ** t for t in range(1, 6))
assert close(pv, 5195.37, 0.01)
assert close(93750 + pv, 98945.37, 0.01)

# --- Risky debt: coupon yield vs expected return (slides 62-63) ----------------
Dt, expected_payoff, coupon, tau = 525.0, 700.0, 50.0, 0.35
rD_risky = expected_payoff / Dt - 1
rbar = coupon / Dt
assert close(rD_risky, 0.3333, 1e-4) and close(rbar, 0.095238, 1e-5)
assert close(rD_risky * Dt, 175)
assert close(rD_risky - tau * rbar, 0.30, 1e-9)

# --- 100%-debt puzzle (slide 33) ------------------------------------------------
assert close(0.35 * 0.20, 0.07) and close(0.35 * 0.50, 0.175)

# --- Static trade-off with uniform cash flow (constructed) --------------------
Xbar, tau, C = 200.0, 0.30, 30.0


def gain(K, Xlow=0.0, Xhigh=Xbar, tau=tau, C=C, r=0.0):
    """V(K) - V_U for X ~ U[Xlow, Xhigh] in the slides' trade-off model."""
    width = Xhigh - Xlow
    if K <= Xlow:
        return tau * K / (1 + r)
    H = (K - Xlow) / width
    int_x = (K ** 2 - Xlow ** 2) / (2 * width)       # integral of x h(x) from Xlow to K
    return (tau * (int_x + K * (1 - H)) - C * H) / (1 + r)


Kstar = Xbar - C / tau
assert close(Kstar, 100)
assert close(gain(100), 7.5) and close(gain(50), 5.625) and close(gain(150), 5.625)
assert close(gain(200), 0.0)
assert max(gain(k / 10) for k in range(0, 2001)) <= gain(100) + 1e-12
assert close(0.7 * 100, 70)                             # V_U with r = 0
# Comparative statics in the closed form K* = Xbar - C/tau
assert Xbar - C / 0.35 > Kstar and Xbar - 40 / tau < Kstar

# --- Bank capital (constructed, no taxes) ---------------------------------------
rA, rDb = 0.05, 0.04
roe = lambda e: rA + (rA - rDb) * (1 - e) / e
assert close(roe(0.05), 0.24) and close(roe(0.10), 0.14)

# --- Dividend financed by an equity issue (constructed) ------------------------
V0, n0, div = 1000.0, 100, 1.0
P_ex = (V0 - div * n0) / n0
new_shares = div * n0 / P_ex
assert close(P_ex, 9) and close(new_shares, 11.111, 1e-3)
assert close(div + P_ex, 10)
assert close((n0 + new_shares) * P_ex, 1000)

# --- Miller (1977) ---------------------------------------------------------------
Tg = lambda tc, ts, tb: 1 - (1 - tc) * (1 - ts) / (1 - tb)
assert close(Tg(0.35, 0.0, 0.35), 0.0)
assert close(1 - 0.65 * 0.85, 0.4475)
assert close(Tg(0.35, 0.15, 0.4475), 0.0, 1e-12)
assert close(Tg(0.35, 0.35, 0.35), 0.35)

# --- DeAngelo-Masulis (constructed) ---------------------------------------------
tau, tb, ts = 0.35, 0.30, 0.10
tau_hat = 1 - (1 - tb) / (1 - ts)
assert close(tau_hat, 0.2222, 1e-4)


def istar(ndts):
    """Interest that equates the expected marginal tax rate to tau_hat, X ~ U[0,100]."""
    i = 100 - ndts - 100 * tau_hat / tau
    return max(i, 0.0)


assert close(istar(20), 16.51, 0.01) and close(istar(40), 0.0)
assert close(100 * tau_hat / tau, 63.49, 0.01)
# check: expected marginal tax rate at i* equals tau_hat
assert close(tau * (100 - 20 - istar(20)) / 100, tau_hat, 1e-12)

# --- Effective dividend tax (constructed) ---------------------------------------
td, tgains = 0.40, 0.20
tstar = (td - tgains) / (1 - tgains)
assert close(tstar, 0.25)
assert close(2 * (1 - tstar), 1.5)

# --- Real exercise: Berk 16.22 (Hawar) ------------------------------------------
E0 = 5.50 * 10
P1 = (E0 + 0.30 * 20) / 10
assert close(P1, 6.10)
bought = 20 / P1
assert close((E0 + 6 - 20) / (10 - bought), 6.10)
pv_fdc = 0.30 * 20 - (5.75 * 10 - E0)
assert close(pv_fdc, 3.5)

# --- Real exercise: G&T 16.2 (Nigel) --------------------------------------------
VU = (0.5 * 140 + 0.5 * 44) / 1.10
assert close(VU, 83.64)
D44 = 44 / 1.10
assert close(D44, 40) and 44 + 0.05 * D44 >= 44
E44 = (0.5 * (140 + 2 - 44) + 0.5 * (44 + 2 - 44)) / 1.10
assert close(E44, 45.45) and close(D44 + E44, 85.45)
assert close(VU + 2 / 1.10, 85.45)
D70 = 47 / 1.075
assert close(D70, 43.72)
assert 44 + 0.05 * D70 < 70
E70 = 0.5 * (140 + 0.05 * D70 - 70) / 1.10
assert close(E70, 32.81) and close(D70 + E70, 76.53)
assert D70 + E70 < D44 + E44
# PV of bankruptcy cost and of the tax saving with F = 70
assert close(0.5 * 20 / 1.10, 9.09) and close(0.05 * D70, 2.19)

# Largest safe face value with Nigel's saving: 44 + 0.05 F/1.1 >= F
F_safe = 44 / (1 - 0.05 / 1.10)
assert close(F_safe, 46.10, 0.01)


def nigel_value(F):
    """Firm value D + E for face value F (saving 0.05 x debt raised, cost 20 in default)."""
    D = F / 1.10
    if 44 + 0.05 * D >= F - 1e-12:
        return 92 / 1.10 + 0.05 * D / 1.10
    D = 0.0
    for _ in range(500):
        D = (0.5 * min(F, 140 + 0.05 * D) + 0.5 * (24 + 0.05 * D)) / 1.10
    return D + 0.5 * max(140 + 0.05 * D - F, 0) / 1.10


best_F = max(range(0, 30000), key=lambda f: nigel_value(f / 100)) / 100
assert abs(best_F - F_safe) < 0.02

# --- Real exercise: G&T 14.14 (Jack and Tyler) ----------------------------------
tg = Tg(0.34, 0.14, 0.28)
assert close(tg, 0.21167, 1e-5) and close(tg * 100, 21.17)
assert close(10 * 0.66 * 0.86, 5.676) and close(10 * 0.72, 7.2)
assert close((7.2 - 5.676) / 0.072, 21.1667, 1e-4)

print("topic2b-advanced: all checks passed")
