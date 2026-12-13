# 10 · Instrumental Variables & Two-Stage Least Squares

> Lecture 20 · Wooldridge Ch. 15 · [Back to the map](../README.md)

When $x$ is correlated with $u$ (omitted variables, measurement error, simultaneity), OLS is biased **and** inconsistent. An instrument $z$ isolates variation in $x$ that is unrelated to $u$.

```mermaid
flowchart LR
  Z[Instrument z] -->|relevance: moves x| X[Endogenous x]
  X -->|beta1, the causal effect| Y[Outcome y]
  U[Unobservables in u] --> X
  U --> Y
  Z -.-|must be unrelated: exogeneity and exclusion| U
```

---

## The two conditions

| Condition | Math | Testable? |
|---|---|---|
| **Relevance** | $\operatorname{Cov}(z,x)\ne0$; first-stage $H_0:\pi_1=0$ must be **rejected** | Yes, with the first stage |
| **Validity (exogeneity)** | $\operatorname{Cov}(z,u)=0$: $z$ is unrelated to the omitted factors | No, you must argue it |

**Exclusion restriction:** $z$ affects $y$ *only* through $x$. A strong first stage proves relevance, never validity.

## The estimator

$$\hat\beta_{1,IV}=\frac{\operatorname{Cov}(z,y)}{\operatorname{Cov}(z,x)} \qquad \text{binary }z:\ \hat\beta_{1,IV}=\frac{\bar y_1-\bar y_0}{\bar x_1-\bar x_0}$$

The binary-$z$ version (the Wald estimator) is the reduced-form effect divided by the first-stage effect.

![IV Wald estimator](../assets/10_iv_wald.png)

## Two-stage least squares

1. **First stage:** $x=\pi_0+\pi_1z+(\text{exogenous controls})+v$. Save $\hat x$.
2. **Second stage:** regress $y$ on $\hat x$ and the same controls.

Run both stages in one command (`ivregress 2sls y controls (x = z)`). Doing the second stage by hand gives the right coefficient but **wrong SEs**.

With a binary instrument and no controls, $\pi_0$ is the mean of $x$ when $z=0$, and $\pi_1$ is the difference in mean $x$ for $z=1$.

## Properties

- **Consistent but biased** in finite samples (when relevant and valid).
- **Larger SEs than OLS:**

$$\operatorname{Var}(\hat\beta_{1,IV})=\frac{\sigma^2}{SST_x\,R^2_{x,z}}\ \ge\ \frac{\sigma^2}{SST_x}=\operatorname{Var}(\hat\beta_{1,OLS})$$

  $\hat x$ uses only the part of $x$'s variation driven by $z$, which is small with a weak or binary instrument.
- **Weak instruments** (small $R^2_{x,z}$): huge SEs, and even a tiny violation of exogeneity causes large inconsistency. Rule of thumb: first-stage F > 10.
- If $x$ is actually exogenous, OLS is better (same target, smaller variance).

---

## Worked examples

**1. College proximity and wages (Wooldridge Ex. 15.4, Card 1995).** Growing up near a four-year college is used as an instrument for education. The IV return to education is about 13% versus about 7.5% from OLS, with a much larger SE. Validity is debatable: families who live near colleges may differ in ways that also affect earnings.

**2. Sleep and exam scores (Gillen practice final).** A dorm fire alarm at 2 a.m. is the instrument for sleep.
- First stage $Sleep=\pi_0+\pi_1Alarm$: test $H_0:\pi_1=0$ vs $\pi_1\ne0$.
- Validity requires $\operatorname{Corr}(Alarm,\text{study hours})=0$.
- Exclusion could fail if the alarm causes stress that hurts scores directly.
- IV SEs will almost surely exceed OLS SEs with a binary instrument.

**3. Doctor visits and health (Gillen practice final).** Distance to the nearest doctor instruments for visits. Relevance: distance must predict visits. Validity: distance must be uncorrelated with diet quality (the omitted variable). Controls that explain health but are unrelated to distance (like exercise) are worth including: they shrink SEs.

**4. School construction in Indonesia (Duflo 2001, Gillen practice final).** New schools built in a woman's district at ages 2–5 instrument for her education. First stage: $Educ=\pi_0+\pi_1age+\pi_2Schools+v$, test $\pi_2=0$.

---

## Practice

<details><summary>True or false: IV is unbiased if the instrument is valid.</summary>

False. IV is consistent, but biased in finite samples.
</details>

<details><summary>Why are IV standard errors larger?</summary>

IV only uses the variation in $x$ that $z$ explains ($R^2_{x,z}<1$), so it works with less information than OLS.
</details>

---

[← Heteroskedasticity](09-heteroskedasticity.md) · [Map](../README.md) · [Next: Time series foundations →](11-time-series-foundations-distributed-lags.md)
