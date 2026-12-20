"""Numeric checks for Aula/advanced/extra-mergers-acquisitions-advanced.tex (run: python -I <this file>)."""
from math import comb, sqrt


def close(a, b, tol=1e-4):
    return abs(a - b) < tol


# --- Constructed example: price of control (Higgins Ch. 9 logic) ---
p0, n, D, enh = 40.0, 50.0, 500.0, 800.0          # $ per share, million shares, $ millions
mkt = p0 * n + D
FMVc = mkt + enh
pmax = (FMVc - D) / n
assert close(mkt, 2500) and close(FMVc, 3300) and close(pmax, 56) and close(pmax / p0 - 1, 0.40)
bid = 50.0
assert close((pmax - bid) * n, 300) and close((bid - p0) * n, 500)
assert close((pmax - bid) * n + (bid - p0) * n, enh)

# --- Higgins Exercise 9.3 (News Corp / Dow Jones) ---
eq = 60 * 82e6
assert close(eq / 1e9, 4.92) and close(eq / 1e9 + 1.46, 6.38)
assert close((60 - 33) * 82e6 / 1e9, 2.214) and close(60 / 33 - 1, 0.818182)

# --- Constructed example: charter as monopolist (Tirole 11.3.1), w_hat ~ U[0,1] ---
vw, vhat = 1.0, 1.2
wm = 0.5 * (1 + vw - vhat)
P = vhat + wm
assert close(wm, 0.4) and close(P, 1.6) and close(1 - wm, 0.6)
assert close(P, 0.5 * (1 + vw + vhat))
eta = 1 * (vhat + wm) / (1 - wm)                   # h = 1 for the uniform
assert close((P - vw) / P, 1 / eta) and close(1 / eta, 0.375)
# total surplus: efficient (always sell since vhat + w >= vw for all w >= 0) vs monopoly
eff = vhat + 0.5
mono = vw * wm + (1 - wm) * vhat + (1 - wm ** 2) / 2
assert close(eff, 1.7) and close(mono, 1.54) and close(eff - mono, 0.16)
firm_mono = vw * wm + P * (1 - wm)
assert close(firm_mono, 1.36)

# --- Free riding, private benefit, toehold, dilution, bootstrap (Tirole 11.5.1-11.5.2) ---
kappa = 0.5
def profit_basic(P, w=0.0):          # beta = P in equilibrium
    beta = P
    return kappa * (beta - P) + beta * w
assert close(profit_basic(0.7), 0) and close(profit_basic(1.0, 0.3), 0.3)
theta = 0.1
assert close((kappa - theta) * (1 - 1) + theta * 1, 0.1)       # toehold, P = beta = 1
phi = 0.2
beta = 1.0; Pd = (1 - phi) * beta
assert close(Pd, 0.8) and close(beta * (kappa + (1 - kappa) * phi) - kappa * Pd, phi)
Dsh = 0.25
Pb = 1.0 * (1 - Dsh)
assert close(Pb, 0.75) and close((Dsh - kappa * Pb) + 1.0 * kappa * (1 - Dsh), Dsh)

# --- Pivotal shareholders (Tirole 11.5.3): a = n voting shares, k needed ---
def pivotal(a, k):
    x = k / a
    pi = comb(a - 1, k - 1) * x ** k * (1 - x) ** (a - k)
    # premium P = Pr(m_{-i} >= k) with m_{-i} ~ Bin(a-1, x)
    Pm = sum(comb(a - 1, j) * x ** j * (1 - x) ** (a - 1 - j) for j in range(k, a))
    Pall = sum(comb(a, j) * x ** j * (1 - x) ** (a - j) for j in range(k, a + 1))
    assert close(pi, Pall - Pm)
    return pi, Pm
pi3, P3 = pivotal(3, 2)
assert close(pi3, 8 / 27) and close(P3, 4 / 9)
pi11, _ = pivotal(11, 6)
pi101, _ = pivotal(101, 51)
pi1001, _ = pivotal(1001, 501)
assert close(pi11, 0.128777) and close(pi101, 0.039992) and close(pi1001, 0.012619)
assert pi3 > pi11 > pi101 > pi1001
assert close(sqrt(1001) * pi1001, 0.3992) and close(1 / sqrt(2 * 3.141592653589793), 0.39894)  # sqrt(a)*pi -> 1/sqrt(2 pi) at k/a = 1/2
# optimum x* = k/a maximizes x^k (1-x)^(a-k)
for d in (-1e-3, 1e-3):
    x = 2 / 3 + d
    assert comb(2, 1) * x ** 2 * (1 - x) < pi3

# --- Poison pill (Tirole 11.5.2.4) ---
Delta, w = 0.5, 0.8
P_pill = 1 + Delta
assert close(P_pill, 1.5) and close(w - Delta, 0.3)
# indifference: beta (1 + Delta) = P
assert close(1.0 * (1 + Delta), P_pill)

# --- Tirole Exercise 11.1 numbers (voting pill), v = 2, vhat = 3, w = 2, m = 1 ---
v, vh, wh, m = 2.0, 3.0, 2.0, 1.0
kp = (1 + m) / (2 + m)
Du = m * vh / 2
Dr = m * vh / (2 * (1 + m))
assert close(kp, 2 / 3) and close(Du, 1.5) and close(Dr, 0.75)
assert close(kp * Dr, (1 - kp) * Du) and close(kp * (Dr + Du), Du)
assert close(kp / (kp + (1 + m) * (1 - kp)), 0.5)             # exactly a majority
# per-share values after success
tot = kp + (1 + m) * (1 - kp)
assert close(vh / tot * (1 + m), vh + Du) and close(vh / tot, vh - Dr)
assert close(1 + Du, 2.5) and close(wh - Du, 0.5)
# profit identity for any beta
for b in (0.3, 1.0):
    P11 = b * (1 + Du)
    prof = b * wh + kp * (b * (vh - Dr) + (1 - b) * v - (v + P11))
    assert close(prof, b * (wh - Du))
# non-voting new shares (Tirole fn. 27): Delta = vhat m / (2 + m)
Dn = vh * m / (2 + m)
assert close(Dn, 1.0) and close(1 + Dn, 2.0) and close(wh - Dn, 1.0)
# optimal pill Delta_u = w: voting m = 2w/vhat, kappa' = 0.7; non-voting m = 2w/(vhat - w)
mv = 2 * wh / vh
assert close(mv, 4 / 3) and close((1 + mv) / (2 + mv), 0.7) and close(mv * vh / 2, wh)
mn = 2 * wh / (vh - wh)
assert close(mn, 4) and close(vh * mn / (2 + mn), wh)

# --- Constructed example: dual class with a value-decreasing raider ---
loss = 1.0                                     # v - vhat per share
assert close(0.5 * loss, 0.5) and close(0.25 * loss, 0.25)      # raider's cost of control
assert close((1 - 0.5) * loss, 0.5) and close((1 - 0.25) * loss, 0.75)  # loss to holdouts

# --- Constructed example: LBO equity multiple ---
EV0, D0, EV5, D5 = 500.0, 400.0, 600.0, 200.0
E0, E5 = EV0 - D0, EV5 - D5
assert close(E0, 100) and close(E5, 400) and close(E5 / E0, 4)
irr = (E5 / E0) ** (1 / 5) - 1
assert close(irr, 0.319508)
assert close((EV5 - EV0) + (D0 - D5), E5 - E0)   # EV growth 100 + deleveraging 200 = 300

# --- Shleifer-Vishny (Tirole 14.2.2) ---
rho1, rho0 = 1.5, 0.6
def sv(x, nu, P=None):
    P = rho0 if P is None else P
    mu = 1 - (1 - x) * (1 - nu) / x            # (14.3)
    alpha = x * rho1 + (1 - x) * (1 - nu) * P - 1
    kap = x * (1 - mu) * (rho1 - P)
    k = 1 / (1 - rho0 * (x + (1 - x) * (1 - nu)))
    return mu, alpha, kap, k
mu, a_, k_, kk = sv(0.8, 0.3)
assert close(mu, 0.825) and close(a_, 0.284) and close(k_, 0.126) and close(kk, 2.293578)
assert close(sv(0.8, 0.0)[3], 2.5) and close(sv(0.8, 0.9)[3], 1.968504)
assert sv(0.8, 0.0)[3] > sv(0.8, 0.3)[3] > sv(0.8, 0.9)[3]
# x = 0.6: thresholds
x = 0.6
nu_star = 1 - (1 - x * rho1) / ((1 - x) * rho0)
assert close(nu_star, 0.583333)
_, a3, k3, kk3 = sv(0.6, 0.3)
assert close(a3, 0.068) and close(k3, 0.252) and close(kk3, 2.118644)
_, a7, k7, _ = sv(0.6, 0.7)
assert close(a7, -0.028) and close(k7, 0.108) and close(a7 + k7, 0.08)
nu_2star = 1 - 0.1 / 0.6                      # alpha + kappa = -0.1 + 0.6 (1 - nu) for x = 0.6
assert close(nu_2star, 0.833333)
for nu in (0.2, 0.7, 0.9):
    _, a, kp_, _ = sv(0.6, nu)
    assert close(a + kp_, -0.1 + 0.6 * (1 - nu))
# Exercise 14.2 illustration: P = 0.3
_, ah, kh, _ = sv(0.8, 0.3, P=0.3)
assert close(ah, 0.242) and close(kh, 0.168) and close(ah + kh, 0.41)
den = 1 - 0.8 * rho0 - 0.2 * 0.7 * 0.3
assert close(den, 0.478) and close(0.8 * 0.175 * 0.3 / den, 0.087866)
# symmetric capacity independent of P
for P in (0.0, 0.3, 0.6):
    mu = 0.825
    Isym = 1 / (1 - 0.8 * rho0 - 0.2 * 0.7 * P - 0.8 * (1 - mu) * (rho0 - P))
    assert close(Isym, 2.293578)
assert close(0.41 * 2.293578, 0.940367)

# --- Underdeveloped resale markets (Tirole 14.2.3) ---
x, X, A = 0.8, 1.05, 1.0
Ur = (rho1 - 1) / (1 - rho0) * A
Us = (rho1 - X) / (X - rho0) * A
Ud = (rho1 - (1 - x) * (rho1 - rho0) - 1) / (1 - rho0) * A
assert close(Ur, 1.25) and close(Us, 1.0) and close(Ud, 0.8)
assert ((1 - x) * (X - rho0) > X - 1) == (Us > Ud)
assert close((1 - x) * (X - rho0), 0.09)

print("mergers-acquisitions checks passed")
