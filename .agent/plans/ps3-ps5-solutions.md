# PS3, PS4, PS5 solutions (Listas/PS3.pdf, PS4.pdf, PS5.pdf)

Goal: per problem set, a detailed worked solution and a short answer key, same pattern as PS2.

Outputs per set N in {3,4,5} (in `Listas/`):
1. `PSN-solutions.tex/.pdf`: preamble and macros copied from `PS2-solutions.tex` (Data, Notation,
   numbered steps, numbered equations, Answer box, Intuition, Ref). Refs: slides `Aula/Topic_3.pdf`
   (PS3 Ex1-2), `Aula/Topic_5.pdf` (PS3 Ex3, PS5 Q3), `Aula/Topic4_A.pdf` (PS4), `Aula/Topic4_B.pdf`
   (PS4 Ex3, PS5 Ex1-2), Tirole where it fits.
2. `PSN-solutions-short.tex/.pdf`: direct answers, 1-2 pages.
3. `PSN-solutions_check.py`: asserts every printed number, prints `PASS <n> checks`
   (PS4 check also writes the Ex3 figure `PS4-ex3-default.pdf`).

## Key results (verified by the check scripts)

PS3 Ex1 (I=30, RS=50, RF=20, p=.8, q=.6, alpha=.5): NPV_G=14, NPV_B=8, m=.7.
(b) max pledge .8*30=24<30 -> nobody financed, payoffs 0/0. (c) share 30/41; G 11.805, B 10.195.
(d) F=34.286, i=14.29%; G 12.571, B 9.429. (e) pecking order: debt pools, relevant.
(f) risky debt costs G .2*10 -> 10.571 < equity; optimal: riskless debt 20 + equity 10 (share 10/21)
-> same cash flows, no default, G 12.571, B 9.429.
PS3 Ex2 (R=50, p=.8, q=.7): RuG=37.5 (25%), RuB=42.857 (42.86%). Pool Ru=30/m, m=.7+.1alpha;
alpha=.5: Ru=40, G 8, B 7. Separating (delta=.9): C=500/19=26.316, Ru=31.579, G 180/19=9.474, B 5.
alpha=.9: pool G 9.620 > 9.474. Cutoff alpha_hat=25/29=.8621.
PS3 Ex3: NPV=.257143; .8RuS+.2RuF=1.05; RuF<=1<1.05 -> RuS>RuF. (d) D=1.3125, i=31.25%.
(e) payoff .066667 = NPV - .190476 (deadweight liquidation).
PS4 Ex1: NPV_H=1, low -1. Rf>=40, Ru<=20, PI=18, Abar=35 (uniform A on [0,53] assumed: 66.04%),
i=11.11%. (h) Rf>=38, Ru<=22, PI=19.8, Abar=33.2; welfare ambiguous (expected penalty .2 on all
borrowers); pH=1: Rf>=18, Ru<=42, Abar=11 vs 13, welfare up. (i) b=2,c=1: Rf>=20, Ru<=40,
PI=36, monitored A in [18,35).
PS4 Ex2: NPV_H=2, low -1. Debt PI 37, Abar 16; equity s<=.6, PI 33, Abar 20. Subsistence w0:
RfF>=w0, PI 37-w0, equity ties at w0=4.
PS4 Ex3: e=(1-r/2)^2, default prob r/2 (linear).
PS5 Ex1: NPV X=-13.043, Y=6.087, Z=27.391. D/E: nothing 20/0, X 3.478/3.478, Y 26.087/0,
Z 44.783/2.609. Shareholders pick X; with Z, pick Z.
PS5 Ex2: V=150, D=125, E=25. With 30 internal: A E=45 D=145, B E=50 D=100 -> B; equity gains 20, 25
< 30, no new equity. (c) senior 30 riskless; old D 130, E 30 -> waive. (d) with B, E 35 > 30 picks B,
old D 85; expected .5*130+.5*85=107.5 < 125 -> refuse.
PS5 Q3: I_fb=beta^2 theta^2, C1=E-I_fb, C2=2 beta theta^2. Invest iff theta>=sqrt(K/beta) (>1 since
beta<K) -> never invests: I=0, C1=E, C2=0. Renegotiate K'=4beta/9 (forgive K-4beta/9), bank gets
4beta/27, threshold 2/3. Indexation K(theta)=beta theta^2 -> bank gets beta/3, first-best investment.

Assumption to state: PS4 1(e) gives no distribution of A; report Abar and the share under A ~ U[0,53].

Verify: each check -> PASS; pdflatex twice; `pdffonts` Type 1 only, uni=yes.
