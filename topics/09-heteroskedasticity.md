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

### Three observations: where the noise sits decides the SE

**Smallest example.** Three observations with $x=-1,\ 0,\ 1$. Then $\bar x=0$ and $\sum x_i^2=2$. The OLS slope is

$$\hat\beta_1=\frac{\sum x_iy_i}{\sum x_i^2}=\frac{-y_1+0\cdot y_2+y_3}{2}=\frac{y_3-y_1}{2}$$

The middle point gets **zero weight**. The slope only uses the two end points.

Let the errors have variances $\sigma_1^2,\sigma_2^2,\sigma_3^2$. The slope is $\tfrac12y_3-\tfrac12y_1$, so by $\mathrm{Var}(aX+bY)$ with independent errors:

$$\text{true }\mathrm{Var}(\hat\beta_1)=\frac{\sigma_1^2+\sigma_3^2}{4}$$

The usual formula pretends every point has the *average* variance:

$$\text{usual }\mathrm{Var}(\hat\beta_1)=\frac{\bar\sigma^2}{\sum x_i^2}=\frac{(\sigma_1^2+\sigma_2^2+\sigma_3^2)/3}{2}$$

If all three variances are equal, both give $\sigma^2/2$. If not, they split.

**Name the rule.** Noise far from $\bar x$ (where the weights are big): the usual SE is **too small**. Noise near $\bar x$ (where the weights are small): the usual SE is **too big**. The robust formula weights each squared residual by $(x_i-\bar x)^2$, so it gets this right.

> **Exact problem.** $x=-1,0,1$ with error variances $(4,1,4)$: noise at the ends. True and usual variances of $\hat\beta_1$? Which is bigger?

<details><summary>Answer</summary>

Quantity: the variance of the slope, in (units of $y$ per unit of $x$) squared.
- True: $(4+4)/4=$ **2.0**.
- Usual: average variance $9/3=3$, divided by 2 = **1.5**.

The usual formula is **too small** (1.5 < 2.0). The $t$ statistic would be too big, and you'd over-reject.
</details>

> **Variant: noise in the middle.** Same $x$, variances $(1,4,1)$.

<details><summary>Answer</summary>

- True: $(1+1)/4=$ **0.5**. The noisy middle point gets zero weight.
- Usual: $6/3=2$, divided by 2 = **1.0**.

The usual formula is **too big** (1.0 > 0.5). The robust SE would be *smaller* than the classical SE.
</details>

> **Variant: four points.** $x=-3,-1,1,3$, so $\sum x_i^2=20$ and $\mathrm{Var}(\hat\beta_1)=\sum x_i^2\sigma_i^2/20^2$. Compare true and usual for variances $(4,1,1,4)$ and then $(1,4,4,1)$.

<details><summary>Answer</summary>

Usual for both: average variance $10/4=2.5$, divided by 20 = **0.125**.
- Ends noisy $(4,1,1,4)$: true $=(9\cdot4+1+1+9\cdot4)/400=74/400=$ **0.185**. Usual too small.
- Middle noisy $(1,4,4,1)$: true $=(9+4+4+9)/400=26/400=$ **0.065**. Usual too big.

Same rule as three points. Far-from-mean points carry weight $x_i^2$: 9 here, versus 1 for the inner points.
</details>

> **Course link.** F2025 II.2.b asks exactly this with two scatterplots: Panel A (even spread) gives robust ≈ classical; Panel B (spread grows away from $\bar x$) gives robust > classical. Lecture 19 isn't in the project files, so this section was checked against the F2024 and F2025 exams.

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

### Why divide by the square root of h, not by h

**Smallest example.** An error $u$ has variance 9. Divide it by 3: $u/3$ has variance $9/3^2=1$. Dividing by a number shrinks the variance by that number **squared**: $\mathrm{Var}(cu)=c^2\mathrm{Var}(u)$.

**Name it.** If $\mathrm{Var}(u\mid x)=\sigma^2h$, you want a divisor $d$ with $\mathrm{Var}(u/d)=\sigma^2h/d^2$ equal to a constant. That needs $d^2=h$, so $d=\sqrt h$:

$$\mathrm{Var}\Big(\frac{u}{\sqrt h}\Big)=\frac{\sigma^2h}{h}=\sigma^2$$

Dividing by $h$ itself gives $\sigma^2h/h^2=\sigma^2/h$, which still varies across observations. It overcorrects.

> **Exact problem.** $\mathrm{Var}(u\mid x)=\sigma^2x$ (savings and income, F2023 II.4.b). What do you divide by? What's the transformed intercept term?

<details><summary>Answer</summary>

Divide every term by $\sqrt x$:

$$\frac{y}{\sqrt x}=\beta_0\frac{1}{\sqrt x}+\beta_1\frac{x}{\sqrt x}+\frac{u}{\sqrt x}=\beta_0\frac{1}{\sqrt x}+\beta_1\sqrt x+\frac{u}{\sqrt x}$$

The intercept $\beta_0$ now multiplies the **regressor** $1/\sqrt x$. There's no constant left, so run it with `nocons`. That's Gillen's Approach 1 (Lecture 20, slide 10): `gen const = 1/(h)^0.5`, then `regress savt const inct, nocons robust`.
</details>

> **Variant: h = x².** $\mathrm{Var}(u\mid x)=\sigma^2x^2$. Transform the model and say what happens to the intercept and slope.

<details><summary>Answer</summary>

$\sqrt{x^2}=x$, so divide by $x$:

$$\frac{y}{x}=\beta_0\frac1x+\beta_1+\frac ux$$

The roles swap. The **constant** of the transformed model estimates $\beta_1$ (the original slope), and the coefficient on $1/x$ estimates $\beta_0$ (the original intercept). Report them under their original names.
</details>

> **Test yourself: compute the variance of u/d.** $\mathrm{Var}(u\mid x)=\sigma^2x^2$. Find $\mathrm{Var}(u/d)$ for $d=\sqrt x$, $d=x$ and $d=x^2$. Which one is constant?

<details><summary>Answer</summary>

- $d=\sqrt x$: $\sigma^2x^2/x=\sigma^2x$. Still varies.
- $d=x$: $\sigma^2x^2/x^2=\sigma^2$. **Constant.**
- $d=x^2$: $\sigma^2x^2/x^4=\sigma^2/x^2$. Overcorrected.

The right divisor is always $\sqrt h$, which here is $x$.
</details>

**Equivalent shortcut.** Running the original regression with weights $1/h$ (`regress sav inc [aweight = 1/h], robust`) gives the same estimates. The weight is $1/h$ because each squared residual is $(u/\sqrt h)^2=u^2/h$. Gillen's slides use robust SEs in both approaches.

---

## Feasible GLS (FGLS)

**Start from:** WLS needs $h$; Breusch–Pagan shows the $x$'s can predict $\hat u^2$.

**Move.** When $h$ is unknown, *estimate* it from the residuals. To guarantee a positive variance, model its log: $\mathrm{Var}(u\mid\mathbf x)=\sigma^2\exp(\delta_0+\delta_1x_1+\cdots)$.

1. Run OLS, save $\hat u$.
2. Regress $\log(\hat u^2)$ on the $x$'s.
3. $\hat h_i=\exp(\text{fitted value})$ (always positive).
4. WLS with weights $1/\hat h_i$.
5. Report **robust** SEs, in case $h$ is misspecified.

**In one line:** FGLS is WLS where you don't know $h$, so you **estimate $h$ from the OLS residuals** first. "Feasible" means it uses only things you can compute from the data (Lecture 20).

```mermaid
flowchart LR
  A[OLS] --> B[Residuals u-hat]
  B --> C[Regress log of u-hat squared on x]
  C --> D[h-hat = exp of fitted value]
  D --> E[WLS: divide by sqrt of h-hat]
  E --> F[Robust SEs]
```

### FGLS by hand with four observations

**Smallest example.** $x=1,2,3,4$. Step 1 (OLS) gave residuals $1,\ -2,\ 4,\ -8$. Only their squares matter for FGLS, and these numbers are chosen so every step is exact.

**Step 2: regress $\log\hat u^2$ on $x$.**

| $x$ | $\hat u$ | $\hat u^2$ | $\log\hat u^2$ |
|---|---|---|---|
| 1 | 1 | 1 | 0 |
| 2 | −2 | 4 | 1.386 |
| 3 | 4 | 16 | 2.773 |
| 4 | −8 | 64 | 4.159 |

The log column rises by exactly $1.386=\log4$ per unit of $x$, so the regression fits perfectly: $\widehat{\log\hat u^2}=-1.386+1.386\,x$.

**Step 3: exponentiate.** $\hat h=\exp(-1.386+1.386x)=4^{x-1}$, which gives $1,\ 4,\ 16,\ 64$. Each extra unit of $x$ multiplies the error variance by $e^{1.386}=4$, so it doubles the SD.

**Step 4: WLS.** Divide every term (including the intercept column) by $\sqrt{\hat h}=1,\ 2,\ 4,\ 8$. Weights $1/\hat h=1,\ 0.25,\ 0.0625,\ 0.016$. The $x=4$ observation counts $1/64$ as much as the $x=1$ observation, because it's 8 times as noisy.

**Step 5:** report robust SEs.

**Name it.** That's the whole estimator: OLS, then a regression of log squared residuals, then WLS with the exponentiated fit. The log-then-exp step is what guarantees every $\hat h$ is positive. A straight regression of $\hat u^2$ on $x$ could predict a negative variance.

> **Exact problem.** Residuals at $x=1,2,3,4$ are $3,\ -3,\ 3,\ -3$. Run steps 2–4.

<details><summary>Answer</summary>

$\hat u^2=9$ for everyone, so $\log\hat u^2=2.197$ for everyone: slope 0. $\hat h$ is the same constant for everyone, so all weights are equal and **FGLS = OLS**. With no heteroskedasticity to model, FGLS has nothing to fix (F2025 II.4: FGLS isn't more efficient when the data are homoskedastic).
</details>

> **Variant.** Residuals $8,\ -4,\ 2,\ -1$ at $x=1,2,3,4$. Which observation gets the most weight?

<details><summary>Answer</summary>

$\hat h=64,\ 16,\ 4,\ 1$ (the log line now falls by $\log4$ per unit). **$x=4$** gets the most weight, 64 times that of $x=1$. The fitted variance is falling in $x$, so the large-$x$ points are the precise ones.
</details>

**How FGLS connects to its neighbors:**
- **WLS** is the same estimator when theory hands you $h$ (savings: $h=inc$). FGLS replaces "theory" with steps 2–3.
- **LPM with WLS** is a known-form case: $\hat h=\hat y(1-\hat y)$ comes from $\mathrm{Var}=p(1-p)$, not from a log-residual regression ([page 08](08-binary-response-models.md#efficient-lpm-with-weighted-least-squares)). F2024 III.B.6 gives 1.75 points for the generic FGLS algorithm there and full credit for the LPM formula.
- **OLS** is FGLS with a flat $\hat h$, as in the exact problem above.
- **Breusch–Pagan** uses the same ingredient: it regresses $\hat u^2$ on the $x$'s to *test*. FGLS regresses $\log\hat u^2$ on the $x$'s to *fix*.
- **Biased but consistent**, like IV and MLE: the weights come from the same data.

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

## How this connects

- Robust SE → Breusch–Pagan → WLS → FGLS → LPM weights → HAC: [chain 5](14-connecting-the-dots.md#chain-5-unequal-noise-from-detection-to-fix).
- Robust SEs are the variance rule with unequal variances: [chain 2](14-connecting-the-dots.md#chain-2-one-variance-rule-six-standard-errors).

---

## When you see this

| Trigger in the question | What it means | What to do | Common miss |
|---|---|---|---|
| "residuals fan out as x grows" | heteroskedasticity | no bias; the usual SE is wrong; use robust SEs | claiming OLS is biased |
| "spread is largest far from the mean of x" | noise sits on the high-leverage points | robust SE **bigger** than classical | assuming robust is always bigger, or always the same |
| "spread is largest near the mean of x" | noise sits where the weights are small | robust SE **smaller** than classical | same |
| "p-value 0.30 on Breusch–Pagan" | fail to reject | no evidence of heteroskedasticity; robust SEs still fine | saying it proves homoskedasticity |
| "White test: neither t significant, F p = 0.000" | jointly significant | reject homoskedasticity | judging by the individual $t$'s |
| "variance proportional to income" | known form, $h=inc$ | divide everything by $\sqrt{inc}$, no constant | dividing by $inc$ |
| "after FGLS, which SEs?" | the weights may be wrong | still use robust | dropping robust |
| "robust ≈ classical" | heteroskedasticity is small | little to gain from FGLS | expecting a big efficiency gain |
| "5 million observations" | the SE formula is still wrong | use robust; big $n$ doesn't fix the formula | "big n fixes it" |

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

### Three levels

**(a) Same as lecture.** $x=-1,0,1$ with error variances $(9,1,9)$. True and usual $\mathrm{Var}(\hat\beta_1)$. Robust bigger or smaller than classical?

<details><summary>Answer</summary>

True $=(9+9)/4=4.5$. Usual $=(19/3)/2=3.17$. The usual formula is too small, so robust is **bigger**.
</details>

**(b) Numbers changed.** Same $x$, variances $(1,9,1)$.

<details><summary>Answer</summary>

True $=(1+1)/4=0.5$. Usual $=(11/3)/2=1.83$. The usual formula is too big, so robust is **smaller**.
</details>

**(c) Reworded.** "Household savings are much more variable for rich households. You want the most precise estimate of the savings slope and valid SEs." Write the transformed regression and the Stata options.

<details><summary>Answer</summary>

With $h=inc$: regress $sav/\sqrt{inc}$ on $1/\sqrt{inc}$ and $inc/\sqrt{inc}$, `nocons robust`. Or `regress sav inc [aweight = 1/inc], robust`. Robust in case $h$ is wrong.
</details>

**Real exam questions:** F2025 II.2 (robust formula, Panel A vs B), F2024 II.2 (robust/classical ratio; equals 1 under MLR.5), F2023 II.2 (WHE formula; FGLS when robust ≈ classical), F2023 II.4 (Breusch–Pagan steps; $h=inc$), F2023 II.6 and F2025 II.4 (true/false on FGLS), F2024 III.B.5 (White test), F2023 III.B.1.b (add `, robust` to an LPM).

---

[← Binary outcomes](08-binary-response-models.md) · [Map](../README.md) · [Next: Instrumental variables →](10-instrumental-variables.md)
