# 11 · Time Series Foundations & Distributed Lags

> Lectures 21–22 · Wooldridge Ch. 10–11 · [Back to the map](../README.md)

Time series observations are ordered and connected: today depends on yesterday. That changes both the assumptions and the interpretation.

---

## Static vs distributed lag models

**Static:** $y_t=\beta_0+\beta_1x_t+u_t$. Only today's $x$ matters, interpreted like a cross-section.

**Finite distributed lag (FDL):**

$$y_t=\alpha_0+\delta_0x_t+\delta_1x_{t-1}+\cdots+\delta_qx_{t-q}+u_t$$

| Concept | Formula |
|---|---|
| Impact propensity | $\delta_0$ |
| Temporary one-period shock $h$ | effect $s$ periods later $=\delta_sh$ (impulse response), then back to 0 |
| Permanent shock $h$ | effect $s$ periods later $=(\delta_0+\cdots+\delta_s)h$ (cumulative response) |
| Long-run propensity (LRP) | $\delta_0+\delta_1+\cdots+\delta_q$ |
| Steady state | $\bar y=\alpha_0+(\sum\delta)\bar x$ |
| Total effect of a temporary shock | $(\sum\delta)h$, the sum of the impulse responses |

![Impulse vs cumulative](../assets/11_impulse_cumulative.png)

- In logs, the $\delta$'s are elasticities. A 50% jump in $x$ is $h=0.5$ (approx.) or $h=\log(1.5)$ (exact).
- Many lags ⇒ collinear lags with noisy individual $\delta$'s, but the LRP is often precise.
- "Do past values matter?" is $H_0:\delta_1=\cdots=\delta_q=0$ (F test). "No long-run effect?" is $H_0:LRP=0$ (one restriction).

## Long-run propensity and its standard error

Reparameterize with $\theta=\sum\delta$ ([same trick as topic 05](05-multiple-regression-inference.md#testing-a-linear-combination)):

$$y_t=\alpha_0+\theta x_t+\delta_1(x_{t-1}-x_t)+\cdots+\delta_q(x_{t-q}-x_t)+u_t$$

The coefficient on $x_t$ is $\hat\theta$, with its SE printed.

## Time series assumptions vs cross-section

| TS | Content | Compared with MLR |
|---|---|---|
| TS.1 | Linear in parameters; **stationary, weakly dependent** process | more than MLR.1 |
| TS.2 | No perfect collinearity | same as MLR.3 |
| TS.3 | **Strict exogeneity**: $E[u_t\mid\mathbf X]=0$, so $u_t$ is uncorrelated with past, present and future $x$ | more than MLR.4 |
| TS.4 | Homoskedasticity, $\operatorname{Var}(u_t\mid\mathbf X)=\sigma^2$ | stronger than MLR.5 |
| TS.5 | No serial correlation, $\operatorname{Corr}(u_t,u_s\mid\mathbf X)=0$ | random sampling gives this in cross-sections |
| TS.6 | Normality | like MLR.6 |

- TS.1–3 ⇒ OLS unbiased. TS.1–5 ⇒ usual variance formula, BLUE. TS.1–6 ⇒ exact t and F.
- **Residuals and Newey–West SEs are consistent under TS.1–3 only.**
- **Lagged $y$ as a regressor** violates strict exogeneity (today's shock becomes tomorrow's regressor) ⇒ OLS is biased, but consistent under stationarity and contemporaneous exogeneity.
- Feedback (policy reacting to past $y$) also breaks strict exogeneity.

---

## Worked examples

**1. Fertility and the personal exemption (Wooldridge Ex. 10.4).** General fertility rate on the tax exemption and two lags. Individual lag coefficients are imprecise, but the estimated LRP (about 0.10 births per 1,000 women per extra dollar) is statistically significant.

**2. Housing starts and interest rates (Gillen practice final).**

$$\widehat{starts}=20+1.0\,int_t-1.5\,int_{t-1}$$

- Steady state at int = 5: $20+(1-1.5)(5)=17.5$.
- Temporary rise to 7 for one month: changes of +2.0, then −3.0, then 0. Total −1.0.
- Permanent rise to 7: 19.5 in the first month, then 16.5 forever. Change in steady state $=2(\hat\beta_1+\hat\beta_2)=-1.0$.

![Housing starts](../assets/11_housing_starts.png)

**3. R&D and patents in logs (Gillen practice final).** Lag coefficients 0.2, 0.1, 0.25, 0.4 on lagged log R&D. A one-time 50% rise in R&D raises patents by $0.2(50\%)=10\%$ next quarter, SE $=0.5\cdot se(\hat\delta_1)$. A permanent 50% rise ends at $0.5(0.95)=47.5\%$.

**4. Gas prices and transit (Class Exercise 24).** With lag coefficients (2, 1, 0.5) and a \$2 one-week price rise, the impulse response is 4, 2, 1, 0. The cumulative response, which is also the path for a permanent \$2 rise, is 4, 6, 7, 7.

---

## Practice

<details><summary>Inflation on unemployment and last period's inflation. Unbiased? Consistent?</summary>

Not unbiased: lagged inflation violates strict exogeneity. Consistent if the data are stationary and weakly dependent and the error is contemporaneously exogenous.
</details>

<details><summary>True or false: if TS.4 fails, MLR.5 also fails.</summary>

True. TS.4 conditions on all periods' regressors, so it is the stronger assumption.
</details>

---

[← Instrumental variables](10-instrumental-variables.md) · [Map](../README.md) · [Next: Trends & persistence →](12-trends-persistence-spurious-regression.md)
