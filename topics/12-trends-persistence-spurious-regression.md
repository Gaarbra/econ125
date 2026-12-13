# 12 · Trends, Persistence, Spurious Regression & Serial Correlation

> Lectures 22–23 · Wooldridge Ch. 10.5, 11, 12, 18.2–18.3 · [Back to the map](../README.md)
>
> Format: **Start from** → **Predict** (commit first) → **Resolve** → **Check** on a changed case → **Diagnose** if you miss. Full explanation on [page 01](01-probability-and-distributions.md).

```mermaid
flowchart TD
  P[Plot the series] --> TR{Trend?}
  TR -->|linear| T1[Add t]
  TR -->|exponential| T2[Use log y and add t]
  P --> SE{Seasonal?}
  SE -->|yes| S1[Add Q2, Q3, Q4 dummies]
  T1 --> DF[Dickey-Fuller test on residuals]
  T2 --> DF
  S1 --> DF
  DF -->|fail to reject: unit root| DIFF[Spurious risk: first-difference the data]
  DF -->|reject: stationary| AR[Test residuals for serial correlation]
  DIFF --> AR
  AR --> NW[Report Newey-West HAC standard errors]
```

---

## Trends

**Start from:** omitted variable bias (page 04). A variable related to both $x$ and $y$ that you leave out biases the slope.

**Move.** Time itself can be that variable. If both series grow over time for unrelated reasons, $t$ is correlated with both, so leaving it out creates a spurious relationship. Add $t$ as a control:

$$\text{Linear: } y_t=\beta_0+\beta_1x_t+\beta_2t+u_t \qquad \text{Exponential: } \log y_t=\beta_0+\beta_1\log x_t+\beta_2t+u_t$$

> **Predict.** A series grows from 100 to 110 to 121 to 133. Linear or exponential trend? What's $\beta_2$ in the right model, with units?

<details><summary>Resolve</summary>

**Exponential:** the increments grow (10, 11, 12), but the *percent* growth is constant at 10%. Use $\log y$ with $t$: $\beta_2\approx0.095$ ($=\log1.1$), about **10% growth per period**.

If you said linear: a linear trend means constant *increments*, and these increments rise.
</details>

> **Check (changed case).** Electricity use and computing power both grow exponentially. You regress $\log(Electric)$ on $\log(Compute)$ without a trend and get a huge, significant elasticity. What's the problem, and what's the first fix?

<details><summary>Answer and diagnose</summary>

Both share an upward trend, so the slope picks up "both grew over time." First fix: **add $t$**. If the residuals are still non-stationary, the regression may be spurious (below).

**If you said "it's fine because $t$ is huge":** a big $t$ with trending data is exactly the warning sign.
</details>

---

## Seasonality

**Start from:** category dummies (page 07) and FWL (page 04).

![Trend and seasonality](../assets/12_trend_season.png)

**Move.** Seasons are categories, so they get dummies, with one season omitted as the base:

$$y_t=\beta_0+\beta_1x_t+\beta_2t+\beta_3Q2_t+\beta_4Q3_t+\beta_5Q4_t+u_t$$

> **Predict.** Monthly data: how many seasonal dummies?

<details><summary>Resolve</summary>

**11** with an intercept. Including all 12 is the dummy trap.
</details>

> **Predict.** You seasonally adjust and detrend both $y$ and $x$ first, then regress one on the other. Compared with including $t$ and the dummies, is the slope on $x$ the same or different?

<details><summary>Resolve</summary>

**The same.** Detrending and seasonally adjusting *is* partialling out $t$ and the dummies, which is FWL ([topic 04](04-multiple-regression-estimation.md#partialling-out-frischwaughlovell)). Only the intercept can differ.
</details>

Controlling for trend and seasonality does **not** guarantee stationary residuals: a random walk stays non-stationary.

---

## Stationarity and persistence

**Start from:** the LLN and CLT (page 01) need the data to come from one fixed distribution and to not be too strongly connected.

**Move.** Time series replaces "random sample" with two properties that keep averages well-behaved:
- **Stationary:** the distribution doesn't shift over time (constant mean and variance; covariances depend only on the gap between periods).
- **Weakly dependent:** $\mathrm{Corr}(x_t,x_{t+h})\to0$ as $h\to\infty$. Far-apart observations are nearly independent.

![MA, AR, random walk](../assets/12_processes.png)

| Process | Form | Behavior |
|---|---|---|
| MA(1) | $y_t=e_t+\alpha e_{t-1}$ | stationary; memory of one period |
| AR(1) | $y_t=\rho y_{t-1}+e_t,\ \lvert\rho\rvert<1$ | stationary; $\mathrm{Corr}(y_t,y_{t+h})=\rho^h$; shocks decay |
| Random walk | $y_t=y_{t-1}+e_t$ | **unit root**; $\mathrm{Var}(y_t)=t\sigma^2$; shocks are permanent |
| Random walk + drift | $y_t=\alpha+y_{t-1}+e_t$ | trend plus unit root |

> **Predict.** AR(1) with $\rho=0.8$. What is the correlation between $y_t$ and $y_{t+3}$? What about $\rho=1$?

<details><summary>Resolve</summary>

$0.8^3=$ **0.512**. Each period passes on a fraction 0.8 of the last, so after 3 periods the share is $0.8^3$.

At $\rho=1$ nothing decays: today's value carries every past shock at full strength forever. That's a **random walk** (a unit root), and it isn't weakly dependent.
</details>

> **Check (changed case).** Random walk starting at $y_0=0$ with $\mathrm{Var}(e)=4$. What is $\mathrm{Var}(y_{25})$? Does the variance settle down?

<details><summary>Answer and diagnose</summary>

$y_{25}=e_1+\dots+e_{25}$, a sum of 25 independent shocks: $\mathrm{Var}=25\times4=$ **100**. It grows without bound, so the series is **not stationary**.

**If you said 4:** you treated $y_t$ as one shock. A random walk accumulates all of them.
</details>

**Fix for a unit root: first-difference.** $\Delta y_t=y_t-y_{t-1}=e_t$. A random walk becomes white noise. Logs then differences give growth rates: $100\Delta\log y_t\approx\%\Delta y_t$.

---

## Spurious regression

**Start from:** random walks wander far from their start, with variance growing like $t$.

**Move.** Two *independent* random walks each wander. Over any finite stretch, one may happen to drift up while the other drifts up too. OLS sees co-movement and reports it, and the usual $t$ distribution doesn't apply because the data violate the stationarity part of TS.1.

![Spurious regression](../assets/12_spurious.png)

> **Predict.** You regress one independent random walk on another, 100 periods. Roughly how often will the slope be "significant at 5%" using the usual $t$?

<details><summary>Resolve</summary>

**Far more than 5%**, typically well over half the time. The residuals inherit the random walks' persistence, so the classical SE is much too small.
</details>

Warning signs: residuals that wander and rarely cross zero, and a suspiciously high $R^2$ with trending data.

Exception: **cointegration**, when two unit-root series share a common stochastic trend, so a combination of them (the residual) is stationary. Then the levels regression is meaningful.

---

## The Dickey–Fuller test

**Start from:** a unit root is $\rho=1$ in $u_t=\rho u_{t-1}+\varepsilon_t$.

**Move.** Subtract $u_{t-1}$ from both sides so the null becomes "a coefficient equals 0":

$$\Delta\hat u_t=\alpha+\theta\,\hat u_{t-1}+\varepsilon_t,\qquad\theta=\rho-1$$

$$H_0:\theta=0\ \text{(unit root, non-stationary)}\qquad H_1:\theta<0\ \text{(stationary)}$$

> **Predict.** Why can't you use the usual normal critical value (−1.645 at 5%)?

<details><summary>Resolve</summary>

Under $H_0$ the regressor $\hat u_{t-1}$ is a random walk, so the CLT doesn't apply and the $t$ statistic has a different, left-shifted distribution. You need **Dickey–Fuller critical values**, which are more negative.

| | 10% | 5% | 1% |
|---|---|---|---|
| Intercept only | −2.57 | −2.86 | −3.43 |
| Intercept + trend | −3.12 | −3.41 | −3.96 |
| (Normal, for comparison) | −1.28 | −1.645 | −2.33 |
</details>

- **Fail to reject** ⇒ non-stationary ⇒ the levels regression is likely spurious ⇒ difference the data.
- **Reject** ⇒ stationary ⇒ less worry about spuriousness.
- **Augmented DF** adds lags of $\Delta\hat u$ to absorb serial correlation.

> **Check (changed case).** DF statistic $-2.5$ with intercept only. Conclusion at 10%? At 5%? Watch the direction of the comparison.

<details><summary>Answer and diagnose</summary>

$-2.5>-2.57$, so **fail to reject at 10%** (and therefore at 5%). The series looks non-stationary.

**If you rejected because 2.5 > 2.57 "in size":** it isn't, and the test is one-sided to the left. You reject only when the statistic is *more negative* than the critical value.
</details>

> **Source check: residuals need different critical values.** The table above is for testing a series you **observe**. When you test **residuals from a regression** (to check for spurious regression or cointegration), OLS has already made the residuals as stationary-looking as possible, so Wooldridge (§18.4, Table 18.4) uses stricter **Engle–Granger** critical values: with two variables and an intercept, **−3.04 (10%), −3.34 (5%), −3.90 (1%)**; with a trend, −3.50, −3.78, −4.32. A key that uses −2.86 on regression residuals is too lenient. The example p-values below (0.60, 0.63) are far from any cutoff, so the conclusion doesn't change there.

---

## Serial correlation

**Start from:** the SE formulas assume the errors are uncorrelated across observations (TS.5).

$\mathrm{Corr}(u_t,u_s)\ne0$: TS.5 fails.

> **Predict.** Under strict exogeneity, serial correlation makes OLS (a) biased, (b) inconsistent, (c) have wrong SEs. Which?

<details><summary>Resolve</summary>

**(c) only.** Unbiasedness and consistency don't use TS.5. Classical **and** robust (WHE) SEs are wrong: with $\rho>0$ and a persistent $x$, usually too small, because consecutive errors repeat information, so you have less independent data than $n$ suggests.

Exception: with a lagged $y$ regressor **and** serially correlated errors, OLS is inconsistent, since $y_{t-1}$ contains $u_{t-1}$, which is correlated with $u_t$.
</details>

**AR(1) test:**
1. Run OLS, save $\hat u_t$.
2. Regress $\hat u_t=\rho_0+\rho_1\hat u_{t-1}+v_t$.
3. Test $H_0:\rho_1=0$ with $t=\hat\rho_1/se(\hat\rho_1)$.

Alternatives: Durbin–Watson ($DW\approx2(1-\hat\rho)$, so 2 means none); Breusch–Godfrey (regress $\hat u_t$ on all $x$'s and several lagged residuals, $F$ test; needed when lagged $y$ is a regressor).

> **Check.** $DW=0.8$. What is $\hat\rho$ roughly, and which direction is the serial correlation?

<details><summary>Answer and diagnose</summary>

$0.8\approx2(1-\hat\rho)$ ⇒ $\hat\rho\approx0.6$: **positive** serial correlation.

**If you said negative because 0.8 is below 2:** DW below 2 means positive correlation; above 2 means negative.
</details>

**What to do:** keep the OLS point estimates and use **Newey–West (HAC)** SEs, which are robust to both heteroskedasticity and autocorrelation. GLS for AR(1) errors (transform $y_t-\rho y_{t-1}$, $x_t-\rho x_{t-1}$) can add efficiency.

```mermaid
flowchart LR
  Q{What can go wrong with u?} -->|nothing| C[Classical SEs]
  Q -->|heteroskedasticity only| W[Robust WHE SEs]
  Q -->|serial correlation possible| N[Newey-West HAC SEs]
```

> **Check.** True or false: HAC standard errors fix a spurious regression.

<details><summary>Answer and diagnose</summary>

**False.** HAC fixes inference for serial correlation in *stationary* data. A spurious regression is a unit-root problem and needs differencing (or cointegration).

**If you said true:** you're grouping "persistent residuals" into one problem. A stationary AR(1) with $\rho=0.6$ and a random walk with $\rho=1$ need different fixes.
</details>

---

## Forecasting with autoregressive models

**Start from:** the steady state of an FDL (page 11) and the AR(1) decay $\rho^h$.

**Move.** Put a lagged $y$ in the model and solve for the level where nothing changes ($y_t=y_{t-1}=y^*$):

$$y_t=a+\rho y_{t-1}+bx_t+u_t \qquad y^*=\frac{a+b\bar x}{1-\rho}\ \ (\lvert\rho\rvert<1)$$

> **Predict.** $\hat y_t=4+2\,gas_t+0.5\,y_{t-1}$, with the last actual $y=24$. Gas will be 6, then 4, then 4. Forecast three periods.

<details><summary>Resolve</summary>

- Period 1: $4+2(6)+0.5(24)=28$.
- Period 2: $4+2(4)+0.5(28)=26$.
- Period 3: $4+2(4)+0.5(26)=25$.

Each step uses the *previous forecast* in place of $y_{t-1}$, with future shocks set to 0. The path heads back to the steady state $(4+2\cdot4)/(1-0.5)=24$.

![ADL forecast](../assets/12_adl_forecast.png)
</details>

> **Check (changed case).** Same model, but gas rises permanently from 4 to 6. What's the long-run change in $y$? Compare it with the immediate change.

<details><summary>Answer and diagnose</summary>

Immediate: $b\,h=2(2)=4$. Long run: $bh/(1-\rho)=4/0.5=$ **8**. The lagged $y$ keeps passing part of each increase forward.

**If you said 4:** that's the impact effect. With a lagged $y$, effects accumulate as $bh(1+\rho+\rho^2+\cdots)$.
</details>

- A one-time change $h$ in $x$ gives responses $bh,\ \rho bh,\ \rho^2bh,\dots$ that fade but never reach exactly zero (unlike an FDL).
- AR(1) forecast: $E[y_{t+h}\mid y_t]=\rho^hy_t$.

---

## Worked examples

**1. Computing power and electricity (Gillen practice final).** Both series grow exponentially.

<details><summary>Solution</summary>

Regress $\log(Electric)$ on $\log(Compute)$ and a time trend. A Dickey–Fuller test on the residuals gives $p=0.60$: fail to reject the unit root, so the residuals are non-stationary and the regression is spurious.
</details>

**2. Mortgage debt and house prices (Gillen practice final).** The residual plot crosses zero only twice in 50 years.

<details><summary>Solution</summary>

A visual sign of non-stationarity. DF $p=0.63$ confirms it. The fix is $\Delta\ln debt_t=\beta_0+\beta_1\Delta\ln hpi_t+u_t$, where $\beta_1$ is the elasticity of debt growth with respect to house-price growth.
</details>

**3. Serial correlation test (Gillen practice final).** Regressing $\hat u_t$ on $\hat u_{t-1}$ gives 0.10 (SE 0.10).

<details><summary>Solution</summary>

$t=1$, $p=0.32$. Not significant, but Newey–West SEs are still the safe choice, since they're valid either way.
</details>

**4. Transit forecast (Class Exercise 24).** $\hat y_t=4+2\,gas_t+0.5\,y_{t-1}$, starting from 24 with gas = 6, 4, 4.

<details><summary>Solution</summary>

Forecasts 28, 26, 25, returning toward the steady state $(4+2\cdot4)/0.5=24$. The residual autocorrelation is 0.60 with SE 0.10: $t=6$, clear serial correlation, so slopes are still unbiased (under strict exogeneity) but inference needs HAC SEs.
</details>

**5. Phillips curve (Wooldridge Ex. 10.1, 11.5).**

<details><summary>Solution</summary>

A static regression of inflation on unemployment in levels has serially correlated, persistent residuals. Rewriting in changes of inflation gives the expectations-augmented Phillips curve with much better-behaved errors.
</details>

---

## Practice

<details><summary>True or false: HAC standard errors fix a spurious regression.</summary>

False. HAC fixes inference for serial correlation in stationary data. A spurious regression needs differencing (or cointegration).
</details>

<details><summary>Your DF statistic is −3.1 with an intercept only, on an observed series. Conclusion at 5%? What if it's on regression residuals?</summary>

Observed series: $-3.1<-2.86$, so reject the unit root at 5%; the series looks stationary. Regression residuals: the Engle–Granger 5% value is $-3.34$, and $-3.1>-3.34$, so fail to reject; the regression may be spurious.
</details>

<details><summary>AR(1) with ρ = 0.9 and y today = 10 (mean zero). Forecast for 2 periods ahead?</summary>

$0.9^2\times10=8.1$.
</details>

---

[← Time series foundations](11-time-series-foundations-distributed-lags.md) · [Map](../README.md) · [Next: Problem-solving playbook →](13-problem-solving-playbook.md)
