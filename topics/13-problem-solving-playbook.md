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

## Null, decision, meaning

**Start small.** A $t$ test gives $t=2.5$ against a 5% critical value of 1.96. Three lines:
- **Null:** $\beta=0$.
- **Decision:** $2.5>1.96$, reject.
- **Meaning:** $x$ has a nonzero effect on $y$ (positive, since $t>0$).

Most lost points come from getting the decision right and the meaning backwards. Every test in the course fits one row of this table.

| Test | H0 | Reject when | Reject means | Fail to reject means |
|---|---|---|---|---|
| $t$ test | $\beta=c$ | $\lvert t\rvert>$ critical value, or $p<\alpha$ | $\beta$ differs from $c$ | data are consistent with $c$ (not proof that $\beta=c$) |
| $F$ test | all $q$ restrictions hold | $F>$ critical value (right tail only) | at least one restriction is false | the restrictions fit the data |
| Chow | groups share all $k+1$ coefficients | $F>$ critical value, df $(k+1,\ n-2(k+1))$ | the groups' regressions differ | no evidence of group differences |
| Dickey–Fuller | unit root ($\theta=0$) | statistic **below** the critical value (more negative, e.g. $-3.5<-2.86$) | stationary ("stable"); less worry about spurious regression | unit root plausible: difference the series |
| Breusch–Pagan / White | homoskedastic | $F$ or $LM>$ critical value | heteroskedasticity: use robust SEs or WLS | no evidence of heteroskedasticity (robust SEs are still safe) |
| AR(1) residual test | $\rho=0$ | $\lvert t\rvert>$ critical value | serial correlation: use Newey–West | no evidence; Newey–West is still safe |
| First-stage relevance | $\pi_1=0$ (instrument irrelevant) | $t$ or $F$ beyond critical value; Gillen's rule: first-stage $F\ge12$ | the instrument moves $x$ (relevant) | weak or irrelevant instrument: IV is unreliable |
| LR test (probit/logit) | the $q$ restrictions hold | $2(\log\mathcal L_{ur}-\log\mathcal L_r)>\chi^2_q$ critical value | the restricted variables matter | the restrictions fit the data |

**The rule: write three lines every time.** Null. Decision. Meaning.

> **Exact problem (F2025 I.B.4.c).** A Dickey–Fuller test on regression residuals gives $p=0.63$. Write the three lines.

<details><summary>Answer</summary>

- Null: the residuals have a unit root (non-stationary).
- Decision: $p=0.63>0.05$, fail to reject.
- Meaning: the residuals look non-stationary, so the regression is likely spurious. Difference the data.
</details>

> **Reworded variant.** You regress the change in a residual on its lagged level and get a $t$ of $-3.9$. The table gives $-2.86$ at 5%. Three lines.

<details><summary>Answer</summary>

- Null: unit root.
- Decision: $-3.9<-2.86$, reject.
- Meaning: the residuals are stationary, so the levels regression is not spurious on this evidence.
</details>

---

## Before you submit

Run this list on every answer, in order.

1. **Sign of every effect.** Did you state up or down? Does it match the sign of the coefficient (and of the change in $x$)?
2. **Units.** Percentage points (LPM, probability changes) vs percent (log $y$) vs log points (raw log differences) vs levels in $y$'s units. "Thousands of dollars" and "hundreds of thousands of rides" count.
3. **Which $\beta$ applies.** A scaled effect is $\Delta x\cdot\hat\beta$. A combined effect is $\hat\beta_1+\hat\beta_3z$ or $\hat\beta_1+2\hat\beta_2x$. A main effect alone is the effect when the other variable is 0.
4. **SE too big or too small?** Scaled effect: SE $\times\lvert\Delta x\rvert$. Combined effect: needs the covariance, or a reparameterized regression.
5. **Degrees of freedom.** Regression: $n-k-1$. Chow: numerator $k+1$, denominator $n-2(k+1)$.
6. **Copy each number from the problem once more.** Compare digit by digit with what you used.

> **Exact problem (F2025 II.6).** $\widehat{\ln wage}=1.20+0.08\,educ$, SE 0.01 on $educ$. Effect of 12 → 16 years, its SE, and the 99% CI ($t_{0.995}=2.64$). Run the checklist.

<details><summary>Answer</summary>

Quantity: the change in wages from 4 more years of education, in percent.
- Effect: $4\times0.08=0.32$, about **+32%** (log $y$, so percent; positive).
- SE: $4\times0.01=0.04$.
- 99% CI: $0.32\pm2.64(0.04)=[0.214,\ 0.426]$. Used the 99.5% quantile, as the checklist requires.
</details>

> **Reworded variant.** Same regression. Effect of going from 16 down to 14 years, with SE.

<details><summary>Answer</summary>

$-2\times0.08=-0.16$, about **16% lower** wages. SE $=\lvert-2\rvert\times0.01=0.02$. The SE is never negative.
</details>

---

## When you see this

| Trigger in the question | What it means | What to do | Common miss |
|---|---|---|---|
| "residuals fan out as x grows" | heteroskedasticity | no bias; the usual SE is wrong; use robust SEs | claiming OLS is biased |
| "p-value 0.30 on Breusch–Pagan" | fail to reject | no evidence of heteroskedasticity | saying it proves homoskedasticity |
| "DF statistic −1.3, critical value −2.86" | above the critical value: fail to reject | unit root plausible; difference the series | saying the series is stable |
| "high R-squared with two trending series" | spurious regression warning | test residuals with DF; difference both and regress changes | trusting the R-squared |
| "unrelated variable has 5 million obs" | more data doesn't fix SE assumptions or bias | fix the model or the SE formula | "big n fixes it" |
| "Do not include any unnecessary assumptions" | minimal assumption set | list only what the claim needs (table above) | listing MLR.5 for unbiasedness |
| "write the three lines" or any "test" question | null, decision, meaning | use the table in this page | right decision, backwards meaning |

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

## How this connects

- All seven chains, each with one running example: [page 14](14-connecting-the-dots.md).
- The one-table summary of which concept is secretly which: [the X is Y list](14-connecting-the-dots.md#the-x-is-y-list).

---

## Practice

**(a) Same as lecture.** A Stata table has $n=308$, $k=3$, Model SS 4.25, Residual SS 59. Find Root MSE and the overall $F$. (F2023 III.B.3)

<details><summary>Answer</summary>

Residual MS $=59/304=0.194$, Root MSE $=0.441$. $F=(4.25/3)/0.194\approx7.30$.
</details>

**(b) Numbers changed.** $n=160$, $k=2$, Model SS 26.5, Residual SS 11.5. Find $R^2$, Residual MS and $F$. (Same layout as F2025 III.A)

<details><summary>Answer</summary>

$R^2=26.5/38=0.697$. Residual MS $=11.5/157=0.0732$. $F=(26.5/2)/0.0732\approx181$.
</details>

**(c) Reworded.** "The OLS residuals are uncorrelated with every regressor and sum to zero. A colleague concludes that MLR.4 holds." Write the three lines a grader wants: claim, verdict, reason.

<details><summary>Answer</summary>

Claim: zero sample correlation shows exogeneity. Verdict: false. Reason: OLS forces these properties in every sample through its first-order conditions; MLR.4 is about the true error $u$, which you can't observe.
</details>

**Real exam questions that use this page:** F2023 II.1 (minimal assumptions for Newey–West), F2024 II.1 (minimal assumptions for consistent residuals), F2025 II.1 (TS vs MLR assumptions), and every Section II true/false (F2023 II.6–7, F2024 II.4–5, F2025 II.4–5).

> **Source check: answer-key problems found in the three finals.** Each one is explained on the page named.
> - **F2024 II.5** marks "TS.4 fails ⇒ MLR.5 fails" as true. The implication runs the other way ([page 11](11-time-series-foundations-distributed-lags.md#worked-examples)).
> - **F2025 III.A.5.c**: the printed F table matches $F(2,154)$, but the test has 3 restrictions. With $F(3,154)$, $F=3.30$ gives $p\approx0.022$, not 0.04 ([page 05](05-multiple-regression-inference.md#worked-examples)).
> - **F2023 III.B.4.d**: the Chow denominator should be $n-2(k+1)=1989-8=1981$, not 1,985 ([page 05](05-multiple-regression-inference.md#chow-test-do-two-groups-share-one-regression)).
> - **F2024 III.A.8.c.ii**: the key says "reject the null hypothesis that recessions affect housing start dynamics." The null is *no* difference, and $F=2.10$ fails to reject it at 5% (it rejects at 10%) ([page 07](07-binary-regressors-and-model-selection.md#full-interactions-and-the-chow-test)).
> - **F2024 III.B**: a 0/1 variable with mean 0.35 must have SD $\sqrt{0.35\times0.65}=0.477$, not 0.150. The printed logit numbers also imply a PEA near 0.002, not "about the same" as the LPM's 0.020 ([page 08](08-binary-response-models.md#worked-examples)).
> - **F2023 III.B.2.a** drops the minus sign: $t=-0.014/0.008=-1.75$.

---

[← Trends & persistence](12-trends-persistence-spurious-regression.md) · [Map](../README.md) · [Next: Connecting the dots →](14-connecting-the-dots.md)
