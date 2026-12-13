# 09 · Heteroskedasticity, Robust SEs, WLS & FGLS

> Lectures 19–20 · Wooldridge Ch. 8 · [Back to the map](../README.md)
>
> Format: **Start from** → **Predict** (commit first) → **Resolve** → **Check** on a changed case → **Diagnose** if you miss. Full explanation on [page 01](01-probability-and-distributions.md).

Heteroskedasticity: $\mathrm{Var}(u\mid\mathbf x)$ changes with $\mathbf x$. MLR.5 fails.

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

**Start from:** the assumption table on page 04. MLR.1–4 give unbiasedness; MLR.5 gives the classical variance formula and BLUE.

> **Predict.** Savings regressed on income, and the spread of savings grows with income. Which of these break: (a) unbiasedness of $\hat\beta$, (b) the classical SE, (c) $R^2$, (d) OLS being BLUE?

<details><summary>Resolve</summary>

**(b) and (d).**
- (a) Unbiasedness needs only MLR.1–4, and MLR.5 isn't among them. OLS is still unbiased and consistent.
- (b) The classical formula $\sigma^2/SST_x$ assumes one $\sigma^2$ for everyone, so it's **wrong**, and $t$, $F$ and CIs built from it are invalid.
- (c) $R^2$ is unaffected; it doesn't use the variance assumption.
- (d) OLS treats every observation equally, but noisy ones should count less, so a more efficient estimator exists.

If you said (a): this is the most common true/false trap. Heteroskedasticity is about *precision*, never *bias*.
</details>

---

## Robust (White–Huber–Eicker) standard errors

**Start from:** $\hat\beta_1=\beta_1+\sum(x_i-\bar x)u_i/SST_x$ (page 03).

### Step 1: derive the variance without assuming constant σ²

**Move.** Take the variance of the noise term, but let each observation keep its own variance $\sigma_i^2$:

$$\mathrm{Var}(\hat\beta_1)=\frac{\sum(x_i-\bar x)^2\sigma_i^2}{SST_x^2}$$

If every $\sigma_i^2=\sigma^2$, this collapses to $\sigma^2/SST_x$. We don't know $\sigma_i^2$, but $\hat u_i^2$ estimates it, and the sum averages out the noise:

$$\widehat{\mathrm{Var}}_{WHE}(\hat\beta_1)=\frac{\sum_i(x_i-\bar x)^2\hat u_i^2}{SST_x^2} \qquad \widehat{\mathrm{Var}}_{WHE}(\hat\beta_j)=\frac{\sum_i\hat e_{ij}^2\hat u_i^2}{\big(\sum_i\hat e_{ij}^2\big)^2}$$

The multiple-regression version replaces $x_i-\bar x$ with the FWL residual $\hat e_{ij}$ (page 04).

> **Predict.** With $\bar x=0$ and $\mathrm{Var}(x)=1$, what does $SST_x$ equal, and what does the formula simplify to?

<details><summary>Resolve</summary>

$SST_x=\sum x_i^2=n\cdot1=n$, so $\widehat{\mathrm{Var}}_{WHE}=\frac{1}{n^2}\sum x_i^2\hat u_i^2$.
</details>

### Step 2: when is robust bigger?

**Move.** The formula weights each squared residual by $(x_i-\bar x)^2$. So it matters *where* the big residuals sit:

$$\frac{\mathrm{Var}_{WHE}(\hat\beta_j)}{\mathrm{Var}_{classical}(\hat\beta_j)}\approx1+2\mathrm{Corr}(e_j^2,\hat u^2)$$

![Robust vs classical](../assets/09_robust_vs_classical.png)

> **Predict.** The residual spread grows as $x$ moves away from its mean. Is the robust SE bigger or smaller than the classical one?

<details><summary>Resolve</summary>

**Bigger.** Extreme-$x$ observations carry the most weight in $\hat\beta$ (big $(x_i-\bar x)^2$), and they are also the noisiest. The classical formula averages the noise evenly and misses this.
</details>

> **Check (changed case).** The residuals are biggest near $\bar x$ and small at the extremes. Bigger or smaller?

<details><summary>Answer and diagnose</summary>

**Smaller.** The noisy observations have little leverage on the slope.

**If you said "robust is always bigger":** robust SEs fix the formula; they don't add a penalty. They can go either way, and they equal classical under homoskedasticity.
</details>

Stata: `reg y x1 x2, robust`. After a robust regression, `test` gives a robust Wald $F$. The SSR-based $F$ from page 05 assumes homoskedasticity and is invalid here.

---

## Testing for heteroskedasticity

**Start from:** residuals are consistent for the errors (page 05), so $\hat u_i^2$ estimates $\sigma_i^2$.

**Move.** If the variance depends on $\mathbf x$, the $x$'s should predict $\hat u^2$. So regress $\hat u^2$ on them and test whether they do.

**Breusch–Pagan:**
1. Run OLS, save $\hat u$.
2. Regress $\hat u^2$ on the $x$'s.
3. Test overall significance ($F$, or $LM=nR^2\sim\chi^2_k$).
4. Significant ⇒ reject homoskedasticity.

**White test:** regress $\hat u^2$ on the $x$'s, their squares and cross-products, to catch non-linear patterns. **Special form:** regress $\hat u^2$ on $\hat y$ and $\hat y^2$ ($q=2$), which saves degrees of freedom.

> **Predict.** In the White special form, neither $\hat y$ nor $\hat y^2$ is individually significant, but the overall $F(2,1997)=17.1$ with $p=0.000$. Heteroskedastic or not?

<details><summary>Resolve</summary>

**Heteroskedastic: reject homoskedasticity.** $\hat y$ and $\hat y^2$ are highly collinear, so individual $t$'s are weak, but jointly they clearly predict $\hat u^2$. The test is the joint $F$ (page 05: joint vs individual).
</details>

> **Check (changed case).** $n=500$, Breusch–Pagan auxiliary $R^2=0.01$ with 3 regressors ($\chi^2_3$ 5% critical value 7.81). Reject?

<details><summary>Answer and diagnose</summary>

$LM=500(0.01)=5<7.81$: **don't reject**.

**If you rejected because "any $R^2$ above zero means heteroskedasticity":** sample noise always gives some $R^2$. The test asks whether it's bigger than chance.
</details>

---

## Weighted least squares

**Start from:** $\mathrm{Var}(u/c)=\mathrm{Var}(u)/c^2$ (page 01).

**Move.** If $\mathrm{Var}(u\mid\mathbf x)=\sigma^2h(\mathbf x)$ with $h$ known, divide the whole equation by $\sqrt h$. The new error $u/\sqrt h$ has variance $\sigma^2h/h=\sigma^2$, which is constant:

$$\frac{y}{\sqrt h}=\beta_0\frac{1}{\sqrt h}+\beta_1\frac{x_1}{\sqrt h}+\cdots+\frac{u}{\sqrt h}$$

- The transformed model satisfies MLR.5, so OLS on it is BLUE.
- There's no separate intercept; $1/\sqrt h$ is a regressor. Interpret the $\beta$'s as in the original model.
- Each observation is weighted by $1/h_i$, so noisy observations count less.

> **Predict.** Savings on income, with $\mathrm{Var}(u\mid inc)=\sigma^2\,inc$. What do you divide by, and does a family earning 100 thousand get more or less weight than one earning 25 thousand?

<details><summary>Resolve</summary>

Divide by $\sqrt{inc}$. Weights are $1/inc$, so the 100-thousand family gets **a quarter of the weight** of the 25-thousand family. Its savings are noisier, so they tell you less.
</details>

> **Check (changed case).** Your data are city averages, each computed from $m_i$ people, and individual errors are homoskedastic. What's $h_i$?

<details><summary>Answer and diagnose</summary>

The variance of an average of $m_i$ draws is $\sigma^2/m_i$ (page 01), so $h_i=1/m_i$, and the weight is $1/h_i=m_i$: **bigger cities count more**.

**If you said $h=m_i$:** averages over more people are *less* noisy, so their variance is smaller.
</details>

Other known-form case: the LPM ($h=p(1-p)$, [topic 08](08-binary-response-models.md#efficient-lpm-with-weighted-least-squares)).

---

## Feasible GLS (FGLS)

**Start from:** WLS needs $h$; Breusch–Pagan shows the $x$'s can predict $\hat u^2$.

**Move.** When $h$ is unknown, *estimate* it from the residuals. To guarantee a positive variance, model its log: $\mathrm{Var}(u\mid\mathbf x)=\sigma^2\exp(\delta_0+\delta_1x_1+\cdots)$.

1. Run OLS, save $\hat u$.
2. Regress $\log(\hat u^2)$ on the $x$'s.
3. $\hat h_i=\exp(\text{fitted value})$ (always positive).
4. WLS with weights $1/\hat h_i$.
5. Report **robust** SEs, in case $h$ is misspecified.

> **Predict.** Is FGLS unbiased?

<details><summary>Resolve</summary>

**No.** The weights come from the same data, so they're correlated with the errors. FGLS is **consistent and asymptotically efficient**, but not unbiased (page 01: biased but consistent).
</details>

> **Check.** Robust and classical SEs from OLS are almost identical. Should you expect FGLS to improve precision a lot?

<details><summary>Answer and diagnose</summary>

**No.** Similar SEs suggest the heteroskedasticity barely matters here, so there's little efficiency to gain.

**If you said yes:** FGLS helps in proportion to how much the variance actually varies.
</details>

| Statement | Verdict |
|---|---|
| Heteroskedasticity biases OLS | False: only SEs and efficiency suffer |
| After FGLS you don't need robust SEs | False: robust protects against a wrong $h$ |
| FGLS always beats OLS | False if errors are homoskedastic or $h$ is badly wrong |
| Robust SE ≈ classical SE, so FGLS will help a lot | False: heteroskedasticity barely matters here |

---

## Worked examples

**1. Savings and income (Gillen practice final).** $sav=\beta_0+\beta_1inc+\beta_2inc^2+u$.

<details><summary>Solution</summary>

Breusch–Pagan: regress $\hat u^2$ on $inc$ and $inc^2$ and $F$-test the regression. For WLS, $h=inc$ is a natural choice; otherwise use FGLS.
</details>

**2. White test on an LPM (Gillen practice final).** Regressing $\hat u^2$ on $\hat y$ and $\hat y^2$ gives overall $F(2,1997)=17.1$, $p=0.000$, though neither $t$ is significant.

<details><summary>Solution</summary>

Reject homoskedasticity. The joint $F$ is the test.
</details>

**3. Efficiency and power (Gillen practice final).** An LPM intercept test has $p=0.06$.

<details><summary>Solution</summary>

WLS with $h=\hat y(1-\hat y)$ should shrink the SE, which raises power, so the result could become significant.
</details>

> **Source check.** The ratio $1+2\mathrm{Corr}(e_j^2,\hat u^2)$ is an approximation that assumes normal-like tails. The exact large-sample ratio is $1+\mathrm{Cov}(e_j^2,u^2)/\big(E[e_j^2]E[u^2]\big)$, and the "2" comes from $\mathrm{SD}(z^2)=\sqrt2\,E[z^2]$ for a normal variable. With fat-tailed data the factor differs. Use it for the *direction* (bigger or smaller), not for exact magnitudes.

---

## Practice

<details><summary>Spread of the residuals grows as x moves away from its mean. Robust SE bigger or smaller than classical?</summary>

Bigger. Extreme-$x$ observations carry the most weight in $\hat\beta$, and they are the noisiest.
</details>

<details><summary>Why exponentiate the fitted values in FGLS?</summary>

To guarantee a positive variance estimate $\hat h_i$.
</details>

<details><summary>After WLS, an F test based on SSRs from the weighted regressions: valid?</summary>

Only if $h$ is correctly specified. If you're not sure, use the robust Wald test.
</details>

---

[← Binary outcomes](08-binary-response-models.md) · [Map](../README.md) · [Next: Instrumental variables →](10-instrumental-variables.md)
