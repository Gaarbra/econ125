# 02 · Statistical Inference: Tests, p-values, Confidence Intervals

> Lectures 5–6 · Wooldridge Appendix C · [Back to the map](../README.md)

Inference answers: *given the noise in my estimate, what can I conclude about the true parameter?*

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

1. **Null** $H_0$: the claim being tested (e.g. $\beta=0$).
2. **Alternative** $H_1$: one-sided ($\beta>0$ or $\beta<0$) or two-sided ($\beta\ne0$).
3. **Test statistic** with a known distribution if $H_0$ is true.
4. **Decision rule** at significance level $\alpha$.

| | $H_0$ true | $H_0$ false |
|---|---|---|
| Reject $H_0$ | **Type I error** (prob = α) | correct (prob = **power**) |
| Fail to reject | correct | **Type II error** |

"Fail to reject" is not "accept as true." An insignificant estimate can still be economically large.

## The t statistic

$$t=\frac{\hat\theta-\theta_0}{se(\hat\theta)}$$

| $H_1$ | Reject at level α if | p-value |
|---|---|---|
| $\theta>\theta_0$ | $t>c_{1-\alpha}$ | $1-F(t)$ |
| $\theta<\theta_0$ | $t<-c_{1-\alpha}$ | $F(t)$ |
| $\theta\ne\theta_0$ | $\lvert t\rvert>c_{1-\alpha/2}$ | $2[1-F(\lvert t\rvert)]$ |

![Two-sided test](../assets/02_two_sided_test.png)

- **p-value** = the smallest α at which you would reject = the probability of a statistic at least this extreme if $H_0$ were true.
- One-sided p = half the two-sided p *if* the estimate has the sign of $H_1$; otherwise it is above 0.5.

## Confidence intervals

$$CI_{1-\alpha}=\hat\theta\pm c_{1-\alpha/2}\cdot se(\hat\theta)$$

| CI level | Quantile to use | Normal value |
|---|---|---|
| 90% | 95th | 1.645 |
| 95% | 97.5th | 1.96 (≈ 2) |
| 99% | **99.5th** | 2.576 |

> **The classic trap:** a 99% CI uses the 99.5% quantile, because 0.5% sits in each tail.

**Interpretation.** In repeated samples, 95% of intervals built this way contain the true parameter. It is a statement about the procedure, not a probability about one fixed interval.

![CI coverage simulation](../assets/02_ci_coverage.png)

**Duality:** you reject $H_0:\theta=c$ at 5% (two-sided) exactly when $c$ falls outside the 95% CI.

## Tests about means

$$t=\frac{\bar y-\mu_0}{s/\sqrt n}\sim t_{n-1}$$

Difference in two group means:

$$t=\frac{\bar y_1-\bar y_2}{\sqrt{s_1^2/n_1+s_2^2/n_2}}$$

This is identical to the t-statistic on $D$ in the regression $y=\beta_0+\beta_1D+u$ with robust SEs ([topic 07](07-binary-regressors-and-model-selection.md#a-single-dummy-is-a-difference-in-means)).

## Prediction vs estimation

Predicting **the mean** of $y$ and predicting **one new value** of $y$ have different uncertainty. The second adds the error variance. Covered in regression form in [topic 06](06-functional-form-interactions-prediction.md#prediction-and-prediction-intervals).

---

## Worked examples

**1. Reading a p-value from a CDF table (Gillen practice final).** A coefficient is −0.014 with SE 0.008. The t-table gives $F(1.75)=0.96$.

- $t=-0.014/0.008=-1.75$
- Two-sided: $p=2(1-0.96)=0.08$ → reject at 10%, not at 5%.
- One-sided $H_1:\beta<0$: $p=0.04$. One-sided $H_1:\beta>0$: $p=0.96$.

**2. Testing a value other than zero (Wooldridge Ch. 4).** An elasticity is estimated at 1.27 with SE 0.11. Test $H_0:\beta=1$.

$t=(1.27-1)/0.11=2.45$ → reject at 5%. Stata's printed t only tests $\beta=0$, so you must compute this yourself.

**3. 99% CI (Gillen practice final).** Effect = 0.32, SE = 0.04, the 99.5% t quantile is 2.64.

$0.32\pm2.64(0.04)=[0.214,\ 0.426]$

---

## Practice

<details><summary>A 95% CI for β is [0.10, 0.50]. Do you reject H0: β = 0.6 at 5%? At 1%?</summary>

At 5%: yes, 0.6 is outside the 95% CI. At 1%: can't tell from this interval alone; the 99% CI is wider and might include 0.6.
</details>

<details><summary>Your estimate is negative but H1 is β > 0. What is the one-sided p-value roughly?</summary>

Above 0.5. The data point the wrong way, so they give no evidence for $H_1$.
</details>

---

[← Probability](01-probability-and-distributions.md) · [Map](../README.md) · [Next: Simple regression →](03-simple-regression.md)
