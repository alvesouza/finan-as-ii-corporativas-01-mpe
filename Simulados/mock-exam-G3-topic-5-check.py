"""Check every closed form, sign, limit and number of mock-exam-G3-topic-5.tex.

Run: python -X utf8 Simulados/mock-exam-G3-topic-5-check.py
Aborts (AssertionError) on the first mismatch; prints "ALL CHECKS PASSED" otherwise.
"""
import random
import sympy as sp

ok = 0


def chk(cond, msg):
    global ok
    assert cond, msg
    ok += 1


def zero(e):
    return sp.simplify(e) == 0


# Q1: Laffer curve with uniform output and linear threshold y*(b) = y_lo + kappa b
b, kap, ylo, yhi, r = sp.symbols("b kappa y_lo y_hi r", positive=True)
rev = b * (1 - kap * b / (yhi - ylo)) / (1 + r)
bs = sp.solve(sp.diff(rev, b), b)
chk(len(bs) == 1 and zero(bs[0] - (yhi - ylo) / (2 * kap)), "Q1 b*")
chk(zero(rev.subs(b, bs[0]) - (yhi - ylo) / (4 * kap * (1 + r))), "Q1 max revenue")
chk(zero((kap * bs[0] / (yhi - ylo)) - sp.Rational(1, 2)), "Q1 default prob 1/2 at b*")
chk(zero(sp.diff(rev, b, 2) + 2 * kap / ((yhi - ylo) * (1 + r))), "Q1 concavity")
for d in [(yhi - ylo) / kap, (yhi - ylo) / (2 * kap * (1 + r)), (yhi - ylo) / (4 * kap)]:
    chk(not zero(d - bs[0]), "Q1 distractor equals key")
# general FOC (quiz hard question): d/db [b(1-F(y*(b)))]
F = sp.Function("F")
ys = sp.Function("ystar")
g = b * (1 - F(ys(b)))
chk(zero(sp.diff(g, b) - (1 - F(ys(b)) - b * sp.diff(F(ys(b)), b))), "general FOC structure")

# Q2: payoff change from raising gamma1 by eps and D by eps L
p, R1, D, g0, g1, V2, L, eps, I, A = sp.symbols("p R_1 D gamma_0 gamma_1 V_2 L epsilon I A", positive=True)
U = p * (R1 - D + g1 * V2) + (1 - p) * g0 * V2
dU = U.subs({D: D + eps * L, g1: g1 + eps}) - U
chk(zero(dU - p * eps * (V2 - L)), "Q2 payoff change")
IR = p * (D + (1 - g1) * L) + (1 - p) * (1 - g0) * L
chk(zero(IR.subs({D: D + eps * L, g1: g1 + eps}) - IR), "Q2 IR unchanged")
for d in [eps * (V2 - L), p * eps * V2, (1 - p) * eps * (V2 - L)]:
    chk(not zero(d - p * eps * (V2 - L)), "Q2 distractor equals key")

# Q4: optimal contract
lam = sp.symbols("lambda", positive=True)  # lambda = 1 - gamma0
sol = sp.solve([p * D + (1 - p) * lam * L - (I - A), lam * V2 - D], [D, lam], dict=True)[0]
den = p * V2 + (1 - p) * L
chk(zero(sol[lam] - (I - A) / den), "Q4 liquidation probability")
chk(zero(sol[D] - V2 * (I - A) / den), "Q4 repayment")
# claim 3 move: raise gamma0 by eps, D by eps L (1-p)/p keeps IR; payoff change (1-p) eps (V2 - L)
U0 = p * (R1 - D + V2) + (1 - p) * g0 * V2
IR0 = p * D + (1 - p) * (1 - g0) * L
chk(zero(IR0.subs({g0: g0 + eps, D: D + eps * L * (1 - p) / p}) - IR0), "Q4 claim 3 IR")
chk(zero(U0.subs({g0: g0 + eps, D: D + eps * L * (1 - p) / p}) - U0 - (1 - p) * eps * (V2 - L)), "Q4 claim 3 payoff")
lamx = (I - A) / den
chk(zero(sp.diff(lamx, V2) + (I - A) * p / den ** 2), "Q4 dlam/dV2")
chk(zero(sp.diff(lamx, L) + (I - A) * (1 - p) / den ** 2), "Q4 dlam/dL")
chk(zero(sp.diff(lamx, p) + (I - A) * (V2 - L) / den ** 2), "Q4 dlam/dp")
chk(zero(sp.diff(lamx, A) + 1 / den), "Q4 dlam/dA")
Abar = I - den
Lam = (1 - p) * lamx * (V2 - L)
chk(zero(sp.diff(Lam, L) - (1 - p) * (sp.diff(lamx, L) * (V2 - L) - lamx)), "Q4 dLambda/dL form")
chk(Lam.subs(L, V2) == 0, "Q4 Lambda -> 0 as L -> V2")
chk(zero(lamx.subs(A, Abar) - 1) and zero(lamx.subs(A, I)), "Q4 limits at A-bar_T and I")
NPV = p * R1 + V2 - I
Unet = p * (R1 - sol[D] + V2) + (1 - p) * (1 - sol[lam]) * V2 - A
chk(zero(Unet - (NPV - (1 - p) * sol[lam] * (V2 - L))), "Q4 payoff = NPV - deadweight")
chk(zero(sp.diff(Unet, A) - (1 - p) * (V2 - L) / den), "Q4 shadow value of net worth")
for _ in range(300):
    v = {p: random.uniform(.1, .95), V2: random.uniform(10, 200), I: 100}
    v[L] = random.uniform(0, v[V2] * .99)
    lo = float(Abar.subs(v))
    v[A] = random.uniform(max(lo, 0), 99.9)
    if v[A] <= lo:
        continue
    for x, sg in ((V2, -1), (L, -1), (p, -1), (A, -1)):
        chk(sg * float(sp.diff(lamx, x).subs(v)) > 0, f"Q4 sign dlam/d{x}")
    chk(0 <= float(lamx.subs(v)) <= 1, "Q4 lambda in [0,1] above threshold")
    chk(float(sp.diff(Lam, L).subs(v)) < 0, "Q4 sign dLambda/dL")
# numbers
n = {I: 100, A: 52, p: sp.Rational(4, 5), R1: 90, V2: 80, L: 40}
chk(sol[lam].subs(n) == sp.Rational(2, 3), "Q4 1-gamma0 = 2/3")
chk(sol[D].subs(n) == sp.Rational(160, 3), "Q4 D = 53.33")
chk((p * D + (1 - p) * lam * L).subs(n).subs({D: sp.Rational(160, 3), lam: sp.Rational(2, 3)}) == 48, "Q4 IR = 48")
chk(den.subs(n) == 72, "Q4 denominator 72")
chk(NPV.subs(n) == 52, "Q4 NPV 52")
dwl = ((1 - p) * sol[lam] * (V2 - L)).subs(n)
chk(dwl == sp.Rational(16, 3), "Q4 deadweight 5.33")
chk(Unet.subs(n) == sp.Rational(140, 3), "Q4 net payoff 46.67")
chk(Abar.subs(n) == 28, "Q4 threshold 28")
chk(sol[D].subs(n) <= 90 and V2.subs(n) <= 90, "Q4 limited liability slack (V2 <= R1)")
chk(sp.Rational(40) < 80 and 40 < 100 - 52, "Q4 assumptions A1, A2")
chk((sp.Rational(1, 5) * 40 / 72) == sp.Rational(1, 9), "Q4 shadow value 1/9")
# renegotiation: lender gets L in every state, needs L >= I - A: fails under A2
chk(40 < 48, "Q4 renegotiation kills financing")

print(f"{ok} checks")
print("ALL CHECKS PASSED")
