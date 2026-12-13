# 13 · Problem-Solving Playbook

> Recipes that cut across topics · [Back to the map](../README.md)
>
> Format: **Predict** (commit first) → **Resolve** → **Check** on a changed case → **Diagnose** if you miss. Full explanation on [page 01](01-probability-and-distributions.md).

How to turn a question into an answer. Before any computation, write one line: **"The quantity asked for is ___, measured in ___."**

---

## Reading Stata regression output

**Start from:** $SST=SSE+SSR$ (page 03), $\hat\sigma^2=SSR/(n-k-1)$ (page 04), $t=\hat\beta/se$ (page 05).

**Move.** Every cell in a Stata ANOVA table is one of those identities. If you know which identity makes each cell, you can fill in any blank.

| You need | Get it from |
|---|---|
| Missing coefficient, SE or t | $\hat\beta=t\cdot se$, $se=\hat\beta/t$, $t=\hat\beta/se$ |
| SSR (residual SS) | Total SS − Model SS |
| Degrees of freedom | Model $k$, Residual $n-k-1$, Total $n-1$ |
| $\hat\sigma^2$ | Residual MS = SSR/(n−k−1) |
| Root MSE | $\hat\sigma=\sqrt{\text{Residual MS}}$ |
| Variance of $y$ | Total MS = SST/(n−1) |
| $R^2$ | Model SS / Total SS |
| $\bar R^2$ | $1-\text{Residual MS}/\text{Total MS}$ |
| Overall F | Model MS / Residual MS |
| SE from a CI | (upper − estimate) / c |
| `P>\|t\|` | two-sided; one-sided = half if the sign matches $H_1$ |

> **Predict.** $n=308$, $k=3$, Model SS = 4.25, Residual SS = 59. Fill in: Total SS, residual df, Residual MS, Root MSE, $R^2$ and overall $F$.

<details><summary>Resolve (Gillen practice final)</summary>

- Total SS $=4.25+59=63.25$
- Residual df $=308-3-1=304$
- Residual MS $=59/304=0.194$
- Root MSE $=\sqrt{0.194}=0.441$
- $R^2=4.25/63.25=0.067$
- $F=(4.25/3)/0.194\approx7.30$
</details>

> **Check (changed case).** A 95% CI is [0.10, 0.50] in a large sample. Recover the estimate, the SE and the $t$ statistic.

<details><summary>Answer and diagnose</summary>

Estimate $=$ midpoint $=0.30$. SE $=(0.50-0.30)/1.96=0.102$. $t=0.30/0.102=2.94$.

**If you divided the full width by 1.96:** the half-width is $1.96\times se$, not the full width.
</details>

---

## Which assumptions do you need?

**Start from:** the assumption tables on pages 04 and 11.

| Claim | Minimal assumptions |
|---|---|
| OLS unbiased | MLR.1–4 (TS.1–3 in time series) |
| OLS consistent | MLR.1–4′ |
| Usual variance formula, BLUE, $E[\hat\sigma^2]=\sigma^2$ | MLR.1–5 (TS.1–5) |
| Exact t and F in small samples | MLR.1–6 |
| Approximate t and F | MLR.1–5 and large n |
| Residuals or Newey–West SEs consistent | TS.1–3 |

Name them precisely and don't list extras: listing MLR.5 for unbiasedness is marked wrong.

> **Predict.** A question asks: "What assumptions do you need for the $t$ test on $\hat\beta_1$ to be exactly valid with $n=25$?"

<details><summary>Resolve</summary>

**MLR.1–6.** "Exactly" plus a small $n$ means you can't lean on the CLT, so normality (MLR.6) is needed, and MLR.5 is needed for the classical SE.
</details>

> **Check (changed case).** Same question, but with $n=2{,}000$ and "approximately valid."

<details><summary>Answer and diagnose</summary>

**MLR.1–5.** The CLT replaces normality in large samples.

**If you kept MLR.6:** "approximately" plus a large $n$ is the signal to drop normality.
</details>

---

## Answer templates

**Omitted variable bias.** "Omitted: ___. It raises/lowers $y$ and is positively/negatively correlated with $x$, so $\hat\beta$ is biased up/down."

**Hypothesis test.** State $H_0$/$H_1$ → statistic with numbers → its distribution and df → critical value or p-value → decision in words.

**Interpreting a coefficient.** Always give direction, size and units, and say "holding the other regressors fixed."
- Level-level: "one more unit of x changes y by β̂ units of y."
- Log-level: "… changes y by about 100β̂ percent."
- LPM: "… changes the probability by β̂ (percentage points)."
- Interaction main effect: "the effect of x₁ when x₂ = 0."
- Dummy: "the difference from the base group."

**IV setup.** Relevance (testable, first stage) → validity/exclusion (argue it) → 2SLS → consistent but larger SEs.

**Time series setup.** Trend (logs if exponential) and season dummies → DF test on residuals → difference if unit root → test serial correlation → Newey–West SEs.

> **Check.** Interpret $\hat\beta=-0.012$ on $price$ (in dollars) in an LPM for buying a product.

<details><summary>Answer and diagnose</summary>

"Holding the other regressors fixed, a 1-dollar price increase lowers the probability of buying by **1.2 percentage points**."

**If you wrote "1.2%" or "lowers sales by 0.012":** an LPM coefficient is a probability change, stated in percentage points.
</details>

---

## Classic traps

Predict the right version of each before reading the fix.

<details><summary>Which quantile for a 99% CI?</summary>

The **99.5%** quantile (90% uses 95%).
</details>

<details><summary>Turning a one-tail area into a two-sided p-value?</summary>

Multiply the tail by 2.
</details>

<details><summary>Chow test denominator df with two groups?</summary>

$n-2(k+1)$, not $n-k-1$.
</details>

<details><summary>Probit null for an equal chance at x = 0? The LPM null?</summary>

Probit tests $\beta_0=0$; the LPM tests $\beta_0=0.5$.
</details>

<details><summary>Is a probit coefficient a marginal effect?</summary>

No. Multiply by $g(\mathbf x\boldsymbol\beta)$, or take differences in $G$ for discrete changes.
</details>

<details><summary>What income does log(income in thousands of dollars) = 0 mean?</summary>

1,000 dollars.
</details>

<details><summary>Comparing R² across y and log y?</summary>

Never. Different SSTs.
</details>

<details><summary>DF test on regression residuals: which critical values?</summary>

Engle–Granger (−3.34 at 5% with two variables), not the plain DF table (−2.86). See [page 12](12-trends-persistence-spurious-regression.md#the-dickeyfuller-test).
</details>

---

## True / false bank

Commit to true or false for each one before opening it. Any miss sends you back to the linked page.

<details><summary>More data fixes omitted variable bias.</summary>

**False.** The bias persists as n grows (it's an inconsistency). [Page 05](05-multiple-regression-inference.md#asymptotics).
</details>

<details><summary>Zero sample correlation between x and the residuals proves exogeneity.</summary>

**False.** OLS forces it in every sample; MLR.4 is about the true error. [Page 03](03-simple-regression.md#the-ols-estimator).
</details>

<details><summary>Skewed errors bias OLS.</summary>

**False.** MLR.1–4 suffice for unbiasedness.
</details>

<details><summary>With non-normal errors, you should switch to normal critical values.</summary>

**False.** Still use t; it's a finite-sample refinement.
</details>

<details><summary>Multicollinearity biases the coefficients.</summary>

**False.** It only inflates variance. [Page 04](04-multiple-regression-estimation.md#variance-of-ols-and-multicollinearity).
</details>

<details><summary>A higher R² means a better causal estimate.</summary>

**False.** R² says nothing about MLR.4.
</details>

<details><summary>Heteroskedasticity biases OLS.</summary>

**False.** Only SEs and efficiency. [Page 09](09-heteroskedasticity.md#consequences).
</details>

<details><summary>After FGLS you don't need robust SEs.</summary>

**False.** Robust SEs protect against a wrong variance model.
</details>

<details><summary>FGLS is always more efficient than OLS.</summary>

**False.** Not if errors are homoskedastic or the variance model is badly wrong.
</details>

<details><summary>Probit needs weighting to be efficient.</summary>

**False.** MLE is already efficient.
</details>

<details><summary>IV is unbiased.</summary>

**False.** Consistent only.
</details>

<details><summary>A strong first stage proves the instrument is valid.</summary>

**False.** It proves relevance only.
</details>

<details><summary>Controlling for trend and seasonality makes residuals stationary.</summary>

**False.** A random walk survives.
</details>

<details><summary>Failing to reject in Dickey–Fuller means the series is stationary.</summary>

**False.** H₀ is a unit root, so failing to reject means you can't rule out non-stationarity.
</details>

<details><summary>HAC SEs fix a spurious regression.</summary>

**False.** Difference the data.
</details>

<details><summary>If TS.4 fails, contemporaneous homoskedasticity (MLR.5's time series version) fails.</summary>

**False.** TS.4 is the stronger assumption, so it can fail while the weaker one holds. The reverse implication is the true one. See the source check on [page 11](11-time-series-foundations-distributed-lags.md#worked-examples).
</details>

<details><summary>Dropping an insignificant main effect when its interaction is in the model is fine.</summary>

**False.** Keep the main effects.
</details>

<details><summary>The LPM is always heteroskedastic.</summary>

**True.** Var = p(1−p), which depends on x.
</details>

<details><summary>Statistically insignificant means economically unimportant.</summary>

**False.** It may be large but imprecise.
</details>

---

[← Trends & persistence](12-trends-persistence-spurious-regression.md) · [Map](../README.md)
