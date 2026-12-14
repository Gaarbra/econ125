# 11 · Time Series Foundations & Distributed Lags

> Lectures 21–22 · Wooldridge Ch. 10–11 · [Back to the map](../README.md)
>
> Format: **Start from** → **Predict** (commit first) → **Resolve** → **Check** on a changed case → **Diagnose** if you miss. Full explanation on [page 01](01-probability-and-distributions.md).

Time series observations are ordered and connected: today depends on yesterday. That changes both the assumptions and the interpretation.

---

## Static vs distributed lag models

**Start from:** a regression coefficient is the effect of a one-unit change in $x$ holding the other regressors fixed (page 04).

### Step 1: effects that take time

**Static:** $y_t=\beta_0+\beta_1x_t+u_t$. Only today's $x$ matters.

**Move.** A rate hike doesn't stop housing construction instantly; the effect builds over months. Let past $x$'s enter as separate regressors:

$$y_t=\alpha_0+\delta_0x_t+\delta_1x_{t-1}+\cdots+\delta_qx_{t-q}+u_t$$

This is a **finite distributed lag (FDL)** model. Each $\delta_s$ is the effect of $x$ from $s$ periods ago, holding the other lags fixed.

### Step 2: temporary vs permanent shocks

**Move.** Trace a change in $x$ through the equation period by period.

> **Predict.** Lag coefficients are $(\delta_0,\delta_1,\delta_2)=(2,1,0.5)$, with $y$ in thousands of transit riders per week and $x$ the gas price in dollars. Gas rises by 2 dollars for **one week only**, then returns. What happens to ridership this week, next week, the week after, and after that?

<details><summary>Resolve</summary>

The shock is in $x_t$ this week, in $x_{t-1}$ next week, in $x_{t-2}$ the week after, then gone:
**+4, +2, +1, 0** thousand riders per week. This is the **impulse response**: $\delta_s h$, back to 0 after $q$ periods.

If you got 4, 6, 7, 7: you traced a *permanent* shock.
</details>

> **Check (changed case).** Same lags, but gas rises by 2 dollars **permanently**. Ridership path?

<details><summary>Answer and diagnose</summary>

Now $x_t$, $x_{t-1}$ and $x_{t-2}$ are all higher once enough time passes: **+4, +6, +7, +7, …** This is the **cumulative response**: $(\delta_0+\cdots+\delta_s)h$, which settles at the LRP times $h$.

**If you got the impulse path again:** ask which lagged $x$'s are still elevated in each week. For a permanent change, all of them are, eventually.
</details>

![Impulse vs cumulative](../assets/11_impulse_cumulative.png)

| Concept | Formula |
|---|---|
| Impact propensity | $\delta_0$ |
| Temporary one-period shock $h$ | effect $s$ periods later $=\delta_sh$ (impulse response), then back to 0 |
| Permanent shock $h$ | effect $s$ periods later $=(\delta_0+\cdots+\delta_s)h$ (cumulative response) |
| Long-run propensity (LRP) | $\delta_0+\delta_1+\cdots+\delta_q$ |
| Steady state | $\bar y=\alpha_0+(\sum\delta)\bar x$ |
| Total effect of a temporary shock | $(\sum\delta)h$, the sum of the impulse responses |

> **Predict.** What's the connection between the *total* effect of a temporary shock and the *final* effect of a permanent shock?

<details><summary>Resolve</summary>

**They're equal**, both $(\sum\delta)h$. Summing the impulse responses $4+2+1=7$ gives the permanent shock's final level, 7.
</details>

### Read each lag coefficient one period at a time

**Smallest example.** Three lags:

$$y_t=10+0.5\,x_t+0.3\,x_{t-1}+0.2\,x_{t-2}+0.1\,x_{t-3}$$

$x$ jumps up by 2 in period 1 only. Ask one question each period: **which slot is the shock sitting in now?**

| Period | Where the shock is | Coefficient that applies | Effect on $y$ |
|---|---|---|---|
| 1 | $x_t$ | 0.5 | $0.5\times2=1.0$ |
| 2 | $x_{t-1}$ | 0.3 | $0.6$ |
| 3 | $x_{t-2}$ | 0.2 | $0.4$ |
| 4 | $x_{t-3}$ | 0.1 | $0.2$ |
| 5 | gone | none | $0$ |

Total over all periods: $1.0+0.6+0.4+0.2=2.2$. Lecture 21 says it this way: as time moves forward, the shock moves further into the past, so it passes through each coefficient in turn.

Now make the jump **permanent**. In period $s$, every slot from $x_t$ back to $x_{t-s+1}$ holds the higher value, so the effects stack:

| Period | 1 | 2 | 3 | 4 | 5 on |
|---|---|---|---|---|---|
| Effect on $y$ | 1.0 | 1.6 | 2.0 | 2.2 | 2.2 |

**Name it.** The temporary path is the **impulse response** ($\delta_sh$). The permanent path is the **cumulative response**. Both total to $(\sum\delta)h=1.1\times2=2.2$: the **long-run propensity** $LRP=\sum\delta=1.1$ per unit of $x$.

> **Exact problem (F2024 III.A).** $\widehat{starts}_t=20+1.0\,int_t-1.5\,int_{t-1}$. Rates rise from 5 to 7 for one month. Change in starts each month, and the total.

<details><summary>Answer</summary>

Quantity: the change in housing starts relative to the steady state of 17.5.
Month 1: shock in $int_t$: $1.0\times2=+2.0$. Month 2: shock in $int_{t-1}$: $-1.5\times2=-3.0$. Month 3: gone: $0$. Total $-1.0$.
</details>

> **Variant (F2025 III.B.2).** $\hat Y_t=0.70-0.35C_t-0.25C_{t-1}-0.10C_{t-2}-0.05C_{t-3}$, with $Y$ in percent GDP growth. A one-quarter climate shock $C=100$. Effects for the next four quarters?

<details><summary>Answer</summary>

$-35,\ -25,\ -10,\ -5$ percentage points of quarterly growth. The key also accepts $-34.3,\ -24.3,\ -9.3,\ -4.3$, which add the intercept 0.70. Those are predicted growth **levels**, not effects. If asked for the effect, give $-35$ and so on.
</details>

### The SE of the long-run effect needs covariances

**Smallest example.** Two lags, $\hat\delta_0$ and $\hat\delta_1$, each with SE 0.5, so each variance is 0.25. You want $se(\hat\delta_0+\hat\delta_1)$. By the variance rule (page 01):

$$\mathrm{Var}(\hat\delta_0+\hat\delta_1)=0.25+0.25+2\,\mathrm{Cov}(\hat\delta_0,\hat\delta_1)$$

If the covariance is $-0.2$ (common, because $x_t$ and $x_{t-1}$ move together), the variance is $0.10$ and the SE is **0.32**. Ignoring the covariance gives $\sqrt{0.5}=$ **0.71**, more than twice as big. The regression table doesn't print the covariance.

**Fix: reparameterize** (next section). Define $\theta=\sum\delta$, rewrite the model so $\theta$ is one coefficient, and read its SE off the output. For a long-run effect of a change $h$, the SE is $\lvert h\rvert\cdot se(\hat\theta)$.

> **Exact problem (F2024 III.A.4).** $se(\hat\beta_1+\hat\beta_2)=0.1$ from the reparameterized regression. The steady-state change from a 2-point permanent rise is $2(\hat\beta_1+\hat\beta_2)=-1.0$. 99% CI with $t_{0.995}=2.59$?

<details><summary>Answer</summary>

SE of the change $=2\times0.1=0.2$. CI $=-1.0\pm2.59(0.2)=[-1.52,\ -0.48]$. Housing starts fall in the long run, and zero is excluded.
</details>

> **Variant.** Same model, but rates rise permanently by 0.5. Long-run change and its SE?

<details><summary>Answer</summary>

$0.5\times(-0.5)=-0.25$ starts. SE $=0.5\times0.1=0.05$.
</details>

### Step 3: logs and testing

- In logs, the $\delta$'s are elasticities. A 50% jump in $x$ is $h=0.5$ (approximately) or $h=\log(1.5)$ (exactly).
- Many lags give collinear regressors with noisy individual $\delta$'s, but the LRP is often precise.
- "Do past values matter?" is $H_0:\delta_1=\cdots=\delta_q=0$ ($F$ test). "No long-run effect?" is $H_0:LRP=0$ (one restriction).

> **Check.** Individual lag coefficients are all insignificant, but the LRP is significant. Contradiction?

<details><summary>Answer and diagnose</summary>

**No.** $x_t,x_{t-1},\dots$ are highly correlated, so each separate $\delta$ is imprecise (page 04: VIF). Their sum is a combination where the collinearity largely cancels.

**If you called it a contradiction:** you're treating individual significance as a requirement for joint or combined significance (page 05).
</details>

---

## Long-run propensity and its standard error

**Start from:** reparameterization ([page 05](05-multiple-regression-inference.md#testing-a-linear-combination)).

**Move.** Make $\theta=\sum\delta$ a coefficient. Substitute $\delta_0=\theta-\delta_1-\cdots-\delta_q$ and collect:

$$y_t=\alpha_0+\theta x_t+\delta_1(x_{t-1}-x_t)+\cdots+\delta_q(x_{t-q}-x_t)+u_t$$

The coefficient on $x_t$ is $\hat\theta$, with its SE printed.

> **Predict.** With two lags, which three variables do you regress on?

<details><summary>Resolve</summary>

$x_t$, $(x_{t-1}-x_t)$ and $(x_{t-2}-x_t)$. The $x_t$ coefficient is the LRP.
</details>

> **Check (changed case).** You only want the SE of $\delta_0+\delta_1$ (the cumulative effect after one period) in the two-lag model. Which variables?

<details><summary>Answer and diagnose</summary>

$\theta=\delta_0+\delta_1$, so $\delta_0=\theta-\delta_1$. Regress on $x_t$, $(x_{t-1}-x_t)$ and $x_{t-2}$ (unchanged, since $\delta_2$ isn't part of $\theta$).

**If you subtracted $x_t$ from $x_{t-2}$ too:** only the lags inside $\theta$ get differenced.
</details>

---

## Time series assumptions vs cross-section

**Start from:** MLR.1–6 (page 04). Random sampling (MLR.2) made observations independent, and that can't hold when observations are consecutive months.

**Move.** Replace random sampling with explicit assumptions about how observations are connected over time:

| TS | Content | Compared with MLR |
|---|---|---|
| TS.1 | Linear in parameters; **stationary, weakly dependent** process | more than MLR.1 |
| TS.2 | No perfect collinearity | same as MLR.3 |
| TS.3 | **Strict exogeneity**: $E[u_t\mid\mathbf X]=0$, so $u_t$ is uncorrelated with past, present and future $x$ | more than MLR.4 |
| TS.4 | Homoskedasticity, $\mathrm{Var}(u_t\mid\mathbf X)=\sigma^2$ | conditions on all periods' $x$ |
| TS.5 | No serial correlation, $\mathrm{Corr}(u_t,u_s\mid\mathbf X)=0$ | random sampling gives this in cross-sections |
| TS.6 | Normality | like MLR.6 |

TS.1–3 ⇒ OLS unbiased. TS.1–5 ⇒ usual variance formula, BLUE. TS.1–6 ⇒ exact $t$ and $F$. Residuals and Newey–West SEs are consistent under TS.1–3.

### Strict exogeneity and lagged y

> **Predict.** $inf_t=\beta_0+\beta_1unem_t+\beta_2inf_{t-1}+u_t$. Does this satisfy strict exogeneity? Is OLS unbiased?

<details><summary>Resolve</summary>

**No, and no.** Today's shock $u_t$ raises $inf_t$, which is *next* period's regressor $inf_t$ in the equation for $t+1$. So $u_t$ is correlated with a future regressor, violating TS.3. OLS is **biased**.

It's still **consistent** if the series is stationary and weakly dependent and $u_t$ is uncorrelated with the *current* regressors (contemporaneous exogeneity).
</details>

> **Check (changed case).** $crime_t=\beta_0+\beta_1police_t+u_t$, and the city hires more police after a bad crime year. Strict exogeneity?

<details><summary>Answer and diagnose</summary>

**Fails.** A positive crime shock $u_t$ leads to more police in $t+1$, so $u_t$ is correlated with a future regressor. That's **feedback**, which breaks TS.3 even without a lagged $y$ in the equation.

**If you said it holds because there's no lagged $y$:** strict exogeneity is about $u_t$ and $x$ in *every* period, not just which variables appear.
</details>

---

## How this connects

- FDL → MA(1) → AR(1) → random walk: [chain 7](14-connecting-the-dots.md#chain-7-time-from-lags-to-unit-roots).
- The LRP's SE is the variance rule's "sum" case: [chain 2](14-connecting-the-dots.md#chain-2-one-variance-rule-six-standard-errors).

---

## When you see this

| Trigger in the question | What it means | What to do | Common miss |
|---|---|---|---|
| "increases for one period, then returns" | temporary shock | walk the shock through each lag slot: $\delta_0h,\ \delta_1h,\dots$, then 0 | stacking the coefficients (that's the permanent path) |
| "increases permanently" | permanent shock | cumulative sums: $\delta_0h,\ (\delta_0+\delta_1)h,\dots$ | stopping at the impact effect |
| "total effect of the temporary change" | sum of the impulse responses | $(\sum\delta)h$ | confusing it with "the new level each period" |
| "steady state" | $x$ constant forever | $\alpha_0+(\sum\delta)\bar x$ | forgetting the intercept here (it belongs in a level) |
| "SE of the long-run effect" | needs covariances | reparameterize so $\theta=\sum\delta$ is a coefficient; SE of the effect $=\lvert h\rvert\,se(\hat\theta)$ | adding the SEs or ignoring the covariance |
| "50% increase" in a log model | $\Delta\log x\approx0.5$ | multiply each $\delta$ by 0.5 | using 50 |
| "lagged y on the right side" | strict exogeneity fails | biased, but consistent if stationary | saying OLS is unbiased |
| "no unnecessary assumptions" for consistent residuals or Newey–West | minimal set | TS.1–TS.3 | adding TS.4 or TS.5 |

---

## Worked examples

**1. Fertility and the personal exemption (Wooldridge Ex. 10.4).** General fertility rate on the tax exemption and two lags.

<details><summary>Solution</summary>

Individual lag coefficients are imprecise, but the estimated LRP (about 0.10 births per 1,000 women per extra dollar of exemption) is statistically significant.
</details>

**2. Housing starts and interest rates (F2024 III.A).**

$$\widehat{starts}=20+1.0\,int_t-1.5\,int_{t-1}$$

> **Predict** the steady state at int = 5 and the path for a one-month rise to 7 before opening.

<details><summary>Solution</summary>

- Steady state at int = 5: $20+(1-1.5)(5)=17.5$.
- Temporary rise to 7 for one month: changes of +2.0, then −3.0, then 0. Total −1.0.
- Permanent rise to 7: 19.5 in the first month, then 16.5 forever. Change in steady state $=2(\hat\beta_1+\hat\beta_2)=-1.0$.

![Housing starts](../assets/11_housing_starts.png)
</details>

**3. R&D and patents in logs (F2023 III.A).** Coefficients 0.2, 0.1, 0.25, 0.4 on log R&D lagged 1 to 4 quarters.

<details><summary>Solution</summary>

A one-time 50% rise in R&D raises patents by $0.2(50\%)=10\%$ next quarter, with SE $=0.5\cdot se(\hat\delta_1)$. A permanent 50% rise ends at $0.5(0.95)=47.5\%$.
</details>

**4. Gas prices and transit (Class Exercise 24).** Lag coefficients (2, 1, 0.5) and a 2-dollar one-week price rise.

<details><summary>Solution</summary>

The impulse response is 4, 2, 1, 0. The cumulative response, which is also the path for a permanent 2-dollar rise, is 4, 6, 7, 7.
</details>

> **Source check (F2024 II.5).** The exam asks: "If a model violates TS.4, then it must also violate MLR.5." The key marks it **true**, "because TS.4 is stronger." TS.4 conditions on *every* period's regressors, so it's the **stronger** assumption: TS.4 implies $\mathrm{Var}(u_t\mid x_t)=\sigma^2$, not the reverse. When a stronger assumption fails, the weaker one can still hold, so the statement is **false**. So the key has the implication backwards: its own reason ("TS.4 is stronger") supports **false**. The reverse statement ("if contemporaneous homoskedasticity fails, TS.4 fails") is the true one.

---

## Practice

<details><summary>Inflation on unemployment and last period's inflation. Unbiased? Consistent?</summary>

Not unbiased: lagged inflation violates strict exogeneity. Consistent if the data are stationary and weakly dependent and the error is contemporaneously exogenous.
</details>

<details><summary>True or false: if TS.4 fails, contemporaneous homoskedasticity (the time series version of MLR.5) also fails.</summary>

False. TS.4 is the stronger assumption, so it can fail while the weaker one holds. The true direction: if contemporaneous homoskedasticity fails, TS.4 fails.
</details>

<details><summary>Lags (0.5, 0.3, 0.2). A one-period shock of h = 10. What is the total effect over all periods?</summary>

$(0.5+0.3+0.2)(10)=10$, spread as 5, 3, 2.
</details>

### Three levels

**(a) Same as lecture.** $\widehat{starts}_t=20+1.0\,int_t-1.5\,int_{t-1}$. Rates rise permanently from 5 to 7. Predicted starts in the first three months. (F2024 III.A.3)

<details><summary>Answer</summary>

Month 1: $20+7-7.5=19.5$. Months 2 and 3: $20+7-10.5=16.5$.
</details>

**(b) Numbers changed.** $\widehat{starts}_t=15+0.8\,int_t-1.2\,int_{t-1}$, steady rate 4, one-month rise to 6. Steady state, monthly changes, total.

<details><summary>Answer</summary>

Steady state: $15+(0.8-1.2)(4)=13.4$. Changes: $+1.6$, then $-2.4$, then 0. Total $-0.8$.
</details>

**(c) Reworded.** "Patents respond to R&D with a delay of one to four quarters, with log-log coefficients 0.2, 0.1, 0.25 and 0.4. Management doubles R&D forever." Long-run percent change in patents? (F2023 III.A.2)

<details><summary>Answer</summary>

Quantity: the long-run percent change in patents. The long-run elasticity is $0.2+0.1+0.25+0.4=0.95$.

- Elasticity rule: a 100% rise in R&D gives about $0.95\times100\%=$ **95%** more patents.
- Exact: $\Delta\log Pat=0.95\log2=0.658$ log points, so patents multiply by $2^{0.95}=1.93$: **+93%**.

Don't report 0.658 as "66%". Log points are not percent once the change is this large. The exam's 50% case uses $\Delta\log RD\approx0.5$, giving 47.5%.
</details>

**Real exam questions:** F2024 III.A.1–4 (housing starts: steady state, temporary vs permanent, SE of the steady-state change), F2023 III.A.1–2 (R&D impulse and cumulative responses), F2025 III.B.1–2 (climate shocks; CI for realized growth), F2025 II.1 (TS vs MLR assumptions), F2024 II.1 and F2023 II.1 (minimal assumptions), F2024 II.5 (TS.4 true/false), F2024 II.7.a (lagged inflation: consistent but not unbiased).

---

[← Instrumental variables](10-instrumental-variables.md) · [Map](../README.md) · [Next: Trends & persistence →](12-trends-persistence-spurious-regression.md)
