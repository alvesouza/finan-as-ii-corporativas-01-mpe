"""Check every closed form, sign, limit and number of mock-exam-G2-topics-3-4a-4b.tex.

Run: python -X utf8 Simulados/mock-exam-G2-topics-3-4a-4b-check.py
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


def near(a, b, tol=1e-3):
    return abs(float(a) - float(b)) < tol


# ---------------------------------------------------------------- Block 1
al, phi, p, q, R, I, dl = sp.symbols("alpha phi p q R I delta", positive=True)
# Q1.1 posterior success probability after a good report
mG = (al * phi * p + (1 - al) * (1 - phi) * q) / (al * phi + (1 - al) * (1 - phi))
PG = al * phi / (al * phi + (1 - al) * (1 - phi))
chk(zero(mG - (PG * p + (1 - PG) * q)), "Q1.1 Bayes")
n = {al: sp.Rational(1, 2), phi: sp.Rational(9, 10), p: sp.Rational(8, 10), q: sp.Rational(7, 10)}
chk(mG.subs(n) == sp.Rational(79, 100), "Q1.1 deck value 0.79")
for d in [phi * p + (1 - phi) * q, al * phi * p + (1 - al) * (1 - phi) * q,
          (al * (1 - phi) * p + (1 - al) * phi * q) / (al * (1 - phi) + (1 - al) * phi)]:
    chk(not zero(d - mG), "Q1.1 distractor equals key")
# Q1.2 Stiglitz-Weiss drop at r*
pL, pH, rs = sp.symbols("p_L p_H r_s", positive=True)
m = al * pL + (1 - al) * pH
drop = m * (1 + rs) - pH * (1 + rs)
chk(zero(drop - al * (pL - pH) * (1 + rs)), "Q1.2 drop")
nSW = {pL: sp.Rational(9, 10), pH: sp.Rational(6, 10), al: sp.Rational(1, 2)}
Rbar = sp.Rational(90)
rstar = Rbar / (nSW[pL] * 85) - 1
rmax = Rbar / (nSW[pH] * 85) - 1
chk(near(rstar, 0.17647, 1e-4) and near(rmax, 0.76471, 1e-4), "Q1.2 deck r*, rmax")

# Q1.4 costly collateral signalling
Cv, Rt = sp.symbols("C Rt")
sol = sp.solve([q * Rt + (1 - q) * Cv - I, p * Rt + (1 - p) * dl * Cv - I], [Rt, Cv], dict=True)[0]
Ct = I * (p - q) / ((p - q) + q * (1 - p) * (1 - dl))
Rtt = ((1 - q) - dl * (1 - p)) * I / (p * (1 - q) - dl * q * (1 - p))
chk(zero(sol[Cv] - Ct) and zero(sol[Rt] - Rtt), "Q1.4 separating contract")
chk(zero(Ct - I / (1 + q * (1 - p) * (1 - dl) / (p - q))), "Q1.4 deck form of C_G")
UGsep = p * (R - Rtt) - (1 - p) * Ct
chk(zero(UGsep - (p * R - I - (1 - p) * (1 - dl) * Ct)), "Q1.4 U_G sep = NPV - deadweight")
mm = al * p + (1 - al) * q
UGpool = p * (R - I / mm)
chk(zero(UGpool - (p * R - I - I * (p - mm) / mm)), "Q1.4 U_G pool")
# good type does not want the bad contract; bad type indifferent
for _ in range(300):
    v = {p: random.uniform(.5, .95), dl: random.uniform(.01, .99), I: random.uniform(1, 50)}
    v[q] = random.uniform(.05, v[p] - .01)
    v[R] = v[I] / v[q] * random.uniform(1.01, 3)
    chk(float(UGsep.subs(v)) >= float((p * (R - I / q)).subs(v)) - 1e-9, "Q1.4 good type prefers own contract")
    chk(float(Ct.subs(v)) > 0 and float(Rtt.subs(v)) > 0, "Q1.4 positive contract")
    chk(float(sp.diff(Ct, dl).subs(v)) > 0, "Q1.4 dC/ddelta > 0")
    K = ((1 - p) * (1 - dl) * Ct)
    chk(float(sp.diff(K, dl).subs(v)) < 0, "Q1.4 deadweight falls in delta")
# alpha-hat
Kd = sp.symbols("K_d", positive=True)
mhat = p / (1 + Kd / I)
chk(zero((I * (p - mhat) / mhat) - Kd), "Q1.4 m-hat")
# numbers (deck values + delta = 0.5)
nb = {R: 50, I: 30, p: sp.Rational(8, 10), q: sp.Rational(7, 10), dl: sp.Rational(1, 2), al: sp.Rational(1, 2)}
Ctn, Rtn = Ct.subs(nb), Rtt.subs(nb)
chk(Ctn == sp.Rational(300, 17) and near(Ctn, 17.647), "Q1.4 C~ = 17.647")
chk(Rtn == sp.Rational(600, 17) and near(Rtn, 35.294), "Q1.4 R~ = 35.294")
chk((q * Rt + (1 - q) * Cv).subs(nb).subs({Rt: Rtn, Cv: Ctn}) == 30, "Q1.4 NM binds")
chk((p * Rt + (1 - p) * dl * Cv).subs(nb).subs({Rt: Rtn, Cv: Ctn}) == 30, "Q1.4 BE binds")
Kn = ((1 - p) * (1 - dl) * Ct).subs(nb)
chk(Kn == sp.Rational(30, 17) and near(Kn, 1.7647), "Q1.4 deadweight 1.765")
chk(near(UGsep.subs(nb), 8.2353), "Q1.4 U sep 8.235")
chk(UGpool.subs(nb) == 8, "Q1.4 U pool 8")
nb_na = {k_: v_ for k_, v_ in nb.items() if k_ != al}
mh = mhat.subs({p: sp.Rational(8, 10), Kd: Kn, I: 30})
ah = (mh - sp.Rational(7, 10)) / sp.Rational(1, 10)
chk(ah == sp.Rational(5, 9) and near(mh, 0.755556, 1e-6), "Q1.4 alpha-hat = 5/9")
# pooling utility rises in alpha
chk(all(float(sp.diff(UGpool, al).subs(nb_na).subs(al, a)) > 0 for a in (0, .3, .6, .9)), "Q1.4 U pool increasing")
chk(near(UGpool.subs(nb_na).subs(al, 0), 5.7143) and UGpool.subs(nb_na).subs(al, 1) == 10, "Q1.4 graph endpoints")
chk(all(float(sp.diff(UGpool, al, 2).subs(nb_na).subs(al, a)) < 0 for a in (0, .5, 1)), "Q1.4 U pool concave")

# ---------------------------------------------------------------- Block 2
B, dp, RS, RF, A, g, psi = sp.symbols("B Delta_p R_S R_F A g psi", positive=True)
pHs = sp.symbols("p_H", positive=True)
Adebt = pHs * B / dp - (pHs * (RS - RF) + RF - I)
Aeq = B * RF / (dp * (RS - RF)) + Adebt
chk(zero(Aeq - Adebt - B * RF / (dp * (RS - RF))), "Q2.1 gap")
# check equity threshold from first principles: (1 - B/(dp(RS-RF))) (pH RS + (1-pH) RF) = I - A
Aeq_direct = I - (1 - B / (dp * (RS - RF))) * (pHs * RS + (1 - pHs) * RF)
chk(zero(Aeq_direct - Aeq), "Q2.1 A_equity from primitives")
for d in [B * RS / (dp * (RS - RF)), pHs * B * RF / (dp * (RS - RF)), B / dp]:
    chk(not zero(d - B * RF / (dp * (RS - RF))), "Q2.1 distractor equals key")
# Q2.2 guarantee
Rr = sp.symbols("R_r", positive=True)
Ag = I - pHs * (Rr - B / dp) / (1 - (1 - pHs) * g)
Ru = Rr - B / dp
chk(zero((pHs * Ru + (1 - pHs) * g * (I - Ag)) - (I - Ag)), "Q2.2 IR binds at threshold")
chk(zero(Ag.subs(g, 0) - (pHs * B / dp - (pHs * Rr - I))), "Q2.2 g=0 gives A-bar")
# Q2.4: pledgeable income with renegotiation share psi
P = pHs * RS + (1 - pHs) * RF - pHs * B / dp - psi * RF
RfS = psi * RF + B / dp
Pdirect = pHs * (RS - RfS) + (1 - pHs) * (RF - psi * RF)
chk(zero(P - Pdirect), "Q2.4 pledgeable income with psi")
Apsi = I - P
chk(zero(Apsi - (Adebt + psi * RF)), "Q2.4 A(psi) = A_debt + psi R_F")
psistar = B / (dp * (RS - RF))
chk(zero(Apsi.subs(psi, psistar) - Aeq), "Q2.4 psi* equates debt and equity")
# general max pledgeable income
RfF = sp.symbols("R_fF", nonnegative=True)
Pgen = pHs * (RS - RF) + RF - pHs * B / dp - RfF
chk(zero(Pgen.subs(RfF, psi * RF) - P), "Q2.4 general P")
# signs
signs = {B: 1, dp: -1, RF: -1, RS: -1, I: 1}
gap = B * RF / (dp * (RS - RF))
for _ in range(200):
    v = {pHs: random.uniform(.5, .95), B: random.uniform(1, 10), I: random.uniform(50, 150)}
    v[dp] = random.uniform(.05, v[pHs] - .01)
    v[RF] = random.uniform(5, v[I] * .9)
    v[RS] = v[RF] + random.uniform(10, 200)
    for s_, sg in signs.items():
        chk(sg * float(sp.diff(Adebt, s_).subs(v)) > 0, f"Q2.4 sign dA_debt/d{s_}")
    chk(float(sp.diff(gap, RF).subs(v)) > 0 and float(sp.diff(gap, RS).subs(v)) < 0
        and float(sp.diff(gap, B).subs(v)) > 0 and float(sp.diff(gap, dp).subs(v)) < 0, "Q2.4 gap signs")
# numbers
n2 = {pHs: sp.Rational(8, 10), dp: sp.Rational(2, 10), RS: 120, RF: 40, I: 100, B: 6}
pLn = n2[pHs] - n2[dp]
chk(n2[pHs] * 120 + sp.Rational(2, 10) * 40 - 100 == 4, "Q2.4 A1 NPV = 4")
chk(pLn * 120 + (1 - pLn) * 40 + 6 - 100 == -6, "Q2.4 A2 = -6")
chk(Adebt.subs(n2) == 20, "Q2.4 A_debt = 20")
chk(Aeq.subs(n2) == 35, "Q2.4 A_equity = 35")
chk(psistar.subs(n2) == sp.Rational(3, 8), "Q2.4 psi* = 0.375")
chk(Apsi.subs(n2).subs(psi, sp.Rational(1, 4)) == 30, "Q2.4 A(0.25) = 30")
Dface = (75 - sp.Rational(2, 10) * 40) / sp.Rational(8, 10)
chk(Dface == sp.Rational(335, 4) and near(Dface, 83.75), "Q2.4 face value 83.75")
chk(120 - Dface >= 30, "Q2.4 IC holds at D")
alpha_eq = (100 - 25) / (n2[pHs] * 120 + (1 - n2[pHs]) * 40)
chk(alpha_eq == sp.Rational(75, 104), "Q2.4 equity share needed")
chk((1 - alpha_eq) < (B / (dp * (RS - RF))).subs(n2), "Q2.4 equity violates IC at A=25")
chk(near(1 - alpha_eq, 0.27885, 1e-4), "Q2.4 retained share 0.279")

# ---------------------------------------------------------------- Block 3
# Q3.1 senior new money: equity gain = pi_H (Delta - i)
piH, piL, AH, AL, F, Dl, i = sp.symbols("pi_H pi_L A_H A_L F Delta i", positive=True)
gain_eq = piH * ((AH + Dl - i - F) - (AH - F))
chk(zero(gain_eq - piH * (Dl - i)), "Q3.1 equity gain with senior debt")
gain_old = piL * ((AL + Dl - i) - AL)
chk(zero(gain_old - piL * (Dl - i)), "Q3.1 old creditors gain")
# Q3.2 sqrt utility: Y* and dp/dE
Aa, Y, D, E, sig = sp.symbols("A_a Y D E sigma", positive=True)
Ystar = D - Aa + (sp.sqrt(Aa + E) - sig) ** 2
chk(zero((Aa + Ystar - D) - (sp.sqrt(Aa + E) - sig) ** 2), "Q3.2 indifference at Y* (needs sqrt(A+E) > sigma)")
dY = sp.diff(Ystar, E)
chk(zero(dY - (1 - sig / sp.sqrt(Aa + E))), "Q3.2 dY*/dE")
ratio = (1 / (2 * sp.sqrt(Aa + E))) / (1 / (2 * (sp.sqrt(Aa + E) - sig)))  # sqrt(A+Y*-D) = sqrt(A+E) - sigma > 0
chk(zero(sp.simplify(ratio - dY)), "Q3.2 matches u'(A+E)/u'(A+Y*-D)")
# Q3.4 asset substitution threshold
S, XH, XL, pi, Kk, r, Iv = sp.symbols("S X_H X_L pi K r I_v", positive=True)
Khat = (S - pi * XH) / (1 - pi)
chk(zero(((S - Kk) - pi * (XH - Kk)).subs(Kk, Khat)), "Q3.4 indifference at K-hat")
chk(zero(sp.diff(Khat, pi) - (S - XH) / (1 - pi) ** 2), "Q3.4 dKhat/dpi")
Ashift = Iv - Khat / (1 + r)
for _ in range(300):
    v = {pi: random.uniform(.05, .9), r: random.uniform(0, .3), Iv: 100}
    v[XH] = random.uniform(50, 400)
    v[S] = random.uniform(v[pi] * v[XH] * 1.01, v[XH] * .99)
    if v[S] <= v[pi] * v[XH]:
        continue
    v[XL] = random.uniform(0, float(Khat.subs(v)) * .99)
    kh = float(Khat.subs(v))
    chk(v[XL] < kh < v[S], "Q3.4 X_L < K-hat < S when safe has the higher mean")
    for kk in (kh * .5, kh * 1.5):
        if kk >= v[S]:
            continue
        safe = v[S] - kk
        risky = v[pi] * (v[XH] - kk) + (1 - v[pi]) * max(v[XL] - kk, 0)
        chk((risky > safe) == (kk > kh), "Q3.4 shifting iff K > K-hat")
    chk(float(sp.diff(Ashift, S).subs(v)) < 0 and float(sp.diff(Ashift, XH).subs(v)) > 0
        and float(sp.diff(Ashift, pi).subs(v)) > 0 and float(sp.diff(Ashift, r).subs(v)) > 0, "Q3.4 signs of A_shift")
# numbers
n3 = {S: 126, XH: 240, XL: 30, pi: sp.Rational(2, 5), r: sp.Rational(1, 5), Iv: 100}
chk(Khat.subs(n3) == 50, "Q3.4 K-hat = 50")
chk(126 / sp.Rational(6, 5) - 100 == 5, "Q3.4 safe NPV 5")
chk((sp.Rational(2, 5) * 240 + sp.Rational(3, 5) * 30) == 114 and 114 / sp.Rational(6, 5) == 95, "Q3.4 risky PV 95")
chk(100 * sp.Rational(6, 5) == 120, "Q3.4 safe face 120")
chk(sp.Rational(100) / 105 == sp.Rational(20, 21) and near(sp.Rational(20, 21), 0.95238, 1e-5), "Q3.4 alpha")
chk(near(Khat.subs(n3) / sp.Rational(6, 5), 41.667), "Q3.4 debt capacity 41.67")
chk(near(Ashift.subs(n3), 58.333), "Q3.4 minimum own funds 58.33")
# with own funds 60: borrow 40, face 48 <= 50 -> safe
chk(40 * sp.Rational(6, 5) == 48 and 48 <= 50, "Q3.4 face 48 below K-hat")
chk(sp.Rational(2, 5) * (240 - 48) == sp.Rational(768, 10) and sp.Rational(768, 10) < 78, "Q3.4 risky equity 76.8 < 78 at A=60")
chk(126 - 48 == 78 and sp.Rational(78) / sp.Rational(6, 5) - 60 == 5, "Q3.4 equity NPV with 60 own funds")
# equity under risky at K=120: risky pays 240 or 30; equity 0.4*(120) = 48 vs safe 6
chk(sp.Rational(2, 5) * (240 - 120) == 48 and 126 - 120 == 6, "Q3.4 payoffs at K=120")
# risky debt pricing if lenders expect the risky project: face K s.t. 0.4 K + 0.6*30 = 120 -> K = 255 > X_H
Kr = (120 - sp.Rational(3, 5) * 30) / sp.Rational(2, 5)
chk(Kr == 255 and Kr > 240, "Q3.4 breakdown: required face exceeds X_H")

print(f"{ok} checks")
print("ALL CHECKS PASSED")
