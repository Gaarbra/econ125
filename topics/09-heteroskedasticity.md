# 09 · Heteroskedasticity, Robust SEs, WLS & FGLS

> Lectures 19–20 · Wooldridge Ch. 8 · [Back to the map](../README.md)

Heteroskedasticity: $\operatorname{Var}(u\mid\mathbf x)$ changes with $\mathbf x$. MLR.5 fails.

![Heteroskedastic scatter](../assets/09_hetero_scatter.png)

```mermaid
flowchart TD
  H[Suspect heteroskedasticity] --> T[Test: Breusch-Pagan or White]
  H --> R[Always safe: robust WHE standard errors]
  T -->|substantial| W{Know the form of the variance?}
  W -->|yes, e.g. h = income| WLS[WLS with that h]
  W -->|no| FGLS[FGLS: estimate h]
  WLS --> RB[Still report robust SEs]
  FGLS --> RB
```

---

## Consequences

- OLS is still **unbiased and consistent** (only MLR.1–4 are needed). $R^2$ is unaffected.
- The classical SE formula is **wrong**, so t, F and CIs are invalid.
- OLS is no longer BLUE: a more efficient estimator exists.

## Robust (White–Huber–Eicker) standard errors

$$\widehat{\operatorname{Var}}_{WHE}(\hat\beta_1)=\frac{\sum_i(x_i-\bar x)^2\hat u_i^2}{SST_x^2} \qquad \widehat{\operatorname{Var}}_{WHE}(\hat\beta_j)=\frac{\sum_i\hat e_{ij}^2\hat u_i^2}{\big(\sum_i\hat e_{ij}^2\big)^2}$$

With $\bar x=0$ and $\operatorname{Var}(x)=1$: $SST_x=n$, so $\widehat{\operatorname{Var}}_{WHE}=\frac{1}{n^2}\sum x_i^2\hat u_i^2$.

**Robust vs classical:**

$$\frac{\operatorname{Var}_{WHE}(\hat\beta_j)}{\operatorname{Var}_{classical}(\hat\beta_j)}\approx1+2\operatorname{Corr}(e_j^2,\hat u^2)$$

![Robust vs classical](../assets/09_robust_vs_classical.png)

- Equal to 1 under homoskedasticity.
- Large residuals at extreme $x$ ⇒ robust SE **bigger**. Large residuals near $\bar x$ ⇒ robust SE smaller.
- Stata: `reg y x1 x2, robust`. After robust estimation, `test` gives a robust Wald F (the SSR-based F assumes homoskedasticity).

## Testing for heteroskedasticity

**Breusch–Pagan:**
1. Run OLS, save $\hat u$.
2. Regress $\hat u^2$ on the $x$'s.
3. Test overall significance (F, or $LM=nR^2\sim\chi^2_k$).
4. Significant ⇒ reject homoskedasticity.

**White test:** regress $\hat u^2$ on the $x$'s, their squares and cross-products. **Special form:** regress $\hat u^2$ on $\hat y$ and $\hat y^2$ (q = 2). Judge by the overall F, even if each t is insignificant.

## Weighted least squares

If $\operatorname{Var}(u\mid\mathbf x)=\sigma^2h(\mathbf x)$ with $h$ known, divide everything by $\sqrt h$:

$$\frac{y}{\sqrt h}=\beta_0\frac{1}{\sqrt h}+\beta_1\frac{x_1}{\sqrt h}+\cdots+\frac{u}{\sqrt h}$$

- The transformed error has constant variance, so OLS on the transformed model is BLUE.
- There is no separate intercept; $1/\sqrt h$ is a regressor. Interpret the $\beta$'s as in the original model.
- Intuition: each observation is weighted by $1/h_i$, so noisy observations count less.
- Known-form examples: savings on income ($h=inc$); group averages of size $m_i$ ($h=1/m_i$); the LPM ($h=p(1-p)$, [topic 08](08-binary-response-models.md#efficient-lpm-with-weighted-least-squares)).

## Feasible GLS (FGLS)

When $h$ is unknown, model it as $\operatorname{Var}(u\mid\mathbf x)=\sigma^2\exp(\delta_0+\delta_1x_1+\cdots)$:

1. Run OLS, save $\hat u$.
2. Regress $\log(\hat u^2)$ on the $x$'s.
3. $\hat h_i=\exp(\text{fitted value})$ (always positive).
4. WLS with weights $1/\hat h_i$.
5. Report **robust** SEs, in case $h$ is misspecified.

FGLS is consistent and asymptotically efficient, but **not unbiased**.

| Statement | Verdict |
|---|---|
| Heteroskedasticity biases OLS | False: only SEs and efficiency suffer |
| After FGLS you don't need robust SEs | False: robust protects against a wrong $h$ |
| FGLS always beats OLS | False if errors are homoskedastic or $h$ is badly wrong |
| Robust SE ≈ classical SE, so FGLS will help a lot | False: heteroskedasticity barely matters here |

---

## Worked examples

**1. Savings and income (Gillen practice final).** $sav=\beta_0+\beta_1inc+\beta_2inc^2+u$. Breusch–Pagan: regress $\hat u^2$ on $inc$ and $inc^2$, F-test the regression. For WLS, $h=inc$ is a natural choice; otherwise use FGLS.

**2. White test on an LPM (Gillen practice final).** Regressing $\hat u^2$ on $\hat y$ and $\hat y^2$ gives overall $F(2,1997)=17.1$, p = 0.000, even though neither t-statistic is significant. Reject homoskedasticity.

**3. Efficiency and power (Gillen practice final).** An LPM intercept test has p = 0.06. WLS with $h=\hat y(1-\hat y)$ should shrink the SE, which raises power, so the result could become significant.

---

## Practice

<details><summary>Spread of the residuals grows as x moves away from its mean. Robust SE bigger or smaller than classical?</summary>

Bigger. Extreme-$x$ observations carry the most weight in $\hat\beta$, and they are the noisiest.
</details>

<details><summary>Why exponentiate the fitted values in FGLS?</summary>

To guarantee a positive variance estimate $\hat h_i$.
</details>

---

[← Binary outcomes](08-binary-response-models.md) · [Map](../README.md) · [Next: Instrumental variables →](10-instrumental-variables.md)
