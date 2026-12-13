# 12 · Trends, Persistence, Spurious Regression & Serial Correlation

> Lectures 22–23 · Wooldridge Ch. 10.5, 11, 12, 18.2–18.3 · [Back to the map](../README.md)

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

$$\text{Linear: } y_t=\beta_0+\beta_1x_t+\beta_2t+u_t \qquad \text{Exponential: } \log y_t=\beta_0+\beta_1\log x_t+\beta_2t+u_t$$

- Linear trend = constant increments. Exponential = curving up, constant **percent** growth ($\beta_2$ ≈ growth per period).
- Two trending series look related even when they are not. Controlling for $t$ removes the common trend.

## Seasonality

![Trend and seasonality](../assets/12_trend_season.png)

$$y_t=\beta_0+\beta_1x_t+\beta_2t+\beta_3Q2_t+\beta_4Q3_t+\beta_5Q4_t+u_t$$

- Omit one season (Q1 is the base). Monthly data need 11 dummies.
- Seasonally adjusted and detrended data give **the same slope** as including the trend and dummies (partialling out, [topic 04](04-multiple-regression-estimation.md#partialling-out-frischwaughlovell)). Only the intercept can differ.
- Controlling for trend and seasonality does **not** guarantee stationary residuals: a random walk stays non-stationary.

## Stationarity and persistence

- **Stationary:** the distribution doesn't shift over time (constant mean and variance; covariances depend only on the gap between periods).
- **Weakly dependent:** $\operatorname{Corr}(x_t,x_{t+h})\to0$ as $h\to\infty$.

![MA, AR, random walk](../assets/12_processes.png)

| Process | Form | Behavior |
|---|---|---|
| MA(1) | $y_t=e_t+\alpha e_{t-1}$ | stationary; memory of one period |
| AR(1) | $y_t=\rho y_{t-1}+e_t,\ \lvert\rho\rvert<1$ | stationary; $\operatorname{Corr}(y_t,y_{t+h})=\rho^h$; shocks decay |
| Random walk | $y_t=y_{t-1}+e_t$ | **unit root**; $\operatorname{Var}(y_t)=t\sigma^2$; shocks are permanent |
| Random walk + drift | $y_t=\alpha+y_{t-1}+e_t$ | trend plus unit root |

**Fix for a unit root: first-difference.** $\Delta y_t=y_t-y_{t-1}$. A random walk becomes white noise. Logs then differences give growth rates: $100\Delta\log y_t\approx\%\Delta y_t$.

## Spurious regression

Regressing one non-stationary series on another can produce a large, "significant" relationship even when the series are independent. It violates the stationarity part of TS.1.

![Spurious regression](../assets/12_spurious.png)

Warning signs: residuals that wander and rarely cross zero, and a suspiciously high $R^2$ with trending data. Exception: **cointegration**, when two unit-root series share a common stochastic trend so the residual is stationary.

## The Dickey–Fuller test

$$\Delta\hat u_t=\alpha+\theta\,\hat u_{t-1}+\varepsilon_t,\qquad\theta=\rho-1$$

$$H_0:\theta=0\ \text{(unit root, non-stationary)}\qquad H_1:\theta<0\ \text{(stationary)}$$

- One-sided t test, but with Dickey–Fuller critical values (more negative than normal):

| | 10% | 5% | 1% |
|---|---|---|---|
| Intercept only | −2.57 | −2.86 | −3.43 |
| Intercept + trend | −3.12 | −3.41 | −3.96 |
| (Normal, for comparison) | −1.28 | −1.645 | −2.33 |

- **Fail to reject** ⇒ residuals non-stationary ⇒ the levels regression is likely spurious ⇒ difference the data.
- **Reject** ⇒ residuals stationary ⇒ less worry about spuriousness.
- Augmented DF adds lags of $\Delta\hat u$ to absorb serial correlation.

## Serial correlation

$\operatorname{Corr}(u_t,u_s)\ne0$: TS.5 fails.

- Under strict exogeneity, OLS is still **unbiased and consistent**. Classical **and** robust SEs are wrong (usually too small when $\rho>0$).
- With a lagged $y$ regressor **and** serially correlated errors, OLS is inconsistent.

**AR(1) test:**
1. Run OLS, save $\hat u_t$.
2. Regress $\hat u_t=\rho_0+\rho_1\hat u_{t-1}+v_t$.
3. Test $H_0:\rho_1=0$ with $t=\hat\rho_1/se(\hat\rho_1)$.

Alternatives: Durbin–Watson ($DW\approx2(1-\hat\rho)$, so 2 means none); Breusch–Godfrey (regress $\hat u_t$ on all $x$'s and several lagged residuals, F test; needed when lagged $y$ is a regressor).

**What to do:** keep the OLS point estimates and use **Newey–West (HAC)** SEs, which are robust to both heteroskedasticity and autocorrelation. GLS for AR(1) errors (transform $y_t-\rho y_{t-1}$, $x_t-\rho x_{t-1}$) can add efficiency.

```mermaid
flowchart LR
  Q{What can go wrong with u?} -->|nothing| C[Classical SEs]
  Q -->|heteroskedasticity only| W[Robust WHE SEs]
  Q -->|serial correlation possible| N[Newey-West HAC SEs]
```

## Forecasting with autoregressive models

$$y_t=a+\rho y_{t-1}+bx_t+u_t \qquad y^*=\frac{a+b\bar x}{1-\rho}\ \ (\lvert\rho\rvert<1)$$

- Forecast step by step: the first step uses the last actual $y$, each later step uses the previous forecast; set future shocks to zero.
- A one-time change $h$ in $x$ gives responses $bh,\ \rho bh,\ \rho^2bh,\dots$ that fade but never reach zero (unlike an FDL). A permanent change has long-run effect $bh/(1-\rho)$.
- AR(1) forecast: $E[y_{t+h}\mid y_t]=\rho^hy_t$.

---

## Worked examples

**1. Computing power and electricity (Gillen practice final).** Both series grow exponentially, so regress $\log(Electric)$ on $\log(Compute)$ and a time trend. A Dickey–Fuller test on the residuals gives p = 0.60: fail to reject the unit root, so the residuals are non-stationary and the regression is spurious.

**2. Mortgage debt and house prices (Gillen practice final).** The residual plot crosses zero only twice in 50 years, a visual sign of non-stationarity. DF p = 0.63 confirms it. The fix is $\Delta\ln debt_t=\beta_0+\beta_1\Delta\ln hpi_t+u_t$, where $\beta_1$ is the elasticity of debt growth with respect to house-price growth.

**3. Serial correlation test (Gillen practice final).** Regressing $\hat u_t$ on $\hat u_{t-1}$ gives 0.10 (SE 0.10): t = 1, p = 0.32. Not significant, but Newey–West SEs are still the safe choice since they are valid either way.

**4. Transit forecast (Class Exercise 24).** $\hat y_t=4+2\,gas_t+0.5\,y_{t-1}$, starting from 24 with gas = 6, 4, 4:

![ADL forecast](../assets/12_adl_forecast.png)

Forecasts 28, 26, 25, returning toward the steady state $(4+2\cdot4)/0.5=24$. The residual autocorrelation is 0.60 with SE 0.10: t = 6, clear serial correlation, so slopes are still unbiased (under strict exogeneity) but inference needs HAC SEs.

**5. Phillips curve (Wooldridge Ex. 10.1, 11.5).** A static regression of inflation on unemployment in levels has serially correlated, persistent residuals. Rewriting in changes of inflation gives the expectations-augmented Phillips curve with much better-behaved errors.

---

## Practice

<details><summary>True or false: HAC standard errors fix a spurious regression.</summary>

False. HAC fixes inference for serial correlation in stationary data. A spurious regression needs differencing (or cointegration).
</details>

<details><summary>Your DF statistic is −3.1 with an intercept only. Conclusion at 5%?</summary>

−3.1 < −2.86, so reject the unit root at 5%: the series (or residuals) look stationary.
</details>

---

[← Time series foundations](11-time-series-foundations-distributed-lags.md) · [Map](../README.md) · [Next: Problem-solving playbook →](13-problem-solving-playbook.md)
