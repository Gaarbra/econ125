# 01 · Probability, Distributions & Sampling

> Lectures 1–4 · Wooldridge Appendices B–C · [Back to the map](../README.md)

Everything later in the course is built on four ideas: **expectation**, **variance/covariance**, **conditional expectation**, and **what happens to averages as n grows**.

```mermaid
flowchart LR
  RV[Random variable] --> E[Expectation E X]
  RV --> V[Variance and covariance]
  E --> CE[Conditional expectation E Y given X]
  CE --> LIE[Law of iterated expectations]
  V --> SD[Sampling distribution of x-bar]
  SD --> LLN[Law of large numbers]
  SD --> CLT[Central limit theorem]
  CLT --> INF[Inference: t, CI, tests]
```

---

## Expectation and its rules

The expected value is the probability-weighted average of a random variable.

$$E[aX+b]=aE[X]+b \qquad E[X+Y]=E[X]+E[Y]$$

Expectation is **linear**, which is why OLS algebra works so cleanly. It is *not* multiplicative in general: $E[XY]\ne E[X]E[Y]$ unless $X$ and $Y$ are uncorrelated.

## Variance, covariance, correlation

$$\operatorname{Var}(X)=E[(X-\mu)^2]=E[X^2]-\mu^2$$

$$\operatorname{Var}(aX+bY)=a^2\operatorname{Var}X+b^2\operatorname{Var}Y+2ab\operatorname{Cov}(X,Y)$$

$$\operatorname{Cov}(X,Y)=E[XY]-E[X]E[Y] \qquad \operatorname{Corr}(X,Y)=\frac{\operatorname{Cov}(X,Y)}{\sigma_X\sigma_Y}\in[-1,1]$$

- Independence ⇒ zero covariance. The reverse is **false** (e.g. $Y=X^2$ with symmetric $X$).
- The variance formula for $aX+bY$ is the engine behind every "SE of a linear combination" question later ([topic 05](05-multiple-regression-inference.md#testing-a-linear-combination)).

## Conditional expectation

$E[Y\mid X]$ is the average of $Y$ for each value of $X$. It is the best predictor of $Y$ given $X$ (it minimizes mean squared error). Regression is an attempt to estimate it.

**Law of iterated expectations:** $E[Y]=E\big[E[Y\mid X]\big]$. In words: the overall mean is the weighted average of group means, weighted by group shares.

> **Example.** Average wage is 30 dollars for college grads (40% of workers) and 20 dollars for everyone else. Then $E[\text{wage}]=0.4(30)+0.6(20)=24$ dollars.

**Key implication for regression:** if $E[u\mid x]=0$ then $E[u]=0$ **and** $\operatorname{Cov}(x,u)=0$. This is why the zero-conditional-mean assumption (MLR.4) delivers unbiased OLS.

## The distributions you need

| Distribution | Built from | Used for |
|---|---|---|
| Normal $N(\mu,\sigma^2)$ | (baseline) | errors under MLR.6; large-sample approximations |
| Chi-square $\chi^2_q$ | sum of $q$ squared $N(0,1)$ | LM and LR tests |
| $t_{df}$ | $Z/\sqrt{\chi^2_{df}/df}$ | single-coefficient tests and CIs |
| $F_{q,df}$ | $(\chi^2_q/q)/(\chi^2_{df}/df)$ | joint tests of several restrictions |

Useful links: $F_{1,df}=t_{df}^2$, and $q\cdot F_{q,df}\to\chi^2_q$ as $df\to\infty$.

![t and chi-square distributions](../assets/01_distributions.png)

## Sampling: estimators are random variables

A statistic like $\bar x$ changes from sample to sample. Its **sampling distribution** describes that variation.

$$E[\bar x]=\mu \qquad \operatorname{Var}(\bar x)=\frac{\sigma^2}{n} \qquad se(\bar x)=\frac{s}{\sqrt n}$$

- Quadrupling $n$ halves the standard error.
- The sample variance $s^2=\frac{1}{n-1}\sum(x_i-\bar x)^2$ is unbiased (dividing by $n$ would be biased down). Its square root $s$ is biased but consistent.

### Estimator properties

| Property | Meaning |
|---|---|
| **Unbiased** | $E[\hat\theta]=\theta$ for any sample size |
| **Efficient** | smallest variance among a class of estimators |
| **Consistent** | $\hat\theta\to\theta$ as $n\to\infty$ (written $\operatorname{plim}\hat\theta=\theta$) |

An estimator can be biased but consistent (IV, FGLS, MLE) or unbiased but inconsistent (rare in practice).

## Law of large numbers and the CLT

- **LLN:** $\bar x\to\mu$ as $n$ grows.
- **CLT:** $\dfrac{\bar x-\mu}{\sigma/\sqrt n}\to N(0,1)$, *whatever the shape of the original distribution*.

![CLT simulation](../assets/01_clt.png)

The CLT is why t-tests and F-tests remain approximately valid even when regression errors are not normal ([topic 05](05-multiple-regression-inference.md#asymptotics)).

---

## Worked examples

**1. Variance of a portfolio (Wooldridge App. B style).** $X$ and $Y$ have variances 4 and 9 and covariance −2. Find $\operatorname{Var}(2X-Y)$.

$$4(4)+1(9)+2(2)(-1)(-2)=16+9+8=33$$

Careful with the sign: $a=2$, $b=-1$, so $2ab\operatorname{Cov}=2(2)(-1)(-2)=+8$.

**2. Standard error and sample size (Gillen, Lecture 4).** A survey of 100 people gives $se(\bar x)=3$. How many people are needed for $se=1.5$?

Halving the SE needs 4× the data: **400 people**.

---

## Practice

<details><summary>If <i>Corr(X, Y) = 0</i>, are X and Y independent?</summary>

Not necessarily. Zero correlation only rules out a *linear* relationship. $Y=X^2$ with $X\sim N(0,1)$ has zero correlation but is completely determined by $X$.
</details>

<details><summary>Why does <i>E[u | x] = 0</i> imply <i>Cov(x, u) = 0</i>?</summary>

By iterated expectations, $E[xu]=E\big[x\,E[u\mid x]\big]=E[x\cdot0]=0$, and $E[u]=0$, so $\operatorname{Cov}(x,u)=E[xu]-E[x]E[u]=0$.
</details>

---

[← Map](../README.md) · [Next: Statistical inference →](02-statistical-inference.md)
