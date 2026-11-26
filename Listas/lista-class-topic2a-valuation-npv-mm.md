---
tags: [exercise-list, class-list, lecture-topic2a, valuation, npv, state-prices, mm-benchmark]
date: 2026-11-20
---

# Exercise list — Topic 2A - Valuation, NPV and MM (fresh real exercises)

One list for the Topic 2A class (`Aula/Topic2A.pdf`, mapped in [[Map/lectures-index|lectures-index]]): discount rates and systematic risk, incremental cash flows, the NPV rule and its IRR pitfalls, complete markets, state prices and no arbitrage, Fisher separation, and MM I–II. 10 real exercises ordered easy → really hard, none repeated from any other list or mock exam, copied verbatim from the course books for personal study; pages are printed, with the PDF page in brackets. No unused exercise in this class's pool targets block 2A.10 (cost of debt vs. yield) or prices equity as a call directly; the debt and equity payoffs $\min\{F, V_j\}$ and $\max[0, V_j - F]$ appear in the context of exercise 8. Links: [[Map/exercises-index|exercise index]] · [[rules/02_valuation|rules: valuation]] · [[rules/03_benchmark_mm|rules: MM benchmark]].

## Lecture block → exercises

| Lecture block | Exercises |
|---|---|
| 2A.1 Present value; valuation principle (market prices, not preferences, set value) | 1 |
| 2A.2 Discount rates and betas (CAPM, comparables, project vs. firm risk) | 3, 5 |
| 2A.3 Which cash flows (incremental, sunk, opportunity costs, financing flows out) | 2 |
| 2A.4 NPV rule; IRR pitfalls | 6, 9 |
| 2A.6 Complete markets, state prices, no arbitrage | 7, 10 |
| 2A.6–2A.7 Fisher separation (investment independent of preferences) | 1, 9 |
| 2A.8 MM I, homemade leverage, debt and equity payoffs | 4, 8 |
| 2A.9 MM II and the WACC | 4, 5 |

## References

| # | Tier | Book | Ch. | Exercise | Printed p. (PDF) | Answer in book | Trains |
|----|------------|------------------------------|-----|------------------|--------------------|----------------------|-----------------------------------------------------------------------------------------------|
| 1 | Easy | Berk–DeMarzo–Harford | 3 | 3.8 | 81 (112) | no | Valuation principle: value a trade at market prices, whatever one's tastes |
| 2 | Easy | Berk–DeMarzo–Harford | 9 | 9.22 | 276 (307) | no | Incremental cash flows: sunk costs, opportunity cost of land, cannibalization, interest expense |
| 3 | Easy | Higgins (Koski–Higgins–Mitton) | 8 | 8.5 | 328 (349) | yes, p. 422 | The discount rate belongs to the project's risk, not to the bidder |
| 4 | Exam | Higgins (Koski–Higgins–Mitton) | 6 | 6.8 | 231 (252) | no | Leverage raises expected equity return and risk; MM II reproduces the 24% exactly |
| 5 | Exam | Grinblatt & Titman | 13 | 13.14 | 493–494 (506) | no | CAPM cost of capital; relevering beta at D/E = 5; WACC with and without taxes |
| 6 | Exam | Ross | 9 | 9.24 (DESAFIO) | 316 (340) | no | Multiple IRRs (four roots); accept/reject only from the NPV profile |
| 7 | Exam | Amaro de Matos | 1 | 1.2.6 #6 | 28–29 (46–47) | yes, pp. 247–248 | Completeness of a two-asset market; no arbitrage iff $D < R < U$ |
| 8 | Really hard | Amaro de Matos | 2 | 2.1.5 #2 | 48 (66) | yes, p. 252 | MM I by arbitrage with risky debt: homemade leverage and undoing leverage |
| 9 | Really hard | Amaro de Matos | 1 | 1.1.8 #9 | 17 (35) | yes, pp. 243–244 | Fisher separation in a two-agent economy; consumption demands; equilibrium $r = 0.2$ |
| 10 | Really hard | Amaro de Matos | 1 | 1.2.6 #7 | 29 (47) | yes, pp. 248–249 | Incomplete market: optimal portfolios, agent-specific state prices; completing the market |

## Tier 1 — Easy

### 1. Almonds for walnuts
**Source:** Berk, Ch. 3, Exercise 3.8, p. 81 (PDF 112) · Answer in book: no

Brett has almond orchards, but he is sick of almonds and prefers to eat walnuts instead. The owner of the walnut orchard next door has offered to swap this year's crop with him. Assume he produces 1000 tons of almonds and his neighbor produces 800 tons of walnuts. If the market price of almonds is \$100 per ton and the market price of walnuts is \$110 per ton:

a. Should he make the exchange?

b. Does it matter whether he prefers almonds or walnuts? Why or why not?

---

### 2. Home Builder Supply: what belongs in the analysis
**Source:** Berk, Ch. 9, Exercise 9.22, p. 276 (PDF 307) · Answer in book: no

Home Builder Supply, a retailer in the home improvement industry, currently operates seven retail outlets in Georgia and South Carolina. Management is contemplating building an eighth retail store across town from its most successful retail outlet. The company already owns the land for this store, which currently has an abandoned warehouse located on it. Last month, the marketing department spent \$10,000 on market research to determine the extent of customer demand for the new store. Now Home Builder Supply must decide whether to build and open the new store.

Which of the following should be included as part of the incremental earnings for the proposed new retail store?

a. The original purchase price of the land where the store will be located.

b. The cost of demolishing the abandoned warehouse and clearing the lot.

c. The loss of sales in the existing retail outlet, if customers who previously drove across town to shop at the existing outlet become customers of the new store instead.

d. The \$10,000 in market research spent to evaluate customer demand.

e. Construction costs for the new store.

f. The value of the land if sold.

g. Interest expense on the debt borrowed to pay the construction costs.

---

### 3. Two bidders, one plant
**Source:** Higgins (Koski–Higgins–Mitton), Ch. 8, Exercise 8.5, p. 328 (PDF 349) · Answer in book: yes, p. 422

ABC Corporation and XYZ Corporation are both bidding for an existing food processing plant located in Monterrey, Mexico. Both firms are highly profitable and have similar debt ratios and costs of debt, but XYZ operates in a more volatile industry than ABC and thus has a higher beta. As ABC and XYZ separately prepare their valuations of the plant, what difference would you expect to see in the appropriate weighted-average cost of capital each firm will use to discount the projected cash flows from the plant?

---

## Tier 2 — Exam level

### 4. The broker's leverage pitch
**Source:** Higgins (Koski–Higgins–Mitton), Ch. 6, Exercise 6.8, p. 231 (PDF 252) · Answer in book: no

A broker wants to sell a customer an investment costing \$100 with an expected payoff in one year of \$106. The customer indicates that a 6 percent return is not very attractive. The broker responds by suggesting the customer borrow \$90 for one year at 4 percent interest to help pay for the investment.

a. What is the customer's expected return if she borrows the money?

b. Does borrowing the money make the investment more attractive?

c. What does the irrelevance proposition say about whether borrowing the money makes the investment more attractive?

#### Context needed to solve it

*From Higgins, Ch. 6, Appendix "The Irrelevance Proposition", p. 223 (PDF 244):*

This appendix demonstrates the irrelevance of capital structure proposition mentioned in the chapter and illustrates in greater detail why the tax deductibility of interest favors debt financing. The irrelevance proposition says that holding expected cash flows constant, the way a company finances its operations has no effect on firm or shareholder value. As far as owners are concerned, a company might just as well use 90 percent debt financing as 10 percent.

*From Higgins, Ch. 6, p. 207 (PDF 228):*

Just for good measure, here is a second intuitive argument supporting the M&M irrelevance proposition, based on what is known as "homemade" leverage. It rests on the observation that investors have two ways to lever an investment: They can rely on the company to borrow money, or they can borrow money themselves and buy the stock on margin. It is like a boat with two tillers, and whatever leverage tack the company takes with its corporate financing decision, the investor can override with her homemade decision. But if investors can readily substitute homemade leverage for corporate leverage, why would they care how much debt the company employs? How could firm leverage affect its value?

---

### 5. SL, Inc.: leverage, beta and the WACC
**Source:** Grinblatt & Titman, Ch. 13, Exercise 13.14, pp. 493–494 (PDF 506) · Answer in book: no

SL, Inc., is currently an all equity-firm with a beta of equity of 1. The risk-free rate is 5 percent and the market risk premium is 8 percent. Assume the CAPM is true and that there are no taxes. What is the company's weighted average cost of capital? If management levers the company at a debt to equity ratio of 5 to 1, using perpetual riskless debt, what will the WACC become? How would your WACC answer change if the government raises the tax rate from zero to 30 percent?

#### Context needed to solve it

*From Grinblatt & Titman §13.2, p. 465 (PDF 478) — equity betas with perpetual risk-free debt (Hamada model):*

Equity Betas and Asset Betas. Equity betas are also affected by taxes. Chapter 11 indicated that (assuming risk-free debt) the equity beta is

$$\beta_E = \left(1 + \frac{D}{E}\right)\beta_A \qquad (13.5)$$

Substituting the right-hand side of equation (13.4) for $\beta_A$ in equation (13.5) gives

$$\beta_E = \left(1 + \frac{D}{E}\right)\left[\frac{D + E - T_c D}{D + E}\right]\beta_{UA}$$

With a little simplification, this equation, which is based on the Hamada model, becomes

$$\beta_E = \left[1 + (1 - T_c)\frac{D}{E}\right]\beta_{UA} \qquad (13.6)$$

Assuming that $\beta_{UA}$ does not change with leverage, equation (13.6) states that, for a given debt increase, the beta of the firm's equity increases less the larger is the corporate tax rate, and increases the most when there are no taxes.

*From Grinblatt & Titman §13.4, p. 476 (PDF 489):*

$$\text{WACC} = w_E\,\bar r_E + w_D\,(1 - T_c)\,\bar r_D \qquad (13.8)$$

where WACC = weighted average cost of capital; $w_E = \frac{E}{D+E}$ = market value of equity over market value of all financing; $w_D = \frac{D}{D+E}$ = market value of debt over market value of all financing; $T_c$ = marginal corporate tax rate if interest is fully tax deductible (or, more generally, the debt financing subsidy in percentage terms). The costs of the financing components are $\bar r_E$ = the expected return on equity to investors; $\bar r_D$ = the expected return on debt to investors.

---

### 6. TIRs múltiplas
**Source:** Ross, Cap. 9, Exercise 9.24 (DESAFIO), p. 316 (PDF 340) · Answer in book: no

Esse problema é útil para testar a capacidade de calculadoras financeiras e *softwares*. Considere os seguintes fluxos de caixa. Quantas TIRs diferentes existem? (Dica: procure entre 20 e 70%.) Quando deveríamos aceitar esse projeto?

| Ano | Fluxo de caixa |
|---|---|
| 0 | −\$1.512 |
| 1 | 8.586 |
| 2 | −18.210 |
| 3 | 17.100 |
| 4 | −6.000 |

---

### 7. A two-asset market: completeness and no arbitrage
**Source:** Amaro de Matos, Ch. 1, Exercise 1.2.6 #6, pp. 28–29 (PDF 46) · Answer in book: yes, pp. 247–248

Consider a two-period model with two assets: a risk-free asset that pays *R* in each state of nature and a risky asset that pays *D* in the first state of nature and *U* in the second state. Suppose that the price of each asset is equal to 1.

(a) Under what condition is this a complete market problem?

(b) Show that under this condition, a market is free of arbitrage if and only if $D < R < U$.

#### Context needed to solve it

*From Amaro de Matos §1.2.1, pp. 19–21 (PDF 37–39):*

Now, consider the consumption problem in a one-period setting under uncertainty. […] assume that the investor faces a bundle of $N$ different one-period projects. Each of these projects has an initial value $V_i$, $i = 1, \ldots, N$, and at time $t = 1$ pays $\Gamma_i(w_j)$ in state $j = 1, 2, \ldots, K$. For simplicity of notation, let $\Gamma_i(w_j)$ be denoted by $\Gamma_{ij}$. These values define a value vector $V \in \mathbb{R}^N$ and a payoff $N \times K$ matrix $\Gamma$ […].

An investment decision amounts to choosing a portfolio of projects, namely a vector $\theta \in \mathbb{R}^N$ with one component for each project. It follows that a portfolio has market value $V^\intercal\theta = \sum_i V_i\theta_i$ and payoff vector $\Gamma^\intercal\theta \in \mathbb{R}^K$. […]

It is a standard result from linear algebra that a unique solution $\theta$ to the preceding system of equations exists for any vector $(y - Y)$ if and only if $K = N$. When a unique solution is possible, the market is said to be complete at time $t = 0$. Otherwise, is said to be incomplete at that point in time.

In other words, completeness of the market is equivalent to having the number of projects with linearly independent payoffs $N$ equal to the number of states $K$.

*From Amaro de Matos §1.2.2, pp. 22–23 (PDF 40–41):*

An arbitrage opportunity is a portfolio $\theta$ such that initial consumption is not reduced below $X$ and, still, future consumption may be greater than $Y$. […] by construction an arbitrage opportunity is a portfolio $\theta$ such that $V^\intercal\theta \le 0$ […].

The absence of arbitrage opportunities implies that any portfolio $\theta$ such that the $K$-dimensional vector of payoffs $\Gamma^\intercal\theta$ is positive in all states of nature must also satisfy $V^\intercal\theta \ge 0$. There is a mathematical result known as Farka's lemma that states that this is true if and only if there exists a vector $\lambda \in \mathbb{R}^K_+$ of strictly positive components such that

$$V = \Gamma\lambda$$

[…] This result is summarized in the following:

**Proposition 1.2.1.** The absence of arbitrage opportunities is equivalent to the existence of a strictly positive vector of state-prices $\psi \in \mathbb{R}^K_+$ such that $V = \Gamma\psi$.

[…] if the market is complete at $t = 0$, the $K$ components of $\psi$ solve a system of $K = N$ independent linear equations. In other words, the vector of state-prices is clearly uniquely defined as

$$\psi = \Gamma^{-1}V.$$

---

## Tier 3 — Really hard

### 8. MM I by arbitrage when debt is risky
**Source:** Amaro de Matos, Ch. 2, Exercise 2.1.5 #2, p. 48 (PDF 66) · Answer in book: yes, p. 252

Show how to explore arbitrage opportunities when *V*~l~ $\neq$ *V*~u~, if individuals can borrow capital with the same characteristics as firms.

#### Context needed to solve it

*From Amaro de Matos §2.1.1 "The Irrelevancy Statement", pp. 40–42 (PDF 58–60):*

Assume that a firm starts at time $t = 0$ and has payoffs $\Gamma_j(t)$ in state $j$ at any point in time $t$, with $j = 1, 2, \ldots, k(t)$ denoting the possible states of nature at time $t$.

In the setting to be considered here, it is assumed that markets do not allow for arbitrage opportunities and also that markets are perfect, in the sense that there are no frictions of any type, taxes included. Also, there are two ways to finance the firm: either through equity only or through equity together with debt. When debt is issued, the firm is said to be levered; otherwise it is unlevered.

Equityholders and debtholders have different claims on the final payoff of the firm. Debtholders, also known as bondholders or creditors, buy a debt contract issued by the firm giving them the claim to a face value $F$ at time $T$. If at that point in time the state of nature is such that $\Gamma_j(T)$ is less than $F$, the firm is said to go bankrupt, in which case the creditholder will receive $\Gamma_j(T)$ if positive. Let $V_j(T)$ denote the positive part of $\Gamma_j(T)$, or $V_j(T) \equiv [\Gamma_j(T)]^+$. Bankruptcy is then defined by the set of states of nature where the firm is unable to pay its debt. The payoff to a debt instrument in the $j$-th state of nature is thus

$$B_j(T) = \min\{F, V_j(T)\}$$

If $K$ is the number of possible states of nature at time $T$, then, under the absence of arbitrage opportunities, there exists a strictly positive vector $\psi \in \mathbb{R}^K$ such that the present value of the debt is

$$B = \sum_{j=1}^{K}\psi_j B_j(T).$$

Notice that, if there is no state leading to bankruptcy, $B_j(T) = F$ and the preceding expression implies that

$$B = F\sum_{j=1}^{K}\psi_j \Rightarrow B = \frac{F}{R}. \qquad (2.1)$$

In other words, in the absence of bankruptcy, debt is contracted at the risk-free rate. On the other hand, given the positiveness of the vector $\psi$, the existence of bankruptcy in some states of nature leads to

$$B < \frac{F}{R}.$$

This means that $F$ should be discounted at a higher rate than the risk-free rate in order to provide the no-arbitrage value of the debt.

The equityholders, on the other hand, are the true owners of the firm, having the right to receive what is left from the payoff of the firm once the creditholders are paid, provided that the remaining value is positive. […] In other words, the payoff to equityholders in state $j$ is

$$S_j(T) = [\Gamma_j(T) - \min\{F, V_j(T)\}]^+ = V_j(T) - \min\{F, V_j(T)\} = \max[0, V_j(T) - F], \qquad (2.2)$$

implying that

$$V_j(T) = S_j(T) + B_j(T).$$

The present value of the equity is thus

$$S = \sum_{j=1}^{K}\psi_j S_j(T)$$

In this setting, it is clear that the value of the unlevered firm $V_u$ is equal to the value $V_l$ of a levered firm since

$$V_l = S + B = \sum_{j=1}^{K}\psi_j[B_j(T) + S_j(T)] = \sum_{j=1}^{K}\psi_j V_j(T) = V_u$$

This result is known as the first proposition of Modigliani and Miller and may be stated as

**Proposition 2.1.1 (MM1).** The market value of any firm is independent of its capital structure

$$V_l = V_u \qquad (2.3)$$

---

### 9. Fisher separation with two agents
**Source:** Amaro de Matos, Ch. 1, Exercise 1.1.8 #9, p. 17 (PDF 35) · Answer in book: yes, pp. 243–244

Consider an economy with two agents, A and B, who live in a one-period economy defined by two points in time. The preferences of agents A and B are represented respectively by $U^A(x, y) = x^2y$ and $U^B(x, y) = xy^2$, where $x$ is the level of consumption now and $y$ is the level of consumption in the future. They are given equal endowments. Each one receives 100 now and 48.46 in the future. Both agents have the possibility of making productive investments with return given by $\varphi(I) = -I + 10$.

(a) What is the optimal level of investment by each agent?

(b) Is that dependent on the preferences of each agent?

(c) How much does each one wish to consume now as a function of the interest rate?

(d) Verify that in equilibrium $r = 0.2$.

#### Context needed to solve it

*From Amaro de Matos §1.1.3 "Production Opportunities", p. 8 (PDF 26):*

**Assumption 1.1.4.** At an investment level $I$, assume that an additional marginal investment has a marginal nonincreasing rate of return $\varphi(I)$, which is always positive.

If at time 0 there is an endowment $X$, for an initial consumption $x$ there is the possibility of a total investment $X - x$ made at that point in time. This leads to a total amount $y_p$ for consumption at time 1 given by

$$y_p(x) = Y + \int_0^{X-x}[1 + \varphi(I)]\,dI$$

*From Amaro de Matos §1.1.5 "Consumption and Investment with Capital Markets", pp. 11–12 (PDF 29–30):*

Given the endowment pair $(X, Y)$, the existence of financial markets allows us to borrow money for investment. Let $\epsilon$ be the amount to be invested in the investment schedule. Thus, consuming $x$ at the initial time $t = 0$, the amount available for the investment is $X - x$. If the required investment $\epsilon$ is greater than $X - x$, the amount $\epsilon - (X - x)$ must be borrowed from the bank. This implies that at time $t = 1$ the investor must pay back $[\epsilon - (X - x)](1 + r)$ to the bank. If, on the other hand, the required investment $\epsilon$ is smaller than $X - x$, the amount $(X - x) - \epsilon$ must be lent to the bank. Hence, in any case, the future consumption will be given by

$$y(x) = Y + \int_0^{\epsilon}[1 + \varphi(I)]\,dI - [\epsilon - (X - x)](1 + r) \qquad (1.5)$$

$$= X + Y - x + \int_0^{\epsilon}\varphi(I)\,dI - [\epsilon - (X - x)]r \qquad (1.6)$$

Then the problem is to maximize the utility $U(x, y)$ subject to the possibilities allowed by the production schedule or, equivalently, maximizing $U(x, y(x))$ with $y(x)$ given by equation (1.5), subject to $\epsilon \ge 0$. Maximization must be performed with respect to $x$ and $\epsilon$. It is simple to check that the first-order condition with respect to $\epsilon$ does not depend on $x$ and $y$, leading to an optimal value $\epsilon^*$ of $\epsilon$ given by

$$\epsilon^* = \begin{cases} 0 & r \ge \varphi(0) \\ \varphi^{-1}(r) & \varphi(0) \ge r \end{cases}$$

[…] **Proposition 1.1.1 (Fisher separation).** The optimal production decision is determined by an objective market criterion independently of individuals' subjective preferences that define their consumption decisions.

---

### 10. Two agents, three states: portfolios and state prices
**Source:** Amaro de Matos, Ch. 1, Exercise 1.2.6 #7, p. 29 (PDF 47) · Answer in book: yes, pp. 248–249

Consider the following one-period model with two agents (A and B). At time *t* = 0 each agent chooses how to allocate his/her initial endowment (5) between the risk-free asset and a project. At time $t = 1$ there are three possible states of nature with equal assigned probabilities. The endowment of agent A is 1 in all states of nature, while agent B has an endowment of 1 in the second state of nature and of 2 in the others. Each agent maximizes a utility function of the form $U(x, y) = u(x) + \sum_{i=1} p_i u(y_i)$ where $u(w) = w^{0.5}$. The riskless asset has a rate of return of 1%. The project has an initial cost of 85 and payoffs $(60, 120, 95)$ in each of the three states of nature.

(a) Compute the optimal portfolio for each agent.

(b) Is the vector of state-prices of this economy unique? Justify.

(c) Suppose that there is a new project available in this economy with payoffs $(50, 70, 30)$. If the arbitrage-free price of this project is 38.02, what are the state-prices in this economy? Are they different between agents?

#### Context needed to solve it

*From Amaro de Matos §1.2.1, pp. 20–21 (PDF 38–39):*

An investment decision amounts to choosing a portfolio of projects, namely a vector $\theta \in \mathbb{R}^N$ with one component for each project. It follows that a portfolio has market value $V^\intercal\theta = \sum_i V_i\theta_i$ and payoff vector $\Gamma^\intercal\theta \in \mathbb{R}^K$. In other words, for a given choice of $\theta$, consumption at $t = 0$ is

$$x(\theta) = X - V^\intercal\theta \qquad (1.9)$$

and consumption at $t = 1$ will be

$$y(\theta) = Y + \Gamma^\intercal\theta \qquad (1.10)$$

where $y$ is a $K$-dimensional vector, with the $j$-th component $y_j$ denoting consumption in state $j$. […]

[…] completeness of the market is equivalent to having the number of projects with linearly independent payoffs $N$ equal to the number of states $K$.

Using this notation and assuming as before that the investors maximize strictly increasing, concave, differentiable utility functions, the optimal portfolio choice can be characterized as follows: Let $U(x, y)$ be one such utility function. Then an optimal portfolio must maximize the expected utility, satisfying

$$\max_\theta E[U(x, y)] \equiv \max_\theta E\{U[x(\theta), y(\theta)]\}$$

subject to the constraints (1.9) and (1.10). First-order conditions imply that at the optimal portfolio choice

$$dE(U) = 0 \;\Rightarrow\; -U_x V^\intercal + E(U_y\Gamma^\intercal) = 0$$

[…] In other words, an optimal portfolio choice links the $N$-dimensional value vector of the projects $V$ to the $N \times K$ matrix of future payoffs by the relationship

$$V = \sum_{j=1}^{K} p_j\Gamma_j\frac{\partial U/\partial y_j}{\partial U/\partial x} = \sum_{j=1}^{K}\Gamma_j\psi_j \quad\text{where}\quad p_j\frac{\partial U/\partial y_j}{\partial U/\partial x} \equiv \psi_j > 0 \qquad (1.12)$$

given the assumption that utilities are strictly increasing. […] the $K$-dimensional vector $\psi$ is termed the vector of state-prices and $\psi_j$ is called the price of state $j$.

*From Amaro de Matos §1.2.2, pp. 22–23 (PDF 40–41):*

**Proposition 1.2.1.** The absence of arbitrage opportunities is equivalent to the existence of a strictly positive vector of state-prices $\psi \in \mathbb{R}^K_+$ such that $V = \Gamma\psi$.

[…] Whether or not the vector $\psi$ of state-prices is uniquely defined depends once more on the number of independent lines of the matrix $\Gamma$, defined as the number of projects with linearly independent payoffs, $N$. Again, if the market is complete at $t = 0$, the $K$ components of $\psi$ solve a system of $K = N$ independent linear equations. In other words, the vector of state-prices is clearly uniquely defined as $\psi = \Gamma^{-1}V$.
