# 02 · Statistical Inference: Tests, p-values, Confidence Intervals

> Lectures 5–6 · Wooldridge Appendix C · [Back to the map](../README.md)
>
> Format: **Start from** → **Predict** (commit first) → **Resolve** → **Check** on a changed case → **Diagnose** if you miss. Full explanation on [page 01](01-probability-and-distributions.md).

The question this page answers: *my estimate has noise in it, so what can I conclude about the true parameter?*

```mermaid
flowchart TD
  Q[Question about a parameter] --> H[State H0 and H1]
  H --> S[Compute test statistic]
  S --> D[Know its distribution under H0]
  D --> C{Compare}
  C -->|critical value| R1[Reject if stat beyond c]
  C -->|p-value| R2[Reject if p below alpha]
  S --> CI[Or build a confidence interval]
```

---

## Hypothesis testing framework

**Start from:** an estimator is a random variable with a sampling distribution (page 01). Even if the true $\beta$ is 0, your $\hat\beta$ will almost never be exactly 0.

### Step 1: the logic of a test

**Move.** You can't prove a parameter equals a value, but you can ask: *if it did, how surprising would my estimate be?* That gives the structure:

1. **Null** $H_0$: the claim you assume in order to compute probabilities (e.g. $\beta=0$).
2. **Alternative** $H_1$: what you conclude if the null looks implausible. One-sided ($\beta>0$ or $\beta<0$) or two-sided ($\beta\ne0$).
3. **Test statistic** whose distribution you know *if $H_0$ is true*.
4. **Decision rule**: reject if the statistic lands in a region that has probability $\alpha$ under $H_0$.

### Step 2: the two errors

> **Predict.** You test at $\alpha=0.05$. If $H_0$ is actually true, what is the probability you reject it anyway?

<details><summary>Resolve</summary>

**0.05**, by construction. The rejection region was chosen to have probability $\alpha$ when $H_0$ is true. That's the Type I error rate.

| | $H_0$ true | $H_0$ false |
|---|---|---|
| Reject $H_0$ | **Type I error** (prob = α) | correct (prob = **power**) |
| Fail to reject | correct | **Type II error** |
</details>

> **Check (changed case).** You lower $\alpha$ from 0.05 to 0.01. Which direction does the Type II error probability move, and why?

<details><summary>Answer and diagnose</summary>

**Up.** A smaller rejection region means you reject less often, both when you should and when you shouldn't. Power falls, so Type II errors rise.

**If you said down:** you are treating "stricter test" as "better test in every way." There is a trade-off between the two errors at a fixed sample size; only more data reduces both.
</details>

### Step 3: what "fail to reject" means

> **Predict.** $\hat\beta=0.30$ (a 30% wage effect), $se=0.20$, not significant at 5%. Should you conclude the effect is zero?

<details><summary>Resolve</summary>

**No.** "Fail to reject" means the data are consistent with zero, *and* with a lot of other values, including large ones (a 95% CI of about $[-0.09,\ 0.69]$). The estimate is imprecise, not evidence of no effect. Statistical significance and economic size are separate questions.
</details>

---

## The t statistic

**Start from:** standardizing a normal variable, $Z=(X-\mu)/\sigma\sim N(0,1)$, and that $t$ replaces $\sigma$ with an estimate (page 01).

### Step 1: build the statistic

**Move.** Under $H_0:\theta=\theta_0$, the estimate is centered at $\theta_0$. Measure how far it landed in units of its own standard error:

$$t=\frac{\hat\theta-\theta_0}{se(\hat\theta)}$$

> **Predict.** An elasticity estimate is 1.27 with SE 0.11. Stata prints $t=11.5$. Test $H_0:\beta=1$. Name the quantity, then compute it.

<details><summary>Resolve</summary>

Quantity: the $t$ statistic for $H_0:\beta=1$, which is a unitless number of standard errors.

$t=(1.27-1)/0.11=2.45$. That's above 1.96, so **reject at 5%**.

Stata's printed $t=11.5$ is for $H_0:\beta=0$. If you used it, you tested the wrong null. Whenever $\theta_0\ne0$, compute $t$ yourself.
</details>

> **Check (changed case).** Same estimate and SE. Test $H_0:\beta=1.5$. Give the sign of $t$ first.

<details><summary>Answer and diagnose</summary>

Negative, because the estimate is below the null value. $t=(1.27-1.5)/0.11=-2.09$, and $|t|>1.96$, so **reject at 5%** (two-sided).

**If you got +2.09:** you subtracted in the wrong order. Always estimate minus null value. The sign tells you which side of the null you're on, and that matters for one-sided tests.
</details>

### Step 2: rejection rules and p-values

| $H_1$ | Reject at level α if | p-value |
|---|---|---|
| $\theta>\theta_0$ | $t>c_{1-\alpha}$ | $1-F(t)$ |
| $\theta<\theta_0$ | $t<-c_{1-\alpha}$ | $F(t)$ |
| $\theta\ne\theta_0$ | $\lvert t\rvert>c_{1-\alpha/2}$ | $2[1-F(\lvert t\rvert)]$ |

![Two-sided test](../assets/02_two_sided_test.png)

**Move.** Instead of picking an $\alpha$ first, ask: what is the smallest $\alpha$ at which I would reject? That number is the **p-value**, which is the probability of a statistic at least this extreme if $H_0$ were true.

> **Predict.** A coefficient is −0.014 with SE 0.008. The table gives $F(1.75)=0.96$. Find the two-sided p-value, then the one-sided p-values for $H_1:\beta<0$ and for $H_1:\beta>0$.

<details><summary>Resolve</summary>

$t=-1.75$.
- Two-sided: $p=2(1-0.96)=0.08$. Reject at 10%, not at 5%.
- $H_1:\beta<0$: $p=F(-1.75)=1-0.96=0.04$. The estimate points the way $H_1$ says, so the p-value is half the two-sided one.
- $H_1:\beta>0$: $p=1-F(-1.75)=0.96$. The estimate points the *wrong* way, so there is no evidence for $H_1$.
</details>

> **Check (changed case).** The two-sided p-value is 0.12 and $\hat\beta>0$. Do you reject $H_0$ against $H_1:\beta>0$ at 10%? Against $H_1:\beta<0$?

<details><summary>Answer and diagnose</summary>

Against $\beta>0$: one-sided $p=0.06<0.10$, so **reject**. Against $\beta<0$: $p=0.94$, so **don't reject**.

**If you halved for both:** halving only works when the estimate has the sign of $H_1$. Otherwise the one-sided p-value is 1 minus that half.
</details>

---

## Confidence intervals

**Start from:** under the truth, $(\hat\theta-\theta)/se\sim t$, so it lands within $\pm c$ with known probability.

### Step 1: invert the test

**Move.** Rearrange "the standardized estimate lands within $\pm c$" into a statement about $\theta$:

$$CI_{1-\alpha}=\hat\theta\pm c_{1-\alpha/2}\cdot se(\hat\theta)$$

> **Predict.** For a 99% CI, which quantile of the normal do you use: the 99th or the 99.5th? Give the critical value.

<details><summary>Resolve</summary>

**The 99.5th, 2.576.** A 99% interval leaves 1% outside, split into 0.5% in *each* tail. The upper cutoff therefore has 99.5% below it.

| CI level | Quantile to use | Normal value |
|---|---|---|
| 90% | 95th | 1.645 |
| 95% | 97.5th | 1.96 (≈ 2) |
| 99% | **99.5th** | 2.576 |

If you said 99th (2.326), you put all the leftover probability in one tail. This is the most common lost point on these exams.
</details>

> **Check (changed case).** Effect = 0.32, SE = 0.04, and the problem gives the 99.5% $t$ quantile as 2.64. Build the 99% CI, then say whether you reject $H_0:\theta=0.2$ at 1%.

<details><summary>Answer and diagnose</summary>

$0.32\pm2.64(0.04)=[0.214,\ 0.426]$. 0.2 is outside, so **reject at 1%**.

**If you used 2.576:** use the $t$ quantile the problem gives; it reflects the actual degrees of freedom.
</details>

### Step 2: what the 95% means

> **Predict.** Your 95% CI is [0.10, 0.50]. Is the probability that the true $\beta$ is in [0.10, 0.50] equal to 95%?

<details><summary>Resolve</summary>

**No, not in this framework.** The true $\beta$ is a fixed number; it's either in this interval or not. The 95% describes the *procedure*: in repeated samples, 95% of intervals built this way contain the truth.

![CI coverage simulation](../assets/02_ci_coverage.png)
</details>

### Step 3: duality

**Move.** The CI is the set of null values you would *not* reject. So you reject $H_0:\theta=c$ at 5% (two-sided) exactly when $c$ is outside the 95% CI.

> **Check.** A 95% CI is [0.10, 0.50]. Do you reject $H_0:\beta=0.6$ at 5%? At 1%?

<details><summary>Answer and diagnose</summary>

At 5%: **yes**, 0.6 is outside. At 1%: **can't tell** from this interval alone. The 99% CI is wider and might reach 0.6.

**If you said yes at 1%:** you have the direction backwards. Lower $\alpha$ means a wider interval and *harder* rejection.
</details>

---

## Tests about means

**Start from:** $se(\bar y)=s/\sqrt n$ (page 01) and the $t$ statistic above.

**Move.** Plug the sample mean into the $t$ template:

$$t=\frac{\bar y-\mu_0}{s/\sqrt n}\sim t_{n-1}$$

For a difference between two independent groups, the variance of a difference is the sum of the variances (page 01, with $b=-1$ and zero covariance):

$$t=\frac{\bar y_1-\bar y_2}{\sqrt{s_1^2/n_1+s_2^2/n_2}}$$

> **Predict.** Why is it $+$ under the square root even though you are *subtracting* the means?

<details><summary>Resolve</summary>

$\mathrm{Var}(A-B)=\mathrm{Var}A+(-1)^2\mathrm{Var}B$. Subtracting doesn't cancel noise, because the two samples' errors are independent and both add uncertainty.
</details>

This $t$ is identical to the $t$ on $D$ in the regression $y=\beta_0+\beta_1D+u$ with robust SEs ([topic 07](07-binary-regressors-and-model-selection.md#a-single-dummy-is-a-difference-in-means)).

---

## Prediction vs estimation

> **Predict.** Which is more uncertain: the average wage of all 40-year-olds, or the wage of one particular 40-year-old?

<details><summary>Resolve</summary>

**One particular person.** The average has only estimation error, which shrinks with $n$. One person's wage also has their own error term $u$, which never shrinks. Covered in regression form in [topic 06](06-functional-form-interactions-prediction.md#prediction-and-prediction-intervals).
</details>

---

## How this connects

- The $t$ test is the first link in the testing chain that ends at Chow, LR, LM and Dickey–Fuller: [chain 3](14-connecting-the-dots.md#chain-3-t-f-chow-lr-lm-df-one-testing-idea).
- Prediction vs estimation is the variance rule with two independent pieces: [chain 2](14-connecting-the-dots.md#chain-2-one-variance-rule-six-standard-errors).

---

## When you see this

| Trigger in the question | What it means | What to do | Common miss |
|---|---|---|---|
| "99% confidence interval" | 0.5% in each tail | use the **99.5%** quantile | using 99% |
| "90% confidence interval" | 5% in each tail | use the 95% quantile (1.65) | using 90% (1.28) |
| "two-sided p-value from a CDF table" | both tails | $2[1-F(\lvert t\rvert)]$ | forgetting the 2 |
| "test $\beta_0=0.5$" | null other than 0 | $(\hat\beta-0.5)/se$ | using the printed $t$ |
| "p = 0.06, reject at 5%?" | $p>\alpha$ | fail to reject | rejecting because it's "close" |
| "fail to reject, so the effect is zero" | false | data consistent with zero and with large values | treating it as proof |
| "estimate negative, $H_1:\beta>0$" | wrong side | one-sided $p>0.5$ | halving the two-sided $p$ |
| "2-sigma rule" | rough 95% | $\pm2\,se$ | using 1.96 is also fine |

---

## Worked examples

**1. Reading a p-value from a CDF table (Gillen practice final).** A coefficient is −0.014 with SE 0.008. The $t$-table gives $F(1.75)=0.96$.

<details><summary>Solution</summary>

- $t=-0.014/0.008=-1.75$
- Two-sided: $p=2(1-0.96)=0.08$, so reject at 10%, not at 5%.
- One-sided $H_1:\beta<0$: $p=0.04$. One-sided $H_1:\beta>0$: $p=0.96$.
</details>

**2. Testing a value other than zero (Wooldridge Ch. 4).** An elasticity is estimated at 1.27 with SE 0.11. Test $H_0:\beta=1$.

<details><summary>Solution</summary>

$t=(1.27-1)/0.11=2.45$, so reject at 5%. Stata's printed $t$ only tests $\beta=0$.
</details>

**3. 99% CI (Gillen practice final).** Effect = 0.32, SE = 0.04, the 99.5% $t$ quantile is 2.64.

<details><summary>Solution</summary>

$0.32\pm2.64(0.04)=[0.214,\ 0.426]$
</details>

> **Source check.** Printed tables differ. Some give the CDF $F(t)$ (Gillen's exams), some give upper-tail areas, and Wooldridge Table G.2 gives critical values by significance level. A "wrong" key answer for a p-value is often a table-reading difference. Before comparing answers, check which kind of table the key used.

---

## Practice

<details><summary>A 95% CI for β is [0.10, 0.50]. Do you reject H0: β = 0.6 at 5%? At 1%?</summary>

At 5%: yes, 0.6 is outside the 95% CI. At 1%: can't tell from this interval alone; the 99% CI is wider and might include 0.6.
</details>

<details><summary>Your estimate is negative but H1 is β > 0. What is the one-sided p-value roughly?</summary>

Above 0.5. The data point the wrong way, so they give no evidence for $H_1$.
</details>

<details><summary>The SE doubles but the estimate stays the same. What happens to t, the p-value and the CI width?</summary>

$t$ halves, the p-value rises, and the CI width doubles.
</details>

### Three levels

**(a) Same as lecture.** Effect 0.32, SE 0.04, $t_{0.995}=2.64$. 99% CI. (F2025 II.6.c)

<details><summary>Answer</summary>

$0.32\pm2.64(0.04)=[0.214,\ 0.426]$.
</details>

**(b) Numbers changed.** Effect 0.10 (a 10% patent increase), SE 0.05. 90% CI using the table's 95% quantile 1.65. (F2023 III.A.1.c)

<details><summary>Answer</summary>

$0.10\pm1.65(0.05)=[0.0175,\ 0.1825]$: between about 2% and 18%.
</details>

**(c) Reworded.** "The lagged-residual coefficient is 0.10 with SE 0.10, and the table gives $F_t(1.00)=0.84$." Two-sided p-value and conclusion. (F2024 II.7.c–d)

<details><summary>Answer</summary>

$t=1$, $p=2(1-0.84)=0.32$. Fail to reject $\rho=0$. Newey–West is still the safe choice.
</details>

**Real exam questions:** F2025 II.6.c (99% CI), F2025 III.A.2 ($H_0:\beta_0=0.5$; $p=0.06$), F2023 III.A.1.c (90% CI), F2023 III.B.2 (missing $t$; two-sided p from a CDF table), F2024 II.7.c–d ($t$ and p from a CDF table), F2024 III.A.4.c (99% CI with 2.59).

---

[← Probability](01-probability-and-distributions.md) · [Map](../README.md) · [Next: Simple regression →](03-simple-regression.md)
