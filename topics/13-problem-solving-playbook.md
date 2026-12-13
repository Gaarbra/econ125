# 13 · Problem-Solving Playbook

> Recipes that cut across topics · [Back to the map](../README.md)

How to turn a question into an answer, fast.

---

## Reading Stata regression output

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

**Example (Gillen practice final).** n = 308, k = 3, Model SS = 4.25, Residual SS = 59: Total = 63.25, residual df = 304, MS = 0.194, Root MSE = 0.441, $R^2=0.067$, $F=(4.25/3)/0.194\approx7.30$.

## Which assumptions do you need?

| Claim | Minimal assumptions |
|---|---|
| OLS unbiased | MLR.1–4 (TS.1–3 in time series) |
| OLS consistent | MLR.1–4′ |
| Usual variance formula, BLUE, $E[\hat\sigma^2]=\sigma^2$ | MLR.1–5 (TS.1–5) |
| Exact t and F in small samples | MLR.1–6 |
| Approximate t and F | MLR.1–5 and large n |
| Residuals or Newey–West SEs consistent | TS.1–3 |

Name them precisely and don't list extras.

## Answer templates

**Omitted variable bias.** "Omitted: ___. It raises/lowers $y$ and is positively/negatively correlated with $x$, so $\hat\beta$ is biased up/down."

**Hypothesis test.** State $H_0$/$H_1$ → statistic with numbers → its distribution and df → critical value or p-value → decision in words.

**Interpreting a coefficient.**
- Level-level: "Holding the others fixed, one more unit of x changes y by β̂ units."
- Log-level: "… changes y by about 100β̂ percent."
- LPM: "… changes the probability by β̂ (percentage points)."
- Interaction main effect: "the effect of x₁ when x₂ = 0."
- Dummy: "the difference from the base group, holding the others fixed."

**IV setup.** Relevance (testable, first stage) → validity/exclusion (argue it) → 2SLS → consistent but larger SEs.

**Time series setup.** Trend (logs if exponential) and season dummies → DF test on residuals → difference if unit root → test serial correlation → Newey–West SEs.

## Classic traps

- A 99% CI uses the **99.5%** quantile (90% uses 95%).
- Two-sided p-value: multiply the tail by 2.
- Chow denominator df is $n-2(k+1)$, not $n-k-1$.
- Probit "equal chance at $x=0$" tests $\beta_0=0$; the LPM version tests $\beta_0=0.5$.
- Probit/logit coefficients are not marginal effects.
- log(income in thousands of dollars) = 0 means an income of 1,000 dollars.
- Never compare $R^2$ across $y$ and $\log y$.

## True / false bank

| Statement | Verdict |
|---|---|
| More data fixes omitted variable bias | False: the bias persists as n grows |
| Zero sample correlation between x and residuals proves exogeneity | False: OLS forces it; MLR.4 is about the true error |
| Skewed errors bias OLS | False: MLR.1–4 suffice for unbiasedness |
| Non-normal errors mean you should use normal critical values | False: still use t |
| Multicollinearity biases β̂ | False: it only inflates variance |
| Higher R² means a better causal estimate | False: R² says nothing about MLR.4 |
| Heteroskedasticity biases OLS | False: only SEs and efficiency |
| After FGLS you don't need robust SEs | False |
| FGLS is always more efficient than OLS | False |
| Probit needs weighting to be efficient | False: MLE is already efficient |
| IV is unbiased | False: consistent only |
| A strong first stage proves validity | False: it proves relevance only |
| Controlling for trend and seasonality makes residuals stationary | False: a random walk survives |
| Failing to reject in Dickey–Fuller means stationary | False: H₀ is a unit root |
| HAC SEs fix a spurious regression | False: difference the data |
| If TS.4 fails, MLR.5 fails | True: TS.4 is stronger |
| Dropping an insignificant x₂ when x₁x₂ is in the model is fine | False: keep the main effects |
| The LPM is always heteroskedastic | True: Var = p(1−p) |
| Statistically insignificant means economically unimportant | False |

---

[← Trends & persistence](12-trends-persistence-spurious-regression.md) · [Map](../README.md)
