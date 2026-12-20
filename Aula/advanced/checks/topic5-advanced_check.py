"""Numeric checks for Aula/advanced/topic5-advanced.tex (run: python -I <this file>)."""
import math


def close(a, b, tol=1e-6):
    return abs(a - b) < tol


# --- Constructed example 1: termination threat (slides 7-11, Tirole Sec. 3.8) ---
p, R1, R2, L, need = 0.6, 8.0, 10.0, 4.0, 5.0          # need = I - A
liq = need / (p * R2 + (1 - p) * L)                      # 1 - gamma0, eq. (3.21)
D = liq * R2                                             # IC binds, gamma1 = 1
assert close(liq, 0.657895) and close(D, 6.578947)
assert D <= R1                                           # LL not binding
assert close(p * D + (1 - p) * liq * L, need)            # IR binds
Ub = p * (R1 - D + R2) + (1 - p) * (1 - liq) * R2
first_best = p * R1 + R2 - need
waste = (1 - p) * liq * (R2 - L)
assert close(Ub, 8.221053) and close(first_best, 9.8) and close(waste, 1.578947)
assert close(Ub, first_best - waste)


def liq_prob(p, R2, L, need):
    return need / (p * R2 + (1 - p) * L)


h = 1e-6
base = liq_prob(p, R2, L, need)
assert liq_prob(p, R2 + h, L, need) < base      # more to lose -> less termination
assert liq_prob(p, R2, L + h, need) < base      # higher L -> less termination
assert liq_prob(p + h, R2, L, need) < base      # higher p -> less termination
assert liq_prob(p, R2, L, need - h) < base      # more net worth -> less termination

# Renegotiation (slide 12): borrower pays at most L, lender gets at most L < I - A
assert p * L + (1 - p) * L < need

# --- PS3 Exercise 3 ---
npv = (0.8 * 1.4 + 0.2 * 1.0) / 1.05 - 1
assert close(npv, 0.257143)
Dps = 1.05 / 0.8
assert close(Dps, 1.3125) and Dps <= 1.4
UE = 0.8 * (1.4 - Dps) / 1.05
assert close(UE, 0.066667) and close(npv - UE, 0.2 / 1.05) and close(0.2 / 1.05, 0.190476)
assert close(1.0 / 1.05, 0.952381)

# --- PS5 Question 3 (beta = 0.8, K = 1 > beta) ---
beta = 0.8
Kp = 4 * beta / 9
rev = Kp * (1 - math.sqrt(Kp / beta))
assert close(rev, 4 * beta / 27)
grid = max(k / 10000 * beta * (1 - math.sqrt(k / 10000)) for k in range(10001))
assert close(grid, rev, 1e-6)
n = 200000
gain = sum((beta**2 * th**2 - beta * Kp) for th in ((2 / 3) + (i + 0.5) / n / 3 for i in range(n))) / n / 3
assert close(gain, 7 * beta**2 / 81, 1e-6)
assert close(beta / 3 / (4 * beta / 27), 2.25)
assert close(4 / 9, 0.444444) and close(20 / 27, 0.740741)
assert close(4 / 27, 0.148148)

# --- Amaro de Matos 5.2.5 #1: beta0 decreasing in q (alpha*y/2 <= cbar) ---
for K, y, alpha, cbar in [(1, 4, 0.5, 2), (2, 10, 1.0, 5), (1, 3, 0.8, 1.3)]:
    assert alpha * y / 2 <= cbar
    b = lambda q: K / (q * y / 2 + (1 - q) * alpha**2 * y**2 / (4 * cbar))
    assert b(0.6) <= b(0.5) + 1e-12

# --- Constructed example 2: static sovereign default (slides 21, 27-29) ---
lo, hi, yhat, r = 50.0, 150.0, 45.0, 0.05
F = lambda x: min(max((x - lo) / (hi - lo), 0.0), 1.0)
delta = lambda b: F(yhat + b)                           # default iff y < yhat + b
q = lambda b: (1 - delta(b)) / (1 + r)
assert close(q(5), 1 / 1.05) and close(q(5), 0.952381)  # risk-free up to b = 5
bstar = max((i / 100 for i in range(0, 10501)), key=lambda b: q(b) * b)
assert close(bstar, 52.5) and close(q(52.5), 0.5) and close(delta(52.5), 0.475)
assert close(q(52.5) * 52.5, 26.25) and close(1 / q(52.5) - 1, 1.0)
assert close(q(80) * 80, q(25) * 25) and close(q(80) * 80, 19.047619)

# Claim 4: concavity makes repayment costlier at low y
u = math.log
k = 10.0
assert (u(60) - u(60 - k)) > (u(120) - u(120 - k))

print("topic5-advanced checks: all assertions passed")
print(f"  termination: 1-gamma0={liq:.6f}, D={D:.6f}, Ub={Ub:.6f}, waste={waste:.6f}")
print(f"  PS3: NPV={npv:.6f}, D={Dps:.4f}, U_E={UE:.6f}")
print(f"  PS5: K'={Kp:.6f} (4b/9), revenue={rev:.6f} (4b/27), gain={gain:.6f} (7b^2/81)")
print(f"  sovereign: b*={bstar}, q={q(bstar):.4f}, delta={delta(bstar):.3f}, raised={q(bstar)*bstar:.4f}")
