---
tags: [exercise-list, article-list, liquidity, cash-holdings, marginal-value-of-cash, hedging, bolton-chen-wang]
date: 2026-12-02
---

# Exercise list — The marginal value of cash (Bolton, Chen & Wang 2024)

One list for the article "The Marginal Value of Cash: Corporate Savings, Investment, and Financing" (Bolton, Chen and Wang, *Annual Review of Financial Economics* 16, 2024, pp. 295–324; `Artigos/The Marginal Value of Cash.pdf`, printed page = PDF page + 294). It trains why firms hold cash, what to do with excess cash, short-term financing plans and credit lines, hedging with forwards, futures and options when cash is scarce, and the article's own models: the static model of costly external finance, the dynamic $q$-model with payout, equity-issuance and credit-line boundaries, and the conditional beta of a cash-holding firm. 11 exercises ordered easy → really hard: 7 real exercises copied verbatim from the course books for personal study (the Ross statements stay in Portuguese; pages are printed, with the PDF page in brackets), none used in any other list or mock exam, and 4 original exercises.

**Topics with no exercise in any course book.** The article's core models have no book exercise (Tirole Ch. 5, the closest, is used up by other lists): (1) the static model of the marginal value of cash, $P_w = 1 + C'(e) \ge 1$, with the investment–cash sensitivity and the net tax benefit of debt (Eq. 3); (2) the dynamic model's value function and HJB equation, the marginal value of cash $p'(w)$ between the payout boundary and the financing (liquidation, equity-issuance, credit-line) boundaries; (3) the conditional beta $\beta(w) \propto p'(w)/p(w)$ and the error of the textbook unlevering formula. The user approved original exercises on these topics on 2026-12-02; exercises 8–11 are original, open with **Origin:**, and are built on the article's equations, with every simplification stated. The numbers in exercises 9–10 come from solving the article's Eqs. 21–25 with the Bolton, Chen and Wang (2011) parameters, which reproduce the article's $i^{FB} = 15.1\%$, $p(0) = \ell = 0.9$ and the divestment of more than 60% at $w = 0$. Links: [[Map/exercises-index|exercise index]] · [[Map/lectures-index|lectures index]] · narration `Leituras/marginal-value-of-cash-narrated.txt`.

| Article section | Exercises |
|---|---|
| §1 Two margins, the rise in cash holdings, Eqs. 1–3 | 1, 2, 8 |
| §2 Static model: costly external finance, $P_w = 1 + C'(e)$ | 8 |
| §2.3 Limits of the static model; timing of external finance | 4, 5 |
| §3.1 Self-financing model: HJB, payout boundary, investment rule | 9, 10, 11 |
| §3.2.1 Equity issuance (fixed and proportional costs) | 9 |
| §3.2.3 Credit line and the pecking order | 5, 9 |
| §3.2.4 Hedging; Eq. 2 (margin requirements drain liquidity) | 3, 6, 7, 10 |
| §4 Conditional beta, cash as negative debt, unlevering (Eqs. 28–31) | 2, 10, 11 |
| §5.6 Cash is not negative debt | 2 |

## References

| # | Tier | Book | Ch. | Exercise | Printed p. (PDF) | Answer in book | Trains |
|--|----|------|---|----|-----|------|----------------------|
| 1 | Easy | Ross *Fundamentos* 9e | Cap. 19 | CQ 19.4 | 690 (714) | no | Why firms hold huge cash balances: precautionary, speculative and transaction motives |
| 2 | Easy | Ross *Fundamentos* 9e | Cap. 19 | CQ 19.11–19.12 | 690 (714) | no | Using excess cash to pay suppliers early or repay debt; why cash is not negative debt |
| 3 | Easy | Grinblatt & Titman 2e | Ch. 21 | 21.4 | 771 (784) | no | Cheaper hedging, debt capacity and the precautionary cash buffer |
| 4 | Exam | Berk, DeMarzo & Harford 2e | Ch. 20 | 20.1–20.2 | 612 (643) | no | Forecasting seasonal working capital and short-term financing needs |
| 5 | Exam | Berk, DeMarzo & Harford 2e | Ch. 20 | 20.18 | 614–615 (645–646) | no | A short-term financial plan after a positive cash flow shock: cash first, then the bank |
| 6 | Exam | Grinblatt & Titman 2e | Ch. 22 | 22.8 | 815 (828) | no | Forwards vs. futures: tailing the hedge and the cash that marking to market drains |
| 7 | Exam | Grinblatt & Titman 2e | Ch. 22 | 22.1 | 814 (827) | no | Puts vs. forwards to avoid distress while keeping cash for exploration |
| 8 | Exam | Original | — | — | article §1 Eq. 3, §2 (pp. 298–303) | solutions file | Static model: $I^{FB}$, $\hat w$, $I^*(w)$, $P_w = 1 + C'(e)$, investment–cash sensitivity, net tax benefit of debt |
| 9 | Exam | Original | — | — | article §3.1–3.2.3 (pp. 306–312) | solutions file | Payout, equity-issuance and credit-line boundaries in numbers; why fixed issuance costs raise $p'(0)$ |
| 10 | Really hard | Original | — | — | article §3, §3.2.4, §4 (pp. 305–315) | solutions file | Homogeneity, the investment rule, $q_a$ vs. $q_m$, risk aversion $-p''/p'$, conditional beta, unlevering error |
| 11 | Really hard | Original | — | — | article §3.1, §4 (pp. 306–307, 313–315) | solutions file | Closed-form self-financing firm: solve the HJB, find the payout boundary, beta and volatility |

## Tier 1 — Easy

### 1. Why hold so much cash?
**Source:** Ross, Cap. 19, Exercise CQ 19.4 (Revisão de conceitos e questões instigantes), p. 690 (PDF 714) · Answer in book: no

4. **Motivações para reter caixa** [OA3] Na abertura do capítulo, discutimos as situações de enormes saldos de caixa em várias empresas. Por que essas empresas reteriam esses valores tão grandes em caixa?

#### Context needed to solve it

*From the opening of Ross Cap. 19 "Gestão do Caixa e da Liquidez", p. 661 (PDF 685), verbatim:*

"COM MUITA FREQUÊNCIA, SURGEM NOTÍCIAS sobre a situação do caixa de uma empresa. Quando isso acontece, é porque a empresa está ficando com pouco caixa. Mas esse não era o caso de muitas empresas no início de 2008. Por exemplo, a fabricante de automóveis Ford tinha um saldo de caixa de \$45,5 bilhões ou \$24,02 por ação. O impressionante em relação a essa quantia é que cada ação era negociada a apenas \$7. Portanto, o saldo de caixa por ação da Ford era muito maior do que o preço da ação – normalmente isso não é um bom sinal. Outras empresas com operações mais saudáveis também tinham grandes quantias de caixa. Por exemplo, a General Electric tinha um saldo de caixa de aproximadamente \$76 bilhões. Mas nenhuma empresa chegou perto do banco de investimento Goldman Sachs, com um caixa acumulado de \$87 bilhões."

---

### 2. Two uses of excess cash
**Source:** Ross, Cap. 19, Exercises CQ 19.11–19.12 (Revisão de conceitos e questões instigantes), p. 690 (PDF 714) · Answer in book: no

11. **Uso do caixa excedente** [OA3] Uma opção que uma empresa geralmente tem com caixa excedente é pagar seus fornecedores mais rapidamente. Quais são as vantagens e as desvantagens desse tipo de uso do caixa excedente?

12. **Uso do caixa excedente** [OA3] Outra opção normalmente disponível é reduzir a dívida pendente da empresa. Quais são as vantagens e as desvantagens desse uso do caixa excedente?

---

### 3. Cheaper hedging and capital structure
**Source:** Grinblatt & Titman, Ch. 21, Exercise 21.4, p. 771 (PDF 784) · Answer in book: no

21.4 It is now much easier to hedge risks than it was in the past. How should this affect a firm's optimal capital structure? Why?

---

## Tier 2 — Exam

### 4. Sailboats Etc. and Emerald City Umbrellas: short-term financing needs
**Source:** Berk, DeMarzo & Harford, Ch. 20, Exercises 20.1–20.2, p. 612 (PDF 643) · Answer in book: no

1. Sailboats Etc. is a retail company specializing in sailboats and other sailing-related equipment. The following table contains financial forecasts as well as current (month 0) working capital levels.

| (\$000) / Month | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Net Income | | \$10 | \$12 | \$15 | \$25 | \$30 | \$18 |
| Depreciation | | 2 | 3 | 3 | 4 | 5 | 4 |
| Capital Expenditures | | 1 | 0 | 0 | 1 | 0 | 0 |
| *Levels of Working Capital* | | | | | | | |
| Accounts Receivable | \$2 | 3 | 4 | 5 | 7 | 10 | 6 |
| Inventory | 3 | 2 | 4 | 5 | 5 | 4 | 2 |
| Accounts Payable | 2 | 2 | 2 | 2 | 2 | 2 | 2 |

a. During which month are the firm's seasonal working capital needs the greatest?

b. When does the firm have surplus cash?

2. Emerald City Umbrellas sells umbrellas and rain gear in Seattle, so its sales are fairly level across the year. However, it is branching out to other markets where it expects demand to be much more variable across the year. It expects sales in its new market of:

| Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|
| \$20,000 | \$50,000 | \$10,000 | \$50,000 |

It carries inventory equal to 20% of next quarter's sales, has accounts payable of 10% of next quarter's sales, and accounts receivable of 20% of this quarter's sales.

a. Assume that it starts with \$4000 in inventory, \$2000 in accounts payable, and no accounts receivable for the new market. Forecast its working capital levels and changes over the four quarters.

b. If Emerald City Umbrellas has net income equal to 20% of sales, what will its financing needs be over the quarter?

---

### 5. Springfield Snowboards: financing a positive cash flow shock
**Source:** Berk, DeMarzo & Harford, Ch. 20, Exercise 20.18, pp. 614–615 (PDF 645–646) · Answer in book: no

18. Construct a short-term financial plan for Springfield Snowboards based on its expansion opportunity described in the "Positive Cash Flow Shocks" part of Section 20.1. Base the plan on the following table, which forecasts additional capital expenditures, marketing (SG&A), and working capital in Q1 and Q2 along with higher sales in Q2–Q4. Assume that Springfield ends 2012 with \$1 million in cash and that its bank will offer it a short-term loan at the rate 2.5% per quarter.

| 1 | Quarter | 2012Q4 | 2013Q1 | 2013Q2 | 2013Q3 | 2013Q4 |
|---|---|---|---|---|---|---|
| 2 | **Income Statement (\$000)** | | | | | |
| 3 | Sales | 4,545 | 5,000 | 6,000 | 6,000 | 6,000 |
| 4 | Cost of Goods Sold | −2,955 | −3,250 | −3,900 | −3,900 | −3,900 |
| 5 | Selling, General, and Administrative | −455 | −1,000 | −600 | −600 | −600 |
| 6 | **EBITDA** | 1,136 | 750 | 1,500 | 1,500 | 1,500 |
| 7 | Depreciation | −455 | −500 | −525 | −525 | −525 |
| 8 | **EBIT** | 682 | 250 | 975 | 975 | 975 |
| 9 | Taxes | −239 | −88 | −341 | −341 | −341 |
| 10 | **Net Income** | 443 | 162 | 634 | 634 | 634 |
| 11 | **Statement of Cash Flows** | | | | | |
| 12 | Net Income | | 162 | 634 | 634 | 634 |
| 13 | Depreciation | | 500 | 525 | 525 | 525 |
| 14 | Changes in Working Capital | | | | | |
| 15 | Accounts Receivable | | −136 | −300 | — | — |
| 16 | Inventory | | — | — | — | — |
| 17 | Accounts Payable | | 48 | 105 | — | — |
| 18 | **Cash from Operating Activities** | | 574 | 964 | 1,159 | 1,159 |
| 19 | Capital Expenditures | | −1,500 | −525 | −525 | −525 |
| 20 | Other Investment | | — | — | — | — |
| 21 | **Cash from Investing Activities** | | −1,500 | −525 | −525 | −525 |
| 22 | Net Borrowing | | — | — | — | — |
| 23 | Dividends | | — | — | — | — |
| 24 | Capital Contributions | | — | — | — | — |
| 25 | **Cash from Financing Activities** | | — | — | — | — |
| 26 | **Change in Cash and Equivalents** (18 + 21 + 25) | | −926 | 439 | 634 | 634 |

(The 2012Q4 column is shown in gray in the book: it is the last quarter before the plan.)

#### Context needed to solve it

*From Berk §20.1 "Forecasting Short-Term Financing Needs", Application: Springfield Snowboards, p. 593 (PDF 624), verbatim in the parts the exercise uses:* "To illustrate, let's assume that it is currently December 2012 and consider the case of Springfield Snowboards, Inc. Springfield manufactures snowboarding equipment, which it sells primarily to sports retailers. Springfield anticipates that in 2013 its sales will grow by 10% to \$20 million and its total net income will be \$1,950,000." Footnote 2: "For simplicity, we have assumed Springfield has no debt, and earns no interest on retained cash."

*"Positive Cash Flow Shocks", p. 594 (PDF 625), verbatim:* "We next analyze a case in which a positive cash flow shock affects short-term financing needs. Although this surprise is good news, it still creates demand for short-term financing. During the first quarter of 2013, a major sporting goods chain agrees to exclusively sell Springfield Snowboards. The opportunity to grow comes with large upfront marketing, working capital, and production capacity expenses. The unexpected event in this case—the opportunity to grow more rapidly—is positive. It would result, however, in a negative net cash flow during the first quarter, due primarily to the new marketing expenses and capital expenditures. Because the company will be even more profitable in subsequent quarters, this financing need is temporary."

*From Berk §20.6 "Putting It All Together: Creating a Short-Term Financial Plan", p. 609 (PDF 640), verbatim:* "Springfield will end the fourth quarter of 2012 with \$1 million in cash, and it needs to maintain a minimum cash balance of \$500,000 to meet its basic transaction needs." Table 20.7 (the plan format) has the rows: Starting Cash Balance; Change in Cash and Equivalents; Minimum Cash Balance; Surplus (Deficit) Relative to Minimum (3 + 4 − 5); Increase (Decrease) in Short-Term Financing; Existing Short-Term Financing; Total Short-Term Financing (7 + 8); Ending Cash Balance (3 + 4 + 7). In that example, a one-quarter bank loan of \$1,231 thousand at 3% per quarter is repaid the next quarter as $1{,}231 \times 1.03 = 1{,}268$.

---

### 6. Forwards, futures and the cash that changes hands
**Source:** Grinblatt & Titman, Ch. 22, Exercise 22.8, p. 815 (PDF 828) · Answer in book: no

22.8 Suppose you wish to hedge your exposure to oil prices by means of forwards and futures over the next year. You have the following information: the current price of oil is \$20 per barrel and the risk-free rate of interest is 10 percent per year compounded annually. Assume that the spot price of oil changes instantaneously from \$20 to \$21 per barrel.

a. Describe the necessary number of one-year forwards you must hold in order to perfectly hedge a long position in 1 barrel of oil. Then describe any changes in the perfectly hedged position of spot oil and forwards, including any cash that changes hands, when the spot price of oil instantaneously increases by \$1.00.

b. Repeat part a for a perfectly hedged position using futures contracts.

c. Repeat parts a and b, assuming that you now want to hedge a short position of 5,000 barrels of oil.

---

### 7. National Petroleum: puts to avoid distress and still fund exploration
**Source:** Grinblatt & Titman, Ch. 22, Exercise 22.1, p. 814 (PDF 827) · Answer in book: no

22.1 Consider, again, National Petroleum from Example 21.3 in Chapter 21. In addition to the forward contracts described in Example 21.3, National Petroleum also can buy (put) options that give them the right to sell the oil in one, two, or three years at an exercise price of \$20 per barrel. The one-year option costs \$2.00, the two-year option \$3.00, and the three-year option \$3.50 per barrel. What should National Petroleum do to eliminate the possibility of financial distress and still have money to fund new exploration in the event that oil prices increase?

#### Context needed to solve it

*Grinblatt & Titman, Ch. 21, Example 21.3 "National Petroleum's Partial Hedge", p. 749 (PDF 762), verbatim:*

National Petroleum currently has 3 million barrels of oil in reserves that will be extracted within the next three years at the rate of 1 million barrels of oil per year. Extraction costs are \$6 per barrel and are expected to remain stable for the next three years. The current price of oil is \$22 per barrel. Given current conditions, National is no longer exploring for new oil, but the company plans to reassess the situation after three years. If oil prices exceed \$30 per barrel, National will reestablish its exploration operations, which will require a capital investment of \$35 million.

Forward contracts for the delivery of oil in one, two, and three years are available at a price of \$24 per barrel. National has overhead costs of about \$3 million per year and interest obligations of \$8 million per year. The firm will suffer significant financial distress-related costs if it cannot meet these fixed obligations should oil prices fall significantly. How much should National hedge?

Answer: National would like to hedge its oil price risk in a way that guarantees it will generate at least \$11 million from its operations, so that it can cover its overhead costs and interest obligations. National can accomplish this by selling its entire supply of oil on the forward markets, which would guarantee cash flows of \$18 million in each year. However, if the firm is completely hedged, it will not accumulate enough internally generated capital to fund new exploration efforts if oil prices exceed \$30 per barrel. For this reason, National should hedge only enough to avoid financial distress, so that it has more money available if oil prices rise. Using the forward markets to sell 17/24 of its extracted oil annually is one way to achieve this.

---

### 8. The static model: underinvestment, the marginal value of cash and the tax benefit of debt
**Origin:** original exercise on the static model of the marginal value of cash and the net tax benefit of debt, built on Bolton, Chen & Wang (2024) §1 Eq. 3 (p. 298), §2.1 Eqs. 4–9 (pp. 300–301), §2.2 with Figure 4 and footnotes 5–6 (pp. 301–303) · Answer: in the solutions file

A firm has internal funds $w \ge 0$ at $t = 0$ and a scalable project: investing $I$ at $t = 0$ returns $f(I) = I^{\alpha}$ at $t = 1$, with $\alpha = 0.7$. The interest rate is zero. If the firm raises external funds $e = \max(I - w, 0)$, it pays the cost $C(e) = \theta_1 e + \theta_2 e^2/2$, with $\theta_1 = 0.09$ and $\theta_2 = 0.04$. The firm chooses $I$ and $e$ to maximize $f(I) + w - (I + C(e))$ (Eqs. 4–5); $P(w)$ is the maximized value and $V(w) = P(w) - w$ the enterprise value. These are the parameters of the article's Figure 4.

a. With costless external finance, show that $I^{FB} = \alpha^{1/(1-\alpha)}$ and $V^{FB} = (1-\alpha)\alpha^{\alpha/(1-\alpha)}$, and compute both.

b. Show that the firm raises external funds only when $w < \hat w = [\alpha/(1+\theta_1)]^{1/(1-\alpha)}$, and compute $\hat w$. What does the firm do when $\hat w \le w < I^{FB}$, and when $w \ge I^{FB}$?

c. Let $w = 0.10$. Find $I^*(w)$ from the first-order condition (Eq. 7) with Newton's method starting at $I = 0.23$ (two steps give four decimals). Compute $e^*$, the marginal value of cash $P_w$ (Eq. 9), the net shadow value of cash $V_w = P_w - 1$, the enterprise value $V^*(w)$, and the enterprise value of a firm with no access to external finance, $f(w) - w$. What is access to external finance worth?

d. Let $w = 0.25$. Find $I^*$ and $V_w$, and confirm that the firm raises no external funds.

e. Compute the investment–cash sensitivity at $w = 0.10$ with footnote 6, $I^*_w = \theta_2 / [\theta_2 - \alpha(\alpha-1)(I^*)^{\alpha-2}]$. What is $I^*_w$ on $(\hat w, I^{FB})$ and above $I^{FB}$? Why does the article call it "nonlinear and nonmonotonic"?

f. Eq. 3 gives the marginal net tax benefit of a dollar of debt as $[(1-\tau_i) - m(1-\tau_c)]/(1-\tau_i)$, where $m$ is the marginal value of cash to equity holders. Take $\tau_c = 34\%$, $\tau_i = 40\%$ and $\tau_e = 20\%$. Compute the benefit when the firm is unconstrained ($m = 1-\tau_e$, the Miller case), when $m = 0.88$ (a constrained firm whose retained dollar is worth 10% more than in the Miller case) and when $m = 1$. Find the $m$ at which debt has no net tax benefit, and explain why the relevant comparison for a constrained firm is "interest vs. retention" rather than "interest vs. dividends".

---

### 9. The boundaries of the dynamic model: payout, equity issuance and the credit line
**Origin:** original exercise on the payout and financing boundaries of the dynamic model, built on Bolton, Chen & Wang (2024) §3.1 Eqs. 17–18, 21 and 24 (pp. 306–307), §3.2.1 Eq. 25, footnote 12 and Figure 6 (pp. 309–310), §3.2.3 Eqs. 26–27 and Figure 7 (pp. 311–312) · Answer: in the solutions file

Use the article's dynamic model in per-unit-of-capital terms: cash–capital ratio $w$, value–capital ratio $p(w)$, marginal value of cash $p'(w)$, adjustment cost $g(i) = \theta i^2/2$, and the investment rule of Eq. 21, $1 + g'(i(w)) = p(w)/p'(w) - w$. Parameters (Bolton, Chen and Wang 2011, the values footnote 11 refers to): $r = 6\%$, $\delta = 10.07\%$, $\mu = 18\%$, $\sigma = 9\%$, $\theta = 1.5$, $\lambda = 1\%$, liquidation value $\ell = 0.9$. Solving the model numerically gives:

| | Self-financing (§3.1) | Equity issuance, $\phi = 1\%$, $\gamma = 6\%$ (§3.2.1) |
|---|---|---|
| Payout boundary $\bar w$ | 0.2218 | 0.1926 |
| $p(\bar w)$ | 1.3800 | 1.3563 |
| $p(0)$ | 0.9000 | 1.1480 |
| $p'(0)$ | 30.3749 | 1.6900 |
| Target cash after an issue, $m$ | — | 0.0626 |
| $p(m)$ | — | 1.2245 |
| $p'(m)$ | — | 1.0600 |

a. A firm at $W > \bar W(K)$ pays out $W - \bar W(K)$, so $P(K, W) = P(K, \bar W) + (W - \bar W)$; equivalently, a firm just below the boundary satisfies $P(K, W) = P(K, \bar W) - (\bar W - W)$. Derive Eq. 17, $P_W(K, \bar W) = 1$. Explain why the super contact condition (Eq. 18), $P_{WW}(K, \bar W) = 0$, is the condition that picks the boundary, while Eq. 17 holds for any boundary.

b. Using Eq. 21, compute investment $i(\bar w)$ and average $q$, $q_a(\bar w) = p(\bar w) - \bar w$, in both models.

c. Check that the equity-issuance numbers satisfy both conditions of Eq. 25 (up to rounding). Should this firm recapitalize or liquidate when it runs out of cash?

d. For a firm with $K = \$100$ million that runs out of cash: how much cash does the issue put in the firm, what are the fixed and the proportional issuance costs, how much do new investors pay in total, and what fraction of that is lost to issuance costs?

e. Compute investment as cash runs out, $i(0)$ from Eq. 21, in both models (with equity issuance this is the rate just before the firm reaches $w = 0$ and issues). Explain why access to equity lowers the marginal value of cash at $w = 0$ from 30.37 to 1.69, and why $p'(0) = 1.69$ exceeds $1 + \gamma = 1.06$ when there is a fixed cost (compare footnote 12: with $\phi = 0$ the firm issues only small amounts at $w = 0$).

f. Why is the payout boundary lower with equity issuance than without it? Now add a credit line with limit $c = 0.2$ and spread $\alpha$ (§3.2.3): write the boundary conditions at $w = -c$ (Eq. 27), describe the order in which the firm uses its sources of funds, and say how $\bar w$, $p'(w)$ and $i(w)$ change.

g. In the credit region marginal $q$ falls as $w$ rises, while investment rises (Figure 7). Using Eq. 21, explain how both can be true.

---

## Tier 3 — Really hard

### 10. Reading a solved self-financing model: investment, q, hedging demand and beta
**Origin:** original exercise on the dynamic model's value function, the marginal value of cash and the conditional beta, built on Bolton, Chen & Wang (2024) §3 Eqs. 15–16 and 19–24 (pp. 305–307), Figure 5 (p. 308), §3.2.4 (p. 312), §4 Eqs. 28–31 and Figure 8 (pp. 313–315) · Answer: in the solutions file

Same parameters as exercise 9 ($r = 6\%$, $\delta = 10.07\%$, $\mu = 18\%$, $\sigma = 9\%$, $g(i) = \theta i^2/2$ with $\theta = 1.5$, $\lambda = 1\%$, $\ell = 0.9$), self-financing firm. The numerical solution of Eqs. 21–24 gives the payout boundary $\bar w = 0.2218$ and:

| $w$ | $p(w)$ | $p'(w)$ | $p''(w)$ |
|---|---|---|---|
| 0 | 0.9000 | 30.3749 | −3668.32 |
| 0.02 | 1.1396 | 3.8097 | −289.873 |
| 0.05 | 1.1998 | 1.3196 | −15.6510 |
| 0.10 | 1.2567 | 1.0526 | −1.5979 |
| 0.15 | 1.3080 | 1.0107 | −0.3884 |
| 0.20 | 1.3582 | 1.0007 | −0.0664 |
| 0.2218 | 1.3800 | 1.0000 | 0 |

a. Homogeneity. With $P(K, W) = K\,p(W/K)$, show that $P_K = p(w) - w\,p'(w)$, $P_W = p'(w)$ and $P_{WW} = p''(w)/K$. Use these to obtain Eq. 21 from Eq. 20 and, with the quadratic $g$, the rule $i(w) = [\,p(w)/p'(w) - w - 1\,]/\theta$. Substitute into Eq. 19 to obtain Eq. 22 with the drift of Eq. 23.

b. First best. Solve Eq. 16 with the quadratic $g$: show that the optimum satisfies $q^{FB} = 1 + \theta i^{FB}$ and $i^{FB} = r + \delta - \sqrt{(r+\delta)^2 - 2(\mu - r - \delta)/\theta}$. Compute $i^{FB}$ and $q^{FB}$ and compare with the article's 15.1%.

c. Compute $i(w)$, $q_a(w) = p - w$, $q_m(w) = p - w\,p'$ and $q_m/p'$ at $w = 0$, $0.05$, $0.10$ and $\bar w$. Comment on the article's statements that the firm "disposes of more than 60 percent of its capital stock" near $w = 0$ and that $i(w) < i^{FB}$ everywhere.

d. Check Eq. 22 at $w = 0.10$: compute both sides with the table values.

e. The firm's aversion to cash-flow risk is $-p''(w)/p'(w)$ (§3.2.4). Compute it at $w = 0.02$, $0.10$ and $0.20$. Where is the firm's demand for hedging strongest, and why does Eq. 2 (a margin requirement costs the margin times the marginal value of cash) make hedging most expensive in exactly those states?

f. Conditional beta. With Eqs. 28–29, $\beta(w)/\beta^{FB} = q^{FB}\,p'(w)/p(w)$. Compute it at $w = 0.05$, $0.10$, $0.15$ and $\bar w$. Use Eq. 31 to explain why $\beta(\bar w) < \beta^{FB}$ even though $q_a(\bar w) < q^{FB}$ and $p'(\bar w) = 1$.

g. Textbook unlevering (Eq. 30), $\hat\beta(w; w_0) = \dfrac{p(w_0)}{p(w_0) + (w - w_0)}\,\beta(w_0)$. (i) Starting from $w_0 = \bar w$, estimate $\beta(0.05)$ and give the percentage error relative to the actual value. (ii) Starting from $w_0 = 0.05$, estimate $\beta(\bar w)$ and give the percentage error. Compare the signs and sizes with the article's "24 percent lower" and "32 percent higher" (Figure 8a uses another calibration), and explain the source of the bias.

---

### 11. A self-financing firm in closed form
**Origin:** original exercise on solving the HJB equation for the value of cash, built on Bolton, Chen & Wang (2024) §3.1 Eqs. 17–19 and 22–24 (pp. 306–307) and §4 Eqs. 28–31 (pp. 313–315); simplified as stated in the exercise · Answer: in the solutions file

Simplify the self-financing model of §3.1 in two ways. (i) The firm only replaces depreciation, $I = \delta K$, so $K$ is constant; normalize $K = 1$, so $w = W$ and $p(w) = P(1, W)$. (ii) Cash earns nothing inside the firm: $\lambda = r$. Let $\tilde\mu = \mu - \delta - g(\delta) = 6\%$ be the expected operating cash flow per unit of capital net of replacement investment, $\sigma = 10\%$ its volatility, and $r = 5\%$. There is no external finance; the firm is liquidated at $w = 0$ for $\ell$ and pays out cash above an optimal boundary $\bar w$. A firm with costless external finance would hold no cash and be worth $q^{FB} = \tilde\mu/r$ per unit of capital.

a. Show that Eq. 19 reduces, on $0 < w < \bar w$, to $r\,p(w) = \tilde\mu\,p'(w) + \tfrac{\sigma^2}{2}\,p''(w)$, with $p'(\bar w) = 1$, $p''(\bar w) = 0$ (Eq. 24) and $p(0) = \ell$.

b. Write $p(w) = A e^{\beta_+ w} + B e^{\beta_- w}$ and find $\beta_\pm$ (numbers). Use the two conditions at $\bar w$ to express $p$ in terms of $w - \bar w$, and show that $p(\bar w) = \tilde\mu/r$. Interpret $q_a(\bar w) = \tilde\mu/r - \bar w$.

c. Show that $p''(w) < 0$ on $[0, \bar w)$, so that $p'(w) > 1$ and the marginal value of cash falls as cash rises.

d. Show that $p(0)$ depends only on $\bar w$; call it $G(\bar w)$. Compute $G(0.15)$ and $G(0.20)$. With $\ell = 1$, locate $\bar w$ by linear interpolation, and then check that the exact root is $\bar w = 0.1809$.

e. With $\bar w = 0.1809$, compute $p'(0)$ and $p'(\bar w/2)$.

f. With $\beta^{FB} = (\rho\sigma/\sigma_m)/q^{FB}$ (Eq. 29), compute $\beta(w)/\beta^{FB}$ at $w = 0$, $\bar w/2$ and $\bar w$. Show that here $\beta(\bar w) = \beta^{FB}$ exactly, whereas the article reports a payout-boundary beta as low as 81% of $\beta^{FB}$ (and exercise 10 finds 0.89). Use Eq. 31 to explain the difference. Compute also the textbook estimate $\hat\beta(0; \bar w)$ (Eq. 30) and its percentage error.

g. Keep $\bar w = 0.1809$ but raise volatility to $\sigma = 12\%$. Compute $p(0)$. Is it above or below $\ell = 1$? Conclude whether the optimal payout boundary rises or falls with cash-flow volatility (the exact root is $\bar w = 0.1879$), and connect the result to §4.3 of the article.
