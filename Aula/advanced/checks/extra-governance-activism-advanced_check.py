"""Numeric checks for Aula/advanced/extra-governance-activism-advanced.tex (run: python -I <this file>)."""
from math import comb


def close(a, b, tol=1e-4):
    return abs(a - b) < tol


# --- Common base parameters (constructed examples, Tirole Sec. 3.2 model) ---
pH, pL, R, I, B = 0.8, 0.5, 2.0, 1.0, 0.3
dp = pH - pL
PI0 = pH * (R - B / dp)                      # pledgeable income, no monitoring
assert close(dp, 0.3) and close(PI0, 0.8) and close(pH * R - I, 0.6)
assert close(I - PI0, 0.2)                   # minimum A without help

# --- Constructed example: early signal (Tirole Sec. 8.2.2) ---
nuH, nuL = 0.9, 0.4
sHH = (pH - nuL) / (nuH - nuL)               # from (8.1)
sLH = (pL - nuL) / (nuH - nuL)               # from (8.2)
assert close(sHH, 0.8) and close(sLH, 0.2)
assert nuH > pH                               # Assumption 8.1
PIs = pH * R - sHH / (sHH - sLH) * B         # (8.3)
assert close(sHH / (sHH - sLH), 4 / 3) and close(pH / dp, 8 / 3)
assert close(PIs, 1.2) and close(I - PIs, -0.2)
B1 = sHH * (nuH - nuL) / (sHH * (nuH - nuL) + nuL) * B
assert close(B1, 0.15) and close(B1, B * (sHH / (sHH - sLH)) / (pH / dp))
# identity pH/dp = [sHH(nuH-nuL)+nuL] / [(sHH-sLH)(nuH-nuL)]
assert close(pH / dp, (sHH * (nuH - nuL) + nuL) / ((sHH - sLH) * (nuH - nuL)))
# designated monitor's options (8.4), c = 0.02
c_m = 0.02
s_star = c_m / (sHH * (nuH * R - pH * R))
assert close(s_star, 0.125)
# entrepreneur reward with A = 0.1: pH R - sHH Rb* = I - A
Rb_star = (pH * R - (I - 0.1)) / sHH
assert close(Rb_star, 0.875) and Rb_star >= B / (sHH - sLH) and close(B / (sHH - sLH), 0.5)

# --- Constructed example: active monitoring (Tirole Sec. 9.2.1) ---
b, c = 0.09, 0.03
PIm = pH * (R - b / dp) - c                  # (9.8) left side minus c
assert close(PIm, 1.33)
assert close(pH * b / dp + c, 0.27) and pH * b / dp + c < pH * B / dp   # (9.9)
Rm = c / dp
Im = pL * c / dp
assert close(Rm, 0.1) and close(Im, 0.05) and close(pH * Rm - c, Im)     # (9.6)
assert close(pH * R - I - c, 0.57)           # (9.10)
assert close(I - PIm, -0.33)
# uninformed investors (9.7) with Rb = b/dp, A = 0
Rb = b / dp
assert close(pH * (R - Rb - Rm), I - 0.0 - Im + (PIm - I))   # slack equals PIm - I

# --- Tirole Exercise 9.6 illustration ---
assert close(c / dp, 0.1)

# --- Constructed example: CARA-normal pay (Holmstrom-Milgrom) ---
r, k = 2.0, 1.0
for s2, beta_exp, S_exp in [(0.25, 2 / 3, 1 / 3), (0.10, 5 / 6, 5 / 12)]:
    beta = 1 / (1 + r * k * s2)
    e = beta / k
    S = e - k * e ** 2 / 2 - r * beta ** 2 * s2 / 2
    assert close(beta, beta_exp) and close(S, S_exp)
    assert close(S, 1 / (2 * k * (1 + r * k * s2)))
    # FOC check: surplus is maximized at beta
    for d in (-1e-3, 1e-3):
        bb = beta + d
        assert bb / k - bb ** 2 / (2 * k) - r * bb ** 2 * s2 / 2 < S

# --- Higgins Exercise 1.2 (Braintree) ---
assets, equity, profit = 7000.0, 5000.0, 100.0   # $ millions
assert close(profit / equity, 0.02) and close(profit / assets, 0.0142857)
assert close(profit - 0.10 * equity, -400.0)

# --- Shleifer-Vishny uniform case (Amaro 8.1.5 #5) ---
def sv(alpha):
    Zc = (1 - 2 * alpha) / (1 + 2 * alpha)
    pi = 1 / (1 + 2 * alpha)
    return Zc, pi

for a, Zc_e, pi_e in [(0.0, 1.0, 1.0), (0.1, 2 / 3, 0.833333), (0.2, 3 / 7, 0.714286)]:
    Zc, pi = sv(a)
    assert close(Zc, Zc_e) and close(pi, pi_e)
    assert close(pi, (1 + Zc) / 2)            # pi* = E[Z | Z >= Zc]
    assert close(0.5 * Zc - (0.5 - a) * pi, 0)  # (8.2) binds at Zc with c = 0
    assert close(Zc, (0.5 - a) / (0.5 + a))
h = 1e-6
for a in (0.05, 0.2, 0.4):
    dpi = (sv(a + h)[1] - sv(a - h)[1]) / (2 * h)
    dZ = (sv(a + h)[0] - sv(a - h)[0]) / (2 * h)
    assert close(dpi, -2 / (1 + 2 * a) ** 2) and close(dZ, -1 / (0.5 + a) ** 2)
# value terms and research gain
for a, val_e, G_e in [(0.1, 5 / 18, 1 / 36), (0.2, 20 / 49, 4 / 49)]:
    Zc, _ = sv(a)
    assert close((1 - Zc ** 2) / 2, val_e) and close((1 - Zc) ** 2 / 4, G_e)
I1, I2 = (1 / 36) / 0.1, (4 / 49) / 0.1
assert close(I1, 0.277778) and close(I2, 0.816327)
assert close(I1 * 5 / 18, 0.07716) and close(I2 * 20 / 49, 0.33319)

# --- Constructed example: Aghion-Bolton (Tirole Sec. 10.2.1) ---
tau, gamma = 0.1, 0.3
assert tau * R < gamma                        # investor control first-best suboptimal
PI_E = pH * (R - B / dp)
PI_I = (pH + tau) * (R - B / dp)
assert close(PI_E, 0.8) and close(PI_I, 0.9)
assert close(pH * R - I, 0.6) and close((pH + tau) * R - I - gamma, 0.5)
assert close(I - PI_E, 0.2) and close(I - PI_I, 0.1)
A = 0.15
x = ((I - A) / (R - B / dp) - pH) / tau      # stochastic control
assert close(x, 0.5) and close(pH * R - I - x * (gamma - tau * R), 0.55)

# --- Contingent control (Tirole Sec. 10.2.3) with sHH = 0.8, sLH = 0.2 ---
sHL = 1 - sHH
PI_nc = (pH + tau) * R - sHH * B / (sHH - sLH)
PI_ct = (pH + sHL * tau) * R - sHH * (B / (sHH - sLH) - gamma)
assert close(PI_nc, 1.4) and close(PI_ct, 1.48)
assert close(PI_ct - PI_nc, sHH * gamma - (1 - sHL) * tau * R) and close(PI_ct - PI_nc, 0.08)
assert B / (sHH - sLH) - gamma >= 0

# --- Tirole Exercise 10.5 illustration ---
nu = 0.1
assert close(nu * B / dp, 0.1)
g_small = 0.05                                 # nu B / dp > gamma -> IC2 binds
Rb2 = (B - g_small) / (dp - nu)
assert close(Rb2, 1.25) and Rb2 > B / dp and close(pH * (R - Rb2), 0.6)
PI_inv = pH * (R - B / (dp - nu))
assert close(PI_inv, 0.4) and PI_inv < PI0

# --- Proxy contests: Tirole p. 38 numbers are quotes, not computed ---
print("governance-activism checks passed")
