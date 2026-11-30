"""Check every number printed in PS3-solutions.tex and PS3-solutions-short.tex.

Run: python -I Listas/PS3-solutions_check.py
Prints "PASS <n> checks" or stops at the first failing assert.
Tolerance: |computed - printed| <= half a unit in the last printed digit
(passed explicitly to each check as `tol`).
"""

n = 0


def check(value, printed, tol):
    """Assert that `value` rounds to the number printed in the solutions.

    value   -- number computed here from the statement's data.
    printed -- number as displayed in the .tex.
    tol     -- half a unit of the last printed digit.
    """
    global n
    assert abs(value - printed) <= tol, (value, printed, tol)
    n += 1


# Exercise 1: I=30, RS=50, RF=20, p=0.8 (good), q=0.6 (bad), alpha=0.5, r=0.
I, RS, RF, p, q, a = 30, 50, 20, 0.8, 0.6, 0.5
VG, VB = p * RS + (1 - p) * RF, q * RS + (1 - q) * RF
check(VG, 44, 1e-12)
check(VB, 38, 1e-12)
check(VG - I, 14, 1e-12)
check(VB - I, 8, 1e-12)
m = a * p + (1 - a) * q
check(m, 0.7, 1e-12)
Vm = m * RS + (1 - m) * RF
check(Vm, 41, 1e-12)
# (a) symmetric information: debt face values and equity shares
check((I - (1 - p) * RF) / p, 32.5, 1e-12)
check((I - (1 - q) * RF) / q, 36.67, 5e-3)
check(I / VG, 0.6818, 5e-5)
check(I / VB, 0.7895, 5e-5)
# (b) RuF = 0, RuS <= 30
check(I / m, 42.86, 5e-3)
check(m * 30, 21, 1e-12)
check(p * 30, 24, 1e-12)
check(I / p, 37.5, 1e-12)
check(I / q, 50, 1e-12)
# (c) all equity, pooled
s = I / Vm
check(s, 0.7317, 5e-5)
check(1 - s, 0.2683, 5e-5)
uGc, uBc = (1 - s) * VG, (1 - s) * VB
check(uGc, 11.805, 5e-4)
check(uBc, 10.195, 5e-4)
check(VG - I - uGc, 2.195, 5e-4)
check(s * RS, 36.585, 5e-4)
check(s * RF, 14.634, 5e-4)
check(s * (RS - RF), 21.951, 5e-4)
check((m - p) * s * (RS - RF), -2.195, 5e-4)
# (d) all debt, pooled
F = (I - (1 - m) * RF) / m
check(F, 34.286, 5e-4)
check(F / I - 1, 0.1429, 5e-5)
uGd, uBd = p * (RS - F), q * (RS - F)
check(RS - F, 15.714, 5e-4)
check(uGd, 12.571, 5e-4)
check(uBd, 9.429, 5e-4)
check(F - RF, 14.286, 5e-4)
check(14 + (m - p) * (F - RF), 12.571, 5e-4)
check((p - m) * (F - RF), 1.429, 5e-4)
check(8 + (m - q) * (F - RF), 9.429, 5e-4)
check(VB - I, 8, 1e-12)              # bad type if it issued equity alone (revealed)
# (f) reputational cost 10 on default
check(uGd - (1 - p) * 10, 10.571, 5e-4)
check(uBd - (1 - q) * 10, 5.429, 5e-4)
s2 = 10 / (m * (RS - RF))           # equity share of residual (30, 0) to raise 10
check(m * (RS - RF), 21, 1e-12)
check(s2, 0.4762, 5e-5)
check(RF + s2 * (RS - RF), 34.286, 5e-4)

# Exercise 2: I=30, R=50, p=0.8, q=0.7, delta=0.9.
I, R, p, q, d = 30, 50, 0.8, 0.7, 0.9
RuG, RuB = I / p, I / q
check(RuG, 37.5, 1e-12)
check(RuB, 42.857, 5e-4)
check(RuG / I - 1, 0.25, 1e-12)
check(RuB / I - 1, 0.4286, 5e-5)
check(p * R - I, 10, 1e-12)
check(q * R - I, 5, 1e-12)


def pool(alpha):
    """Pooled repayment and payoffs (good, bad) for prior alpha."""
    mm = alpha * p + (1 - alpha) * q
    Ru = I / mm
    return mm, Ru, p * (R - Ru), q * (R - Ru)


mm, Ru, uG, uB = pool(0.5)
check(mm, 0.75, 1e-12)
check(Ru, 40, 1e-12)
check(uG, 8, 1e-12)
check(uB, 7, 1e-12)
# (c) separating: (BE) p R~ + (1-p) d C = I ; (NM) q(R - R~) - (1-q) C = qR - I
check((1 - p) * d, 0.18, 1e-12)
check(q * R - (q * R - I), 30, 1e-12)
check(q * (R - RuG), 8.75, 1e-12)
check((1 - p) * d / p, 0.225, 1e-12)
check(q * 0.225, 0.1575, 1e-12)
check((1 - q) - q * 0.225, 0.1425, 1e-12)
C = (q * (R - RuG) - (q * R - I)) / ((1 - q) - q * (1 - p) * d / p)
check(q * (R - RuG) - (q * R - I), 3.75, 1e-12)
check(C, 26.316, 5e-4)
check(C, 500 / 19, 1e-12)
Rt = (I - (1 - p) * d * C) / p
check(Rt, 31.579, 5e-4)
check((1 - p) * d * C / p, 5.921, 5e-4)
# slide formula
check(((1 - q) - d * (1 - p)) / (p * (1 - q) - d * q * (1 - p)) * I, 31.579, 5e-4)
check((1 - q) - d * (1 - p), 0.12, 1e-12)
check(p * (1 - q) - d * q * (1 - p), 0.114, 1e-12)
uGs = p * (R - Rt) - (1 - p) * C
check(R - Rt, 18.421, 5e-4)
check(p * (R - Rt), 14.737, 5e-4)
check((1 - p) * C, 5.263, 5e-4)
check(uGs, 9.474, 5e-4)
check(uGs, 180 / 19, 1e-12)
check((1 - p) * (1 - d) * C, 0.526, 5e-4)
check(q * (R - Rt) - (1 - q) * C, 5, 1e-9)     # NM binds
check(p * Rt + (1 - p) * d * C, 30, 1e-9)      # BE binds
check(p * (R - RuB), 5.714, 5e-4)              # good mimicking bad
# (d) alpha = 0.9
mm, Ru, uG, uB = pool(0.9)
check(mm, 0.79, 1e-12)
check(Ru, 37.975, 5e-4)
check(R - Ru, 12.025, 5e-4)
check(uG, 9.620, 5e-4)
check(uB, 8.418, 5e-4)
# (e) cutoff: 40 - 24/m = 180/19
mhat = 24 / (40 - 180 / 19)
check(mhat, 114 / 145, 1e-12)
check(mhat, 0.786207, 5e-7)
check(40 - 180 / 19, 30.526, 5e-4)
ahat = (mhat - q) / (p - q)
check(ahat, 25 / 29, 1e-12)
check(ahat, 0.8621, 5e-5)

# Exercise 3: I=1, success 1.4 (0.8), failure 1 (0.2), r_f = 5%.
EX = 0.8 * 1.4 + 0.2 * 1
check(EX, 1.32, 1e-12)
check(EX / 1.05, 1.257143, 5e-7)
NPV = EX / 1.05 - 1
check(NPV, 0.257143, 5e-7)
check((EX - 1.05) / 1.05, 0.257143, 5e-7)
check(1 / 1.05, 0.952381, 5e-7)
D = 1.05 / 0.8
check(D, 1.3125, 1e-12)
check(D - 1, 0.3125, 1e-12)
check(1.4 - D, 0.0875, 1e-12)
check(0.8 * (1.4 - D), 0.07, 1e-12)
uE = 0.8 * (1.4 - D) / 1.05
check(uE, 0.066667, 5e-7)
check(0.2 * 1 / 1.05, 0.190476, 5e-7)
check(NPV - 0.2 / 1.05, 0.066667, 5e-7)

print(f"PASS {n} checks")
