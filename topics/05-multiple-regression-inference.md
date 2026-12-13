# 05 · Inference in Multiple Regression

> Lectures 12–14 · Wooldridge Ch. 4–5 · [Back to the map](../README.md)
>
> Format: **Start from** → **Predict** (commit first) → **Resolve** → **Check** on a changed case → **Diagnose** if you miss. Full explanation on [page 01](01-probability-and-distributions.md).

```mermaid
flowchart TD
  A{How many restrictions?} -->|one| T[t test or CI]
  A -->|several| F[F test]
  T --> T1{Single coefficient?}
  T1 -->|yes| T2[t = beta-hat minus value, over se]
  T1 -->|no, a combination| T3[Reparameterize or use the Cov formula]
  F --> F1[Compare SSR restricted vs unrestricted]
  F1 --> F2[Groups differ? Chow test]
```

---

## Sampling distributions

**Start from:** the $t$ statistic (page 02) and $\hat\sigma^2=SSR/(n-k-1)$ (page 04).

**Move.** Under MLR.1–6, $\hat\beta_j$ is a linear combination of normal errors, so it's normal. Replacing $\sigma$ with $\hat\sigma$ turns the standardized version into a $t$:

$$\frac{\hat\beta_j-\beta_j}{se(\hat\beta_j)}\sim t_{n-k-1}$$

> **Predict.** $n=100$ with 3 regressors plus an intercept. How many degrees of freedom?

<details><summary>Resolve</summary>

$100-3-1=$ **96**. The $-1$ is for the intercept. If you said 97, you forgot it; if you said 99, you used the single-mean formula from page 02. As $n$ grows, $t_{n-k-1}\to N(0,1)$.
</details>

---

## t tests and confidence intervals

**Start from:** the mechanics on [page 02](02-statistical-inference.md#the-t-statistic), now with $df=n-k-1$.

> **Predict.** A regression table shows a coefficient of 0.42 and a $t$ of 3.0, but the SE is missing. What is the SE? Then test $H_0:\beta=0.5$.

<details><summary>Resolve</summary>

$se=\hat\beta/t=0.42/3=$ **0.14**. Test: $t=(0.42-0.5)/0.14=-0.57$, which is far inside $\pm1.96$, so **don't reject**.

The printed $t$ only tests $\beta=0$. Every other null value needs the subtraction.
</details>

> **Check (changed case).** The table shows a $t$ of $-2.5$ and an SE of 0.06. What is $\hat\beta$, and is it significant at 1% (critical 2.58)?

<details><summary>Answer and diagnose</summary>

$\hat\beta=t\cdot se=-0.15$. $|t|=2.5<2.58$, so **not significant at 1%** (it is at 5%).

**If you dropped the minus sign:** the sign of $t$ is the sign of $\hat\beta$, since the SE is always positive.
</details>

Rule of thumb: $\lvert t\rvert>2$ is about 5% significance.

---

## Testing a linear combination

**Start from:** $\mathrm{Var}(aX+bY)=a^2\mathrm{Var}X+b^2\mathrm{Var}Y+2ab\,\mathrm{Cov}$ (page 01).

### Step 1: the formula, and why it's stuck

**Move.** Question: is the return to a year of junior college equal to a year of university, $\beta_1=\beta_2$? Test $\theta=\beta_1-\beta_2=0$. Its SE uses the variance rule with $a=1$, $b=-1$:

$$se(\hat\beta_1-\hat\beta_2)=\sqrt{\mathrm{Var}\hat\beta_1+\mathrm{Var}\hat\beta_2-2\mathrm{Cov}(\hat\beta_1,\hat\beta_2)}$$

> **Predict.** Can you compute this from a standard Stata regression table?

<details><summary>Resolve</summary>

**No.** The table gives both SEs but not $\mathrm{Cov}(\hat\beta_1,\hat\beta_2)$. Dropping the covariance gives the wrong answer, since estimates of related coefficients are usually correlated.
</details>

### Step 2: reparameterize

**Move.** Make $\theta$ itself a coefficient so that Stata prints its SE. Substitute $\beta_1=\theta+\beta_2$ into $\log(wage)=\beta_0+\beta_1jc+\beta_2univ+\beta_3exper+u$ and collect terms:

$$\log(wage)=\beta_0+\theta\,jc+\beta_2(jc+univ)+\beta_3\,exper+u$$

Regress on $jc$ and $totcoll=jc+univ$. The coefficient and SE on $jc$ test $\theta=0$ directly.

> **Predict.** Same model, but you want to test $\beta_1+\beta_2=1$. Define $\theta$, and say which new variable you create.

<details><summary>Resolve</summary>

$\theta=\beta_1+\beta_2$, so $\beta_1=\theta-\beta_2$. Substitute: $\theta\,jc+\beta_2(univ-jc)$. Create **$univ-jc$**, regress on $jc$ and $univ-jc$, then test the coefficient on $jc$ against **1**, not 0.

If you created $jc+univ$ again, you reused the last recipe instead of substituting. Always substitute, then collect.
</details>

> **Check (changed case).** Test $\beta_1=2\beta_2$.

<details><summary>Answer and diagnose</summary>

$\theta=\beta_1-2\beta_2$, so $\beta_1=\theta+2\beta_2$. Substitute: $\theta\,jc+\beta_2(2jc+univ)$. Regress on $jc$ and $2jc+univ$; test the $jc$ coefficient against 0.

**If you stalled:** the procedure is always the same. (1) Name $\theta$. (2) Solve for one $\beta$. (3) Substitute. (4) Collect each $\beta$ with its variables.
</details>

The same trick gives the SE of a long-run propensity ([topic 11](11-time-series-foundations-distributed-lags.md#long-run-propensity-and-its-standard-error)) and of a quadratic slope at a point ([topic 06](06-functional-form-interactions-prediction.md#quadratics)).

---

## F tests for multiple restrictions

**Start from:** OLS minimizes SSR. Forcing coefficients to take certain values can only make the minimized SSR bigger or equal.

### Step 1: build the statistic

**Move.** If the restrictions are true, imposing them should barely raise the SSR. So measure the rise, per restriction, relative to the noise level:

$$F=\frac{(SSR_r-SSR_{ur})/q}{SSR_{ur}/(n-k-1)}\sim F_{q,\,n-k-1}$$

If both models have the same $y$, dividing the top and bottom by $SST$ gives

$$F=\frac{(R^2_{ur}-R^2_r)/q}{(1-R^2_{ur})/(n-k-1)}\quad\text{(only when y is the same in both models)}$$

- $q$ = number of restrictions. $k$ and $n$ come from the **unrestricted** model.
- $F$ tests are right-tailed: $p=1-F_{q,df}(F)$. A large $F$ means the restrictions cost a lot of fit.
- Overall significance: $F=\dfrac{R^2/k}{(1-R^2)/(n-k-1)}$.
- One restriction: $F=t^2$.

![F test](../assets/05_f_test.png)

> **Predict.** Restricted SSR 6750, unrestricted SSR 6600, 3 restrictions, 232 residual df. Compute $F$, and say whether it's large or small relative to a 5% critical value near 2.6.

<details><summary>Resolve</summary>

$F=\dfrac{150/3}{6600/232}=\dfrac{50}{28.45}\approx$ **1.76**, below 2.6, so **don't reject**. The three restrictions cost little fit.

If you put $SSR_r$ in the denominator: the denominator estimates $\sigma^2$, and only the unrestricted model gives a valid estimate whether or not $H_0$ is true.
</details>

> **Check (changed case).** Two regressors each have $|t|<1$, but their joint $F$ is 9.5. Is that a contradiction?

<details><summary>Answer and diagnose</summary>

**No.** If they are highly collinear, each one's individual effect is imprecise (page 04: high VIF), but together they clearly matter. The $F$ asks "do they matter as a group," which collinearity doesn't hurt.

**If you called it a mistake:** you are treating joint significance as the sum of individual significance. Collinearity inflates the individual SEs, not the joint test.
</details>

### General linear restrictions

**Move.** When $H_0$ sets coefficients to values other than zero, impose them and move the known terms to the left side.

> **Predict.** To test whether house assessments are rational, $H_0:\beta_1=1,\ \beta_2=\beta_3=\beta_4=0$ in $\log(price)=\beta_0+\beta_1\log(assess)+\dots$. What's the restricted regression, and can you use the $R^2$ form?

<details><summary>Resolve</summary>

Restricted: regress $\log(price)-\log(assess)$ on a constant. **Use the SSR form.** The $R^2$ form is invalid because the dependent variable changed, so the two $R^2$'s have different SSTs.
</details>

### Chow test: do two groups share one regression?

**Move.** Restricted = one pooled regression for everyone. Unrestricted = separate regressions per group, whose SSRs add up. Each group has $k+1$ coefficients, so pooling imposes $k+1$ restrictions:

$$F=\frac{\big[SSR_P-(SSR_A+SSR_B)\big]/(k+1)}{(SSR_A+SSR_B)/\big[n-2(k+1)\big]}$$

For $g$ groups: $q=(g-1)(k+1)$ and denominator df $=n-g(k+1)$. Requires equal error variance across groups. Fitting groups separately is equivalent to the fully interacted model ([topic 07](07-binary-regressors-and-model-selection.md#full-interactions-and-the-chow-test)).

> **Predict.** Pooled SSR = 11.5; urban SSR = 5.8; rural SSR = 5.0; $n=160$; 3 coefficients per group. Find $q$, the denominator df and $F$.

<details><summary>Resolve</summary>

$q=3$, df $=160-2(3)=154$, $SSR_{ur}=10.8$.

$$F=\frac{(11.5-10.8)/3}{10.8/154}\approx3.33 \Rightarrow p\approx0.021$$

Reject equal regressions at 5%.
</details>

> **Check (changed case).** Same, but three groups (urban, suburban, rural) whose SSRs sum to 10.2. Find $q$, the df and $F$.

<details><summary>Answer and diagnose</summary>

$q=(3-1)(3)=6$, df $=160-3(3)=151$. $F=\dfrac{(11.5-10.2)/6}{10.2/151}=\dfrac{0.2167}{0.0675}\approx3.21$.

**If you kept $q=3$:** $q$ counts the coefficients the pooled model forces to be equal. Each extra group adds $k+1$ more.
</details>

---

## Asymptotics

**Start from:** the CLT and consistency (page 01).

| Concept | Meaning |
|---|---|
| Consistency | $\mathrm{plim}\hat\beta_j=\beta_j$; needs only MLR.1–4′ |
| Asymptotic normality | under MLR.1–5, $t$ and $F$ are approximately valid **without** MLR.6 |
| Rate | SEs shrink at $1/\sqrt n$ |

**Move.** Take FWL's formula and let $n$ grow. Sample covariances converge to population ones:

$$\mathrm{plim}\hat\beta_j=\beta_j+\frac{\mathrm{Cov}(e_j,u)}{\mathrm{Var}(e_j)}$$

> **Predict.** OVB makes $\hat\beta_1$ biased in a sample of 500. In a sample of 5 million, is it still off?

<details><summary>Resolve</summary>

**Yes, by the same amount.** $\mathrm{Cov}(e_1,u)\ne0$ is a population fact, so the plim is $\beta_1$ plus the bias term. More data shrinks the SE around the *wrong* number. You become more confident in a biased answer.
</details>

Even with non-normal errors, use $t$ critical values (they are a finite-sample refinement).

**Residuals are consistent for the errors**, because the $\hat\beta$'s are:

$$\mathrm{plim}\hat u_t=\mathrm{plim}(y_t-\hat\beta_0-\hat\beta_1x_t)=y_t-\beta_0-\beta_1x_t=u_t$$

That's why tests based on residuals (BP, White, serial correlation) work in large samples.

**Lagrange multiplier test.** Regress the restricted model's residuals on *all* the $x$'s. If the excluded variables matter, they will explain the residuals. $LM=nR^2\sim\chi^2_q$.

> **Check.** $n=400$, the auxiliary regression has $R^2=0.02$, and $q=2$ ($\chi^2_2$ 5% critical value is 5.99). Reject?

<details><summary>Answer and diagnose</summary>

$LM=400(0.02)=8>5.99$: **reject**.

**If you compared 0.02 with 5.99:** the statistic is $n$ times $R^2$, not $R^2$ itself.
</details>

---

## Worked examples

**1. Junior college vs university (Wooldridge §4.4).** $\hat\theta=-0.0102$ (SE 0.0069).

<details><summary>Solution</summary>

$t=-1.48$. One-sided p ≈ 0.07: reject $\beta_{jc}=\beta_{univ}$ in favor of $\beta_{jc}<\beta_{univ}$ at 10%, but not at 5%.
</details>

**2. Baseball salaries (Wooldridge §4.5).** Testing whether three performance stats jointly matter. $SSR_r=198.311$, $SSR_{ur}=183.186$, df $=347$.

<details><summary>Solution</summary>

$$F=\frac{(198.311-183.186)/3}{183.186/347}=9.55>3.84=c_{0.01}$$

Jointly very significant, even though each was individually insignificant.
</details>

**3. Are house assessments rational? (Gillen, Lecture 14; Wooldridge §4.5).** $SSR_r=1.880$, $SSR_{ur}=1.822$, $n=88$, 4 restrictions.

<details><summary>Solution</summary>

$$F=\frac{(1.880-1.822)/4}{1.822/83}=0.661$$

That's below the 10% critical value of 2.01 (and the 5% value of 2.48), with $p\approx0.62$. Fail to reject rationality.
</details>

**4. Group differences (Gillen practice final).** Pooled SSR = 11.5; urban SSR = 5.8; rural SSR = 5.0; $n=160$; 3 coefficients per group.

<details><summary>Solution</summary>

$$F=\frac{(11.5-10.8)/3}{10.8/154}\approx3.33 \Rightarrow p\approx0.021$$
</details>

> **Source check.** For example 4, the exact p-value from $F_{3,154}$ is **0.021**. If a key gives about 0.04, it was read off a coarse table or rounded badly. Both reject at 5%, so the conclusion is the same. Also, in example 3, 2.01 is the **10%** critical value; some solutions label it 5%, which is wrong (the 5% value is about 2.48).

---

## Practice

<details><summary>Restricted SSR 6750, unrestricted SSR 6600, 3 restrictions, 232 residual df. Write the F statistic.</summary>

$F=\dfrac{(6750-6600)/3}{6600/232}\approx1.76\sim F_{3,232}$.
</details>

<details><summary>Can you use the R² form of F when testing β = 1?</summary>

No. Imposing $\beta=1$ changes the dependent variable (you move $x$ to the left side), so SST differs. Use the SSR form.
</details>

<details><summary>An F test of one restriction gives F = 4. What is |t|, and is it significant at 5% in a large sample?</summary>

$|t|=\sqrt4=2>1.96$: significant.
</details>

---

[← MLR estimation](04-multiple-regression-estimation.md) · [Map](../README.md) · [Next: Functional form →](06-functional-form-interactions-prediction.md)
