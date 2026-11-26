---
tags: [exercise-list, class-list, lecture-topic4a, moral-hazard, credit-rationing, pledgeable-income, collateral, debt-vs-equity]
date: 2026-11-20
---

# Exercise list — Topic 4A - Moral hazard and credit rationing (fresh real exercises)

One list for the Topic 4A class (`Aula/Topic4_A.pdf`, mapped in [[Map/lectures-index|lectures-index]], block "Topic 4A"): hidden action and private benefits, skin in the game, the fixed- and variable-investment models (IC, IR, pledgeable income, the threshold $\bar A$), collateral, the value of cash and investment–cash-flow sensitivity, and debt versus equity (maximal punishment, $R_b^F = 0$). 10 real exercises ordered easy → really hard (1–3 Easy, 4–7 Exam level, 8–10 Really hard), none repeated from another list or mock, copied verbatim from the course books for personal study; pages are printed, with the PDF page in brackets. The pool of unused exercises for this class held only Tirole and Amaro de Matos, so the list draws on two books (Ross CQ 1.7 was already used in R4). No unused book exercise covers block 4A.1 (definitions of rationing, the De Mel et al. evidence); it is practised only indirectly, through the thresholds in exercises 3, 6, 8 and 10. Worked solutions: `lista-class-topic4a-moral-hazard-rationing-solutions.pdf`. Links: [[Map/exercises-index|exercise index]] · [[rules/04_agencia_estrutura_governanca|rules]] · [[Listas/lista-r4-moral-hazard-financing-capacity|R4]].

| Lecture block | Exercises |
|---|---|
| 4A.2 Hidden action, private benefits (Jensen–Meckling perks, skin in the game) | 1, 2 |
| 4A.3 IC, pledgeable income, IR, wealth threshold $\bar A$ | 3, 4, 6, 8, 10 |
| 4A.4 Equilibrium, rationing; wealth and assets as collateral | 4, 6 |
| 4A.5 Investment–cash-flow sensitivity, value of a unit of cash | 3, 5, 7 |
| 4A.7 Debt vs. equity: maximal punishment $R_b^F = 0$, state prices vs. the MM benchmark | 9 |
| 4A.8 Limits of debt optimality (risk aversion) | 9 (iii) |
| Rationing with competing borrowers (product-market competition, benchmarking) | 10 |

## References

| # | Tier | Book | Ch. | Exercise | Printed p. (PDF) | Answer in book | Trains |
|---|---|---|---|---|---|---|---|
| 1 | Easy | Amaro de Matos | Ch. 3 | 3.1.5 #1 | 77 (95) | yes, p. 255 | Jensen–Meckling: firm value rises with the manager's stake $\alpha$; keeping control puts a floor under $\alpha$ |
| 2 | Easy | Amaro de Matos | Ch. 3 | 3.1.5 #2 | 77 (95) | no (p. 255 only cites Jensen and Meckling 1976, p. 318) | Rational outsiders price the perks the diluted manager will take: they pay $(1-\alpha)V^0$, not $(1-\alpha)V^*$ |
| 3 | Easy | Tirole | Ch. 3 | 3.19 | 151–152 (164) | yes, p. 580 | Balanced-budget subsidy and profit tax leave pledgeable income, $I = A/(1-\rho_0)$ and $U_b$ unchanged |
| 4 | Exam | Tirole | Ch. 4 | 4.3 | 188 (201) | no | Collateral: pledging the full resale value in distress before any of $R$ maximizes pledgeable income |
| 5 | Exam | Tirole | Ch. 3 | 3.16 | 150–151 (163) | yes, pp. 578–579 | Scale vs. riskiness: cost of bringing a unit of investment to completion, risky iff $xX \geqslant 1$ |
| 6 | Exam | Tirole | Ch. 4 | 4.12 | 192–193 (205) | yes, pp. 588–589 | Two-task moral hazard (effort and collateral maintenance): nonpledgeable income $p_H B/\Delta p + c/(1-p_H)$, gain from delegating |
| 7 | Exam | Tirole | Ch. 3 | 3.9 | 148 (161) | yes, pp. 574–575 | Concave private benefit: borrowing capacity and a shadow value of cash that rises with $A$ |
| 8 | Really hard | Tirole | Ch. 4 | 4.6 | 189–190 (202) | yes, p. 585 | Dynamic IC with a contingent doubling: double deviation, nonpledgeable income $(1+\lambda)p_H B/\Delta p$ |
| 9 | Really hard | Tirole | Ch. 3 | 3.12 | 148–149 (161) | yes, p. 576 | State prices $q_S, q_F$: financing condition, when maximal punishment survives (procyclical) and when it fails |
| 10 | Really hard | Tirole | Ch. 3 | 3.4 | 145–146 (158) | yes, pp. 572–573 | Rationing under product-market competition: cutoffs $\underline{A}, \bar A$, two equilibria, benchmarking with correlated projects |

## Tier 1 — Easy

### 1. Managerial ownership and firm value
**Source:** Amaro de Matos, Ch. 3, Exercise 3.1.5 #1, p. 77 (PDF 95) · Answer in book: yes, p. 255

1. In the context of Subsection 3.1.1, what is the effect of an increase in $\alpha$ over the value of the firm $V$? Suppose outsiders receive voting rights. Assuming managers want to keep control, what effect will this have on $\alpha$ and $V$?

#### Context needed to solve it

*From Amaro de Matos §3.1.1 "Agency Costs of Outside Equity", pp. 64–66 (PDF 82–84):*

Consider a firm where the manager owns a fraction of the equity. This manager-owner will make operating decisions maximizing the joint effect of two different sources of utility. The manager's utility will be assumed to be generated not only by the benefits derived from pecuniary returns, but also by some nonpecuniary aspects of the manager's activity. Examples of nonpecuniary aspects are the physical appointments of the office, the kind and amount of contributions to charity, attractiveness of the staff, nature of personal relationship with employees, and an excellent computer.

When the owner-manager sells equity to outsiders, a typical agency problem arises because of the difference of interests between him/her and the outside shareholders.

Consider a firm generating a flow with present market value $\overline{V}$, and let $F$ denote the market value of the stream of the manager's expenditures on nonpecuniary benefits. This reduces the effective value of the firm to $V = \overline{V} - F$. If the owner-manager holds a fraction $\alpha$ of the shares of the firm, its utility will be described by the real function

$$U(\alpha V, F),$$

which is increasing and concave in both arguments. In this context, two main results are in order. First, given an optimal choice of $F$ utility to the owner-manager decreases as new equity is issued. Second, the effective value of the firm decreases. In fact, the decline in the value of the firm is entirely imposed on the owner-manager. This is reflected in the decrease of his/her utility.

For fixed $\alpha$, the optimal value $F^*(\alpha)$ is obtained maximizing the utility

$$\max_F U[\alpha(\overline{V} - F), F].$$

In other words, $F^*(\alpha)$ must satisfy the first-order condition

$$-\alpha U_1 + U_2 = 0. \qquad (3.1)$$

Let $\xi(\alpha)$ denote the optimal value of the utility, or

$$\xi(\alpha) \equiv U[\alpha(\overline{V} - F^*(\alpha)), F^*(\alpha)].$$

Using the first-order condition (3.1), it is clear that $\xi(\alpha)$ is a monotonic increasing function of $\alpha$, since

$$d\xi(\alpha) = (-\alpha U_1 + U_2)\,dF^* + V\,d\alpha = V\,d\alpha.$$

This means that as $\alpha$ increases, the optimal utility of the owner-manager increases. Issuing equity is just the reverse process, reducing the value of $\alpha$. Thus, the first result comes:

**Proposition 3.1.1.** *As new equity is issued, the utility to the owner-manager decreases.*

It was just stressed that the decrease in the utility comes from the fact that the owner-manager carries all the reduction in value of the firm when new equity is issued. Indeed, since

$$V = \overline{V} - F,$$

it follows that $dV = -dF$. In order to show that the value increases with $\alpha$, it suffices to show that $F$ decreases. This follows since $dF/d\alpha$ can be obtained differentiating the first-order condition (3.1) and using the envelope theorem. It follows that

$$\frac{d^2U}{dF^2}\frac{dF}{d\alpha} = U_1.$$

By assumption $U_1 > 0$ and since these derivatives are calculated at the optimum,

$$\frac{d^2U}{dF^2} < 0,$$

leading to

$$\frac{dF}{d\alpha} < 0.$$

Thus, this confirms the second result:

**Proposition 3.1.2.** *As new equity is issued, the effective value of the firm decreases.*

It is clear from the preceding formalism that the reason why the value of the firm decreases is that the optimal market value $F^*$ of the nonpecuniary benefits increases. The managers would have an incentive to convince the outsiders that the value of the firm will remain at the level $V^* = \overline{V} - F^*$ and the fringe benefits will be kept at $F^*$. Jensen and Meckling (1976) point out that this suggestion is not credible if the outsiders are rational. Basically, they know that it would be optimal for the management to stay at $V^*$ only if they hold the fraction $\alpha$ of the shares.

Under the assumption that $\overline{V}$ is fixed, the new shareholders know beforehand that managers will be tempted to increase their benefits, given that now they only bear a smaller fraction of the costs associated with $F$. That is why selling some shares will decrease the value of the firm to a level $V^\circ < V^*$, with benefits at a level $F^\circ > F^*$. […] Knowing that, the new shareholders in fact would not be willing to pay more than the fraction of the new value $V^\circ$ corresponding to their fraction of shares.

In order to solve this problem, the management may accept being controlled by the outsiders. This can be done either by systematic auditing (to see whether $F = F^*$), by formal control systems, by budget restrictions, by incentive compensations to the management, or by the market for corporate control.


---

### 2. What an outsider pays for a diluted firm
**Source:** Amaro de Matos, Ch. 3, Exercise 3.1.5 #2, p. 77 (PDF 95) · Answer in book: no (p. 255 only cites Jensen and Meckling 1976, p. 318)

2. Prove that an outsider will not pay more than $(1-\alpha)$ times the value he expects the firm to have—that is, he will not pay the value $(1 - \alpha)V^*$, but only $(1 - \alpha)V^0$, for the fraction $(1 - \alpha)$ of the shares.

#### Context needed to solve it

The statement's $V^0$ is the text's $V^\circ$ (the value of the firm after the sale of shares).

*From Amaro de Matos §3.1.1 "Agency Costs of Outside Equity", pp. 64–66 (PDF 82–84):*

Consider a firm where the manager owns a fraction of the equity. This manager-owner will make operating decisions maximizing the joint effect of two different sources of utility. The manager's utility will be assumed to be generated not only by the benefits derived from pecuniary returns, but also by some nonpecuniary aspects of the manager's activity. Examples of nonpecuniary aspects are the physical appointments of the office, the kind and amount of contributions to charity, attractiveness of the staff, nature of personal relationship with employees, and an excellent computer.

When the owner-manager sells equity to outsiders, a typical agency problem arises because of the difference of interests between him/her and the outside shareholders.

Consider a firm generating a flow with present market value $\overline{V}$, and let $F$ denote the market value of the stream of the manager's expenditures on nonpecuniary benefits. This reduces the effective value of the firm to $V = \overline{V} - F$. If the owner-manager holds a fraction $\alpha$ of the shares of the firm, its utility will be described by the real function

$$U(\alpha V, F),$$

which is increasing and concave in both arguments. In this context, two main results are in order. First, given an optimal choice of $F$ utility to the owner-manager decreases as new equity is issued. Second, the effective value of the firm decreases. In fact, the decline in the value of the firm is entirely imposed on the owner-manager. This is reflected in the decrease of his/her utility.

For fixed $\alpha$, the optimal value $F^*(\alpha)$ is obtained maximizing the utility

$$\max_F U[\alpha(\overline{V} - F), F].$$

In other words, $F^*(\alpha)$ must satisfy the first-order condition

$$-\alpha U_1 + U_2 = 0. \qquad (3.1)$$

Let $\xi(\alpha)$ denote the optimal value of the utility, or

$$\xi(\alpha) \equiv U[\alpha(\overline{V} - F^*(\alpha)), F^*(\alpha)].$$

Using the first-order condition (3.1), it is clear that $\xi(\alpha)$ is a monotonic increasing function of $\alpha$, since

$$d\xi(\alpha) = (-\alpha U_1 + U_2)\,dF^* + V\,d\alpha = V\,d\alpha.$$

This means that as $\alpha$ increases, the optimal utility of the owner-manager increases. Issuing equity is just the reverse process, reducing the value of $\alpha$. Thus, the first result comes:

**Proposition 3.1.1.** *As new equity is issued, the utility to the owner-manager decreases.*

It was just stressed that the decrease in the utility comes from the fact that the owner-manager carries all the reduction in value of the firm when new equity is issued. Indeed, since

$$V = \overline{V} - F,$$

it follows that $dV = -dF$. In order to show that the value increases with $\alpha$, it suffices to show that $F$ decreases. This follows since $dF/d\alpha$ can be obtained differentiating the first-order condition (3.1) and using the envelope theorem. It follows that

$$\frac{d^2U}{dF^2}\frac{dF}{d\alpha} = U_1.$$

By assumption $U_1 > 0$ and since these derivatives are calculated at the optimum,

$$\frac{d^2U}{dF^2} < 0,$$

leading to

$$\frac{dF}{d\alpha} < 0.$$

Thus, this confirms the second result:

**Proposition 3.1.2.** *As new equity is issued, the effective value of the firm decreases.*

It is clear from the preceding formalism that the reason why the value of the firm decreases is that the optimal market value $F^*$ of the nonpecuniary benefits increases. The managers would have an incentive to convince the outsiders that the value of the firm will remain at the level $V^* = \overline{V} - F^*$ and the fringe benefits will be kept at $F^*$. Jensen and Meckling (1976) point out that this suggestion is not credible if the outsiders are rational. Basically, they know that it would be optimal for the management to stay at $V^*$ only if they hold the fraction $\alpha$ of the shares.

Under the assumption that $\overline{V}$ is fixed, the new shareholders know beforehand that managers will be tempted to increase their benefits, given that now they only bear a smaller fraction of the costs associated with $F$. That is why selling some shares will decrease the value of the firm to a level $V^\circ < V^*$, with benefits at a level $F^\circ > F^*$. […] Knowing that, the new shareholders in fact would not be willing to pay more than the fraction of the new value $V^\circ$ corresponding to their fraction of shares.

In order to solve this problem, the management may accept being controlled by the outsiders. This can be done either by systematic auditing (to see whether $F = F^*$), by formal control systems, by budget restrictions, by incentive compensations to the management, or by the market for corporate control.


---

### 3. A balanced-budget subsidy and profit tax
**Source:** Tirole, Ch. 3, Exercise 3.19, pp. 151–152 (PDF 164) · Answer in book: yes, p. 580

**Exercise 3.19 (balanced-budget investment subsidy and profit tax).** This exercise shows that a balanced-budget public policy that is not based on information that is superior to investors' does not boost pledgeable income and therefore outside financing capacity (unless there are externalities among firms: see Exercise 3.17). This general point is illustrated in the context of the variable-investment model: an entrepreneur has cash amount $A$ and wants to invest $I > A$ into a (variable size) project. The project yields $RI > 0$ with probability $p$ and 0 with probability $1 - p$. The probability of success is $p_H$ if the entrepreneur works and $p_L = p_H - \Delta p$ ($\Delta p > 0$) if she shirks. The entrepreneur obtains private benefit $BI$ if she shirks and 0 otherwise. The borrower is protected by limited liability and everyone is risk neutral. The project is worthwhile only if the entrepreneur behaves. Competitive lenders demand a zero expected rate of return. Assume that the NPV is positive:

$$\rho_1 \equiv p_H R > 1,$$

but

$$\rho_0 \equiv p_H\left(R - \frac{B}{\Delta p}\right) < 1.$$

The government has two instruments: a subsidy $s$ per unit of investment, and a proportional tax $t$ on the final profit.

The government must set $(s, t)$ so as to balance its budget. Show that the government's policy is neutral:

$$I = \frac{A}{1 - \rho_0} \quad \text{and} \quad U_b = (\rho_1 - 1)I$$

for any $(s, t)$, where $U_b$ is the entrepreneur's utility.

#### Context needed to solve it

The statement defines the whole model it uses. The pointer to Exercise 3.17 (many firms whose output price falls with aggregate output) is an aside about when the neutrality result fails; nothing from that exercise is needed here. For the base case without policy ($s = t = 0$):

*From Tirole §3.4.1 "The Continuous-Investment Model", p. 127 (PDF 140):*

The continuous-investment model of this section is the polar opposite of the fixed-investment one. […] we now assume that there are constant returns to scale in the investment technology. An investment $I \in [0, \infty)$ yields income $RI$, proportional to $I$, in the case of success, and 0 in the case of failure. The borrower's private benefit from misbehaving is also taken to be proportional to investment. As before, the borrower has a choice between behaving, in which case she derives no private benefit and the probability of success is $p_H$, and misbehaving, that is, enjoying private benefit $BI$, and reducing the probability of success to $p_L = p_H - \Delta p < p_H$. […]

The borrower initially has cash $A$, and must therefore borrow $I - A$ to finance a project of size $I$. A loan agreement specifies that the lenders (who as before are assumed to make no profit) and the borrower receive 0 each in the case of failure, and $R_l$ and $R_b$, respectively, in the case of success, where $R_l + R_b = RI$.

As in Section 3.2, we assume that investment has positive NPV (net present value), here per unit of investment, if the borrower behaves,

$$p_H R > 1, \qquad (3.7)$$

but negative NPV otherwise,

$$1 > p_L R + B, \qquad (3.8)$$

so that unless one can control the agency problem the investment cannot be funded. We also make an assumption that guarantees that the equilibrium investment is finite:

$$p_H R < 1 + \frac{p_H B}{\Delta p}. \qquad (3.9)$$

[…] Finally, we keep assuming that the capital market is competitive. […]

*From Tirole §3.4.2 "The Lenders' Credit Analysis", pp. 127–128 (PDF 140–141):*

Following the steps of Section 3.2, the incentive compatibility and the breakeven conditions are

$$(\Delta p) R_b \geqslant BI \qquad (\text{IC}_b)$$

and

$$p_H(RI - R_b) \geqslant I - A. \qquad (\text{IR}_l)$$

In equilibrium, competitive lenders make no profit on the contract that is most advantageous for the borrower; the borrower's net utility is therefore equal to the social surplus brought about by the investment:

$$U_b = (p_H R - 1) I. \qquad (3.10)$$

From (3.10) it is optimal for the borrower to invest as much as possible. The upper bound on investment and in turn her borrowing capacity ("outside financing capacity" or "debt capacity") are determined by constraints (IC$_b$) and (IR$_l$). Substituting (IC$_b$) into (IR$_l$), we obtain

$$I \leqslant kA, \qquad (3.11)$$

where

$$k = \frac{1}{1 - p_H(R - B/\Delta p)} > 1. \qquad (3.12)$$

[…] the fact that $k > 1$ shows that the borrower can lever her wealth, $k$ being the multiplier. […]

Another important concept (which will be used, for example, in computing the value of retained earnings in a dynamic context) is the *shadow value $v$ of equity (here cash)*. The entrepreneur derives gross utility $v > 1$ from one more unit of equity. Letting $U_b^g \equiv A + U_b$ denote the borrower's gross utility, and using (3.10) and (3.11), we have

$$U_b^g \equiv vA, \qquad (3.14)$$

where the shadow value of equity is

$$v = \frac{p_H B/\Delta p}{1 - p_H(R - B/\Delta p)} > 1. \qquad (3.15)$$

[…] Finally, let us introduce some notation that will be used repeatedly throughout the book. Let

$$\rho_1 \equiv p_H R$$

denote the expected payoff per unit of investment and

$$\rho_0 \equiv p_H\left(R - \frac{B}{\Delta p}\right)$$

denote the expected pledgeable income per unit of investment. Assumptions (3.7) and (3.9) can be rewritten as

$$\rho_1 > 1 > \rho_0.$$

The equity multiplier is then

$$k = \frac{1}{1 - \rho_0}, \qquad (3.11')$$

the debt capacity per unit of net worth

$$d = \frac{\rho_0}{1 - \rho_0}, \qquad (3.12')$$

and the borrower's gross utility

$$U_b^g = vA = \frac{\rho_1 - \rho_0}{1 - \rho_0} A. \qquad (3.14')$$

The borrower's net utility can then be written as

$$U_b^n = U_b = U_b^g - A = \frac{\rho_1 - 1}{1 - \rho_0} A = (\rho_1 - 1) I,$$

as one could have expected.

---

## Tier 2 — Exam level

### 4. Full pledging of the resale value
**Source:** Tirole, Ch. 4, Exercise 4.3, p. 188 (PDF 201) · Answer in book: no

**Exercise 4.3 (full pledging).** In Section 4.3.1, we claimed that it is optimal to pledge the full value of the resale in the case of distress before committing any of the income $R$ obtained in the absence of distress. Prove this formally.

#### Context needed to solve it

*From Tirole §4.3.1 "Redeployability", pp. 164–165 (PDF 177–178):*

We start with the straightforward point that the option to use a productive asset for other purposes outside the firm helps raise external finance. Suppose that we extend the fixed-investment framework of Section 3.2 to allow for the possibility of learning that the investment could have superior alternative uses. More precisely, let $I$ be spent to purchase some productive asset such as land or equipment. After the investment is sunk but before the entrepreneur starts working on the project, a public signal accrues that indicates whether the project is viable:

- with probability $x$, the project is viable and its characteristics are as described in Section 3.2 (so, the model of Section 3.2 corresponds to $x = 1$);
- with probability $1 - x$, the parties learn that the project will not deliver any income (at least under current management), regardless of the entrepreneur's effort (for example, there might turn out to be no demand for the corresponding product or perhaps the entrepreneur will prove to be an incompetent manager of the assets).

In the second situation, labeled "distress," the asset can be sold to a third party at some exogenous price $P \leqslant I$ (this value of collateral in the case of distress is here taken as exogenous: see the discussion below). A high resale price $P$ corresponds to a highly redeployable asset. […]

The timing of this extension of the basic model is summarized in Figure 4.1.

Figure 4.1 (timeline, left to right; p. 165, PDF 178): Loan agreement → Investment → Public signal: either distress (probability $1 - x$) → resale at price $P$; or no distress (probability $x$) → Moral hazard → Outcome.

With a positive probability of distress ($x < 1$) and with asset specialization ($P < I$), the condition for a positive NPV becomes more stringent,

$$x p_H R + (1 - x)P > I,$$

and thus condition (3.1) becomes

$$x(p_H R - I) > (1 - x)(I - P). \qquad (4.6)$$

That is, the expected profit must dominate the expected capital loss associated with distress. […]

Assuming (4.6) holds and turning to the lenders' credit analysis, we compute the pledgeable income. Obviously, *it is optimal to pledge the full amount of the resale price in the case of distress to the lenders before committing part of the income $R$ obtained in the case of success.* This results from the fact that pledging the resale value has no adverse incentive effect, while profit sharing reduces the entrepreneur's stake when there is no distress. Accordingly, one possible interpretation of what happens in distress is that the firm goes bankrupt and the lenders seize the collateralized asset.

A necessary and sufficient condition for the project to be funded (the modification of condition (3.3)) is that the pledgeable income exceed the lenders' initial outlay:

$$x p_H\left(R - \frac{B}{\Delta p}\right) + (1 - x)P \geqslant I - A. \qquad (4.7)$$

The threshold asset level $\bar A$, above which the project is funded, is given by condition (4.7) satisfied with equality; it decreases with the redeployability of the asset […].

*From Tirole §3.2.1 "The Fixed-Investment Model", pp. 115–116 (PDF 128–129):*

Variants of the following entrepreneurial model will be used in the following: an entrepreneur (also called the "insider" or the "borrower," "she") has a project. This project requires a fixed investment $I$. The entrepreneur initially has "assets" ("cash on hand" or "net worth") $A < I$. For the moment we interpret these assets as being cash or liquid securities that can be used toward covering the cost of investment. […] The entrepreneur's cash can either be invested in the project or used for consumption. To implement the project the entrepreneur must borrow $I - A$ from lenders. […]

*Project.* If undertaken, the project either succeeds, that is, yields verifiable income $R > 0$, or fails, that is, yields no income. The probability of success is denoted by $p$. The project is subject to moral hazard. The entrepreneur can "behave" ("work," "exert effort," "take no private benefit") or "misbehave" ("shirk," "take a private benefit") […].

Behaving yields probability $p = p_H$ of success and no private benefit to the entrepreneur, and misbehaving results in probability $p = p_L < p_H$ of success and private benefit $B > 0$ (measured in units of account) to the entrepreneur. In the "effort interpretation," $B$ can also be interpreted as a disutility of effort saved by the entrepreneur when shirking. Let $\Delta p \equiv p_H - p_L$.

*Preferences and the loan agreement.* Both the borrower and the potential lenders (or "investors") are risk neutral. For notational simplicity, there is no time preference; the rate of return expected by investors (which is also the riskless rate, due to risk neutrality) is taken to be 0. The borrower is protected by limited liability, and so her income cannot take negative values.

Lenders behave competitively in the sense that the loan, if any, makes zero profit. […]

Let us turn to the loan contract. A contract first stipulates whether the project is financed. If so, it further specifies how the profit is shared between the lenders and the borrower. The borrower's limited liability will imply that both sides receive 0 in the case of failure […]. In the case of success, the two parties share the profit $R$; $R_b$ goes to the borrower and $R_l$ to the lenders. To sum up, we posit an incentive scheme for the entrepreneur of the following form: $R_b$ in the case of success, 0 in the case of failure.

[…] We summarize the timing in Figure 3.1.

Figure 3.1 (timeline, left to right): Loan agreement (sharing rule) → Investment → Moral hazard → Outcome.

We assume that the project is viable only in the absence of moral hazard. That is, the project has positive NPV if the entrepreneur behaves,

$$p_H R - I > 0, \qquad (3.1)$$

but negative NPV, even if one includes the borrower's private benefit, if she does not,

$$p_L R - I + B < 0. \qquad (3.2)$$

*From Tirole §3.2.2 "The Lenders' Credit Analysis", pp. 116–117 (PDF 129–130):*

[…] the borrower will therefore behave if the following "incentive compatibility constraint" is satisfied:

$$p_H R_b \geqslant p_L R_b + B \quad \text{or} \quad (\Delta p) R_b \geqslant B. \qquad (\text{IC}_b)$$

From this incentive compatibility constraint we infer that the highest income in the case of success that can be pledged to the lenders without jeopardizing the borrower's incentives is

$$R - \frac{B}{\Delta p}.$$

The *(expected) pledgeable income* is then

$$\mathcal{P} = p_H\left(R - \frac{B}{\Delta p}\right).$$

Because the lenders must break even in order to be willing to finance the project, a necessary condition for the borrower to receive a loan is that the expected pledgeable income exceed the lenders' initial outlay:

$$\mathcal{P} \equiv p_H\left(R - \frac{B}{\Delta p}\right) \geqslant I - A, \qquad (\text{IR}_l)$$

[…] Thus a necessary condition for financing to be arranged is

$$A \geqslant \bar A = p_H \frac{B}{\Delta p} - (p_H R - I). \qquad (3.3)$$

To make things interesting, we will assume that

$$\bar A > 0 \iff p_H R - I < p_H \frac{B}{\Delta p}, \qquad (3.4)$$

otherwise even a borrower with no wealth of her own would be able to obtain credit. […]

Thus, *the borrower must have enough assets in order to be granted a loan.* Note that, if $A < \bar A$, the project has positive NPV and yet is not funded. […] There is *credit rationing*. […]

Conversely, if $A \geqslant \bar A$, the entrepreneur is able to secure financing, and so condition (3.3) is both a necessary and a sufficient condition for financing. The entrepreneur offers claim $R_l$ to competitive investors so as not to leave them with a surplus:

$$p_H R_l = I - A.$$

Her stake,

$$R_b = R - R_l = R - \frac{I - A}{p_H} \geqslant R - \frac{I - \bar A}{p_H} = \frac{B}{\Delta p}, \qquad (3.5)$$

then induces her to behave.

[…] Using the breakeven condition for the lenders ($p_H R_l = I - A$), the borrower obtains net utility or payoff (where "net" means that we subtract the consumption utility, $A$, that the entrepreneur would get by not undertaking the project):

$$U_b = \begin{cases} 0 & \text{if } A < \bar A, \\ p_H R_b - A = p_H(R - R_l) - A = p_H R - I & \text{if } A \geqslant \bar A. \end{cases} \qquad (3.6)$$

As could have been expected from the zero-profit condition for the lenders, *the borrower receives the entire social surplus or net present value if the project is funded.*

So, the borrower's utility jumps up at $A = \bar A$. […]

---

### 5. Scale versus riskiness
**Source:** Tirole, Ch. 3, Exercise 3.16, pp. 150–151 (PDF 163) · Answer in book: yes, pp. 578–579

**Exercise 3.16 (scale versus riskiness tradeoff).** Consider an entrepreneur with a project of variable investment $I$. The entrepreneur has initial wealth $A$, is risk neutral, and is protected by limited liability. Investors are risk neutral and demand a rate of return equal to 0.

The project comes in two versions:

*Risky.* The project costs $I$ and ends up (potentially) productive only with probability $x < 1$. The timing goes as follows. (a) The scale of investment $I$ is selected. (b) After the investment has been sunk, news accrues as to the profitability of the project. With probability $1 - x$, the project stops and yields 0. With probability $x$, the project continues (without any need for reinvestment). In the latter case, (c) the entrepreneur chooses an effort; good behavior confers no private benefit on the entrepreneur and yields subsequent probability of success $p_H$; misbehavior confers private benefit $BI$ and yields probability of success $p_L$. Finally, (d) the outcome accrues: success yields $RI$ and failure 0.

*Safe.* The investment cost, $XI$ with $X > 1$, is higher for a given size $I$. But the project is always productive ("$x = 1$"). The moral hazard and outcome stages are as in the case of a risky choice.

We will assume that the contract aims at inducing good behavior. Letting

$$\rho_1 \equiv p_H R \quad \text{and} \quad \rho_0 \equiv p_H\left(R - \frac{B}{\Delta p}\right),$$

one will further assume that $x > 1/\rho_1$ and $X < \rho_1$.

Assume that entrepreneur and investors contract on which version will be selected.

(i) Show that the risky version is chosen if and only if

$$xX \geqslant 1.$$

(ii) Interpret this condition in terms of a "cost of bringing 1 unit of investment to completion."

#### Context needed to solve it

The statement defines its own model (the variable-investment model of Tirole §3.4 with a viability stage); the base-case results it modifies are:

*From Tirole §3.4.1 "The Continuous-Investment Model", p. 127 (PDF 140):*

The continuous-investment model of this section is the polar opposite of the fixed-investment one. […] we now assume that there are constant returns to scale in the investment technology. An investment $I \in [0, \infty)$ yields income $RI$, proportional to $I$, in the case of success, and 0 in the case of failure. The borrower's private benefit from misbehaving is also taken to be proportional to investment. As before, the borrower has a choice between behaving, in which case she derives no private benefit and the probability of success is $p_H$, and misbehaving, that is, enjoying private benefit $BI$, and reducing the probability of success to $p_L = p_H - \Delta p < p_H$. […]

The borrower initially has cash $A$, and must therefore borrow $I - A$ to finance a project of size $I$. A loan agreement specifies that the lenders (who as before are assumed to make no profit) and the borrower receive 0 each in the case of failure, and $R_l$ and $R_b$, respectively, in the case of success, where $R_l + R_b = RI$.

As in Section 3.2, we assume that investment has positive NPV (net present value), here per unit of investment, if the borrower behaves,

$$p_H R > 1, \qquad (3.7)$$

but negative NPV otherwise,

$$1 > p_L R + B, \qquad (3.8)$$

so that unless one can control the agency problem the investment cannot be funded. We also make an assumption that guarantees that the equilibrium investment is finite:

$$p_H R < 1 + \frac{p_H B}{\Delta p}. \qquad (3.9)$$

[…] Finally, we keep assuming that the capital market is competitive. […]

*From Tirole §3.4.2 "The Lenders' Credit Analysis", pp. 127–128 (PDF 140–141):*

Following the steps of Section 3.2, the incentive compatibility and the breakeven conditions are

$$(\Delta p) R_b \geqslant BI \qquad (\text{IC}_b)$$

and

$$p_H(RI - R_b) \geqslant I - A. \qquad (\text{IR}_l)$$

In equilibrium, competitive lenders make no profit on the contract that is most advantageous for the borrower; the borrower's net utility is therefore equal to the social surplus brought about by the investment:

$$U_b = (p_H R - 1) I. \qquad (3.10)$$

From (3.10) it is optimal for the borrower to invest as much as possible. The upper bound on investment and in turn her borrowing capacity ("outside financing capacity" or "debt capacity") are determined by constraints (IC$_b$) and (IR$_l$). Substituting (IC$_b$) into (IR$_l$), we obtain

$$I \leqslant kA, \qquad (3.11)$$

where

$$k = \frac{1}{1 - p_H(R - B/\Delta p)} > 1. \qquad (3.12)$$

[…] the fact that $k > 1$ shows that the borrower can lever her wealth, $k$ being the multiplier. […]

Another important concept (which will be used, for example, in computing the value of retained earnings in a dynamic context) is the *shadow value $v$ of equity (here cash)*. The entrepreneur derives gross utility $v > 1$ from one more unit of equity. Letting $U_b^g \equiv A + U_b$ denote the borrower's gross utility, and using (3.10) and (3.11), we have

$$U_b^g \equiv vA, \qquad (3.14)$$

where the shadow value of equity is

$$v = \frac{p_H B/\Delta p}{1 - p_H(R - B/\Delta p)} > 1. \qquad (3.15)$$

[…] Finally, let us introduce some notation that will be used repeatedly throughout the book. Let

$$\rho_1 \equiv p_H R$$

denote the expected payoff per unit of investment and

$$\rho_0 \equiv p_H\left(R - \frac{B}{\Delta p}\right)$$

denote the expected pledgeable income per unit of investment. Assumptions (3.7) and (3.9) can be rewritten as

$$\rho_1 > 1 > \rho_0.$$

The equity multiplier is then

$$k = \frac{1}{1 - \rho_0}, \qquad (3.11')$$

the debt capacity per unit of net worth

$$d = \frac{\rho_0}{1 - \rho_0}, \qquad (3.12')$$

and the borrower's gross utility

$$U_b^g = vA = \frac{\rho_1 - \rho_0}{1 - \rho_0} A. \qquad (3.14')$$

The borrower's net utility can then be written as

$$U_b^n = U_b = U_b^g - A = \frac{\rho_1 - 1}{1 - \rho_0} A = (\rho_1 - 1) I,$$

as one could have expected.

---

### 6. Two tasks: effort and maintaining the collateral
**Source:** Tirole, Ch. 4, Exercise 4.12, pp. 192–193 (PDF 205) · Answer in book: yes, pp. 588–589

**Exercise 4.12 (conflict of interest and division of labor).** Consider the timing in Figure 4.9.

Figure 4.9 (timeline, left to right; p. 193, PDF 206)

| Step 1 | Step 2 | Step 3 | Step 4 |
|---|---|---|---|
| Entrepreneur has fixed-size project, must borrow $I - A$ to buy a physical asset. | Entrepreneur's multitask problem. | Project is successful (probability $p_\bullet$) or fails (probability $1 - p_\bullet$). | Success: asset is used internally. Sure payoff $R$. Failure: asset is sold. |

The entrepreneur (who is protected by limited liability) is assigned two simultaneous tasks (the moral-hazard problem is bidimensional):

- The entrepreneur chooses between probabilities of success $p_H$ (and then receives no private benefit) and $p_L$ (in which case she receives private benefit $B$).
- The entrepreneur is in charge of overseeing that the asset remains attractive to external buyers in the case where the project fails and the asset is thus not used internally. At private cost $c$, the entrepreneur maintains the resale value at level $L$. The resale value is 0 if the entrepreneur does not incur cost $c$. The resale value is observed by the investors if and only if the project fails.

Let $R_b$ denote the entrepreneur's reward if the project is successful (by assumption, this reward is not contingent on the maintenance performance); $\hat R_b$ is the entrepreneur's reward if the project fails and the asset is sold at price $L$; last, the entrepreneur (optimally) receives nothing if the project fails and the asset is worth nothing to external buyers.

The entrepreneur and the investors are risk neutral and the market rate of interest is 0. Assume that to enable financing the contract must induce good behavior in the two moral-hazard dimensions.

(i) Write the three incentive compatibility constraints; show that the constraint that the entrepreneur does not want to choose $p_L$ and not maintain the asset is not binding.

(ii) Compute the nonpledgeable income. What is the minimum level of $A$ such that the entrepreneur can obtain financing?

(iii) Suppose now that the maintenance task can be delegated to another agent. The latter is also risk neutral and protected by limited liability. Show that the pledgeable income increases and so financing is eased.

---

### 7. Concave private benefit and the value of cash
**Source:** Tirole, Ch. 3, Exercise 3.9, p. 148 (PDF 161) · Answer in book: yes, pp. 574–575

**Exercise 3.9 (concave private benefit).** Consider the variable-investment model with a concave private benefit. The entrepreneur obtains $B(I)$ when shirking and 0 when behaving, where $B(0) = 0$, $B' > 0$, $B'' < 0$ (and $B'(0)$ large, $\lim_{I \to \infty} B'(I) = B$, where $p_H(R - B/\Delta p) < 1$).

(i) Compute the borrowing capacity.

(ii) How does the shadow price $v$ of the entrepreneur's cash on hand vary with $A$?

#### Context needed to solve it

*From Tirole §3.4.1 "The Continuous-Investment Model", p. 127 (PDF 140):*

The continuous-investment model of this section is the polar opposite of the fixed-investment one. […] we now assume that there are constant returns to scale in the investment technology. An investment $I \in [0, \infty)$ yields income $RI$, proportional to $I$, in the case of success, and 0 in the case of failure. The borrower's private benefit from misbehaving is also taken to be proportional to investment. As before, the borrower has a choice between behaving, in which case she derives no private benefit and the probability of success is $p_H$, and misbehaving, that is, enjoying private benefit $BI$, and reducing the probability of success to $p_L = p_H - \Delta p < p_H$. […]

The borrower initially has cash $A$, and must therefore borrow $I - A$ to finance a project of size $I$. A loan agreement specifies that the lenders (who as before are assumed to make no profit) and the borrower receive 0 each in the case of failure, and $R_l$ and $R_b$, respectively, in the case of success, where $R_l + R_b = RI$.

As in Section 3.2, we assume that investment has positive NPV (net present value), here per unit of investment, if the borrower behaves,

$$p_H R > 1, \qquad (3.7)$$

but negative NPV otherwise,

$$1 > p_L R + B, \qquad (3.8)$$

so that unless one can control the agency problem the investment cannot be funded. We also make an assumption that guarantees that the equilibrium investment is finite:

$$p_H R < 1 + \frac{p_H B}{\Delta p}. \qquad (3.9)$$

[…] Finally, we keep assuming that the capital market is competitive. […]

*From Tirole §3.4.2 "The Lenders' Credit Analysis", pp. 127–128 (PDF 140–141):*

Following the steps of Section 3.2, the incentive compatibility and the breakeven conditions are

$$(\Delta p) R_b \geqslant BI \qquad (\text{IC}_b)$$

and

$$p_H(RI - R_b) \geqslant I - A. \qquad (\text{IR}_l)$$

In equilibrium, competitive lenders make no profit on the contract that is most advantageous for the borrower; the borrower's net utility is therefore equal to the social surplus brought about by the investment:

$$U_b = (p_H R - 1) I. \qquad (3.10)$$

From (3.10) it is optimal for the borrower to invest as much as possible. The upper bound on investment and in turn her borrowing capacity ("outside financing capacity" or "debt capacity") are determined by constraints (IC$_b$) and (IR$_l$). Substituting (IC$_b$) into (IR$_l$), we obtain

$$I \leqslant kA, \qquad (3.11)$$

where

$$k = \frac{1}{1 - p_H(R - B/\Delta p)} > 1. \qquad (3.12)$$

[…] the fact that $k > 1$ shows that the borrower can lever her wealth, $k$ being the multiplier. […]

Another important concept (which will be used, for example, in computing the value of retained earnings in a dynamic context) is the *shadow value $v$ of equity (here cash)*. The entrepreneur derives gross utility $v > 1$ from one more unit of equity. Letting $U_b^g \equiv A + U_b$ denote the borrower's gross utility, and using (3.10) and (3.11), we have

$$U_b^g \equiv vA, \qquad (3.14)$$

where the shadow value of equity is

$$v = \frac{p_H B/\Delta p}{1 - p_H(R - B/\Delta p)} > 1. \qquad (3.15)$$

[…] Finally, let us introduce some notation that will be used repeatedly throughout the book. Let

$$\rho_1 \equiv p_H R$$

denote the expected payoff per unit of investment and

$$\rho_0 \equiv p_H\left(R - \frac{B}{\Delta p}\right)$$

denote the expected pledgeable income per unit of investment. Assumptions (3.7) and (3.9) can be rewritten as

$$\rho_1 > 1 > \rho_0.$$

The equity multiplier is then

$$k = \frac{1}{1 - \rho_0}, \qquad (3.11')$$

the debt capacity per unit of net worth

$$d = \frac{\rho_0}{1 - \rho_0}, \qquad (3.12')$$

and the borrower's gross utility

$$U_b^g = vA = \frac{\rho_1 - \rho_0}{1 - \rho_0} A. \qquad (3.14')$$

The borrower's net utility can then be written as

$$U_b^n = U_b = U_b^g - A = \frac{\rho_1 - 1}{1 - \rho_0} A = (\rho_1 - 1) I,$$

as one could have expected.

---

## Tier 3 — Really hard

### 8. Doubling the project at an intermediate date
**Source:** Tirole, Ch. 4, Exercise 4.6, pp. 189–190 (PDF 202) · Answer in book: yes, p. 585

**Exercise 4.6 (project size increase at an intermediate date).** An entrepreneur has initial net worth $A$ and starts at date 0 with a fixed-investment project costing $I$. The project succeeds (yields $R$) or fails (yields 0) with probability $p \in \{p_L, p_H\}$. The entrepreneur obtains private benefit $B$ at date 0 when misbehaving (choosing $p = p_L$) and 0 otherwise. Everyone is risk neutral, investors demand a 0 rate of return, and the entrepreneur is protected by limited liability.

The twist relative to this standard fixed-investment model is that, with probability $\lambda$, the size may be doubled *at no additional cost* to the investors (i.e., the project duplicated) at date 1. The new investment is identical with the initial one (same date-2 stochastic revenue; same description of moral hazard, except that it takes place at date 1) and is perfectly correlated with it. That is, there are three states of nature: either both projects succeed independently of the entrepreneur's effort, or both fail independently of effort, or a project for which the entrepreneur behaved succeeds and the other for which she misbehaved fails.

Denote by $R_b$ the entrepreneur's compensation in the case of success when the reinvestment opportunity does not occur, and by $\mathcal{R}_b$ that when both the initial and the new projects are successful. (The entrepreneur optimally receives 0 if any activity fails.)

Show that the project and its (contingent) duplication receive funding if and only if

$$(1 + \lambda)\left[p_H\left(R - \frac{B}{\Delta p}\right)\right] \geqslant I - A.$$

#### Context needed to solve it

The statement defines its own model. The probabilities of the three states are those Tirole gives for perfectly correlated projects in the next exercise:

*From Tirole Exercise 4.8 (peer monitoring), p. 190 (PDF 203):* (See Sections 3.2.4 and 4.2. There are three states of nature: favorable (both projects always succeed), unfavorable (both projects always fail), and intermediate (a project succeeds if and only if the entrepreneur behaves), with respective probabilities $p_L$, $1 - p_H$, and $\Delta p$.)

---

### 9. Investor risk aversion and state prices
**Source:** Tirole, Ch. 3, Exercise 3.12, pp. 148–149 (PDF 161) · Answer in book: yes, p. 576

**Exercise 3.12 (investor risk aversion and risk premia).** One of the key developments in the theory of *market* finance has been to find methods to price claims held by investors. Market finance emphasizes state-contingent pricing, the fact that 1 unit of income does not have a uniform value across states of nature. This book assumes that investors are risk neutral, and so it does not matter how the pledgeable income is spread across states of nature. This assumption is made only for the sake of computational simplicity, and can easily be relaxed.

Consider a two-date model of market finance with a representative consumer/investor. This consumer has utility of consumption $u(c_0)$ at date 0, the date at which he lends to the firm, and utility of consumption $u(c(\omega))$ at date 1, date at which he receives the return from investment. There is macroeconomic uncertainty in that the representative consumer's date-1 consumption depends on the state of nature $\omega$. The state of nature describes both what happens in this particular firm and in the rest of the economy (even though aggregate consumption is independent of the outcome in this particular firm to the extent that the firm is atomistic, which we will assume).

Suppose that the entrepreneur works. Let S denote the event "the project succeeds" and F the event "the project fails." Let

$$q_S = E\left[\frac{u'(c(\omega))}{u'(c_0)} \,\middle|\, \omega \in S\right]$$

and

$$q_F = E\left[\frac{u'(c(\omega))}{u'(c_0)} \,\middle|\, \omega \in F\right].$$

The firm's activity is said to covary positively with the economy (be "procyclical") if $q_S < q_F$, and negatively (be "countercyclical") if $q_F < q_S$.

Suppose that

$$p_H q_S + (1 - p_H) q_F = 1.$$

(i) Interpret this assumption.

(ii) In the fixed-investment model of Section 3.2 (and still assuming that the entrepreneur is risk neutral), derive the necessary and sufficient condition for the project to receive financing.

(iii) What is the optimal contract between the investors and the entrepreneur? Does it involve maximum punishment ($R_b = 0$) in the case of failure? How would your answer change if the entrepreneur were risk averse? (For simplicity, assume that her only claim is in the firm. She does not hold any of the market portfolio.)

#### Context needed to solve it

*From Tirole §3.2.1 "The Fixed-Investment Model", pp. 115–116 (PDF 128–129):*

Variants of the following entrepreneurial model will be used in the following: an entrepreneur (also called the "insider" or the "borrower," "she") has a project. This project requires a fixed investment $I$. The entrepreneur initially has "assets" ("cash on hand" or "net worth") $A < I$. For the moment we interpret these assets as being cash or liquid securities that can be used toward covering the cost of investment. […] The entrepreneur's cash can either be invested in the project or used for consumption. To implement the project the entrepreneur must borrow $I - A$ from lenders. […]

*Project.* If undertaken, the project either succeeds, that is, yields verifiable income $R > 0$, or fails, that is, yields no income. The probability of success is denoted by $p$. The project is subject to moral hazard. The entrepreneur can "behave" ("work," "exert effort," "take no private benefit") or "misbehave" ("shirk," "take a private benefit") […].

Behaving yields probability $p = p_H$ of success and no private benefit to the entrepreneur, and misbehaving results in probability $p = p_L < p_H$ of success and private benefit $B > 0$ (measured in units of account) to the entrepreneur. In the "effort interpretation," $B$ can also be interpreted as a disutility of effort saved by the entrepreneur when shirking. Let $\Delta p \equiv p_H - p_L$.

*Preferences and the loan agreement.* Both the borrower and the potential lenders (or "investors") are risk neutral. For notational simplicity, there is no time preference; the rate of return expected by investors (which is also the riskless rate, due to risk neutrality) is taken to be 0. The borrower is protected by limited liability, and so her income cannot take negative values.

Lenders behave competitively in the sense that the loan, if any, makes zero profit. […]

Let us turn to the loan contract. A contract first stipulates whether the project is financed. If so, it further specifies how the profit is shared between the lenders and the borrower. The borrower's limited liability will imply that both sides receive 0 in the case of failure […]. In the case of success, the two parties share the profit $R$; $R_b$ goes to the borrower and $R_l$ to the lenders. To sum up, we posit an incentive scheme for the entrepreneur of the following form: $R_b$ in the case of success, 0 in the case of failure.

[…] We summarize the timing in Figure 3.1.

Figure 3.1 (timeline, left to right): Loan agreement (sharing rule) → Investment → Moral hazard → Outcome.

We assume that the project is viable only in the absence of moral hazard. That is, the project has positive NPV if the entrepreneur behaves,

$$p_H R - I > 0, \qquad (3.1)$$

but negative NPV, even if one includes the borrower's private benefit, if she does not,

$$p_L R - I + B < 0. \qquad (3.2)$$

*From Tirole §3.2.2 "The Lenders' Credit Analysis", pp. 116–117 (PDF 129–130):*

[…] the borrower will therefore behave if the following "incentive compatibility constraint" is satisfied:

$$p_H R_b \geqslant p_L R_b + B \quad \text{or} \quad (\Delta p) R_b \geqslant B. \qquad (\text{IC}_b)$$

From this incentive compatibility constraint we infer that the highest income in the case of success that can be pledged to the lenders without jeopardizing the borrower's incentives is

$$R - \frac{B}{\Delta p}.$$

The *(expected) pledgeable income* is then

$$\mathcal{P} = p_H\left(R - \frac{B}{\Delta p}\right).$$

Because the lenders must break even in order to be willing to finance the project, a necessary condition for the borrower to receive a loan is that the expected pledgeable income exceed the lenders' initial outlay:

$$\mathcal{P} \equiv p_H\left(R - \frac{B}{\Delta p}\right) \geqslant I - A, \qquad (\text{IR}_l)$$

[…] Thus a necessary condition for financing to be arranged is

$$A \geqslant \bar A = p_H \frac{B}{\Delta p} - (p_H R - I). \qquad (3.3)$$

To make things interesting, we will assume that

$$\bar A > 0 \iff p_H R - I < p_H \frac{B}{\Delta p}, \qquad (3.4)$$

otherwise even a borrower with no wealth of her own would be able to obtain credit. […]

Thus, *the borrower must have enough assets in order to be granted a loan.* Note that, if $A < \bar A$, the project has positive NPV and yet is not funded. […] There is *credit rationing*. […]

Conversely, if $A \geqslant \bar A$, the entrepreneur is able to secure financing, and so condition (3.3) is both a necessary and a sufficient condition for financing. The entrepreneur offers claim $R_l$ to competitive investors so as not to leave them with a surplus:

$$p_H R_l = I - A.$$

Her stake,

$$R_b = R - R_l = R - \frac{I - A}{p_H} \geqslant R - \frac{I - \bar A}{p_H} = \frac{B}{\Delta p}, \qquad (3.5)$$

then induces her to behave.

[…] Using the breakeven condition for the lenders ($p_H R_l = I - A$), the borrower obtains net utility or payoff (where "net" means that we subtract the consumption utility, $A$, that the entrepreneur would get by not undertaking the project):

$$U_b = \begin{cases} 0 & \text{if } A < \bar A, \\ p_H R_b - A = p_H(R - R_l) - A = p_H R - I & \text{if } A \geqslant \bar A. \end{cases} \qquad (3.6)$$

As could have been expected from the zero-profit condition for the lenders, *the borrower receives the entire social surplus or net present value if the project is funded.*

So, the borrower's utility jumps up at $A = \bar A$. […]

---

### 10. Product-market competition and financing
**Source:** Tirole, Ch. 3, Exercise 3.4, pp. 145–146 (PDF 158) · Answer in book: yes, pp. 572–573

**Exercise 3.4 (product-market competition and financing).** Two firms, *i* = 1, 2, compete for a new market. To enter the market, a firm must develop a new technology. It must invest (a fixed amount) $I$. Each firm is run by an entrepreneur. Entrepreneur $i$ has initial cash $A_i < I$. The entrepreneurs must borrow from investors at expected rate of interest 0. As in the single-firm model, an entrepreneur enjoys private benefit $B$ from shirking and 0 when working. The probability of success is $p_H$ and $p_L = p_H - \Delta p$ when working and shirking.

The return for a firm is

$$R = \begin{cases} D & \text{if both firms succeed in developing the technology (which results in a duopoly),} \\ M & \text{if only this firm succeeds (and therefore enjoys a monopoly situation),} \\ 0 & \text{if the firm fails,} \end{cases}$$

where $M > D > 0$.

Assume that $p_H(M - B/\Delta p) < I$. We look for a Nash equilibrium in contracts (when an entrepreneur negotiates with investors, both parties correctly anticipate whether the other entrepreneur obtains funding). In a first step, assume that the two firms' projects or research technologies are independent, so that nothing is learned from the success or failure of the other firm concerning the behavior of the borrower.

(i) Show that there is a cutoff $\underline{A}$ such that if $A_i < \underline{A}$, entrepreneur $i$ obtains no funding.

(ii) Show that there is a cutoff $\bar A$ such that if $A_i > \bar A$ for $i = 1, 2$, both firms receive funding.

(iii) Show that if $\underline{A} < A_i < \bar A$ for $i = 1, 2$, then there exist two (pure-strategy) equilibria.

(iv) The previous questions have shown that when investment projects are independent, product-market competition makes it *more difficult* for an entrepreneur to obtain financing. Let us now show that when projects are correlated, product-market competition may *facilitate financing* by allowing financiers to benchmark the entrepreneur's performance on that of competing firms.

Let us change the entrepreneur's preferences slightly:

$$u(c) = \begin{cases} c & \text{if } c \geqslant c_0, \\ -\infty & \text{otherwise.} \end{cases}$$

That is, the entrepreneur is infinitely risk averse below $c_0$ (this assumption is stronger than needed, but it simplifies the computations).

Suppose, first, that only one firm can invest. Show that the necessary and sufficient condition for investment to take place is

$$p_H\left(M - \frac{B}{\Delta p}\right) - c_0 \geqslant I - A.$$

(v) Continuing on from question (iv), suppose now that there are two firms and that their technologies are *perfectly correlated* in that if both invest and both entrepreneurs work, then they both succeed or both fail. (For the technically oriented reader, there exists an underlying state variable $\omega$ distributed uniformly on $[0, 1]$ and common to both firms such that a firm always succeeds if $\omega < p_L$, always fails if $\omega > p_H$, and succeeds if and only if the entrepreneur works when $p_L < \omega < p_H$.)

Show that if

$$p_H D - c_0 \geqslant I - A,$$

then it is an equilibrium for both entrepreneurs to receive finance. Conclude that product-market competition may facilitate financing.

#### Context needed to solve it

"The single-firm model" is the fixed-investment model of Tirole §3.2:

*From Tirole §3.2.1 "The Fixed-Investment Model", pp. 115–116 (PDF 128–129):*

Variants of the following entrepreneurial model will be used in the following: an entrepreneur (also called the "insider" or the "borrower," "she") has a project. This project requires a fixed investment $I$. The entrepreneur initially has "assets" ("cash on hand" or "net worth") $A < I$. For the moment we interpret these assets as being cash or liquid securities that can be used toward covering the cost of investment. […] The entrepreneur's cash can either be invested in the project or used for consumption. To implement the project the entrepreneur must borrow $I - A$ from lenders. […]

*Project.* If undertaken, the project either succeeds, that is, yields verifiable income $R > 0$, or fails, that is, yields no income. The probability of success is denoted by $p$. The project is subject to moral hazard. The entrepreneur can "behave" ("work," "exert effort," "take no private benefit") or "misbehave" ("shirk," "take a private benefit") […].

Behaving yields probability $p = p_H$ of success and no private benefit to the entrepreneur, and misbehaving results in probability $p = p_L < p_H$ of success and private benefit $B > 0$ (measured in units of account) to the entrepreneur. In the "effort interpretation," $B$ can also be interpreted as a disutility of effort saved by the entrepreneur when shirking. Let $\Delta p \equiv p_H - p_L$.

*Preferences and the loan agreement.* Both the borrower and the potential lenders (or "investors") are risk neutral. For notational simplicity, there is no time preference; the rate of return expected by investors (which is also the riskless rate, due to risk neutrality) is taken to be 0. The borrower is protected by limited liability, and so her income cannot take negative values.

Lenders behave competitively in the sense that the loan, if any, makes zero profit. […]

Let us turn to the loan contract. A contract first stipulates whether the project is financed. If so, it further specifies how the profit is shared between the lenders and the borrower. The borrower's limited liability will imply that both sides receive 0 in the case of failure […]. In the case of success, the two parties share the profit $R$; $R_b$ goes to the borrower and $R_l$ to the lenders. To sum up, we posit an incentive scheme for the entrepreneur of the following form: $R_b$ in the case of success, 0 in the case of failure.

[…] We summarize the timing in Figure 3.1.

Figure 3.1 (timeline, left to right): Loan agreement (sharing rule) → Investment → Moral hazard → Outcome.

We assume that the project is viable only in the absence of moral hazard. That is, the project has positive NPV if the entrepreneur behaves,

$$p_H R - I > 0, \qquad (3.1)$$

but negative NPV, even if one includes the borrower's private benefit, if she does not,

$$p_L R - I + B < 0. \qquad (3.2)$$

*From Tirole §3.2.2 "The Lenders' Credit Analysis", pp. 116–117 (PDF 129–130):*

[…] the borrower will therefore behave if the following "incentive compatibility constraint" is satisfied:

$$p_H R_b \geqslant p_L R_b + B \quad \text{or} \quad (\Delta p) R_b \geqslant B. \qquad (\text{IC}_b)$$

From this incentive compatibility constraint we infer that the highest income in the case of success that can be pledged to the lenders without jeopardizing the borrower's incentives is

$$R - \frac{B}{\Delta p}.$$

The *(expected) pledgeable income* is then

$$\mathcal{P} = p_H\left(R - \frac{B}{\Delta p}\right).$$

Because the lenders must break even in order to be willing to finance the project, a necessary condition for the borrower to receive a loan is that the expected pledgeable income exceed the lenders' initial outlay:

$$\mathcal{P} \equiv p_H\left(R - \frac{B}{\Delta p}\right) \geqslant I - A, \qquad (\text{IR}_l)$$

[…] Thus a necessary condition for financing to be arranged is

$$A \geqslant \bar A = p_H \frac{B}{\Delta p} - (p_H R - I). \qquad (3.3)$$

To make things interesting, we will assume that

$$\bar A > 0 \iff p_H R - I < p_H \frac{B}{\Delta p}, \qquad (3.4)$$

otherwise even a borrower with no wealth of her own would be able to obtain credit. […]

Thus, *the borrower must have enough assets in order to be granted a loan.* Note that, if $A < \bar A$, the project has positive NPV and yet is not funded. […] There is *credit rationing*. […]

Conversely, if $A \geqslant \bar A$, the entrepreneur is able to secure financing, and so condition (3.3) is both a necessary and a sufficient condition for financing. The entrepreneur offers claim $R_l$ to competitive investors so as not to leave them with a surplus:

$$p_H R_l = I - A.$$

Her stake,

$$R_b = R - R_l = R - \frac{I - A}{p_H} \geqslant R - \frac{I - \bar A}{p_H} = \frac{B}{\Delta p}, \qquad (3.5)$$

then induces her to behave.

[…] Using the breakeven condition for the lenders ($p_H R_l = I - A$), the borrower obtains net utility or payoff (where "net" means that we subtract the consumption utility, $A$, that the entrepreneur would get by not undertaking the project):

$$U_b = \begin{cases} 0 & \text{if } A < \bar A, \\ p_H R_b - A = p_H(R - R_l) - A = p_H R - I & \text{if } A \geqslant \bar A. \end{cases} \qquad (3.6)$$

As could have been expected from the zero-profit condition for the lenders, *the borrower receives the entire social surplus or net present value if the project is funded.*

So, the borrower's utility jumps up at $A = \bar A$. […]

