# 05 · Inference in Multiple Regression

> Lectures 12–14 · Wooldridge Ch. 4–5 · [Back to the map](../README.md)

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

Under the classical linear model (MLR.1–6):

$$\frac{\hat\beta_j-\beta_j}{se(\hat\beta_j)}\sim t_{n-k-1}$$

$n-k-1$ counts the intercept. As $n$ grows, $t_{n-k-1}\to N(0,1)$.

## t tests and confidence intervals

Same mechanics as [topic 02](02-statistical-inference.md#the-t-statistic), with $df=n-k-1$.

- Stata's t column tests $\beta=0$ only. For $H_0:\beta=0.5$, compute $(\hat\beta-0.5)/se$ yourself.
- Missing entry in a table: $\hat\beta=t\cdot se$, $se=\hat\beta/t$.
- Rule of thumb: $\lvert t\rvert>2$ ≈ significant at 5%.

## Testing a linear combination

Is the return to junior college equal to the return to university?

$$se(\hat\beta_1-\hat\beta_2)=\sqrt{\operatorname{Var}\hat\beta_1+\operatorname{Var}\hat\beta_2-2\operatorname{Cov}(\hat\beta_1,\hat\beta_2)}$$

Stata does not print the covariance, so **reparameterize**: let $\theta=\beta_1-\beta_2$, substitute $\beta_1=\theta+\beta_2$:

$$\log(wage)=\beta_0+\theta\,jc+\beta_2(jc+univ)+\beta_3\,exper+u$$

Regress on $jc$ and $totcoll=jc+univ$; the coefficient and SE on $jc$ test $\theta=0$ directly. The same trick gives the SE of a long-run propensity ([topic 11](11-time-series-foundations-distributed-lags.md#long-run-propensity-and-its-standard-error)) and of a quadratic slope at a point ([topic 06](06-functional-form-interactions-prediction.md#quadratics)).

## F tests for multiple restrictions

$$F=\frac{(SSR_r-SSR_{ur})/q}{SSR_{ur}/(n-k-1)}\sim F_{q,\,n-k-1}$$

$$F=\frac{(R^2_{ur}-R^2_r)/q}{(1-R^2_{ur})/(n-k-1)}\quad\text{(only when y is the same in both models)}$$

- $q$ = number of restrictions. $k$ and $n$ come from the **unrestricted** model.
- F tests are right-tailed: $p=1-F_{q,df}(F)$.
- Overall significance: $F=\dfrac{R^2/k}{(1-R^2)/(n-k-1)}$.
- Variables can be individually insignificant (collinear) yet jointly significant.
- One restriction: $F=t^2$.

![F test](../assets/05_f_test.png)

### General linear restrictions

Impose $H_0$ and move known terms to the left side. Example: to test that assessments are rational, $H_0:\beta_1=1,\ \beta_2=\beta_3=\beta_4=0$, run $\log(price)-\log(assess)$ on a constant. Use the **SSR form** (the R² form is invalid because $y$ changed).

### Chow test: do two groups share one regression?

$$F=\frac{\big[SSR_P-(SSR_A+SSR_B)\big]/(k+1)}{(SSR_A+SSR_B)/\big[n-2(k+1)\big]}$$

For $g$ groups: $q=(g-1)(k+1)$ and denominator df $=n-g(k+1)$. Requires equal error variance across groups. Fitting groups separately is equivalent to the fully interacted model ([topic 07](07-binary-regressors-and-model-selection.md#full-interactions-and-the-chow-test)).

## Asymptotics

| Concept | Meaning |
|---|---|
| Consistency | $\operatorname{plim}\hat\beta_j=\beta_j$; needs only MLR.1–4′ |
| Asymptotic normality | under MLR.1–5, t and F are approximately valid **without** MLR.6 |
| Rate | SEs shrink at $1/\sqrt n$ |

$$\operatorname{plim}\hat\beta_j=\beta_j+\frac{\operatorname{Cov}(e_j,u)}{\operatorname{Var}(e_j)}$$

Even with non-normal errors, use t critical values (they are a finite-sample refinement).

**Residuals are consistent for the errors** because the $\hat\beta$'s are:

$$\operatorname{plim}\hat u_t=\operatorname{plim}(y_t-\hat\beta_0-\hat\beta_1x_t)=y_t-\beta_0-\beta_1x_t=u_t$$

**Lagrange multiplier test:** regress restricted-model residuals on all $x$'s; $LM=nR^2\sim\chi^2_q$.

---

## Worked examples

**1. Junior college vs university (Wooldridge §4.4).** $\hat\theta=-0.0102$ (SE 0.0069), so $t=-1.48$. One-sided p ≈ 0.07: reject $\beta_{jc}=\beta_{univ}$ at 10% but not 5%.

**2. Baseball salaries (Wooldridge §4.5).** Testing whether three performance stats jointly matter:

$$F=\frac{(198.3-183.2)/3}{183.2/347}=9.55>3.84=c_{0.01}$$

Jointly very significant, even though each was individually insignificant.

**3. Are house assessments rational? (Gillen, Lecture 14; Wooldridge §4.5).**

$$F=\frac{(1.88-1.82)/4}{1.82/83}=0.661<2.01$$

Fail to reject rationality.

**4. Group differences (Gillen practice final).** Pooled SSR = 11.5; urban SSR = 5.8; rural SSR = 5.0; n = 160; 3 coefficients per group.

$$F=\frac{(11.5-10.8)/3}{10.8/154}\approx3.3 \Rightarrow p\approx0.04$$

---

## Practice

<details><summary>Restricted SSR 6750, unrestricted SSR 6600, 3 restrictions, 232 residual df. Write the F statistic.</summary>

$F=\dfrac{(6750-6600)/3}{6600/232}\approx1.76\sim F_{3,232}$.
</details>

<details><summary>Can you use the R² form of F when testing β = 1?</summary>

No. Imposing $\beta=1$ changes the dependent variable (you move $x$ to the left side), so SST differs. Use the SSR form.
</details>

---

[← MLR estimation](04-multiple-regression-estimation.md) · [Map](../README.md) · [Next: Functional form →](06-functional-form-interactions-prediction.md)
