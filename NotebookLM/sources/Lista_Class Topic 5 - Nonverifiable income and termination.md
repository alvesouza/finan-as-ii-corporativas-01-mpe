---
tags: [exercise-list, class-list, lecture-topic5, nonverifiable-income, strategic-default, termination, renegotiation, class-topic5-nonverifiable-termination]
date: 2026-11-20
---

# Exercise list — Topic 5 - Nonverifiable income and termination (fresh real exercises)

One list for Prof. Ricca's Topic 5 class (`Aula/Topic_5.pdf`, mapped in [[Map/lectures-index|lectures-index]]): income the lender cannot verify, strategic default, the threat of termination, control rights in default and renegotiation. 10 real exercises ordered easy → really hard, none repeated from the other lists or the mocks, copied verbatim from the course books for personal study; pages are printed, with the PDF page in brackets. **Gap:** no unused book exercise covers the sovereign-debt model (Eaton–Gersovitz, Arellano: default sets, price schedule, borrowing limit; lecture blocks 5.3–5.5), and the two-period truth-telling contract $\{D, \gamma_0, \gamma_1\}$ of block 5.2 has no unused book exercise left; this list does not cover them (the original exercises 14–17 of [[Listas/lista-topic5-nonverifiable-income-termination|the Topic 5 list]] do). Links: [[Map/exercises-index|exercise index]] · [[rules/04_agencia_estrutura_governanca|rules]].

| Lecture block → exercises | Exercises |
|---|---|
| 5.1 Strategic default: threatening bankruptcy to extract concessions | 1 |
| Control rights and renegotiation (slide 12; Aghion–Bolton) | 2–6 |
| 5.2 Threat of termination as an incentive device | 7–10 |
| Renegotiation vs. termination (soft budget constraint) | 8 (iii), 9, 10 |
| 5.3–5.5 Sovereign debt | none (gap) |

## References

| # | Tier | Book | Ch. | Exercise | Printed p. (PDF) | Answer in book | Trains |
|---|---|---|---|---|---|---|---|
| 1 | Easy | Ross *Fundamentos* 9e | Ch. 16 | Revisão de conceitos 8 | 575–576 (599) | no | Strategic use of the bankruptcy threat to force creditors to renegotiate: strategic vs. liquidity default, creditors' outside option |
| 2 | Easy | Amaro de Matos | Ch. 5 | 5.1.6 #1 | 134 (152) | no (p. 266 only cites footnote 8 of Aghion and Bolton 1992) | Why any transfer $t(s, r)$ with $r \in \{0, 1\}$ is affine in $r$: $t_s r + t'_s$ |
| 3 | Easy | Amaro de Matos | Ch. 5 | 5.1.6 #2 | 134 (152) | no (p. 266 only cites page 482 of Aghion and Bolton 1992) | Restricting the schedule to $t_s \le 1$, $t'_s = 0$: fixed fees have no incentive effect and cost pledgeable income |
| 4 | Exam | Amaro de Matos | Ch. 5 | 5.1.6 #5 | 134 (152) | no (p. 267 only cites page 483 of Aghion and Bolton 1992) | Proposition 5.1.3: investor control is efficient and feasible when monetary returns are comonotonic |
| 5 | Exam | Amaro de Matos | Ch. 5 | 5.1.6 #4 | 134 (152) | yes, pp. 266–267 | Deriving the investor's payoffs $\pi_1, \pi_2, \pi_3$ (entrepreneur control, with and without renegotiation) and $\pi_4$ (investor control with renegotiation) |
| 6 | Exam | Amaro de Matos | Ch. 5 | 5.1.6 #6 | 134 (152) | no (p. 267 only cites page 484 of Aghion and Bolton 1992) | Proposition 5.1.4: a wealthless entrepreneur can only "bribe" the controlling investor with a lower share; renegotiation feasible iff $t \ge 1 - y^g_g/y^g_b$ |
| 7 | Exam | Tirole | Ch. 10 | 10.1 | 418 (431) | yes, pp. 610–611 | Short-term debt that hands control to "tough" creditors after a bad date-1 result: termination as the stick, deferred pay instead of short-term bonuses |
| 8 | Really hard | Tirole | Ch. 4 | 4.11 | 192 (205) | yes, p. 588 | Optimal sale (termination) threshold $s^*$ between $L/R$ and $L/(R - B/\Delta p)$; minimum-incentive result; first-stage moral hazard and renegotiation of the sale |
| 9 | Really hard | Tirole | Ch. 5 | 5.3 | 230–231 (243) | yes, p. 592 | Salvage value as a signal of maintenance effort: state-contingent continuation $\rho^*(L)$, cash vs. continuation rewards, soft budget constraint for $L \le L_0$ |
| 10 | Really hard | Tirole | Ch. 5 | 5.4 (with 5.3 as Part 0) | 231 (244) | yes, p. 592 | Same programme with the long-term income $R_L$ as the signal: $\rho^*(R_L)$, soft budget constraint below a threshold of $R_L$ |

## Tier 1 — Easy

### 1. Threatening reorganization to force creditors to renegotiate
**Source:** Ross, Ch. 16, Exercise Revisão de conceitos e questões instigantes 8, pp. 575–576 (PDF 599) · Answer in book: no

8. Falência e ética empresarial [OA3] Às vezes, as empresas norte-americanas ameaçam pedir reorganização para forçar os credores a renegociar a dívida. Os críticos argumentam que, nesses casos, a empresa está usando o códico de falências como “espada e não como escudo”. Essa é uma tática ética?

---

### 2. Why the transfer schedule is linear in the return
**Source:** Amaro de Matos, Ch. 5, Exercise 5.1.6 #1, p. 134 (PDF 152) · Answer in book: no (p. 266 only cites footnote 8 of Aghion and Bolton 1992)

1. Since *r* can take only the values 0 and 1, show that the schedule *t*(*s*, *r*) can be written as in (5.2) with no loss of generality.

#### Context needed to solve it

*From Amaro de Matos §5.1.1 "The Model", pp. 127–129 (PDF 145–147):*

The relationship between incomplete financial contracts and the allocation of control in a firm may be discussed within a simple analytical context, as in the paper of Aghion and Bolton (1992). This section discusses their model, where a bilateral contract is considered between an entrepreneur having no initial wealth and an investor who has the resources to invest the amount $K$ at $t = 0$. This is a model with three points in time characterizing the following dynamic setting:

At $t = 1$, the state of nature $\theta$ is revealed. This state may be either good ($\theta_g$) with probability $q$ or bad ($\theta_b$) with probability $1 - q$. Finally, at $t = 2$, the result of the investment is obtained, expressed as a rate of return $r$. After the realization of the state of nature at $t = 1$ and before the maturity of the contract at $t = 2$, an action $a$ is undertaken by one of the agents, either the investor or the entrepreneur. The decision about who takes the action is to be contracted at $t = 0$. The agent who chooses the action is said to be the one who owns the project or who retains control.

The action $a$ and the state of nature $\theta$ are determining elements of the stochastic return $r$. An action is said to be optimal if it maximizes the expected wealth conditional to a given state of nature. Let $a_g$ denote the optimal action under the state of nature $\theta_g$ and let $a_b$ denote the optimal action under the state of nature $\theta_b$.

The model follows the idea of Grossman and Hart (1986) that incomplete contracts are characterized by the fact that the state of nature is impossible or very costly to describe ex-ante and, therefore, the ex-ante contract cannot be contingent on the state $\theta$. Unlike Grossman and Hart (1986), however, it is assumed here that at $t = 1$ there is a publicly verifiable signal $s \in \{0, 1\}$ that is correlated with the state of nature $\theta$ and that the contract may be contingent on $s$. One then defines the two conditional probabilities

$$\beta_g = \text{Prob}(s = 1 \mid \theta = \theta_g) > 1/2$$

$$\beta_b = \text{Prob}(s = 1 \mid \theta = \theta_b) < 1/2$$

[…] The entrepreneur (E) and the investor (I) are assumed to be risk neutral in income and to have utility functions given, respectively, by

$$U_E(r, a) = g(r) + l(a, \theta)$$

$$U_I(r, a) = r - g(r),$$

where $l(a, \theta)$ is part of the total payoff of the entrepreneur that, although depending on the action undertaken and on the state of nature, is nonmonetary and not observable by third parties. Therefore, this term is taken as reflecting the *private benefits* for the entrepreneur.

It is also assumed that the stochastic return at $t = 2$ may take only two values: $r = 1$ or $r = 0$. As described previously, the stochastic return depends on both the state of nature $\theta$ and on the undertaken action $a$. Define $y^i_j$ as

$$y^i_j = E\big[r \mid \theta = \theta_i;\ a = a_j\big].$$

In other words, $y^i_j$ is the expected rate of return given that the state of nature is $\theta_i$ and the action undertaken is $a_j$. Under the same state of nature and action, let the private benefit to the entrepreneur be denoted by $l^i_j$. Then, for the project to be feasible from the point of view of the investor, one must have a positive net present value for the project,

$$q y^g_g + (1 - q) y^b_b > K.$$

Also, the optimality of $a_g$ and $a_b$ is assumed to be expressed as

$$y^g_g + l^g_g > y^g_b + l^g_b$$

$$y^b_b + l^b_b > y^b_g + l^b_g.$$

Finally, it is assumed that the entrepreneur is compensated with a positive monetary transfer schedule $g(r) = t(s, r)$, which is a function of the first-time-period public signal, revealing information about the state of nature and also the function of the return of the project at the end of the second period. Given that $r$ can take only the values 0 and 1, with no loss of generality, this implies that the schedule $t(s, r)$ is composed of a fixed part and a variable part, proportional to $r$:

$$t(s, r) = t_s r + t'_s \geq 0, \qquad (5.2)$$

where $t_s$ and $t'_s$ are constants. All residual returns go to the investor. Hence, if each one of the agents could choose the action to be taken maximizing his/her utilitiy, then the entrepreneur would maximize $t_s y^i_j + t'_s + l^i_j$ and the investor would maximize $(1 - t_s) y^i_j - t'_s$. The problem to be discussed within this model is the following: How does the structure presented induce the agents to settle an ex-ante agreement on who should decide which action should be taken after the state of nature is revealed? Is there room for renegotiation of the contract once the state of the world is revealed, but before the action is undertaken?

---

### 3. Restricting the schedule: $t_s \le 1$ and $t'_s = 0$
**Source:** Amaro de Matos, Ch. 5, Exercise 5.1.6 #2, p. 134 (PDF 152) · Answer in book: no (p. 266 only cites page 482 of Aghion and Bolton 1992)

2. Analyzing the case where private benefits are not comonotonic with total revenues in Section 5.1.2, attention is restricted to compensating schemes such that $t'_s = 0$ and $t_s \leq 1$.

(a) Show why $t_s$ will not be greater than 1.

(b) Show that $t'_s = 0$ is optimal compared to other situations with $t'_s > 0$.

#### Context needed to solve it

*From Amaro de Matos §5.1.1 "The Model", pp. 127–129 (PDF 145–147):*

The relationship between incomplete financial contracts and the allocation of control in a firm may be discussed within a simple analytical context, as in the paper of Aghion and Bolton (1992). This section discusses their model, where a bilateral contract is considered between an entrepreneur having no initial wealth and an investor who has the resources to invest the amount $K$ at $t = 0$. This is a model with three points in time characterizing the following dynamic setting:

At $t = 1$, the state of nature $\theta$ is revealed. This state may be either good ($\theta_g$) with probability $q$ or bad ($\theta_b$) with probability $1 - q$. Finally, at $t = 2$, the result of the investment is obtained, expressed as a rate of return $r$. After the realization of the state of nature at $t = 1$ and before the maturity of the contract at $t = 2$, an action $a$ is undertaken by one of the agents, either the investor or the entrepreneur. The decision about who takes the action is to be contracted at $t = 0$. The agent who chooses the action is said to be the one who owns the project or who retains control.

The action $a$ and the state of nature $\theta$ are determining elements of the stochastic return $r$. An action is said to be optimal if it maximizes the expected wealth conditional to a given state of nature. Let $a_g$ denote the optimal action under the state of nature $\theta_g$ and let $a_b$ denote the optimal action under the state of nature $\theta_b$.

The model follows the idea of Grossman and Hart (1986) that incomplete contracts are characterized by the fact that the state of nature is impossible or very costly to describe ex-ante and, therefore, the ex-ante contract cannot be contingent on the state $\theta$. Unlike Grossman and Hart (1986), however, it is assumed here that at $t = 1$ there is a publicly verifiable signal $s \in \{0, 1\}$ that is correlated with the state of nature $\theta$ and that the contract may be contingent on $s$. One then defines the two conditional probabilities

$$\beta_g = \text{Prob}(s = 1 \mid \theta = \theta_g) > 1/2$$

$$\beta_b = \text{Prob}(s = 1 \mid \theta = \theta_b) < 1/2$$

[…] The entrepreneur (E) and the investor (I) are assumed to be risk neutral in income and to have utility functions given, respectively, by

$$U_E(r, a) = g(r) + l(a, \theta)$$

$$U_I(r, a) = r - g(r),$$

where $l(a, \theta)$ is part of the total payoff of the entrepreneur that, although depending on the action undertaken and on the state of nature, is nonmonetary and not observable by third parties. Therefore, this term is taken as reflecting the *private benefits* for the entrepreneur.

It is also assumed that the stochastic return at $t = 2$ may take only two values: $r = 1$ or $r = 0$. As described previously, the stochastic return depends on both the state of nature $\theta$ and on the undertaken action $a$. Define $y^i_j$ as

$$y^i_j = E\big[r \mid \theta = \theta_i;\ a = a_j\big].$$

In other words, $y^i_j$ is the expected rate of return given that the state of nature is $\theta_i$ and the action undertaken is $a_j$. Under the same state of nature and action, let the private benefit to the entrepreneur be denoted by $l^i_j$. Then, for the project to be feasible from the point of view of the investor, one must have a positive net present value for the project,

$$q y^g_g + (1 - q) y^b_b > K.$$

Also, the optimality of $a_g$ and $a_b$ is assumed to be expressed as

$$y^g_g + l^g_g > y^g_b + l^g_b$$

$$y^b_b + l^b_b > y^b_g + l^b_g.$$

Finally, it is assumed that the entrepreneur is compensated with a positive monetary transfer schedule $g(r) = t(s, r)$, which is a function of the first-time-period public signal, revealing information about the state of nature and also the function of the return of the project at the end of the second period. Given that $r$ can take only the values 0 and 1, with no loss of generality, this implies that the schedule $t(s, r)$ is composed of a fixed part and a variable part, proportional to $r$:

$$t(s, r) = t_s r + t'_s \geq 0, \qquad (5.2)$$

where $t_s$ and $t'_s$ are constants. All residual returns go to the investor. Hence, if each one of the agents could choose the action to be taken maximizing his/her utilitiy, then the entrepreneur would maximize $t_s y^i_j + t'_s + l^i_j$ and the investor would maximize $(1 - t_s) y^i_j - t'_s$. The problem to be discussed within this model is the following: How does the structure presented induce the agents to settle an ex-ante agreement on who should decide which action should be taken after the state of nature is revealed? Is there room for renegotiation of the contract once the state of the world is revealed, but before the action is undertaken?

*From Amaro de Matos §5.1.2 "Entrepreneur Control", pp. 129–131 (PDF 147–149):*

In this section, the case where the entrepreneur has full control is studied. This means that the entrepreneur chooses the action $a$. The action will therefore be chosen so as to maximize the entrepreneur's reward and will be given by

$$a^E(\theta_i, s) = \arg\max_{a_j}\{t_s y^i_j + t'_s + l^i_j\},$$

for $i = g, b$ and $j = g, b$. In order to describe the nature of the different contracts that may arise in this context, we say that a contract is *efficient* if the action chosen is the optimal action for the realized state of nature. Also, we say that a contract is *feasible* if the investor expects to obtain at least as much as the amount invested, $K$.

First, consider the case where the private benefits ($l$) satisfy the inequalities $l^g_g > l^g_b$ and $l^b_b > l^b_g$. In that case, it is said that the private benefits ($l$) are comonotonic¹ with the total revenues ($y + l$). It is fairly simple to show that, in this situation, a contract with a schedule $t(s, r)$ given by a constant $t$, independent of the signal perceived and of the return obtained, is efficient. Under the assumption of comonotonic private benefits,

$$t + l^g_g > t + l^g_b$$

$$t + l^b_b > t + l^b_g,$$

thus ensuring that the revelation of a good state ($i = g$) implies $a^E = a_g$ and the revelation of a bad state ($i = b$) implies $a^E = a_b$. In other words, the optimal choice of the entrepreneur coincides with the optimal choice for the project and one may say that entrepreneur control is efficient.

In this case, for the contract also to be feasible, the constant fee schedule $t \geq 0$ must be chosen such that $q y^g_g + (1 - q) y^b_b - t = K$. One such constant always exists given the assumption $q y^g_g + (1 - q) y^b_b > K$ and it follows

**Proposition 5.1.1 (Aghion and Bolton).** *If $l^g_g > l^g_b$ and $l^b_b > l^b_g$, then entrepreneur control is always efficient and feasible.*

A different treatment is required when the assumptions of the preceding result are not satisfied. Without loss of generality, assume that in state $\theta_b$ the inequality $l^b_b < l^b_g$ holds.

Under such a condition and depending on the fee schedule designed (namely, on $t_s$), the action chosen by the entrepreneur in certain states may not be the one that maximizes the value of the project. Therefore, there is room for renegotiation of the contract, in order to guarantee that there are no ex-post inefficiencies. It is also clear that all the gains from renegotiation revert to the entrepreneur.

Since the issue of renegotiating or not depends on the design of the fee schedule, one first looks for sufficient conditions that guarantee the absence of renegotiation and feasibility of the contract. In this case one would like the contract to induce the entrepreneur to choose action $a_b$ in state $\theta_b$. In other words, the fee schedule and the private benefits to the entrepreneur should relate as

$$t_s y^b_b + l^b_b \geq t_s y^b_g + l^b_g$$

or $t_s \geq (l^b_g - l^b_b)/(y^b_b - y^b_g)$. Let this lower bound be denoted by

$$\hat t \equiv \frac{l^b_g - l^b_b}{y^b_b - y^b_g}.$$

For the contract with $t_s = \hat t$ to be feasible, then it is required that the expected payoff to the investor be greater than $K$ or, denoting by $\pi_1$ the expected payoff,

$$\pi_1 \equiv q(1 - \hat t) y^g_g + (1 - q)(1 - \hat t) y^b_b \geq K.$$

This case is feasible only if $K$ is low enough as compared to the expected payoff (that is what the preceding condition means) and/or the fee schedule is high enough (that is the meaning of $t_s \geq \hat t$), transferring to the entrepreneur a relatively high part of the monetary proceedings of the project.

Consider now the case where $t_s < \hat t$ for $s = 0, 1$. In order to maximize the ex-ante expected payoff, the investor will only accept a contract with $t_s = 0$ whatever signal is observed. The schedule $t(r, s)$ in this contract becomes a simple fixed fee. This fact, together with the assumption that $l^b_b < l^b_g$, implies that the entrepreneur will always choose $a_g$, independently of the state of nature. Then, the ex-ante expected return to the investor is given by

$$\pi_2 = q y^g_g + (1 - q) y^b_g.$$

For the contract to be feasible, one requires that $\pi_2 \geq K$. In this situation, and given that $y^b_b > y^b_g$, there is an incentive to renegotiate. The investor is willing to pay up to $q y^g_g + (1 - q) y^b_b - \pi_2$ for the entrepreneur to choose action $a_b$ in state $\theta_b$. It turns out that this is an interesting offer to the entrepreneur who in this way increases its expected payoff. All the bargaining power being on the side of the entrepreneur, the ex-ante expected payoff to the investor remains $\pi_2$ after the renegotiation.

Finally, consider the case where the investor's expected payoff is maximized for an optimal schedule such that $t_s = \hat t$ for $s = 0$ and $t_s = 0$ for $s = 1$. Thus, if $s = 1$ and the state of nature is $\theta_b$, the entrepreneur will be induced to choose the action $a_g$. It is then in the best interest of the investor to renegotiate the contract in order to invert the entrepreneur's choice. Thus, the ex-ante expected profit to the investor is

$$\pi_3 = q\big[\beta_g y^g_g + (1 - \beta_g) y^g_g (1 - \hat t)\big] + (1 - q)\big[\beta_b y^b_g + (1 - \beta_b) y^b_b (1 - \hat t)\big]$$

and for the contract to be feasible, one requires that $\pi_3 \geq K$. These three results are summarized in the following:

**Proposition 5.1.2 (Aghion and Bolton).** *Entrepreneur control is efficient and feasible if and only if $\max(\pi_1, \pi_2, \pi_3) \geq K$.*

Thus, for high values of $K$, entrepreneur control is not feasible.

*From Amaro de Matos, Notes, Chapter Five, note 1, p. 281 (PDF 299):*

1. Take $\gamma$ and $\delta$ as the expected values conditioned on $\theta$ and $a$ of two random variables. If $\gamma^g_g > \gamma^g_b$ and $\gamma^b_b > \gamma^b_g$ then $\delta$ is said to be comonotonic with $\gamma$ if $\delta^g_g > \delta^g_b$ and $\delta^b_b > \delta^b_g$.

---

## Tier 2 — Exam level

### 4. Investor control with comonotonic monetary returns
**Source:** Amaro de Matos, Ch. 5, Exercise 5.1.6 #5, p. 134 (PDF 152) · Answer in book: no (p. 267 only cites page 483 of Aghion and Bolton 1992)

5. Prove Proposition 5.1.3.

#### Context needed to solve it

*From Amaro de Matos §5.1.1 "The Model", pp. 127–129 (PDF 145–147):*

The relationship between incomplete financial contracts and the allocation of control in a firm may be discussed within a simple analytical context, as in the paper of Aghion and Bolton (1992). This section discusses their model, where a bilateral contract is considered between an entrepreneur having no initial wealth and an investor who has the resources to invest the amount $K$ at $t = 0$. This is a model with three points in time characterizing the following dynamic setting:

At $t = 1$, the state of nature $\theta$ is revealed. This state may be either good ($\theta_g$) with probability $q$ or bad ($\theta_b$) with probability $1 - q$. Finally, at $t = 2$, the result of the investment is obtained, expressed as a rate of return $r$. After the realization of the state of nature at $t = 1$ and before the maturity of the contract at $t = 2$, an action $a$ is undertaken by one of the agents, either the investor or the entrepreneur. The decision about who takes the action is to be contracted at $t = 0$. The agent who chooses the action is said to be the one who owns the project or who retains control.

The action $a$ and the state of nature $\theta$ are determining elements of the stochastic return $r$. An action is said to be optimal if it maximizes the expected wealth conditional to a given state of nature. Let $a_g$ denote the optimal action under the state of nature $\theta_g$ and let $a_b$ denote the optimal action under the state of nature $\theta_b$.

The model follows the idea of Grossman and Hart (1986) that incomplete contracts are characterized by the fact that the state of nature is impossible or very costly to describe ex-ante and, therefore, the ex-ante contract cannot be contingent on the state $\theta$. Unlike Grossman and Hart (1986), however, it is assumed here that at $t = 1$ there is a publicly verifiable signal $s \in \{0, 1\}$ that is correlated with the state of nature $\theta$ and that the contract may be contingent on $s$. One then defines the two conditional probabilities

$$\beta_g = \text{Prob}(s = 1 \mid \theta = \theta_g) > 1/2$$

$$\beta_b = \text{Prob}(s = 1 \mid \theta = \theta_b) < 1/2$$

[…] The entrepreneur (E) and the investor (I) are assumed to be risk neutral in income and to have utility functions given, respectively, by

$$U_E(r, a) = g(r) + l(a, \theta)$$

$$U_I(r, a) = r - g(r),$$

where $l(a, \theta)$ is part of the total payoff of the entrepreneur that, although depending on the action undertaken and on the state of nature, is nonmonetary and not observable by third parties. Therefore, this term is taken as reflecting the *private benefits* for the entrepreneur.

It is also assumed that the stochastic return at $t = 2$ may take only two values: $r = 1$ or $r = 0$. As described previously, the stochastic return depends on both the state of nature $\theta$ and on the undertaken action $a$. Define $y^i_j$ as

$$y^i_j = E\big[r \mid \theta = \theta_i;\ a = a_j\big].$$

In other words, $y^i_j$ is the expected rate of return given that the state of nature is $\theta_i$ and the action undertaken is $a_j$. Under the same state of nature and action, let the private benefit to the entrepreneur be denoted by $l^i_j$. Then, for the project to be feasible from the point of view of the investor, one must have a positive net present value for the project,

$$q y^g_g + (1 - q) y^b_b > K.$$

Also, the optimality of $a_g$ and $a_b$ is assumed to be expressed as

$$y^g_g + l^g_g > y^g_b + l^g_b$$

$$y^b_b + l^b_b > y^b_g + l^b_g.$$

Finally, it is assumed that the entrepreneur is compensated with a positive monetary transfer schedule $g(r) = t(s, r)$, which is a function of the first-time-period public signal, revealing information about the state of nature and also the function of the return of the project at the end of the second period. Given that $r$ can take only the values 0 and 1, with no loss of generality, this implies that the schedule $t(s, r)$ is composed of a fixed part and a variable part, proportional to $r$:

$$t(s, r) = t_s r + t'_s \geq 0, \qquad (5.2)$$

where $t_s$ and $t'_s$ are constants. All residual returns go to the investor. Hence, if each one of the agents could choose the action to be taken maximizing his/her utilitiy, then the entrepreneur would maximize $t_s y^i_j + t'_s + l^i_j$ and the investor would maximize $(1 - t_s) y^i_j - t'_s$. The problem to be discussed within this model is the following: How does the structure presented induce the agents to settle an ex-ante agreement on who should decide which action should be taken after the state of nature is revealed? Is there room for renegotiation of the contract once the state of the world is revealed, but before the action is undertaken?

*From Amaro de Matos §5.1.3 "Investor Control", pp. 131–132 (PDF 149–150):*

This section analyses the extreme opposite of entrepreneur control. Here, the investor is assumed to be the one who decides on the action $a$, and every possible opportunistic behavior of the entrepreneur is avoided.

Similarly to what occurred in the previous section, when the action chosen by the investor is not the first-best, there is room for renegotiation. However, and unlike what happened before, if the entrepreneur is supposed to compensate the investor under the renegotiation, wealth constraints may not allow the renegotiation to take place.

An analogy with the previous section, however, should make it clear that if monetary benefits are comonotonic with total revenues, then the first-best choice can be achieved under investor control.

In fact, with the proportional schedule $t(s, r) = \bar t r$, the investor chooses the optimal action $a_i$ in state $\theta_i$. To see this, notice that the expected profit for the investor choosing action $a_j$ in state $\theta_i$ is simply $\pi^i(a_j) = (1 - \bar t) y^i_j$. Then, given the comonotonic property that makes $y^g_g > y^g_b$ and $y^b_b > y^b_g$, it follows that $\pi^i(a_j)$ is maximized when $i = j$. Therefore, the following result holds:

**Proposition 5.1.3 (Aghion and Bolton).** *If $y^g_g > y^g_b$ and $y^b_b > y^b_g$, then investor control is always efficient and feasible.*

If, however, monetary returns are not comonotonic with total returns, a renegotiation of the parameters at time $t = 1$ may allow for the first-best solution, but it requires a lower value of $\bar t$ for the entrepreneur.

Taking, without loss of generality, the case $y^g_g < y^g_b$, and assuming $t_s \leq 1$ and $t'_s = 0$,² it follows that the investor will not choose $a_g$ in state $\theta_g$ since

$$(1 - t_s) y^g_g < (1 - t_s) y^g_b.$$

In order for the investor to make a different choice of action at date $t = 1$, it is necessary to have a renegotiation at that point in time that redefines the value of $t_s$ in the fee schedule. Denoting this new value by $\hat t_s$, it must satisfy

$$(1 - \hat t_s) y^g_g \geq (1 - t_s) y^g_b$$

or

$$\hat t_s \leq 1 - (1 - t_s)\frac{y^g_b}{y^g_g}.$$

Clearly, it follows from this solution that either a large ratio $y^g_b / y^g_g$ or a small $t_s$ are sufficient conditions to get a negative $\hat t_s$, thus making a successful renegotiation impossible. This result may be condensed in the following:

**Proposition 5.1.4 (Aghion and Bolton).** *When monetary returns are not comonotonic with total returns, investor control is always efficient and feasible if and only if $\pi_4 = [q y^g_b + (1 - q) y^b_b](y^g_g / y^g_b) \geq K$.*

Here, $\pi_4$ denotes the expected payoff for the investor under renegotiation. The proof of this proposition is left as an exercise.

*From Amaro de Matos, Notes, Chapter Five, notes 1–2, p. 281 (PDF 299):*

1. Take $\gamma$ and $\delta$ as the expected values conditioned on $\theta$ and $a$ of two random variables. If $\gamma^g_g > \gamma^g_b$ and $\gamma^b_b > \gamma^b_g$ then $\delta$ is said to be comonotonic with $\gamma$ if $\delta^g_g > \delta^g_b$ and $\delta^b_b > \delta^b_g$.

2. The results generated are without loss of generality. See Aghion and Bolton (1992).

---

### 5. The investor's payoffs $\pi_1$ to $\pi_4$
**Source:** Amaro de Matos, Ch. 5, Exercise 5.1.6 #4, p. 134 (PDF 152) · Answer in book: yes, pp. 266–267

4. Show that the expressions for $\pi_1, \pi_2, \pi_3$, and $\pi_4$ are those given in the text.

#### Context needed to solve it

*From Amaro de Matos §5.1.1 "The Model", pp. 127–129 (PDF 145–147):*

The relationship between incomplete financial contracts and the allocation of control in a firm may be discussed within a simple analytical context, as in the paper of Aghion and Bolton (1992). This section discusses their model, where a bilateral contract is considered between an entrepreneur having no initial wealth and an investor who has the resources to invest the amount $K$ at $t = 0$. This is a model with three points in time characterizing the following dynamic setting:

At $t = 1$, the state of nature $\theta$ is revealed. This state may be either good ($\theta_g$) with probability $q$ or bad ($\theta_b$) with probability $1 - q$. Finally, at $t = 2$, the result of the investment is obtained, expressed as a rate of return $r$. After the realization of the state of nature at $t = 1$ and before the maturity of the contract at $t = 2$, an action $a$ is undertaken by one of the agents, either the investor or the entrepreneur. The decision about who takes the action is to be contracted at $t = 0$. The agent who chooses the action is said to be the one who owns the project or who retains control.

The action $a$ and the state of nature $\theta$ are determining elements of the stochastic return $r$. An action is said to be optimal if it maximizes the expected wealth conditional to a given state of nature. Let $a_g$ denote the optimal action under the state of nature $\theta_g$ and let $a_b$ denote the optimal action under the state of nature $\theta_b$.

The model follows the idea of Grossman and Hart (1986) that incomplete contracts are characterized by the fact that the state of nature is impossible or very costly to describe ex-ante and, therefore, the ex-ante contract cannot be contingent on the state $\theta$. Unlike Grossman and Hart (1986), however, it is assumed here that at $t = 1$ there is a publicly verifiable signal $s \in \{0, 1\}$ that is correlated with the state of nature $\theta$ and that the contract may be contingent on $s$. One then defines the two conditional probabilities

$$\beta_g = \text{Prob}(s = 1 \mid \theta = \theta_g) > 1/2$$

$$\beta_b = \text{Prob}(s = 1 \mid \theta = \theta_b) < 1/2$$

[…] The entrepreneur (E) and the investor (I) are assumed to be risk neutral in income and to have utility functions given, respectively, by

$$U_E(r, a) = g(r) + l(a, \theta)$$

$$U_I(r, a) = r - g(r),$$

where $l(a, \theta)$ is part of the total payoff of the entrepreneur that, although depending on the action undertaken and on the state of nature, is nonmonetary and not observable by third parties. Therefore, this term is taken as reflecting the *private benefits* for the entrepreneur.

It is also assumed that the stochastic return at $t = 2$ may take only two values: $r = 1$ or $r = 0$. As described previously, the stochastic return depends on both the state of nature $\theta$ and on the undertaken action $a$. Define $y^i_j$ as

$$y^i_j = E\big[r \mid \theta = \theta_i;\ a = a_j\big].$$

In other words, $y^i_j$ is the expected rate of return given that the state of nature is $\theta_i$ and the action undertaken is $a_j$. Under the same state of nature and action, let the private benefit to the entrepreneur be denoted by $l^i_j$. Then, for the project to be feasible from the point of view of the investor, one must have a positive net present value for the project,

$$q y^g_g + (1 - q) y^b_b > K.$$

Also, the optimality of $a_g$ and $a_b$ is assumed to be expressed as

$$y^g_g + l^g_g > y^g_b + l^g_b$$

$$y^b_b + l^b_b > y^b_g + l^b_g.$$

Finally, it is assumed that the entrepreneur is compensated with a positive monetary transfer schedule $g(r) = t(s, r)$, which is a function of the first-time-period public signal, revealing information about the state of nature and also the function of the return of the project at the end of the second period. Given that $r$ can take only the values 0 and 1, with no loss of generality, this implies that the schedule $t(s, r)$ is composed of a fixed part and a variable part, proportional to $r$:

$$t(s, r) = t_s r + t'_s \geq 0, \qquad (5.2)$$

where $t_s$ and $t'_s$ are constants. All residual returns go to the investor. Hence, if each one of the agents could choose the action to be taken maximizing his/her utilitiy, then the entrepreneur would maximize $t_s y^i_j + t'_s + l^i_j$ and the investor would maximize $(1 - t_s) y^i_j - t'_s$. The problem to be discussed within this model is the following: How does the structure presented induce the agents to settle an ex-ante agreement on who should decide which action should be taken after the state of nature is revealed? Is there room for renegotiation of the contract once the state of the world is revealed, but before the action is undertaken?

*From Amaro de Matos §5.1.2 "Entrepreneur Control", pp. 129–131 (PDF 147–149):*

In this section, the case where the entrepreneur has full control is studied. This means that the entrepreneur chooses the action $a$. The action will therefore be chosen so as to maximize the entrepreneur's reward and will be given by

$$a^E(\theta_i, s) = \arg\max_{a_j}\{t_s y^i_j + t'_s + l^i_j\},$$

for $i = g, b$ and $j = g, b$. In order to describe the nature of the different contracts that may arise in this context, we say that a contract is *efficient* if the action chosen is the optimal action for the realized state of nature. Also, we say that a contract is *feasible* if the investor expects to obtain at least as much as the amount invested, $K$.

First, consider the case where the private benefits ($l$) satisfy the inequalities $l^g_g > l^g_b$ and $l^b_b > l^b_g$. In that case, it is said that the private benefits ($l$) are comonotonic¹ with the total revenues ($y + l$). It is fairly simple to show that, in this situation, a contract with a schedule $t(s, r)$ given by a constant $t$, independent of the signal perceived and of the return obtained, is efficient. Under the assumption of comonotonic private benefits,

$$t + l^g_g > t + l^g_b$$

$$t + l^b_b > t + l^b_g,$$

thus ensuring that the revelation of a good state ($i = g$) implies $a^E = a_g$ and the revelation of a bad state ($i = b$) implies $a^E = a_b$. In other words, the optimal choice of the entrepreneur coincides with the optimal choice for the project and one may say that entrepreneur control is efficient.

In this case, for the contract also to be feasible, the constant fee schedule $t \geq 0$ must be chosen such that $q y^g_g + (1 - q) y^b_b - t = K$. One such constant always exists given the assumption $q y^g_g + (1 - q) y^b_b > K$ and it follows

**Proposition 5.1.1 (Aghion and Bolton).** *If $l^g_g > l^g_b$ and $l^b_b > l^b_g$, then entrepreneur control is always efficient and feasible.*

A different treatment is required when the assumptions of the preceding result are not satisfied. Without loss of generality, assume that in state $\theta_b$ the inequality $l^b_b < l^b_g$ holds.

Under such a condition and depending on the fee schedule designed (namely, on $t_s$), the action chosen by the entrepreneur in certain states may not be the one that maximizes the value of the project. Therefore, there is room for renegotiation of the contract, in order to guarantee that there are no ex-post inefficiencies. It is also clear that all the gains from renegotiation revert to the entrepreneur.

Since the issue of renegotiating or not depends on the design of the fee schedule, one first looks for sufficient conditions that guarantee the absence of renegotiation and feasibility of the contract. In this case one would like the contract to induce the entrepreneur to choose action $a_b$ in state $\theta_b$. In other words, the fee schedule and the private benefits to the entrepreneur should relate as

$$t_s y^b_b + l^b_b \geq t_s y^b_g + l^b_g$$

or $t_s \geq (l^b_g - l^b_b)/(y^b_b - y^b_g)$. Let this lower bound be denoted by

$$\hat t \equiv \frac{l^b_g - l^b_b}{y^b_b - y^b_g}.$$

For the contract with $t_s = \hat t$ to be feasible, then it is required that the expected payoff to the investor be greater than $K$ or, denoting by $\pi_1$ the expected payoff,

$$\pi_1 \equiv q(1 - \hat t) y^g_g + (1 - q)(1 - \hat t) y^b_b \geq K.$$

This case is feasible only if $K$ is low enough as compared to the expected payoff (that is what the preceding condition means) and/or the fee schedule is high enough (that is the meaning of $t_s \geq \hat t$), transferring to the entrepreneur a relatively high part of the monetary proceedings of the project.

Consider now the case where $t_s < \hat t$ for $s = 0, 1$. In order to maximize the ex-ante expected payoff, the investor will only accept a contract with $t_s = 0$ whatever signal is observed. The schedule $t(r, s)$ in this contract becomes a simple fixed fee. This fact, together with the assumption that $l^b_b < l^b_g$, implies that the entrepreneur will always choose $a_g$, independently of the state of nature. Then, the ex-ante expected return to the investor is given by

$$\pi_2 = q y^g_g + (1 - q) y^b_g.$$

For the contract to be feasible, one requires that $\pi_2 \geq K$. In this situation, and given that $y^b_b > y^b_g$, there is an incentive to renegotiate. The investor is willing to pay up to $q y^g_g + (1 - q) y^b_b - \pi_2$ for the entrepreneur to choose action $a_b$ in state $\theta_b$. It turns out that this is an interesting offer to the entrepreneur who in this way increases its expected payoff. All the bargaining power being on the side of the entrepreneur, the ex-ante expected payoff to the investor remains $\pi_2$ after the renegotiation.

Finally, consider the case where the investor's expected payoff is maximized for an optimal schedule such that $t_s = \hat t$ for $s = 0$ and $t_s = 0$ for $s = 1$. Thus, if $s = 1$ and the state of nature is $\theta_b$, the entrepreneur will be induced to choose the action $a_g$. It is then in the best interest of the investor to renegotiate the contract in order to invert the entrepreneur's choice. Thus, the ex-ante expected profit to the investor is

$$\pi_3 = q\big[\beta_g y^g_g + (1 - \beta_g) y^g_g (1 - \hat t)\big] + (1 - q)\big[\beta_b y^b_g + (1 - \beta_b) y^b_b (1 - \hat t)\big]$$

and for the contract to be feasible, one requires that $\pi_3 \geq K$. These three results are summarized in the following:

**Proposition 5.1.2 (Aghion and Bolton).** *Entrepreneur control is efficient and feasible if and only if $\max(\pi_1, \pi_2, \pi_3) \geq K$.*

Thus, for high values of $K$, entrepreneur control is not feasible.

*From Amaro de Matos, Notes, Chapter Five, note 1, p. 281 (PDF 299):*

1. Take $\gamma$ and $\delta$ as the expected values conditioned on $\theta$ and $a$ of two random variables. If $\gamma^g_g > \gamma^g_b$ and $\gamma^b_b > \gamma^b_g$ then $\delta$ is said to be comonotonic with $\gamma$ if $\delta^g_g > \delta^g_b$ and $\delta^b_b > \delta^b_g$.

*From Amaro de Matos §5.1.3 "Investor Control", pp. 131–132 (PDF 149–150):*

This section analyses the extreme opposite of entrepreneur control. Here, the investor is assumed to be the one who decides on the action $a$, and every possible opportunistic behavior of the entrepreneur is avoided.

Similarly to what occurred in the previous section, when the action chosen by the investor is not the first-best, there is room for renegotiation. However, and unlike what happened before, if the entrepreneur is supposed to compensate the investor under the renegotiation, wealth constraints may not allow the renegotiation to take place.

An analogy with the previous section, however, should make it clear that if monetary benefits are comonotonic with total revenues, then the first-best choice can be achieved under investor control.

In fact, with the proportional schedule $t(s, r) = \bar t r$, the investor chooses the optimal action $a_i$ in state $\theta_i$. To see this, notice that the expected profit for the investor choosing action $a_j$ in state $\theta_i$ is simply $\pi^i(a_j) = (1 - \bar t) y^i_j$. Then, given the comonotonic property that makes $y^g_g > y^g_b$ and $y^b_b > y^b_g$, it follows that $\pi^i(a_j)$ is maximized when $i = j$. Therefore, the following result holds:

**Proposition 5.1.3 (Aghion and Bolton).** *If $y^g_g > y^g_b$ and $y^b_b > y^b_g$, then investor control is always efficient and feasible.*

If, however, monetary returns are not comonotonic with total returns, a renegotiation of the parameters at time $t = 1$ may allow for the first-best solution, but it requires a lower value of $\bar t$ for the entrepreneur.

Taking, without loss of generality, the case $y^g_g < y^g_b$, and assuming $t_s \leq 1$ and $t'_s = 0$,² it follows that the investor will not choose $a_g$ in state $\theta_g$ since

$$(1 - t_s) y^g_g < (1 - t_s) y^g_b.$$

In order for the investor to make a different choice of action at date $t = 1$, it is necessary to have a renegotiation at that point in time that redefines the value of $t_s$ in the fee schedule. Denoting this new value by $\hat t_s$, it must satisfy

$$(1 - \hat t_s) y^g_g \geq (1 - t_s) y^g_b$$

or

$$\hat t_s \leq 1 - (1 - t_s)\frac{y^g_b}{y^g_g}.$$

Clearly, it follows from this solution that either a large ratio $y^g_b / y^g_g$ or a small $t_s$ are sufficient conditions to get a negative $\hat t_s$, thus making a successful renegotiation impossible. This result may be condensed in the following:

**Proposition 5.1.4 (Aghion and Bolton).** *When monetary returns are not comonotonic with total returns, investor control is always efficient and feasible if and only if $\pi_4 = [q y^g_b + (1 - q) y^b_b](y^g_g / y^g_b) \geq K$.*

Here, $\pi_4$ denotes the expected payoff for the investor under renegotiation. The proof of this proposition is left as an exercise.

*From Amaro de Matos, Notes, Chapter Five, notes 1–2, p. 281 (PDF 299):*

1. Take $\gamma$ and $\delta$ as the expected values conditioned on $\theta$ and $a$ of two random variables. If $\gamma^g_g > \gamma^g_b$ and $\gamma^b_b > \gamma^b_g$ then $\delta$ is said to be comonotonic with $\gamma$ if $\delta^g_g > \delta^g_b$ and $\delta^b_b > \delta^b_g$.

2. The results generated are without loss of generality. See Aghion and Bolton (1992).

---

### 6. Investor control and renegotiation without wealth
**Source:** Amaro de Matos, Ch. 5, Exercise 5.1.6 #6, p. 134 (PDF 152) · Answer in book: no (p. 267 only cites page 484 of Aghion and Bolton 1992)

6. Prove Proposition 5.1.4.

#### Context needed to solve it

*From Amaro de Matos §5.1.1 "The Model", pp. 127–129 (PDF 145–147):*

The relationship between incomplete financial contracts and the allocation of control in a firm may be discussed within a simple analytical context, as in the paper of Aghion and Bolton (1992). This section discusses their model, where a bilateral contract is considered between an entrepreneur having no initial wealth and an investor who has the resources to invest the amount $K$ at $t = 0$. This is a model with three points in time characterizing the following dynamic setting:

At $t = 1$, the state of nature $\theta$ is revealed. This state may be either good ($\theta_g$) with probability $q$ or bad ($\theta_b$) with probability $1 - q$. Finally, at $t = 2$, the result of the investment is obtained, expressed as a rate of return $r$. After the realization of the state of nature at $t = 1$ and before the maturity of the contract at $t = 2$, an action $a$ is undertaken by one of the agents, either the investor or the entrepreneur. The decision about who takes the action is to be contracted at $t = 0$. The agent who chooses the action is said to be the one who owns the project or who retains control.

The action $a$ and the state of nature $\theta$ are determining elements of the stochastic return $r$. An action is said to be optimal if it maximizes the expected wealth conditional to a given state of nature. Let $a_g$ denote the optimal action under the state of nature $\theta_g$ and let $a_b$ denote the optimal action under the state of nature $\theta_b$.

The model follows the idea of Grossman and Hart (1986) that incomplete contracts are characterized by the fact that the state of nature is impossible or very costly to describe ex-ante and, therefore, the ex-ante contract cannot be contingent on the state $\theta$. Unlike Grossman and Hart (1986), however, it is assumed here that at $t = 1$ there is a publicly verifiable signal $s \in \{0, 1\}$ that is correlated with the state of nature $\theta$ and that the contract may be contingent on $s$. One then defines the two conditional probabilities

$$\beta_g = \text{Prob}(s = 1 \mid \theta = \theta_g) > 1/2$$

$$\beta_b = \text{Prob}(s = 1 \mid \theta = \theta_b) < 1/2$$

[…] The entrepreneur (E) and the investor (I) are assumed to be risk neutral in income and to have utility functions given, respectively, by

$$U_E(r, a) = g(r) + l(a, \theta)$$

$$U_I(r, a) = r - g(r),$$

where $l(a, \theta)$ is part of the total payoff of the entrepreneur that, although depending on the action undertaken and on the state of nature, is nonmonetary and not observable by third parties. Therefore, this term is taken as reflecting the *private benefits* for the entrepreneur.

It is also assumed that the stochastic return at $t = 2$ may take only two values: $r = 1$ or $r = 0$. As described previously, the stochastic return depends on both the state of nature $\theta$ and on the undertaken action $a$. Define $y^i_j$ as

$$y^i_j = E\big[r \mid \theta = \theta_i;\ a = a_j\big].$$

In other words, $y^i_j$ is the expected rate of return given that the state of nature is $\theta_i$ and the action undertaken is $a_j$. Under the same state of nature and action, let the private benefit to the entrepreneur be denoted by $l^i_j$. Then, for the project to be feasible from the point of view of the investor, one must have a positive net present value for the project,

$$q y^g_g + (1 - q) y^b_b > K.$$

Also, the optimality of $a_g$ and $a_b$ is assumed to be expressed as

$$y^g_g + l^g_g > y^g_b + l^g_b$$

$$y^b_b + l^b_b > y^b_g + l^b_g.$$

Finally, it is assumed that the entrepreneur is compensated with a positive monetary transfer schedule $g(r) = t(s, r)$, which is a function of the first-time-period public signal, revealing information about the state of nature and also the function of the return of the project at the end of the second period. Given that $r$ can take only the values 0 and 1, with no loss of generality, this implies that the schedule $t(s, r)$ is composed of a fixed part and a variable part, proportional to $r$:

$$t(s, r) = t_s r + t'_s \geq 0, \qquad (5.2)$$

where $t_s$ and $t'_s$ are constants. All residual returns go to the investor. Hence, if each one of the agents could choose the action to be taken maximizing his/her utilitiy, then the entrepreneur would maximize $t_s y^i_j + t'_s + l^i_j$ and the investor would maximize $(1 - t_s) y^i_j - t'_s$. The problem to be discussed within this model is the following: How does the structure presented induce the agents to settle an ex-ante agreement on who should decide which action should be taken after the state of nature is revealed? Is there room for renegotiation of the contract once the state of the world is revealed, but before the action is undertaken?

*From Amaro de Matos §5.1.3 "Investor Control", pp. 131–132 (PDF 149–150):*

This section analyses the extreme opposite of entrepreneur control. Here, the investor is assumed to be the one who decides on the action $a$, and every possible opportunistic behavior of the entrepreneur is avoided.

Similarly to what occurred in the previous section, when the action chosen by the investor is not the first-best, there is room for renegotiation. However, and unlike what happened before, if the entrepreneur is supposed to compensate the investor under the renegotiation, wealth constraints may not allow the renegotiation to take place.

An analogy with the previous section, however, should make it clear that if monetary benefits are comonotonic with total revenues, then the first-best choice can be achieved under investor control.

In fact, with the proportional schedule $t(s, r) = \bar t r$, the investor chooses the optimal action $a_i$ in state $\theta_i$. To see this, notice that the expected profit for the investor choosing action $a_j$ in state $\theta_i$ is simply $\pi^i(a_j) = (1 - \bar t) y^i_j$. Then, given the comonotonic property that makes $y^g_g > y^g_b$ and $y^b_b > y^b_g$, it follows that $\pi^i(a_j)$ is maximized when $i = j$. Therefore, the following result holds:

**Proposition 5.1.3 (Aghion and Bolton).** *If $y^g_g > y^g_b$ and $y^b_b > y^b_g$, then investor control is always efficient and feasible.*

If, however, monetary returns are not comonotonic with total returns, a renegotiation of the parameters at time $t = 1$ may allow for the first-best solution, but it requires a lower value of $\bar t$ for the entrepreneur.

Taking, without loss of generality, the case $y^g_g < y^g_b$, and assuming $t_s \leq 1$ and $t'_s = 0$,² it follows that the investor will not choose $a_g$ in state $\theta_g$ since

$$(1 - t_s) y^g_g < (1 - t_s) y^g_b.$$

In order for the investor to make a different choice of action at date $t = 1$, it is necessary to have a renegotiation at that point in time that redefines the value of $t_s$ in the fee schedule. Denoting this new value by $\hat t_s$, it must satisfy

$$(1 - \hat t_s) y^g_g \geq (1 - t_s) y^g_b$$

or

$$\hat t_s \leq 1 - (1 - t_s)\frac{y^g_b}{y^g_g}.$$

Clearly, it follows from this solution that either a large ratio $y^g_b / y^g_g$ or a small $t_s$ are sufficient conditions to get a negative $\hat t_s$, thus making a successful renegotiation impossible. This result may be condensed in the following:

**Proposition 5.1.4 (Aghion and Bolton).** *When monetary returns are not comonotonic with total returns, investor control is always efficient and feasible if and only if $\pi_4 = [q y^g_b + (1 - q) y^b_b](y^g_g / y^g_b) \geq K$.*

Here, $\pi_4$ denotes the expected payoff for the investor under renegotiation. The proof of this proposition is left as an exercise.

*From Amaro de Matos, Notes, Chapter Five, notes 1–2, p. 281 (PDF 299):*

1. Take $\gamma$ and $\delta$ as the expected values conditioned on $\theta$ and $a$ of two random variables. If $\gamma^g_g > \gamma^g_b$ and $\gamma^b_b > \gamma^b_g$ then $\delta$ is said to be comonotonic with $\gamma$ if $\delta^g_g > \delta^g_b$ and $\delta^b_b > \delta^b_g$.

2. The results generated are without loss of generality. See Aghion and Bolton (1992).

---

### 7. Security design as a disciplining device
**Source:** Tirole, Ch. 10, Exercise 10.1, p. 418 (PDF 431) · Answer in book: yes, pp. 610–611

**Exercise 10.1 (security design as a disciplining device).** Go through the analysis in Section 10.4.2 more formally. The date-1 income is $r$ with probability $p^1_H$ (if the entrepreneur exerts a high effort at date 1) or $p^1_L$ (if the entrepreneur exerts a low effort at date 1), and 0 otherwise. The entrepreneur enjoys date-1 private benefit $B_0$ when shirking and 0 otherwise. Let $R^*_b$ be defined by

$$I - A - p^1_H r - (1 - p^1_H)L = p^1_H\big[p_H(R - R^*_b)\big],$$

and assume that

$$R^*_b \geqslant \frac{B}{\Delta p},$$

$$p_H(R - R^*_b) > L,$$

and

$$(p^1_H - p^1_L)\big[p_H R^*_b\big] \geqslant B_0.$$

(i) Interpret those conditions.

(ii) Describe an optimal incentive scheme and security design.

(iii) Suppose that $R^*_b = B/\Delta p$. Argue that a short-term bonus (a payment in the case of date-1 profit $r$) is suboptimal. Argue more generally that there is no benefit in having such a payment.

#### Context needed to solve it

*From Tirole §10.4.2 "Security Design as a Disciplining Device", pp. 406–408 (PDF 419–421):*

[…] Let us consider debtholders. The fact that they do not benefit from the upside makes them conservative, inclined to liquidate assets, downsize, encourage routine management, and more generally interfere to make the firm's return safer. Debtholder control is feared by managers and should arise when the firm's performance is poor. In contrast, equityholders, who are compensated on the upside, are somewhat less likely than debtholders to interfere with management (although they still have substantial conflicts of interest with management) and should receive control in good times.

To illustrate the carrot-and-stick idea, let us enrich the basic model of Chapter 3 by adding an intermediate date and performance, and a decision over whether to "continue" or "interfere" in the firm's management after this intermediate performance is observed. The timing is summarized in Figure 10.7, where the new building block relative to the standard model is in bold characters.

Figure 10.7 "Multiple securities as a disciplining device" (timeline, left to right; p. 407, PDF 420)

| Financing stage | **First effort** | **Intermediate profit $r$** | **Decision** | Moral-hazard stage | Outcome stage |
|---|---|---|---|---|---|
| Project costs $I$. Entrepreneur has equity $A < I$; borrows $I - A$. | (date-1 effort) | (observed) | **Interference**: firm value $L$, no rent for entrepreneur; or continuation → | Choice of probability of success: $p = p_H$ (no private benefit) or $p_L$ (private benefit $B$). | Verifiable profit: $R$ with probability $p$, 0 with probability $1 - p$. |

After the financing stage ("date 0"), the entrepreneur exerts a first effort, that (possibly stochastically) determines a "date-1" or intermediate performance. This performance (short-term profit/EBIT, functionality test, drug approval, etc.) is verifiable. […]

A decision must then be made as to whether to let the entrepreneur "continue" with her selected course of action or to "interfere." In the case of continuation, the "date-2" operations are as in the basic model. The entrepreneur is subject to moral hazard and must therefore be given a minimum share of the final cake $R$ in the case of eventual success. In the case of interference, the investors can recoup a value $L$ and the entrepreneur receives no rent or, more generally, a lower rent than under continuation.

To make things interesting, let us assume that what constitutes "continuation" and "interference" cannot be contracted upon at the financing stage. […] The inability to describe precisely the decision ex ante will, as in previous sections, lead to an allocation of control rights. Ruling out entrepreneur control, say because it would lead to a shortage of pledgeable income, we focus on the allocation of control to different classes of investors. […]

Returning to our model, let us assume that

$$p_H\left(R - \frac{B}{\Delta p}\right) > L.$$

That is, when the entrepreneur is held to her incompressible share, $R_b = B/\Delta p$, interference reduces the income that can be pledged to the investors (it is "inefficient" even from the point of view of pledgeable income).

The reason why the decision in general is part of the incentives package is again the scarcity of pledgeable income. Paying the entrepreneur a bonus for a high intermediate profit $r_H$ over and above her "quasi-rent" (her expected share in the final profit) under continuation reduces the pledgeable income. Offering the entrepreneur the prospect of this continuation quasi-rent, $p_H R_b$ (where, as earlier, $R_b \geqslant B/\Delta p$ is the entrepreneur's reward in the case of final success), for a high first-period profit and of interference for a low first-period $r_L$ profit may well be a cheaper way to provide the same incentives, in the sense that it delivers a higher pledgeable income […]. There is, of course, a cost of doing so. In this model, interference is costly for the investors as long as $p_H(R - R_b) > L$. Thus, the threat of interference reduces both the project's NPV (since $p_H R > L$) and, for a given date-1 entrepreneurial behavior, pledgeable income. However, if the entrepreneur can control the first-period profit fairly well (there is little noise in first-period performance), the probability of interference conditional on a high first-period effort is low and so is the cost of basing the first-period incentives on the threat of interference.

To implement this contingent continuation decision, the entrepreneur can issue a level of short-term debt $d$ exceeding the low first-period profit and smaller than or equal to the high first-period profit: $r_L < d \leqslant r_H$. If short-term debt is paid back from date-1 income, then equityholders, whose only potential income is an amount $R_E > 0$ in the case of final success (if the firm continues), have control. They choose to continue because (a) debtholders have priority, and so total (short- plus long-term) debt $d + D$ must first be paid in full out of the payoff $L$ under interference before shareholders can receive any income, and (b) debtholders are better off when being paid in full. Because by assumption the investors' total income (debt plus equity) is greater under continuation than under interference, the shareholders' income is a fortiori larger under continuation.

In contrast, in the case of distress (the short-term debt is not paid back entirely), the whole debt (short-term debt $d$ and long-term debt $D = R - R_E - R_b$) becomes due. Assume for simplicity that the low intermediate profit is equal to 0, so that none of $d$ is repaid and so $(d + D)$ remains due. Debtholders, who have priority over the reorganization value $L$ and receive $(d + D)$ in the case of continuation and success and 0 otherwise, want to interfere if $p_H(d + D) < L$.

*[Note added for this list, not book text: as in Tirole's basic model of Chapter 3, $\Delta p \equiv p_H - p_L$, everyone is risk neutral, the entrepreneur is protected by limited liability, and investors are competitive and demand a rate of return equal to 0.]*

---

## Tier 3 — Really hard

### 8. Optimal sale policy
**Source:** Tirole, Ch. 4, Exercise 4.11, p. 192 (PDF 205) · Answer in book: yes, p. 588

**Exercise 4.11 (optimal sale policy).** Consider the timing in Figure 4.8.

The probability of success $s$ is not known initially and is learned publicly after the investment is sunk. If the assets are not sold, the probability of success is $s$ if the entrepreneur works and $s - \Delta p$ if she shirks (in which case she gets private benefit $B$). Assume that the (state-contingent) decision to sell the firm to an acquirer can be contracted upon *ex ante*. It is optimal to keep the entrepreneur (not sell) if and only if $s \geqslant s^*$ for some threshold $s^*$. (Assume in the following that $s$ has a wide enough support and that there are no corner solutions. Further assume that, conditional on not liquidating, it is optimal to induce the entrepreneur to exert effort. If you want to show off, you may derive a sufficient condition for this to be the case.) As is usual, everyone is risk neutral, the entrepreneur is protected by limited liability, and the market rate of interest is 0.

(i) Suppose that the entrepreneur's reward in the case of success (and, of course, continuation) is $R_b = B/\Delta p$. Assuming that the financing constraint is binding, write the NPV and the investors' breakeven constraint and show that

$$s^* = \frac{(1 + \mu)L}{R + \mu(R - B/\Delta p)}$$

for some $\mu > 0$. Explain the economic tradeoff.

(ii) Endogenize $R_b(s)$ assuming that effort is to be encouraged and show that indeed $R_b(s) = B/\Delta p$ for all $s$. What is the intuition for this "minimum incentive result"?

(iii) Suppose now that $s$ can take only two values, $s_1$ and $s_2$, with $s_2 > s_1$ and

$$s_2\left(R - \frac{B}{\Delta p}\right) > \max(L, I - A).$$

Introduce a first-stage moral hazard (just after the investment is sunk). The entrepreneur chooses between taking a private benefit $B_0$, in which case $s = s_1$ for certain, and taking no private benefit, in which case $s = s_2$ for certain. Assume that financing is infeasible if the contract induces the entrepreneur to misbehave at either stage. What is the optimal contract? Is financing feasible? Discuss the issue of contract renegotiation.

#### Context needed to solve it

*From Tirole, Figure 4.8, p. 192 (PDF 205):*

Figure 4.8 (timeline, left to right; p. 192, PDF 205)

| Step 1 | Step 2 | Choice | Continue under current management | Outcome |
|---|---|---|---|---|
| Entrepreneur needs $I - A > 0$ to finance investment of fixed size $I$. | Probability of success $s$, drawn from continuous distribution $f(s)$ on $[\underline{s}, \bar s]$, is publicly observed. | Either sell assets to acquirers willing to pay $L$, or continue under current management → | Moral hazard (work yields no private benefit, shirk yields $B$). | Outcome ($R$ or 0). |

---

### 9. Asset maintenance and the soft budget constraint
**Source:** Tirole, Ch. 5, Exercise 5.3, pp. 230–231 (PDF 243) · Answer in book: yes, p. 592

**Exercise 5.3 (asset maintenance and the soft budget constraint).** Consider the variable-investment framework of Section 5.3.2, except that the date-0 moral hazard affects the per-unit salvage value $L$. Date-1 income is now equal to a constant (0, say). Assets are resold at price $LI$ in the case of date-1 liquidation. The distribution of $L$ on $[0, \bar L]$ is $G(L)$, with density $g(L)$, if the borrower works at date 0, and $\tilde G(L)$, with density $\tilde g(L)$, if the borrower shirks at date 0. We assume the monotone likelihood ratio property:

$$\frac{g(L)}{\tilde g(L)} \text{ is increasing in } L.$$

The borrower enjoys date-0 private benefit $B_0 I$ if she shirks, and 0 if she shirks. The timing is summarized in Figure 5.11.

Figure 5.11 (timeline, left to right; p. 230, PDF 243)

| Date 0 | Date 0 | Date 1 | Date 1 → Date 2 (if continued) | Date 2 |
|---|---|---|---|---|
| Contract. | Entrepreneur chooses distribution $G(L)$ or $\tilde G(L)$. | Liquidity need $\rho I$ and salvage value $LI$ are publicly realized. | Either the project is abandoned ($LI$ recovered), or the project is continued: moral hazard. | Date-2 income accrues. |

As usual, let $\rho_1 \equiv p_H R$ and $\rho_0 = p_H(R - B/\Delta p)$. And let

$$\ell(L) \equiv \frac{g(L) - \tilde g(L)}{g(L)}.$$

(i) Determine the optimal contract $\{\rho^*(L), \Delta(L)\}$ (where $\rho^*(L)$ and $\Delta(L)$ are the state-contingent threshold and extra rent (see Section 5.5.2)) in the absence of the soft budget constraint (that is, the commitment to the contract is credible). Show that

- $\rho^*(L) = -L + (\rho_1 + \mu\rho_0 + \nu(\rho_1 - \rho_0)\ell(L))/(1 + \mu)$ for some positive $\mu$ and $\nu$;
- $\Delta(L) = 0$ as long as $\rho^*(L) \leqslant \rho_1 - L$;
- conclude as to when rewards take the form of an increased likelihood of continuation or cash (or both).

(ii) When would the investors want to rescue the firm at date 1 if it has insufficient liquidity? Draw $\rho^*(L)$ and use a diagram to provide a heuristic description of the soft-budget-constraint problem. Show that the soft budget constraint arises for $L \leqslant L_0$ for some $L_0 \geqslant 0$.

#### Context needed to solve it

*From Tirole §5.3.2 "Continuum of Liquidity Shocks", pp. 209–210 (PDF 222–223):*

After the (endogenous size) investment $I$ is sunk at date 0 and before the borrower works on the project, some exogenous shock occurs at date 1 that determines a per-unit-of-investment level $\rho \in [0, \infty)$ of "cost overruns." That is, a cash infusion equal to $\rho I$ is needed in order for the project to continue. If $\rho I$ is not invested, the project is abandoned altogether and thus yields no income. As in Section 5.2, the fraction $\rho$ is a priori distributed according to the continuous distribution $F(\rho)$ on $[0, \infty)$, with density $f(\rho)$. […]

Regardless of the required amount of the cash infusion, the project, if pursued, is still a project of size $I$, in that the income in the case of success is $RI$ and the borrower's private benefit from misbehaving is $BI$. One cannot increase the size of the project after the initial stage. […]

We first look for the optimal loan agreement. […] It is easy to show that it is optimal to have a "cutoff rule" for infusing cash. There exists an optimal threshold $\rho^*$ such that one should continue if and only if

$$\rho \leqslant \rho^*. \qquad (5.2)$$

The incentive constraint in the case of continuation is the same as in the absence of a liquidity shock (see Section 3.4):

$$(\Delta p) R_b \geqslant BI. \qquad (\text{IC}_b)$$

The breakeven condition is slightly altered by the presence of liquidity shocks:

$$F(\rho^*)\big[p_H(RI - R_b)\big] \geqslant I - A + \int_0^{\rho^*} \rho I f(\rho)\, d\rho. \qquad (\text{IR}_l)$$

That is, the lenders receive a return only if the project is pursued, which has probability $F(\rho^*)$. The left-hand side of $(\text{IR}_l)$ is the expected pledgeable income. Furthermore, there is a new term, representing the expected outlay on overruns, on the right-hand side. […]

*[Note added for this list, not book text: in this framework $p_H$ and $p_L = p_H - \Delta p$ are the probabilities of success, $R$ per unit of investment, when the borrower works or shirks after continuation; shirking gives her the private benefit $BI$; the borrower has cash $A$, is protected by limited liability, and investors are competitive and demand a rate of return equal to 0.]*

*From Tirole §5.5.2 "Endogenous Intermediate Income", pp. 221–224 (PDF 234–237) — the section the exercise refers to for $\rho^*(\cdot)$ and $\Delta(\cdot)$; there the date-1 signal is the income $r$:*

Let us generalize the model of Section 5.3.2 by introducing an endogenous short-term revenue. The investment of variable size $I$ generates a nonnegative date-1 revenue $rI$. This (verifiable) date-1 income is subject to date-0 moral hazard. The distribution of the per-unit income $r$ on an interval $[0, r^+]$ is $G(r)$ with density $g(r)$ if the entrepreneur works at date 0, and $\tilde G(r)$ with density $\tilde g(r)$ if the entrepreneur shirks at date 0. Let

$$\ell(r) \equiv \frac{g(r) - \tilde g(r)}{g(r)}$$

denote the likelihood ratio. As usual, we assume that a high date-1 revenue signals that the entrepreneur is likely to have worked at date 0.

*Monotone likelihood ratio property:* $\ell(r)$ weakly increases with $r$.

This property implies, in particular, that the distribution of the date-1 income improves, in the sense of first-order stochastic dominance, if the entrepreneur works: $G(r) \leqslant \tilde G(r)$ for all $r$. To avoid technical difficulties, we will further assume that the likelihood ratio is constant past some level of $r$ lower than $r^+$. […]

The entrepreneur enjoys private benefit $B_0 I$ at date 0 if she shirks, and 0 if she works. […]

As earlier, we let

$$\rho_1 = p_H R \quad \text{and} \quad \rho_0 = p_H\left(R - \frac{B}{\Delta p}\right)$$

denote the per-unit expected income and pledgeable income, respectively. (Recall that $\rho_0$ embodies the date-1 moral hazard, and so there is no need for including the corresponding incentive constraint $(\text{IC}_b)$ in the program below.)

Let us, in a first step, ignore the credibility issue. Letting "NSBC" stand for "no soft budget constraint," we maximize the project's NPV subject to the constraints that lenders break even and that the entrepreneur has an incentive to work at date 0. A *contract* specifies a state-contingent threshold $\rho^*(r)$ and a per-unit "extra rent" $\Delta(r)$.

A word of explanation is called for here. This per-unit extra rent is equal to the entrepreneur's expected rent per unit of investment when the state of nature is $r$, minus either the minimal per-unit rent, $p_H B/\Delta p$ that is necessary to induce good behavior in the case of continuation, or 0 in the case of liquidation. So, if the entrepreneur receives $R_b \geqslant B/\Delta p$ in the case of success at date 2, then

$$\Delta(r) = p_H\left(R_b - \frac{B}{\Delta p}\right).$$

And, in the case of liquidation, $\Delta(r) \geqslant 0$ represents the cash payment made to the entrepreneur at date 1.

Section 3.4 showed that in the absence of date-0 moral hazard, it is optimal to set this extra rent $\Delta(r)$ equal to 0, so as to pledge as much income as is feasible to the lenders and thus to boost debt capacity. As we will see, this no longer needs to be the case in the presence of date-0 moral hazard. The flip side of punishing the entrepreneur for bad performance, that is, for a low date-1 income, by liquidating the firm even for low liquidity shocks, is that it is optimal to reward her for high date-1 income with continuation even for high liquidity shocks. But, for $\rho > \rho_1$, continuation is inefficient and it is optimal, as we will see, to convert the reward into monetary rewards and thus into extra rents $\Delta(r) > 0$.

Ignoring for simplicity the choice of investment size $I$, we can now write the program when there is no credibility issue.

*Program NSBC:*

$$\max_{\{\rho^*(\cdot),\, \Delta(\cdot) \geqslant 0\}} \left\{\int_0^{r^+}\left[r + F(\rho^*(r))\rho_1 - \int_0^{\rho^*(r)} \rho f(\rho)\, d\rho - 1\right] g(r)\, dr\right\} I$$

$$\text{s.t.} \quad \left\{\int_0^{r^+}\left[r + F(\rho^*(r))\rho_0 - \Delta(r) - \int_0^{\rho^*(r)} \rho f(\rho)\, d\rho\right] g(r)\, dr\right\} I \geqslant I - A \qquad (\text{IR}_l)$$

and

$$\left\{\int_0^{r^+}\big[F(\rho^*(r))(\rho_1 - \rho_0) + \Delta(r)\big]\big[g(r) - \tilde g(r)\big]\, dr\right\} I \geqslant B_0 I, \qquad (\text{IC}'_b)$$

recalling that $B_0 I$ is the *date-0* private benefit of misbehaving.

Note that $(\text{IC}'_b)$ can be rewritten by highlighting the role of the likelihood ratio:

$$\int_0^{r^+}\big[F(\rho^*(r))(\rho_1 - \rho_0) + \Delta(r)\big]\ell(r) g(r)\, dr \geqslant B_0. \qquad (\text{IC}'_b)$$

Letting $\mu$ and $\nu$ denote the (nonnegative) multipliers of constraints $(\text{IR}_l)$ and $(\text{IC}'_b)$, the necessary (and sufficient) conditions for program NSBC yield

$$\rho^*(r) = \frac{\rho_1 + \mu\rho_0 + \nu(\rho_1 - \rho_0)\ell(r)}{1 + \mu}$$

and

$$\Delta(r) = 0 \;\Rightarrow\; \nu\ell(r) \leqslant \mu \;\Rightarrow\; \rho^*(r) \leqslant \rho_1,$$

$$\Delta(r) > 0 \;\Rightarrow\; \nu\ell(r) = \mu \;\Rightarrow\; \rho^*(r) = \rho_1.$$

Note that the latter inequalities imply that there is never a negative-NPV continuation ($\rho > \rho_1$). And, as we suggested earlier, there is no extra rent as long as $\rho^*(r) < \rho_1$. The explanation is that for $\rho < \rho_1$, continuation maximizes net payoff and thus it is better to reward the entrepreneur with continuation than with (nonincentive-based) cash. In contrast, for $\rho > \rho_1$, continuation is inefficient and so, if $\rho^*(r) > \rho_1$, one can improve the welfare of all parties by liquidating the firm and providing the entrepreneur with more cash. […]

Next, we analyze the optimal continuation rule. Because likelihood ratios are equal to 0 in expectation, one has

$$E[\rho^*(r)] = \frac{\rho_1 + \mu\rho_0}{1 + \mu},$$

where $E[\cdot]$ denotes the expectation operator (with respect to density $g$). […] The state-contingent threshold can be rewritten as

$$\rho^*(r) - E[\rho^*(r)] = \lambda\ell(r),$$

where

$$\lambda \equiv \frac{\nu(\rho_1 - \rho_0)}{1 + \mu}.$$

Because the likelihood ratio is increasing, the continuation rule is more lenient, the higher the date-1 income.

[…] When date-0 moral hazard is more substantial ($\lambda$ large), two new phenomena can arise. First, the "constraint" $\rho^*(r) \leqslant \rho_1$ may become binding for $r$ large. Second, $\rho^*(r)$ may fall below the pledgeable income $\rho_0$ for $r$ low. […]

We are now set for a discussion of the soft budget constraint. If the entrepreneur can renegotiate Pareto-suboptimal liquidation, then the relevant program becomes

*Program SBC* = Program NSBC with added constraint $\rho^*(r) \geqslant \rho_0$ for all $r$.

If date-0 moral hazard is small enough ($\lambda$ small) so that $\rho^*(0) \geqslant \rho_0$, the soft-budget-constraint problem does not arise. If date-0 moral hazard is substantial ($\lambda$ large), then $\rho^*(r) < \rho_0$ for $r < r_0$ […].

---

### 10. Long-term prospects and the soft budget constraint
**Source:** Tirole, Ch. 5, Exercise 5.4, p. 231 (PDF 244) · Answer in book: yes, p. 592

**Exercise 5.4 (long-term prospects and the soft budget constraint).** Perform the same analysis as in Exercise 5.3, with the difference that the date-0 choice of the entrepreneur does not affect the salvage value, which is always equal to 0. Rather, the date-0 moral hazard refers to the choice of the distribution of the second-period income in the case of continuation. This income is $R_L \geqslant 0$ or $R_H = R_L + R$, where $R \geqslant 0$ is a constant. The distribution of $R_L$, $G(R_L)$, or $\tilde G(R_L)$ is determined at date 0. Assume that $g(R_L)/\tilde g(R_L)$ is increasing in $R_L$. As usual, let $p_H$ and $p_L$ denote the probabilities of $R_H$ when the entrepreneur works or shirks *ex post*. And let $\rho_1 \equiv p_H R$ and $\rho_0 = p_H(R - B/\Delta p)$. Assume that $R_L$ is publicly revealed at date 1 before the continuation decision. Solve for the optimal state-contingent policy in the absence of the soft budget constraint problem. Show that the soft-budget-constraint problem arises (if it arises at all) under some threshold value of $R_L$.

#### Context needed to solve it

**Part 0 — Exercise 5.3, which this exercise repeats.** *Source:* Tirole, Ch. 5, Exercise 5.3, pp. 230–231 (PDF 243) · Answer in book: yes, p. 592

**Exercise 5.3 (asset maintenance and the soft budget constraint).** Consider the variable-investment framework of Section 5.3.2, except that the date-0 moral hazard affects the per-unit salvage value $L$. Date-1 income is now equal to a constant (0, say). Assets are resold at price $LI$ in the case of date-1 liquidation. The distribution of $L$ on $[0, \bar L]$ is $G(L)$, with density $g(L)$, if the borrower works at date 0, and $\tilde G(L)$, with density $\tilde g(L)$, if the borrower shirks at date 0. We assume the monotone likelihood ratio property:

$$\frac{g(L)}{\tilde g(L)} \text{ is increasing in } L.$$

The borrower enjoys date-0 private benefit $B_0 I$ if she shirks, and 0 if she shirks. The timing is summarized in Figure 5.11.

Figure 5.11 (timeline, left to right; p. 230, PDF 243)

| Date 0 | Date 0 | Date 1 | Date 1 → Date 2 (if continued) | Date 2 |
|---|---|---|---|---|
| Contract. | Entrepreneur chooses distribution $G(L)$ or $\tilde G(L)$. | Liquidity need $\rho I$ and salvage value $LI$ are publicly realized. | Either the project is abandoned ($LI$ recovered), or the project is continued: moral hazard. | Date-2 income accrues. |

As usual, let $\rho_1 \equiv p_H R$ and $\rho_0 = p_H(R - B/\Delta p)$. And let

$$\ell(L) \equiv \frac{g(L) - \tilde g(L)}{g(L)}.$$

(i) Determine the optimal contract $\{\rho^*(L), \Delta(L)\}$ (where $\rho^*(L)$ and $\Delta(L)$ are the state-contingent threshold and extra rent (see Section 5.5.2)) in the absence of the soft budget constraint (that is, the commitment to the contract is credible). Show that

- $\rho^*(L) = -L + (\rho_1 + \mu\rho_0 + \nu(\rho_1 - \rho_0)\ell(L))/(1 + \mu)$ for some positive $\mu$ and $\nu$;
- $\Delta(L) = 0$ as long as $\rho^*(L) \leqslant \rho_1 - L$;
- conclude as to when rewards take the form of an increased likelihood of continuation or cash (or both).

(ii) When would the investors want to rescue the firm at date 1 if it has insufficient liquidity? Draw $\rho^*(L)$ and use a diagram to provide a heuristic description of the soft-budget-constraint problem. Show that the soft budget constraint arises for $L \leqslant L_0$ for some $L_0 \geqslant 0$.

*From Tirole §5.3.2 "Continuum of Liquidity Shocks", pp. 209–210 (PDF 222–223):*

After the (endogenous size) investment $I$ is sunk at date 0 and before the borrower works on the project, some exogenous shock occurs at date 1 that determines a per-unit-of-investment level $\rho \in [0, \infty)$ of "cost overruns." That is, a cash infusion equal to $\rho I$ is needed in order for the project to continue. If $\rho I$ is not invested, the project is abandoned altogether and thus yields no income. As in Section 5.2, the fraction $\rho$ is a priori distributed according to the continuous distribution $F(\rho)$ on $[0, \infty)$, with density $f(\rho)$. […]

Regardless of the required amount of the cash infusion, the project, if pursued, is still a project of size $I$, in that the income in the case of success is $RI$ and the borrower's private benefit from misbehaving is $BI$. One cannot increase the size of the project after the initial stage. […]

We first look for the optimal loan agreement. […] It is easy to show that it is optimal to have a "cutoff rule" for infusing cash. There exists an optimal threshold $\rho^*$ such that one should continue if and only if

$$\rho \leqslant \rho^*. \qquad (5.2)$$

The incentive constraint in the case of continuation is the same as in the absence of a liquidity shock (see Section 3.4):

$$(\Delta p) R_b \geqslant BI. \qquad (\text{IC}_b)$$

The breakeven condition is slightly altered by the presence of liquidity shocks:

$$F(\rho^*)\big[p_H(RI - R_b)\big] \geqslant I - A + \int_0^{\rho^*} \rho I f(\rho)\, d\rho. \qquad (\text{IR}_l)$$

That is, the lenders receive a return only if the project is pursued, which has probability $F(\rho^*)$. The left-hand side of $(\text{IR}_l)$ is the expected pledgeable income. Furthermore, there is a new term, representing the expected outlay on overruns, on the right-hand side. […]

*[Note added for this list, not book text: in this framework $p_H$ and $p_L = p_H - \Delta p$ are the probabilities of success, $R$ per unit of investment, when the borrower works or shirks after continuation; shirking gives her the private benefit $BI$; the borrower has cash $A$, is protected by limited liability, and investors are competitive and demand a rate of return equal to 0.]*

*From Tirole §5.5.2 "Endogenous Intermediate Income", pp. 221–224 (PDF 234–237) — the section the exercise refers to for $\rho^*(\cdot)$ and $\Delta(\cdot)$; there the date-1 signal is the income $r$:*

Let us generalize the model of Section 5.3.2 by introducing an endogenous short-term revenue. The investment of variable size $I$ generates a nonnegative date-1 revenue $rI$. This (verifiable) date-1 income is subject to date-0 moral hazard. The distribution of the per-unit income $r$ on an interval $[0, r^+]$ is $G(r)$ with density $g(r)$ if the entrepreneur works at date 0, and $\tilde G(r)$ with density $\tilde g(r)$ if the entrepreneur shirks at date 0. Let

$$\ell(r) \equiv \frac{g(r) - \tilde g(r)}{g(r)}$$

denote the likelihood ratio. As usual, we assume that a high date-1 revenue signals that the entrepreneur is likely to have worked at date 0.

*Monotone likelihood ratio property:* $\ell(r)$ weakly increases with $r$.

This property implies, in particular, that the distribution of the date-1 income improves, in the sense of first-order stochastic dominance, if the entrepreneur works: $G(r) \leqslant \tilde G(r)$ for all $r$. To avoid technical difficulties, we will further assume that the likelihood ratio is constant past some level of $r$ lower than $r^+$. […]

The entrepreneur enjoys private benefit $B_0 I$ at date 0 if she shirks, and 0 if she works. […]

As earlier, we let

$$\rho_1 = p_H R \quad \text{and} \quad \rho_0 = p_H\left(R - \frac{B}{\Delta p}\right)$$

denote the per-unit expected income and pledgeable income, respectively. (Recall that $\rho_0$ embodies the date-1 moral hazard, and so there is no need for including the corresponding incentive constraint $(\text{IC}_b)$ in the program below.)

Let us, in a first step, ignore the credibility issue. Letting "NSBC" stand for "no soft budget constraint," we maximize the project's NPV subject to the constraints that lenders break even and that the entrepreneur has an incentive to work at date 0. A *contract* specifies a state-contingent threshold $\rho^*(r)$ and a per-unit "extra rent" $\Delta(r)$.

A word of explanation is called for here. This per-unit extra rent is equal to the entrepreneur's expected rent per unit of investment when the state of nature is $r$, minus either the minimal per-unit rent, $p_H B/\Delta p$ that is necessary to induce good behavior in the case of continuation, or 0 in the case of liquidation. So, if the entrepreneur receives $R_b \geqslant B/\Delta p$ in the case of success at date 2, then

$$\Delta(r) = p_H\left(R_b - \frac{B}{\Delta p}\right).$$

And, in the case of liquidation, $\Delta(r) \geqslant 0$ represents the cash payment made to the entrepreneur at date 1.

Section 3.4 showed that in the absence of date-0 moral hazard, it is optimal to set this extra rent $\Delta(r)$ equal to 0, so as to pledge as much income as is feasible to the lenders and thus to boost debt capacity. As we will see, this no longer needs to be the case in the presence of date-0 moral hazard. The flip side of punishing the entrepreneur for bad performance, that is, for a low date-1 income, by liquidating the firm even for low liquidity shocks, is that it is optimal to reward her for high date-1 income with continuation even for high liquidity shocks. But, for $\rho > \rho_1$, continuation is inefficient and it is optimal, as we will see, to convert the reward into monetary rewards and thus into extra rents $\Delta(r) > 0$.

Ignoring for simplicity the choice of investment size $I$, we can now write the program when there is no credibility issue.

*Program NSBC:*

$$\max_{\{\rho^*(\cdot),\, \Delta(\cdot) \geqslant 0\}} \left\{\int_0^{r^+}\left[r + F(\rho^*(r))\rho_1 - \int_0^{\rho^*(r)} \rho f(\rho)\, d\rho - 1\right] g(r)\, dr\right\} I$$

$$\text{s.t.} \quad \left\{\int_0^{r^+}\left[r + F(\rho^*(r))\rho_0 - \Delta(r) - \int_0^{\rho^*(r)} \rho f(\rho)\, d\rho\right] g(r)\, dr\right\} I \geqslant I - A \qquad (\text{IR}_l)$$

and

$$\left\{\int_0^{r^+}\big[F(\rho^*(r))(\rho_1 - \rho_0) + \Delta(r)\big]\big[g(r) - \tilde g(r)\big]\, dr\right\} I \geqslant B_0 I, \qquad (\text{IC}'_b)$$

recalling that $B_0 I$ is the *date-0* private benefit of misbehaving.

Note that $(\text{IC}'_b)$ can be rewritten by highlighting the role of the likelihood ratio:

$$\int_0^{r^+}\big[F(\rho^*(r))(\rho_1 - \rho_0) + \Delta(r)\big]\ell(r) g(r)\, dr \geqslant B_0. \qquad (\text{IC}'_b)$$

Letting $\mu$ and $\nu$ denote the (nonnegative) multipliers of constraints $(\text{IR}_l)$ and $(\text{IC}'_b)$, the necessary (and sufficient) conditions for program NSBC yield

$$\rho^*(r) = \frac{\rho_1 + \mu\rho_0 + \nu(\rho_1 - \rho_0)\ell(r)}{1 + \mu}$$

and

$$\Delta(r) = 0 \;\Rightarrow\; \nu\ell(r) \leqslant \mu \;\Rightarrow\; \rho^*(r) \leqslant \rho_1,$$

$$\Delta(r) > 0 \;\Rightarrow\; \nu\ell(r) = \mu \;\Rightarrow\; \rho^*(r) = \rho_1.$$

Note that the latter inequalities imply that there is never a negative-NPV continuation ($\rho > \rho_1$). And, as we suggested earlier, there is no extra rent as long as $\rho^*(r) < \rho_1$. The explanation is that for $\rho < \rho_1$, continuation maximizes net payoff and thus it is better to reward the entrepreneur with continuation than with (nonincentive-based) cash. In contrast, for $\rho > \rho_1$, continuation is inefficient and so, if $\rho^*(r) > \rho_1$, one can improve the welfare of all parties by liquidating the firm and providing the entrepreneur with more cash. […]

Next, we analyze the optimal continuation rule. Because likelihood ratios are equal to 0 in expectation, one has

$$E[\rho^*(r)] = \frac{\rho_1 + \mu\rho_0}{1 + \mu},$$

where $E[\cdot]$ denotes the expectation operator (with respect to density $g$). […] The state-contingent threshold can be rewritten as

$$\rho^*(r) - E[\rho^*(r)] = \lambda\ell(r),$$

where

$$\lambda \equiv \frac{\nu(\rho_1 - \rho_0)}{1 + \mu}.$$

Because the likelihood ratio is increasing, the continuation rule is more lenient, the higher the date-1 income.

[…] When date-0 moral hazard is more substantial ($\lambda$ large), two new phenomena can arise. First, the "constraint" $\rho^*(r) \leqslant \rho_1$ may become binding for $r$ large. Second, $\rho^*(r)$ may fall below the pledgeable income $\rho_0$ for $r$ low. […]

We are now set for a discussion of the soft budget constraint. If the entrepreneur can renegotiate Pareto-suboptimal liquidation, then the relevant program becomes

*Program SBC* = Program NSBC with added constraint $\rho^*(r) \geqslant \rho_0$ for all $r$.

If date-0 moral hazard is small enough ($\lambda$ small) so that $\rho^*(0) \geqslant \rho_0$, the soft-budget-constraint problem does not arise. If date-0 moral hazard is substantial ($\lambda$ large), then $\rho^*(r) < \rho_0$ for $r < r_0$ […].
