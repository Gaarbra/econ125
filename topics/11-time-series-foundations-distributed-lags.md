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

## Worked examples

**1. Fertility and the personal exemption (Wooldridge Ex. 10.4).** General fertility rate on the tax exemption and two lags.

<details><summary>Solution</summary>

Individual lag coefficients are imprecise, but the estimated LRP (about 0.10 births per 1,000 women per extra dollar of exemption) is statistically significant.
</details>

**2. Housing starts and interest rates (Gillen practice final).**

$$\widehat{starts}=20+1.0\,int_t-1.5\,int_{t-1}$$

> **Predict** the steady state at int = 5 and the path for a one-month rise to 7 before opening.

<details><summary>Solution</summary>

- Steady state at int = 5: $20+(1-1.5)(5)=17.5$.
- Temporary rise to 7 for one month: changes of +2.0, then −3.0, then 0. Total −1.0.
- Permanent rise to 7: 19.5 in the first month, then 16.5 forever. Change in steady state $=2(\hat\beta_1+\hat\beta_2)=-1.0$.

![Housing starts](../assets/11_housing_starts.png)
</details>

**3. R&D and patents in logs (Gillen practice final).** Coefficients 0.2, 0.1, 0.25, 0.4 on log R&D lagged 1 to 4 quarters.

<details><summary>Solution</summary>

A one-time 50% rise in R&D raises patents by $0.2(50\%)=10\%$ next quarter, with SE $=0.5\cdot se(\hat\delta_1)$. A permanent 50% rise ends at $0.5(0.95)=47.5\%$.
</details>

**4. Gas prices and transit (Class Exercise 24).** Lag coefficients (2, 1, 0.5) and a 2-dollar one-week price rise.

<details><summary>Solution</summary>

The impulse response is 4, 2, 1, 0. The cumulative response, which is also the path for a permanent 2-dollar rise, is 4, 6, 7, 7.
</details>

> **Source check.** Watch statements like "if TS.4 fails, then (contemporaneous) homoskedasticity also fails." TS.4 conditions on *every* period's regressors, so it's the **stronger** assumption: TS.4 implies $\mathrm{Var}(u_t\mid x_t)=\sigma^2$, not the reverse. When a stronger assumption fails, the weaker one can still hold, so the statement is **false**. If a key marks it true, it has the implication backwards. The reverse statement ("if contemporaneous homoskedasticity fails, TS.4 fails") is the true one.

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

---

[← Instrumental variables](10-instrumental-variables.md) · [Map](../README.md) · [Next: Trends & persistence →](12-trends-persistence-spurious-regression.md)
