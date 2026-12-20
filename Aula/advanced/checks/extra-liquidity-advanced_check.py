"""Numeric checks for Aula/advanced/extra-liquidity-advanced.tex (run: python -I <this file>)."""
import math


def close(a, b, tol=1e-5):
    return abs(a - b) < tol


# --- Constructed example 1: two-shock liquidity-scale tradeoff (Tirole Sec. 5.3.1) ---
lam, rho, rho1, rho0 = 0.4, 1.25, 2.0, 1.0
assert (1 - lam) * rho <= 1                                  # withstand the shock
c = min(1 + lam * rho, 1 / (1 - lam))
assert close(c, 1.5) and rho0 < c < rho1
k0 = 1 / (1 - (1 - lam) * rho0)                              # abandon: I = k0 A
U0 = ((1 - lam) * rho1 - 1) * k0
k1 = 1 / ((1 + lam * rho) - rho0)                            # rescue: I = k1 A
U1 = (rho1 - (1 + lam * rho)) * k1
assert close(k0, 2.5) and close(U0, 0.5) and close(k1, 2.0) and close(U1, 1.0)
assert close(U0, (rho1 - 1 / (1 - lam)) / (1 / (1 - lam) - rho0))
assert close((rho - rho0) * k1, 0.5) and close(rho * k1, 2.5)  # credit line per unit of A

# --- Constructed example 2: continuum, rho ~ U[0, 4.5], rho1 = 4, rho0 = 2.5 ---
top, rho1, rho0 = 4.5, 4.0, 2.5
F = lambda x: min(x / top, 1.0)
cost = lambda x: (1 + x * x / (2 * top)) / F(x)                # c(rho*) for uniform
k = lambda x: 1 / (1 + x * x / (2 * top) - F(x) * rho0)
m = lambda x: F(x) * rho1 - 1 - x * x / (2 * top)
rstar = math.sqrt(2 * top)                                   # int_0^r F = r^2/(2 top) = 1
assert close(rstar, 3.0) and close(cost(3.0), 3.0)
grid = min((i / 10000 * top for i in range(1, 10001)), key=cost)
assert close(grid, 3.0, 1e-3)
assert close(k(3.0), 3.0) and close(m(3.0), 2 / 3) and close(m(3.0) * k(3.0), 2.0)
assert close((rho1 - 3.0) / (3.0 - rho0), 2.0)
assert close(m(rho0) * k(rho0), 1.727273) and close(k(rho0), 3.272727)
assert close(m(rho1) * k(rho1), 1.4) and close(cost(rho1), 3.125)
assert close(3.0 / 4.0, 0.75)                                # liquidity ratio rho*/(1+rho*)

# Salvage value L = 0.5: int_0^rho* F = 1 - L, d rho*/dL = -1/F(rho*)
L = 0.5
rL = math.sqrt(2 * top * (1 - L))
assert close(rL, 2.121320) and rho0 - L < rL < rho1 - L
h = 1e-6
dr = (math.sqrt(2 * top * (1 - L - h)) - rL) / h
assert close(dr, -1 / F(rL), 1e-3) and close(-1 / F(rL), -2.121320)

# --- Constructed example 3: value of hedging, eps = +/- 0.5 ---
e = 0.5
chat = lambda x: (1 + ((x - e) ** 2 + (x + e) ** 2) / 2 / (2 * top)) / (((x - e) + (x + e)) / 2 / top)
xh = min((i / 100000 * top for i in range(60000, 100000)), key=chat)
assert close(xh, math.sqrt(9.25), 1e-3) and close(chat(xh), 3.041381, 1e-5)
U_hedge = (rho1 - 3.0) / (3.0 - rho0)
U_nohedge = (rho1 - chat(xh)) / (chat(xh) - rho0)
assert close(U_hedge, 2.0) and close(U_nohedge, 1.770691, 1e-5) and U_hedge > U_nohedge

# --- Tirole Exercise 5.5 (ii), illustrative numbers ---
lam5, rho0_, rhoH, rho1_ = 0.1, 1.0, 1.5, 2.0
prem = lam5 * (rho1_ - rhoH) / (rhoH - rho0_)
assert close(prem, 0.1)
assert close(1 - lam5, 0.9)                                  # q' of the state-contingent asset

# --- Amaro de Matos 5.2.5 #5 (Diamond 1991) ---
Lq, R, pi, X, C, f, fd = 1.0, 1.0, 0.5, 1.75, 0.0, 0.5, 1 / 3
q = pi + f * (1 - pi)
qd = pi + fd * (1 - pi)
e_ = fd * (1 - f) / (f * (1 - fd))
assert close(q, 0.75) and close(qd, 2 / 3) and close(e_, 0.5)
assert close(f * e_ / (f * e_ + 1 - f), fd)
rho_LT = R**2 / q
up = (1 - e_) * f
r1 = 1.0
Vsd = min(r1, max(Lq, qd * X / R))
assert close(r1, (R - (1 - up) * Vsd) / up)                  # eq. (5.11) fixed point
assert close(rho_LT, 4 / 3) and rho_LT <= X and qd * X / R > r1 and close(qd * X / R, 7 / 6)
assert close(r1 * R / qd, 1.5) and 1.5 <= X
U_LT = X + C - rho_LT
U_ST = e_ * (X + C - r1 * R / qd) + (1 - e_) * (X + C - r1 * R)
assert close(U_LT, 5 / 12) and close(U_ST, 0.5) and U_ST > U_LT
assert close(U_ST, X + C - R**2 / f + R * Vsd * e_ * (1 / fd - 1 / qd))

# --- Ross Cap. 19A, Questao 4 (BAT) ---
T, Ccur, Ri, Fc = 16000.0, 1500.0, 0.05, 25.0
opp = Ccur / 2 * Ri
trans = T / Ccur * Fc
Cstar = math.sqrt(2 * T * Fc / Ri)
assert close(opp, 37.5) and close(trans, 266.666667) and close(Cstar, 4000.0)
assert close(Cstar / 2 * Ri, T / Cstar * Fc) and close(Cstar / 2 * Ri, 100.0)

# --- Ross Cap. 19A, Questao 7 (Miller-Orr) ---
Fm, Rd, sd, Lb = 40.0, 0.00021, 70.0, 1500.0
z = (0.75 * Fm * sd**2 / Rd) ** (1 / 3)
Cmo = Lb + z
Umo = 3 * Cmo - 2 * Lb
avg = (4 * Cmo - Lb) / 3
assert close(z, 887.904002, 1e-5) and close(Cmo, 2387.904002, 1e-5)
assert close(Umo, 4163.712006, 1e-5) and close(avg, 2683.872003, 1e-5)
# Ross's worked example: F = 10, R = 1%/month, sigma = 200, L = 100 -> C* ~ 411, U* ~ 1033
cz = 100 + (0.75 * 10 * 200**2 / 0.01) ** (1 / 3)
assert round(cz) == 411 and round(3 * cz - 200) == 1032  # Ross rounds C* to 411 first: 3*411-200 = 1033

assert close(Umo - Cmo, 1775.808004, 1e-5) and close(Cmo - Lb, 887.904002, 1e-5)

print("extra-liquidity-advanced checks: all assertions passed")
print(f"  two-shock: I0={k0}A U0={U0:.4f}A, I1={k1}A U1={U1:.4f}A")
print(f"  continuum: rho*={rstar}, c={cost(rstar):.4f}, k={k(3.0):.4f}, Ub={m(3.0)*k(3.0):.4f}A; salvage rho*={rL:.6f}")
print(f"  hedging: unhedged rho*={xh:.4f}, c_hat={chat(xh):.6f}, Ub {U_hedge:.4f}A vs {U_nohedge:.6f}A")
print(f"  Diamond: rho={rho_LT:.4f}, r1={r1}, e={e_}, U_LT={U_LT:.4f}, U_ST={U_ST:.4f}")
print(f"  BAT: opp={opp}, trans={trans:.2f}, C*={Cstar}; Miller-Orr: C*={Cmo:.2f}, U*={Umo:.2f}, avg={avg:.2f}")
