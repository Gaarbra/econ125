# 14 · Connecting the Dots

> How the whole course fits together · [Back to the map](../README.md)

Most topics in this course are one idea seen from a new angle. An AR(1) with $\rho=1$ **is** a random walk. A dummy coefficient **is** a difference in means. FGLS **is** WLS with an estimated $h$. A Dickey–Fuller test **is** a $t$ test.

This page follows seven chains. Each chain carries **one small example** through every step, so you can watch the same numbers turn into the next concept. Every step links to the full lesson.

```mermaid
flowchart TD
  C1[1 Averages to DiD] --> C3[3 One testing idea]
  C2[2 One variance rule] --> C3
  C2 --> C5[5 Unequal noise]
  C4[4 Exogeneity] --> C7[7 Time series]
  C1 --> C4
  C1 --> C6[6 Binary outcomes]
  C5 --> C6
  C3 --> C7
  C5 --> C7
```

---

## Chain 1: from an average to difference-in-differences

```mermaid
flowchart LR
  A[Best single guess = mean] --> B[OLS with only an intercept]
  B --> C[Add a dummy = difference in means]
  C --> D[Dummy x dummy = DiD]
  C --> E[Dummy x every regressor = separate regressions]
  E --> F[Test all interactions = Chow F]
```

**Running example:** hourly wages of three workers, 12, 15 and 30 dollars.

1. **Best single guess.** The number $c$ minimizing $\sum(y_i-c)^2$ is the mean, **19**. ([page 03](03-simple-regression.md#step-1-the-best-single-guess))
2. **OLS with only an intercept** solves the same problem, so $\hat\beta_0=19$. OLS is "the mean" generalized to depend on $x$. ([page 03](03-simple-regression.md#step-2-let-the-guess-depend-on-x))
3. **Add a dummy** $D=1$ for the third worker. OLS fits each group's mean: $\hat\beta_0=13.5$ (mean of 12 and 15), $\hat\beta_1=30-13.5=16.5$. **A dummy coefficient is a difference in means.** ([page 07](07-binary-regressors-and-model-selection.md#a-single-dummy-is-a-difference-in-means))
4. **Two dummies and their product** give a 2×2 table of group means. The interaction is a difference of differences: treated 20 → 21, control 23 → 21, so DiD $=1-(-2)=+3$. **DiD is a dummy × dummy coefficient.** ([page 07](07-binary-regressors-and-model-selection.md#difference-in-differences))
5. **Interact the group dummy with every regressor** and you've fit each group separately: $\delta$ = (group 1 estimate) − (group 0 estimate). ([page 07](07-binary-regressors-and-model-selection.md#full-interactions-and-the-chow-test))
6. **Test all the interactions at once** and you've run a **Chow test**, an $F$ test on $k+1$ restrictions. ([page 05](05-multiple-regression-inference.md#chow-test-do-two-groups-share-one-regression))

> **Connect it.** Why does the Chow test's unrestricted SSR equal $SSR_A+SSR_B$?

<details><summary>Answer</summary>

Step 5: the fully interacted model *is* two separate regressions, so its residuals are the two groups' residuals, and their squares add.
</details>

---

## Chain 2: one variance rule, six standard errors

```mermaid
flowchart LR
  V[Var of aX plus bY] --> S1[Scaled effect: SE x size of change]
  V --> S2[Difference or sum of coefficients]
  S2 --> S3[Long-run propensity]
  S2 --> S4[Quadratic slope at a point]
  V --> S5[Prediction interval]
  V --> S6[Robust and HAC SEs]
```

**The rule** (page 01): $\mathrm{Var}(aX+bY)=a^2\mathrm{Var}X+b^2\mathrm{Var}Y+2ab\,\mathrm{Cov}(X,Y)$. ([page 01](01-probability-and-distributions.md#step-3-variance-of-a-sum-needs-covariance))

**Running example:** two estimates with $\mathrm{Var}(\hat\beta_1)=\mathrm{Var}(\hat\beta_2)=0.25$ (SE 0.5 each) and $\mathrm{Cov}=-0.2$.

1. **Scaled effect** ($a=4$, $b=0$): $\mathrm{Var}(4\hat\beta_1)=16(0.25)=4$, so the SE is $4\times0.5=2$. The SE scales by $\lvert a\rvert$. (F2025 II.6.b; [page 03](03-simple-regression.md#the-habit-effect-is-prediction-after-minus-prediction-before))
2. **Difference** ($a=1$, $b=-1$): $0.25+0.25-2(-0.2)=0.90$, SE 0.95. **Sum** ($a=b=1$): $0.25+0.25+2(-0.2)=0.10$, SE 0.32. Same two estimates, SEs three times apart: the covariance matters. ([page 05](05-multiple-regression-inference.md#testing-a-linear-combination))
3. **Long-run propensity** is a sum of lag coefficients, so it's step 2's "sum" case: SE 0.32, far smaller than adding SEs (1.0). ([page 11](11-time-series-foundations-distributed-lags.md#the-se-of-the-long-run-effect-needs-covariances))
4. **Quadratic slope at $x_0$** is $\hat\beta_1+2x_0\hat\beta_2$: step 2 with $b=2x_0$. ([page 06](06-functional-form-interactions-prediction.md#step-3-the-se-of-the-slope-at-a-point))
5. **Steps 2–4 never need the covariance by hand:** reparameterize so the combination is one coefficient, and Stata prints its SE. It's the same trick every time. ([page 05](05-multiple-regression-inference.md#step-2-reparameterize))
6. **Prediction interval:** a new outcome = prediction + its own error, two independent pieces, so the variances add: $se(\hat y)^2+\hat\sigma^2$. ([page 06](06-functional-form-interactions-prediction.md#step-2-predicting-one-new-outcome))
7. **Robust SEs** are the rule applied to $\hat\beta_1=\sum w_iy_i$ with *each* $y_i$ keeping its own variance: the $-1,0,1$ example. **HAC (Newey–West)** adds back the covariance terms between nearby periods. ([page 09](09-heteroskedasticity.md#three-observations-where-the-noise-sits-decides-the-se), [page 12](12-trends-persistence-spurious-regression.md#why-positive-serial-correlation-makes-the-usual-se-too-small))

> **Connect it.** Robust SEs drop one assumption from the classical formula. HAC drops one more. Which ones?

<details><summary>Answer</summary>

Robust drops "every $\mathrm{Var}(u_i)$ is the same" (MLR.5). HAC also drops "every $\mathrm{Cov}(u_t,u_s)$ is zero" (TS.5). Both are the variance rule with fewer terms set to constants.
</details>

---

## Chain 3: t, F, Chow, LR, LM, DF: one testing idea

```mermaid
flowchart LR
  I[Impose the null, see how much fit you lose] --> T[t: one restriction]
  T --> F[F: several restrictions, SSR]
  F --> CH[Chow: groups share coefficients]
  F --> LR[LR: same idea with log likelihood]
  F --> LM[LM = n R-squared]
  LM --> BP[Breusch-Pagan]
  T --> DF[Dickey-Fuller: t on rho minus 1]
  T --> FS[First-stage relevance]
```

**The one idea:** impose the null, measure how much worse the model fits, and compare that with what chance alone would produce.

**Running example:** one coefficient with $t=2.5$, $n$ large.

1. **$t$ test:** $\lvert2.5\rvert>1.96$, reject $\beta=0$ at 5%. ([page 02](02-statistical-inference.md#the-t-statistic))
2. **The same test as an $F$:** with one restriction, $F=t^2=6.25$. The $F$ just squares away the sign. ([page 01](01-probability-and-distributions.md#the-distributions-you-need))
3. **More restrictions:** $F=\dfrac{(SSR_r-SSR_{ur})/q}{SSR_{ur}/(n-k-1)}$. Fit lost per restriction, relative to noise. ([page 05](05-multiple-regression-inference.md#f-tests-for-multiple-restrictions))
4. **Chow** is an $F$ whose restriction is "the groups share every coefficient" (chain 1, step 6). ([page 05](05-multiple-regression-inference.md#degrees-of-freedom-check-for-chow))
5. **LR** for probit/logit: $2(\log\mathcal L_{ur}-\log\mathcal L_r)\sim\chi^2_q$. Fit is measured by log-likelihood instead of SSR. ([page 08](08-binary-response-models.md#testing-and-fit))
6. **LM** $=nR^2$: regress the restricted model's residuals on everything and ask if anything explains them. **Breusch–Pagan** is an LM test whose "residual" is $\hat u^2$. ([page 05](05-multiple-regression-inference.md#asymptotics), [page 09](09-heteroskedasticity.md#testing-for-heteroskedasticity))
7. **Dickey–Fuller** is a $t$ test on $\theta=\rho-1$ in $\Delta y_t=\alpha+\theta y_{t-1}+e_t$, just with special critical values (chain 7). ([page 12](12-trends-persistence-spurious-regression.md#the-dickeyfuller-test))
8. **First-stage relevance** is a $t$ (or $F$) test on the instrument, which you need to **reject** (chain 4). ([page 10](10-instrumental-variables.md#a-first-stage-with-controls))

> **Connect it.** The AR(1) residual test for serial correlation is which kind of test from this chain?

<details><summary>Answer</summary>

A plain $t$ test (step 1) on $\rho$ in $\hat u_t=\rho\hat u_{t-1}+v_t$. Same regression shape as Dickey–Fuller, but there the question is $\rho=0$ (no correlation), not $\rho=1$ (unit root), so the usual critical values apply.
</details>

Write three lines for every one of them: null, decision, meaning ([page 13](13-problem-solving-playbook.md#null-decision-meaning)).

---

## Chain 4: exogeneity, by subtraction or by construction

Gillen's Lecture 20 splits causal methods into two families: **multiple regression gets exogeneity by subtraction** (control for the confounder), and **IV gets exogeneity by construction** (use variation that's random by design).

```mermaid
flowchart LR
  O[Omitted variable bias] --> P[Subtract it: control and partial out]
  P --> S[Detrending and seasonal adjustment = partialling out]
  O --> T[Leaving out a trend = OVB]
  O --> I[Cannot observe it: build exogeneity with IV]
  I --> W[Binary z: Wald = reduced form over first stage]
  W --> L[Price: biased but consistent, bigger SE]
```

**Running example:** four people, tutoring hours $x_1=(1,2,3,4)$, honors dummy $x_2=(0,0,1,1)$, score $y=(2,3,5,6)$.

1. **OVB.** Regress $y$ on tutoring alone: slope **1.4**. The truth with honors held fixed is **1.0**. Bias $=\beta_2\tilde\delta_1=1.0\times0.4=0.4$: honors raises scores (+) and honors students tutor more (+). ([page 04](04-multiple-regression-estimation.md#the-sign-rule-as-two-facts))
2. **Subtract it.** Residuals of tutoring on honors: $(-0.5,\ 0.5,\ -0.5,\ 0.5)$, tutoring *within* section. Regress $y$ on them: **1.0**. That's FWL. ([page 04](04-multiple-regression-estimation.md#four-observations-partialling-out-by-hand))
3. **Time series version.** Detrending and seasonally adjusting is partialling out $t$ and season dummies, so it gives the same slope (F2023 I.B.3). Leaving the trend out is OVB with $t$ as the omitted variable. ([page 12](12-trends-persistence-spurious-regression.md#leaving-out-the-trend-is-omitted-variable-bias))
4. **When you can't observe the confounder**, build the variation instead. Coin-flip voucher: education +1.0 year, log wage +0.10, so $\hat\beta_{IV}=0.10/1.0=0.10$. ([page 10](10-instrumental-variables.md#start-here-a-coin-flip-that-moves-education))
5. **Both pieces are chain 1 objects:** with a binary $z$, the first stage and the reduced form are each a dummy regression, so each is a **difference in means**. The Wald estimator is a ratio of two of them.
6. **The price.** IV is a ratio of noisy covariances, so it's biased but consistent. And it uses only the $z$-driven variation in $x$:

$$\mathrm{Var}(\hat\beta_{OLS,j})=\frac{\sigma^2}{SST_j(1-R_j^2)} \qquad \mathrm{Var}(\hat\beta_{IV})=\frac{\sigma^2}{SST_x\,R^2_{x,z}}$$

The two formulas say the same thing: **you pay in variance for every bit of variation in $x$ you throw away.** Controls throw away the part the controls explain ($R_j^2$). IV keeps only the part the instrument explains ($R^2_{x,z}$). ([page 04](04-multiple-regression-estimation.md#variance-of-ols-and-multicollinearity), [page 10](10-instrumental-variables.md#why-iv-standard-errors-are-larger))

> **Connect it.** Why is a weak instrument like extreme multicollinearity?

<details><summary>Answer</summary>

Both leave almost no usable variation in $x$: $1-R_j^2\approx0$ in one, $R^2_{x,z}\approx0$ in the other. The denominator collapses and the variance explodes.
</details>

---

## Chain 5: unequal noise, from detection to fix

```mermaid
flowchart LR
  H[Noise differs across obs] --> R[Robust SE: fix the formula]
  H --> BP[Breusch-Pagan: detect it]
  H --> W[WLS: divide by sqrt h, known h]
  W --> G[FGLS: estimate h from residuals]
  W --> L[LPM: h = p times 1 minus p]
  L --> P[Probit by MLE: efficient without weights]
  R --> HAC[HAC: also allow correlation over time]
```

**Running example:** $x=-1,0,1$ with error variances $(4,1,4)$.

1. **Where the noise sits matters.** The slope is $(y_3-y_1)/2$, so the true variance is $(4+4)/4=2.0$, but the usual formula says 1.5. **Usual SE too small**, because the noise sits at the high-leverage ends. ([page 09](09-heteroskedasticity.md#three-observations-where-the-noise-sits-decides-the-se))
2. **Fix the formula: robust SEs.** Each squared residual is weighted by $(x_i-\bar x)^2$. No efficiency gain, just correct inference. ([page 09](09-heteroskedasticity.md#robust-whitehubereicker-standard-errors))
3. **Detect it: Breusch–Pagan,** regress $\hat u^2$ on $x$ (an LM test, chain 3). ([page 09](09-heteroskedasticity.md#testing-for-heteroskedasticity))
4. **Fix the estimator: WLS.** Here $h=(4,1,4)$. Divide each row by $\sqrt h=(2,1,2)$: every error now has variance 1 because $\mathrm{Var}(u/2)=4/4$. ([page 09](09-heteroskedasticity.md#why-divide-by-the-square-root-of-h-not-by-h))
5. **Don't know $h$? FGLS.** Regress $\log\hat u^2$ on $x$, exponentiate, then WLS. With residuals $1,-2,4,-8$: $\hat h=1,4,16,64$. ([page 09](09-heteroskedasticity.md#fgls-by-hand-with-four-observations))
6. **Know $h$ from the model itself: the LPM.** A 0/1 outcome has $\mathrm{Var}=p(1-p)$: 3 owners out of 10 gives 0.21. So $\hat h=\hat y(1-\hat y)$, trimmed to $[0.01,0.99]$. ([page 08](08-binary-response-models.md#the-variance-of-a-01-outcome-from-10-people))
7. **Probit and logit** already build $p(1-p)$ into the likelihood, so MLE is efficient with **no** weights (F2024 II.4). ([page 08](08-binary-response-models.md#maximum-likelihood))
8. **Over time**, errors can also be correlated with each other. Robust SEs don't handle that; HAC does (chain 7, step 7).

> **Connect it.** If FGLS's step 2 slope comes out as 0, what estimator did you just run?

<details><summary>Answer</summary>

OLS. A flat $\hat h$ gives every observation the same weight.
</details>

---

## Chain 6: binary outcomes, from a share to an S-curve

```mermaid
flowchart LR
  M[Mean of a 0-1 variable = share] --> LPM[Regress it: LPM, coefficients in pp]
  LPM --> V[Variance p times 1 minus p]
  LPM --> X[Fitted values can leave 0 to 1]
  X --> S[Pass the index through a CDF: probit, logit]
  S --> E[Effect = beta times G-prime of z]
  E --> A[APE roughly equals the LPM coefficient]
```

**Running example:** 10 applicants, 3 get interviews.

1. **The mean of a 0/1 variable is a share:** 0.3. ([page 08](08-binary-response-models.md#step-1-a-regression-of-a-01-outcome-models-a-probability))
2. **Regress it on $x$ and you're modeling that share:** the LPM. Coefficients are **percentage points**. This is chain 1's "OLS fits means" with a 0/1 $y$. (Chain 1 has the dummy as a *regressor*; here it's the *outcome*.)
3. **Its variance is $p(1-p)=0.21$,** which changes with $x$: always heteroskedastic (chain 5). ([page 08](08-binary-response-models.md#step-2-the-lpm-is-always-heteroskedastic))
4. **A line eventually leaves [0, 1]:** $0.10+0.04\times30=1.30$. ([page 08](08-binary-response-models.md#linear-probability-model-lpm))
5. **Bend it:** $P=\Phi(\text{index})$. Index $-2+0.25\,exper$: from 4 to 8 years, $\Phi(0)-\Phi(-1)=+34.1$ pp. ([page 08](08-binary-response-models.md#probit-and-logit))
6. **Effect at a point** $=\beta\,\phi(z)$: $0.25\times0.399=10$ pp at $z=0$, but $0.25\times0.054=1.35$ pp at $z=-2$. Always $\lvert\text{effect}\rvert<\lvert\beta\rvert$. ([page 08](08-binary-response-models.md#two-students-one-coefficient-two-effects))
7. **Average those effects (APE)** and you're back near the LPM coefficient. The LPM is the straight-line summary of the S-curve. ([page 08](08-binary-response-models.md#partial-effects-pea-and-ape))
8. **Estimate by MLE, test by LR** (chain 3).

> **Connect it.** "Equal chance when $x=0$" is $H_0:\beta_0=0.5$ in the LPM but $H_0:\beta_0=0$ in probit. Why?

<details><summary>Answer</summary>

In the LPM the intercept *is* the probability at $x=0$. In probit the probability is $\Phi(\beta_0)$, and $\Phi(0)=0.5$.
</details>

---

## Chain 7: time, from lags to unit roots

```mermaid
flowchart LR
  FDL[FDL: shock passes through lag slots] --> AR[AR1: one lagged y, shock fades by rho]
  FDL --> MA[MA1: shock lasts one extra period]
  AR --> RW[rho = 1: random walk, shock never fades]
  RW --> SP[Two random walks: spurious regression]
  SP --> DF[Detect: Dickey-Fuller t on rho minus 1]
  DF --> D[Fix: first difference]
  AR --> SC[rho below 1 in the errors: serial correlation]
  SC --> HAC[Fix the SEs: Newey-West]
  AR --> ADL[ADL forecast: long run = b h over 1 minus rho]
```

**Running example:** one shock of size 1 in period 1, then nothing.

1. **Finite distributed lag.** With lags $(0.5,0.3,0.2,0.1)$, a one-time unit shock in $x$ moves $y$ by $0.5,\ 0.3,\ 0.2,\ 0.1$, then 0. The shock walks through the lag slots and falls off the end. ([page 11](11-time-series-foundations-distributed-lags.md#read-each-lag-coefficient-one-period-at-a-time))
2. **MA(1)** is the same idea applied to the shock itself with one lag: $y_t=e_t+0.5e_{t-1}$ gives $1,\ 0.5,\ 0,\ 0$. ([page 12](12-trends-persistence-spurious-regression.md#one-shock-three-processes))
3. **AR(1)** replaces a list of lags with one lagged $y$: $y_t=0.5y_{t-1}+e_t$ gives $1,\ 0.5,\ 0.25,\ 0.125$. Substituting repeatedly shows it *is* an infinite lag of shocks: $y_t=e_t+\rho e_{t-1}+\rho^2e_{t-2}+\cdots$. ([page 12](12-trends-persistence-spurious-regression.md#stationarity-and-persistence))
4. **Set $\rho=1$: a random walk.** $1,\ 1,\ 1,\ 1$. The shock never fades, so the variance grows ($t\sigma^2$) and the series isn't stationary. **An AR(1) with $\rho=1$ is a random walk.**
5. **Regress one random walk on another:** both wander, so OLS finds a "relationship" and a high $R^2$ out of nothing. **Spurious regression.** ([page 12](12-trends-persistence-spurious-regression.md#spurious-regression))
6. **Detect it: Dickey–Fuller.** Subtract $y_{t-1}$ from both sides of step 3: $\Delta y_t=(\rho-1)y_{t-1}+e_t$. "Random walk" becomes "coefficient $=0$," a $t$ test (chain 3) with its own critical values (−2.86 at 5%). Run it on the regression residuals. ([page 12](12-trends-persistence-spurious-regression.md#the-dickeyfuller-test))
7. **Fix it: difference.** For a random walk, $\Delta y_t=e_t$: the accumulated shocks drop out and plain white noise is left. ([page 12](12-trends-persistence-spurious-regression.md#stationarity-and-persistence))
8. **$\rho$ between 0 and 1 in the *errors*** is not spurious, just **serial correlation**: each period repeats part of the last, so the usual SEs are too small. Keep the estimates and use **Newey–West**. The line between the two cases: $\rho=1$ means difference; $\rho<1$ means HAC. ([page 12](12-trends-persistence-spurious-regression.md#why-positive-serial-correlation-makes-the-usual-se-too-small))
9. **ADL forecasting** puts the lagged $y$ in a model with $x$: a permanent change $h$ eventually moves $y$ by $bh/(1-\rho)$. With $\rho=0.5$ that's $2bh$; with $\rho=0.9$, $10bh$; at $\rho=1$ it never settles. That's the random walk again. ([page 12](12-trends-persistence-spurious-regression.md#forecasting-with-autoregressive-models))
10. **Deterministic trends** are a different kind of non-stationarity: add $t$ (chain 4, step 3). A random walk survives that control, which is why F2023 II.7 is false.

> **Connect it.** In one sentence each: what does an FDL's long-run propensity have in common with the ADL's $bh/(1-\rho)$?

<details><summary>Answer</summary>

Both are the total effect of a permanent change, found by adding up all the lagged effects: $\sum\delta$ adds a finite list; $b(1+\rho+\rho^2+\cdots)=b/(1-\rho)$ adds an infinite geometric one.
</details>

---

## The "X is Y" list

Each line is a connection you can use to rebuild a formula you forgot.

| This… | …is really this | Chain |
|---|---|---|
| OLS with only an intercept | the sample mean | 1 |
| A dummy coefficient | a difference in group means | 1 |
| A dummy × dummy coefficient | a difference-in-differences | 1 |
| A fully interacted model | separate regressions per group | 1 |
| A Chow test | an $F$ test that all interactions are zero | 1, 3 |
| An $F$ test of one restriction | $t^2$ | 3 |
| Breusch–Pagan | an LM ($nR^2$) test on $\hat u^2$ | 3, 5 |
| Dickey–Fuller | a $t$ test on $\rho-1$ with special critical values | 3, 7 |
| Detrending or seasonally adjusting | partialling out $t$ and dummies (FWL) | 4 |
| Leaving out a trend | omitted variable bias | 4 |
| The Wald estimator | IV with a binary instrument = reduced form ÷ first stage | 4 |
| A weak instrument | IV's version of extreme multicollinearity | 4 |
| The SE of an LRP, a quadratic slope, a combination | the variance rule, done by reparameterizing | 2 |
| Robust SEs | the variance rule with each observation's own variance | 2, 5 |
| HAC SEs | robust SEs plus covariances between periods | 2, 7 |
| WLS | OLS on data divided by $\sqrt h$ | 5 |
| FGLS | WLS with $h$ estimated from $\log\hat u^2$ | 5 |
| LPM with WLS | FGLS where the model tells you $h=p(1-p)$ | 5, 6 |
| An LPM coefficient | roughly the APE of probit/logit | 6 |
| An AR(1) | an infinite distributed lag of shocks with weights $\rho^s$ | 7 |
| An AR(1) with $\rho=1$ | a random walk | 7 |
| A differenced random walk | white noise | 7 |
| ADL long-run effect $bh/(1-\rho)$ | an infinite LRP | 7 |

---

[← Playbook](13-problem-solving-playbook.md) · [Map](../README.md)
