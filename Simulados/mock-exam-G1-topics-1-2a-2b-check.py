"""Check every closed form, sign, limit and number of mock-exam-G1-topics-1-2a-2b.tex.

Run: python -X utf8 Simulados/mock-exam-G1-topics-1-2a-2b-check.py
Aborts (AssertionError) on the first mismatch; prints "ALL CHECKS PASSED" otherwise.
"""
import random
import sympy as sp

ok = 0


def chk(cond, msg):
    global ok
    assert cond, msg
    ok += 1


def close(a, b, tol=1e-6):
    return abs(float(a) - float(b)) < tol


def zero(e):
    return sp.simplify(e) == 0


# ---------------------------------------------------------------- Block 1
m, tau, w, k, g, S = sp.symbols("m tau w k g S", positive=True)
# Q1.1: FCF_t = m(1-tau)S_t - (w+k)(S_t - S_{t-1}), S_t = (1+g) S_{t-1}
fcf = m * (1 - tau) * (1 + g) * S - (w + k) * g * S
gbar = m * (1 - tau) / ((w + k) - m * (1 - tau))
chk(zero(fcf.subs(g, gbar)), "Q1.1 threshold root")
keyQ11 = gbar
distQ11 = [m * (1 - tau) / (w + k), m / ((w + k) - m), m / (w + k)]
for d in distQ11:
    chk(not zero(d - keyQ11), "Q1.1 distractor equals key")
for _ in range(200):  # FCF<0 iff g > gbar when w+k > m(1-tau)
    vals = {m: random.uniform(.02, .3), tau: random.uniform(.1, .5)}
    vals[w] = random.uniform(.1, .6)
    vals[k] = random.uniform(.0, .5)
    if vals[w] + vals[k] <= vals[m] * (1 - vals[tau]) + 1e-3:
        continue
    gb = float(gbar.subs(vals))
    for gg in (gb * 0.5, gb * 1.5):
        f = float(fcf.subs(vals).subs({g: gg, S: 1}))
        chk((f < 0) == (gg > gb), "Q1.1 sign of FCF around threshold")

# Q1.2: perpetual safe debt, no growth: r_E = r_U + (1-tau)(r_U - r_D) D/E
rU, rD, D, X = sp.symbols("r_U r_D D X", positive=True)
VU = X * (1 - tau) / rU
E = VU + tau * D - D
rE = ((X - rD * D) * (1 - tau)) / E
keyQ12 = rU + (1 - tau) * (rU - rD) * D / E
chk(zero(rE - keyQ12), "Q1.2 MM II with taxes, fixed debt")
for d in [rU + (rU - rD) * D / E, rU + (rU - (1 - tau) * rD) * D / E, rU + (rU - rD) * D / (D + E)]:
    chk(not zero(d - keyQ12), "Q1.2 distractor equals key")
# after-tax WACC with fixed debt equals r_U (1 - tau D/V)
V = E + D
wacc = E / V * keyQ12 + D / V * rD * (1 - tau)
chk(zero(wacc - rU * (1 - tau * D / V)), "Q3.3(d) WACC with fixed debt")

# Q1.4: value drivers
ROIC, IC0, rW, L = sp.symbols("ROIC IC_0 r_W L", positive=True)
V1 = (ROIC - g) * IC0 / (rU - g)
chk(zero(V1 - IC0 - IC0 * (ROIC - rU) / (rU - g)), "Q1.4 NPV of growth")
chk(zero(sp.diff(V1, g) - IC0 * (ROIC - rU) / (rU - g) ** 2), "Q1.4 dV/dg")
MB = V1 / IC0
chk(zero(sp.diff(MB, g, 2) - 2 * (ROIC - rU) / (rU - g) ** 3), "Q1.4 convexity of M/B")
chk(zero(MB.subs(g, 0) - ROIC / rU), "Q1.4 M/B at g=0")
chk(zero(MB.subs(ROIC, rU) - 1), "Q1.4 knife edge ROIC=r_U")
# levered: r_W = r_U - tau r_D L; V_L = (ROIC-g)IC0/(r_W-g); APV equivalence
rWexpr = rU - tau * rD * L
VL = (ROIC - g) * IC0 / (rWexpr - g)
VITS = tau * rD * L * VL / (rU - g)
chk(zero(V1 + VITS - VL), "Q1.4 APV = WACC with constant D/V")
signs = {ROIC: 1, tau: 1, L: 1, rU: -1}
for _ in range(300):
    vals = {rU: random.uniform(.08, .2), tau: random.uniform(.1, .4), rD: random.uniform(.03, .07),
            L: random.uniform(0, .6), IC0: 1}
    vals[g] = random.uniform(0, float(rWexpr.subs(vals)) - 0.01)
    vals[ROIC] = random.uniform(float(vals[g]) + 0.01, 0.4)
    for p, sgn in signs.items():
        chk(sgn * float(sp.diff(VL, p).subs(vals)) > 0, f"Q1.4 sign of dV_L/d{p}")
    dg = float(sp.diff(VL, g).subs(vals))
    chk((dg > 0) == (vals[ROIC] > float(rWexpr.subs(vals))), "Q1.4 sign dV_L/dg = sign(ROIC - r_W)")
# numbers
n = {IC0: 1000, ROIC: sp.Rational(18, 100), rU: sp.Rational(14, 100), g: sp.Rational(5, 100),
     tau: sp.Rational(34, 100), rD: sp.Rational(12, 100), L: sp.Rational(30, 100)}
VUn = V1.subs(n)
chk(close(VUn, 1444.4444444), "Q1.4 V_U")
chk(close(VUn - 1000, 444.4444444), "Q1.4 NPV of growth number")
rWn = rWexpr.subs(n)
chk(close(rWn, 0.12776), "Q1.4 r_WACC")
VLn = VL.subs(n)
chk(close(VLn, 130 / 0.07776, 1e-6) and abs(float(VLn) - 1671.81) < 0.01, "Q1.4 V_L")
Dn = n[L] * VLn
chk(abs(float(Dn) - 501.54) < 0.01, "Q1.4 D")
VITSn = VITS.subs(n)
chk(abs(float(VITSn) - 227.37) < 0.01, "Q1.4 V_ITS")
chk(close(VUn + VITSn, VLn), "Q1.4 APV check")
rEn = n[rU] + (n[L] / (1 - n[L])) * (n[rU] - n[rD])
chk(close(rEn, 0.1485714286, 1e-9), "Q1.4 r_E relevered")
chk(close((1 - n[L]) * rEn + n[L] * n[rD] * (1 - n[tau]), rWn), "Q1.4 WACC from components")
chk(close(MB.subs(n), 1.4444444444), "Q1.4 M/B")

# ---------------------------------------------------------------- Block 2
# Q2.1: two states, risky debt X_L < K < X_H: r_E = piH/pH - 1
pL, pH, piL, piH, XL, XH, K = sp.symbols("p_L p_H pi_L pi_H X_L X_H K", positive=True)
Erisky = pH * (XH - K)
rErisky = piH * (XH - K) / Erisky - 1
chk(zero(rErisky - (piH / pH - 1)), "Q2.1 r_E flat in risky region")
chk(zero(sp.diff(rErisky, K)), "Q2.1 dr_E/dK = 0")
Drisky = pL * XL + pH * K
rDrisky = (piL * XL + piH * K) / Drisky - 1
chk(zero(sp.diff(rDrisky, K) - (piH * pL * XL - piL * pH * XL) / Drisky ** 2), "Q2.1 dr_D/dK")
# Q2.2: NPV = -I + C1 x - Lc x^2
I, C1, Lc, x = sp.symbols("I C_1 L_c x", positive=True)
npv = -I + C1 * x - Lc * x ** 2
disc = sp.discriminant(npv, x)
chk(zero(disc - (C1 ** 2 - 4 * I * Lc)), "Q2.2 discriminant")
for _ in range(200):
    vals = {I: random.uniform(1, 5), Lc: random.uniform(1, 5)}
    vals[C1] = random.uniform(2 * (vals[I] * vals[Lc]) ** .5 * 1.01, 15)
    r1, r2 = sorted(float(r) for r in sp.solve(npv.subs(vals), x))
    mid = (r1 + r2) / 2
    chk(float(npv.subs(vals).subs(x, mid)) > 0, "Q2.2 NPV>0 between roots")
    chk(float(npv.subs(vals).subs(x, r2 * 1.2)) < 0 and float(npv.subs(vals).subs(x, r1 * 0.8)) < 0,
        "Q2.2 NPV<0 outside roots")

# Q2.4 numbers
Rf = sp.Rational(10, 9)
sL, sH = sp.Rational(8, 10), sp.Rational(15, 10)
pLs, pHs = sp.symbols("pLs pHs")
sol = sp.solve([pLs * sL + pHs * sH - 1, (pLs + pHs) * Rf - 1], [pLs, pHs])
chk(sol[pLs] == sp.Rational(1, 2) and sol[pHs] == sp.Rational(2, 5), "Q2.4 state prices")
# symbolic state prices
Sv, sl, sh, R = sp.symbols("S s_L s_H R", positive=True)
pHf = (Sv - sl / R) / (sh - sl)
pLf = (sh / R - Sv) / (sh - sl)
chk(zero(pLf * sl + pHf * sh - Sv) and zero((pLf + pHf) * R - 1), "Q2.4(a) symbolic state prices")
nb = {pL: sp.Rational(1, 2), pH: sp.Rational(2, 5), piL: sp.Rational(1, 2), piH: sp.Rational(1, 2),
      XL: 1, XH: 3}
Vp = (pL * XL + pH * XH).subs(nb)
chk(Vp == sp.Rational(17, 10), "Q2.4 V = 1.7")
chk(Vp - sp.Rational(12, 10) == sp.Rational(1, 2), "Q2.4 NPV = 0.5")
rA = (piL * XL + piH * XH).subs(nb) / Vp - 1
chk(rA == sp.Rational(3, 17) and close(rA, 0.1764705882), "Q2.4 r_A")
rf = Rf - 1
chk(rf == sp.Rational(1, 9), "Q2.4 r_f")


def Dk(Kv):
    return nb[pL] * min(1, Kv) + nb[pH] * min(3, Kv)


def Ek(Kv):
    return nb[pL] * max(1 - Kv, 0) + nb[pH] * max(3 - Kv, 0)


for Kv in [sp.Rational(j, 10) for j in range(0, 41)]:
    chk(Dk(Kv) + Ek(Kv) == Vp, "Q2.4 MM I for every K")
K15 = sp.Rational(3, 2)
chk(Dk(K15) == sp.Rational(11, 10) and Ek(K15) == sp.Rational(3, 5), "Q2.4 D, E at K=1.5")
rDn = (sp.Rational(1, 2) * 1 + sp.Rational(1, 2) * K15) / Dk(K15) - 1
chk(rDn == sp.Rational(3, 22) and close(rDn, 0.1363636364), "Q2.4 r_D at K=1.5")
yn = K15 / Dk(K15) - 1
chk(yn == sp.Rational(4, 11) and close(yn, 0.3636363636), "Q2.4 yield at K=1.5")
rEn2 = sp.Rational(1, 2) * (3 - K15) / Ek(K15) - 1
chk(rEn2 == sp.Rational(1, 4), "Q2.4 r_E at K=1.5")
chk((Dk(K15) * rDn + Ek(K15) * rEn2) / Vp == rA, "Q2.4 WACC = r_A")
alpha = (sp.Rational(12, 10) - Dk(K15)) / Ek(K15)
chk(alpha == sp.Rational(1, 6), "Q2.4 alpha")
chk((1 - alpha) * Ek(K15) == sp.Rational(1, 2), "Q2.4 entrepreneur keeps NPV")
# safe region r_E(K) and MM II
Kk = sp.symbols("Kk", positive=True)
rEsafe = (2 - Kk) / (sp.Rational(17, 10) - Kk / Rf) - 1
Dsafe = Kk / Rf
Esafe = sp.Rational(17, 10) - Dsafe
chk(zero(rEsafe - (rA + Dsafe / Esafe * (rA - rf))), "Q2.4 MM II linear in safe region")
chk(rEsafe.subs(Kk, 1) == sp.Rational(1, 4), "Q2.4 r_E continuous at K = X_L")
chk(all(float(sp.diff(rEsafe, Kk).subs(Kk, v)) > 0 for v in (0, .3, .7, .99)), "Q2.4 r_E rises on safe region")
# general continuity at K = X_L
VV = pL * XL + pH * XH
rEs_gen = (piL * XL + piH * XH - K) / (VV - K * (pL + pH)) - 1
chk(zero(rEs_gen.subs({K: XL, piL: 1 - piH}) - (piH / pH - 1)), "Q2.4 continuity at X_L (symbolic)")
# r_D rises in risky region iff piH/pH > piL/pL  (here 1.25 > 1)
chk(float(sp.diff(rDrisky, K).subs(nb).subs(K, 2)) > 0, "Q2.4 r_D rises on risky region")

# ---------------------------------------------------------------- Block 3
T = sp.symbols("T", positive=True)
# Q3.1 temporary debt
pv = sum(tau * rD * D / (1 + rD) ** t for t in range(1, 6))
chk(zero(sp.simplify(pv - tau * D * (1 - (1 + rD) ** -5))), "Q3.1 annuity of shields (T=5)")
keyQ31 = tau * D * (1 - (1 + rD) ** -T)
chk(sp.limit(keyQ31, T, sp.oo) == tau * D, "Q3.1 limit T->inf")
for d in [tau * D, tau * rD * D * T / (1 + rD) ** T, tau * D * (1 + rD) ** -T]:
    chk(not zero(d - keyQ31), "Q3.1 distractor equals key")
# Q3.2 proportional cost, X ~ U[0, Xbar]
phi, Xb, xx = sp.symbols("phi Xbar xx", positive=True)
h = 1 / Xb
Vg = tau * (sp.integrate(xx * h, (xx, 0, K)) + K * (1 - K / Xb)) - phi * sp.integrate(xx * h, (xx, 0, K))
Ks = sp.solve(sp.diff(Vg, K), K)
chk(len(Ks) == 1 and zero(Ks[0] - tau * Xb / (tau + phi)), "Q3.2 K*")
chk(zero(sp.diff(Vg, K, 2) + (tau + phi) / Xb), "Q3.2 SOC")
for d in [phi * Xb / (tau + phi), tau * Xb / phi, Xb * (1 - phi / tau)]:
    chk(not zero(d - Ks[0]), "Q3.2 distractor equals key")

# Q3.4 trade-off, uniform on [Xl, Xh], fixed cost C
Xl, Xh, Cc, rf3 = sp.symbols("X_l X_h C r_f", positive=True)
H = (K - Xl) / (Xh - Xl)
taxterm = tau * (sp.integrate(xx / (Xh - Xl), (xx, Xl, K)) + K * (1 - H))
Vk = (taxterm - Cc * H) / (1 + rf3)  # V(K) - V_U on [Xl, Xh]
Kst = sp.solve(sp.diff(Vk, K), K)
chk(len(Kst) == 1 and zero(Kst[0] - (Xh - Cc / tau)), "Q3.4 K* = Xh - C/tau")
chk(zero(sp.diff(Vk, K, 2) + tau / ((Xh - Xl) * (1 + rf3))), "Q3.4 concavity")
chk(zero(sp.diff(Vk, K).subs(K, Xl) - (tau - Cc / (Xh - Xl)) / (1 + rf3)), "Q3.4 right slope at X_l")
PDst = H.subs(K, Kst[0])
chk(zero(PDst - (1 - Cc / (tau * (Xh - Xl)))), "Q3.4 PD*")
Kstar = Xh - Cc / tau
chk(zero(sp.diff(Kstar, tau) - Cc / tau ** 2) and zero(sp.diff(Kstar, Cc) + 1 / tau)
    and zero(sp.diff(Kstar, Xh) - 1) and zero(sp.diff(Kstar, Xl)), "Q3.4 comparative statics of K*")
chk(zero(sp.diff(PDst, tau) - Cc / (tau ** 2 * (Xh - Xl))), "Q3.4 dPD/dtau")
# value gain at optimum over the safe corner, closed form
gain = sp.simplify(Vk.subs(K, Kst[0]) - Vk.subs(K, Xl))
chk(zero(gain - (tau * (Xh - Xl) - Cc) ** 2 / (2 * tau * (Xh - Xl) * (1 + rf3))), "Q3.4 gain closed form")
# numbers
n3 = {Xl: 60, Xh: 160, tau: sp.Rational(34, 100), Cc: sp.Rational(204, 10), rf3: sp.Rational(1, 10)}
chk(Kstar.subs(n3) == 100, "Q3.4 K* = 100")
chk(PDst.subs(n3) == sp.Rational(2, 5), "Q3.4 PD = 0.4")
VUn3 = (1 - n3[tau]) * 110 / (1 + n3[rf3])
chk(VUn3 == 66, "Q3.4 V_U = 66")
chk(sp.integrate(xx / 100, (xx, 60, 100)) == 32, "Q3.4 integral 32")
gainK = Vk.subs(n3).subs(K, 100)
chk(close(gainK, 23.12 / 1.1) and abs(float(gainK) - 21.018) < 1e-3, "Q3.4 V*-V_U")
Vst = VUn3 + gainK
chk(abs(float(Vst) - 87.018) < 1e-3, "Q3.4 V*")
Vsafe = VUn3 + n3[tau] * 60 / (1 + n3[rf3])
chk(abs(float(Vsafe) - 84.545) < 1e-3, "Q3.4 V(X_l)")
chk(close(Vst - Vsafe, gain.subs(n3)) and abs(float(Vst - Vsafe) - 2.473) < 1e-3, "Q3.4 gain number")
Dst = ((32 - n3[Cc] * sp.Rational(2, 5)) + 100 * sp.Rational(3, 5)) / (1 + n3[rf3])
chk(abs(float(Dst) - 76.218) < 1e-3, "Q3.4 D*")
Est = (1 - n3[tau]) * sp.integrate((xx - 100) / 100, (xx, 100, 160)) / (1 + n3[rf3])
chk(close(Est, 10.8), "Q3.4 E*")
chk(close(Dst + Est, Vst), "Q3.4 D+E = V")
yst = 100 / Dst - 1
chk(abs(float(yst) - 0.3120) < 1e-4, "Q3.4 promised yield")
chk(close(n3[tau] * 92 / (1 + n3[rf3]), 28.4363636364, 1e-8), "Q3.4 PV shields")
chk(close(n3[Cc] * sp.Rational(2, 5) / (1 + n3[rf3]), 7.4181818182, 1e-8), "Q3.4 PV distress")
# book equity after debt-financed dividend: B0 = 50
chk(abs(float(50 - Dst) - (-26.218)) < 1e-3, "Q3.4 book equity after dividend")
chk(close(Dst + Est - VUn3, gainK), "Q3.4 shareholders capture the net gain")
# sign table: K* and PD* at random admissible draws
for _ in range(300):
    v = {Xl: random.uniform(10, 100), tau: random.uniform(.1, .45), rf3: .05}
    v[Xh] = v[Xl] + random.uniform(20, 150)
    v[Cc] = random.uniform(0.01, 0.99) * v[tau] * (v[Xh] - v[Xl])
    ks = float(Kstar.subs(v))
    chk(v[Xl] < ks < v[Xh], "Q3.4 interior K*")
    vstar = float(Vk.subs(v).subs(K, ks))
    for kk in (v[Xl], (v[Xl] + ks) / 2, (ks + v[Xh]) / 2, v[Xh]):
        chk(vstar >= float(Vk.subs(v).subs(K, kk)) - 1e-9, "Q3.4 K* is the global max on support")

print(f"{ok} checks")
print("ALL CHECKS PASSED")
