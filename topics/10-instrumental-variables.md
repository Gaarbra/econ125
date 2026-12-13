# 10 · Instrumental Variables & Two-Stage Least Squares

> Lecture 20 · Wooldridge Ch. 15 · [Back to the map](../README.md)
>
> Format: **Start from** → **Predict** (commit first) → **Resolve** → **Check** on a changed case → **Diagnose** if you miss. Full explanation on [page 01](01-probability-and-distributions.md).

When $x$ is correlated with $u$ (omitted variables, measurement error, simultaneity), OLS is biased **and** inconsistent (page 05: more data doesn't help). An instrument $z$ isolates variation in $x$ that is unrelated to $u$.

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

**Start from:** FWL (page 04). OLS works when the variation in $x$ it uses is unrelated to $u$. Controls *remove* bad variation, but only for confounders you can observe.

**Move.** If the confounder is unobservable, find something that *creates* variation in $x$ from outside the system, the way a randomized experiment would. That requires two things:

| Condition | Math | Testable? |
|---|---|---|
| **Relevance** | $\mathrm{Cov}(z,x)\ne0$; first-stage $H_0:\pi_1=0$ must be **rejected** | Yes, with the first stage |
| **Validity (exogeneity)** | $\mathrm{Cov}(z,u)=0$: $z$ is unrelated to the omitted factors | No, you must argue it |

**Exclusion restriction:** $z$ affects $y$ *only* through $x$.

> **Predict.** You want the effect of sleep on exam scores. A fire alarm went off at 2 a.m. in some dorms the night before the exam. Is this relevant? Valid? Which one can you check with data?

<details><summary>Resolve</summary>

- **Relevant:** probably. The alarm cuts sleep. Check with the first stage: regress sleep on the alarm and test $\pi_1=0$. You need to *reject*.
- **Valid:** plausibly, since the alarm was random with respect to study habits. But you **can't test** it, because $u$ is unobserved.
- **Exclusion can fail:** if the alarm caused stress that hurt scores directly, $z$ affects $y$ through a channel other than sleep.

A strong first stage proves relevance, never validity.
</details>

> **Check (changed case).** Instrument for sleep: the number of roommates a student has. Which condition is most suspect, and why?

<details><summary>Answer and diagnose</summary>

**Validity and exclusion.** Roommates can distract studying directly (exclusion fails) and may be related to income or housing choice (correlated with $u$). Relevance is likely fine.

**If you said relevance:** you're focusing on what's testable. The hard part of IV is almost always the untestable condition.
</details>

---

## The estimator

**Start from:** $\mathrm{Cov}(z,u)=0$ and $y=\beta_0+\beta_1x+u$.

**Move.** Take the covariance of both sides with $z$: $\mathrm{Cov}(z,y)=\beta_1\mathrm{Cov}(z,x)+\mathrm{Cov}(z,u)$. Validity kills the last term. Solve for $\beta_1$:

$$\hat\beta_{1,IV}=\frac{\mathrm{Cov}(z,y)}{\mathrm{Cov}(z,x)} \qquad \text{binary }z:\ \hat\beta_{1,IV}=\frac{\bar y_1-\bar y_0}{\bar x_1-\bar x_0}$$

The binary-$z$ version (the **Wald estimator**) is the reduced-form effect divided by the first-stage effect.

![IV Wald estimator](../assets/10_iv_wald.png)

> **Predict.** Students in alarm dorms slept 1.5 fewer hours and scored 6 points lower. Name the quantity, then compute the IV effect of sleep, with direction and units.

<details><summary>Resolve</summary>

Quantity: the causal effect of one hour of sleep on the exam score.

$\hat\beta_{IV}=\dfrac{-6}{-1.5}=$ **+4 points per hour of sleep**.

The alarm moved scores by 6 points only *because* it moved sleep by 1.5 hours, so each hour is worth 4 points. If you got $-4$: the signs of both differences are negative, so the ratio is positive.
</details>

> **Check (changed case).** Same score drop, but the alarm cut sleep by only 0.2 hours. What's the IV estimate, and why should you be nervous?

<details><summary>Answer and diagnose</summary>

$-6/-0.2=$ **30 points per hour**, implausibly big. A tiny first stage means the denominator is near zero. Any small direct effect of the alarm on scores (stress) gets blown up 5 times. That's the **weak instrument** problem below.

**If you trusted 30:** the ratio is only as reliable as its denominator.
</details>

---

## Two-stage least squares

**Move.** The Wald logic generalizes. Predict $x$ using only $z$ (and the exogenous controls), then use that prediction, which contains only $z$-driven variation:

1. **First stage:** $x=\pi_0+\pi_1z+(\text{exogenous controls})+v$. Save $\hat x$.
2. **Second stage:** regress $y$ on $\hat x$ and the same controls.

With a binary instrument and no controls, $\pi_0$ is the mean of $x$ when $z=0$, and $\pi_1$ is the difference in mean $x$ for $z=1$ (page 07: a dummy is a difference in means).

> **Predict.** You run the second stage by hand with `reg y xhat controls`. Is the coefficient right? Are the SEs right?

<details><summary>Resolve</summary>

**Coefficient right, SEs wrong.** The manual second stage computes residuals as $y-\hat\beta\hat x$, but the true residuals are $y-\hat\beta x$. Run both stages in one command, `ivregress 2sls y controls (x = z)`, which uses the correct residuals.
</details>

> **Check.** Must the exogenous controls go in the first stage too?

<details><summary>Answer and diagnose</summary>

**Yes.** Every exogenous regressor in the second stage must also be in the first. Otherwise $\hat x$ is correlated with the omitted controls' part of the error.

**If you said no:** the controls act as their own instruments, so they belong in both stages.
</details>

---

## Properties

**Start from:** OLS variance $\sigma^2/SST_x$ (page 03).

**Move.** 2SLS uses only the part of $x$ predicted by $z$. That part's variation is $SST_x\cdot R^2_{x,z}$:

$$\mathrm{Var}(\hat\beta_{1,IV})=\frac{\sigma^2}{SST_x\,R^2_{x,z}}\ \ge\ \frac{\sigma^2}{SST_x}=\mathrm{Var}(\hat\beta_{1,OLS})$$

> **Predict.** The first-stage $R^2$ is 0.04. By what factor is the IV standard error larger than OLS (same $\sigma$)?

<details><summary>Resolve</summary>

Variance ratio $1/0.04=25$, so the SE is **5 times** larger.

If you said 25: that's the variance. SE is the square root.
</details>

- **Consistent but biased** in finite samples (when relevant and valid).
- **Weak instruments** (small $R^2_{x,z}$): huge SEs, and even a tiny violation of exogeneity causes large inconsistency. Rule of thumb: first-stage $F>10$.
- If $x$ is actually exogenous, OLS is better: same target, smaller variance.

> **Check.** True or false: a valid instrument makes IV unbiased.

<details><summary>Answer and diagnose</summary>

**False.** IV is consistent, but biased in finite samples, and the bias toward OLS is worse when the instrument is weak.

**If you said true:** "valid" buys consistency, not unbiasedness (page 01).
</details>

---

## Worked examples

**1. College proximity and wages (Wooldridge Ex. 15.4, Card 1995).** Growing up near a four-year college instruments for education.

> **Predict.** Will the IV return be bigger or smaller than OLS? What about its SE?

<details><summary>Solution</summary>

The IV return is about **13%** versus about **7.5%** from OLS, with a much larger SE (about 0.055 vs 0.003). Validity is debatable: families who live near colleges may differ in ways that also affect earnings.
</details>

**2. Sleep and exam scores (Gillen practice final).** A dorm fire alarm at 2 a.m. instruments for sleep.

<details><summary>Solution</summary>

- First stage $Sleep=\pi_0+\pi_1Alarm$: test $H_0:\pi_1=0$ vs $\pi_1\ne0$.
- Validity requires $\mathrm{Corr}(Alarm,\text{study hours})=0$.
- Exclusion could fail if the alarm causes stress that hurts scores directly.
- IV SEs will almost surely exceed OLS SEs with a binary instrument.
</details>

**3. Doctor visits and health (Gillen practice final).** Distance to the nearest doctor instruments for visits.

<details><summary>Solution</summary>

Relevance: distance must predict visits. Validity: distance must be uncorrelated with diet quality (the omitted variable). Controls that explain health but are unrelated to distance (like exercise) are worth including: they shrink SEs.
</details>

**4. School construction in Indonesia (Duflo 2001, Gillen practice final).** New schools built in a woman's district at ages 2–5 instrument for her education.

<details><summary>Solution</summary>

First stage: $Educ=\pi_0+\pi_1age+\pi_2Schools+v$; test $\pi_2=0$.
</details>

> **Source check.** In Card's study the IV estimate is *larger* than OLS, which is the opposite of what ability bias alone predicts (ability bias should make OLS too big). Wooldridge and Card discuss explanations: measurement error in education biases OLS down, and IV may estimate the return for people whose schooling depends on proximity, which can be higher. If a key says "IV corrects the upward ability bias, so IV should be smaller," it's not consistent with this example.

---

## Practice

<details><summary>True or false: IV is unbiased if the instrument is valid.</summary>

False. IV is consistent, but biased in finite samples.
</details>

<details><summary>Why are IV standard errors larger?</summary>

IV only uses the variation in $x$ that $z$ explains ($R^2_{x,z}<1$), so it works with less information than OLS.
</details>

<details><summary>The first-stage F is 3. What should you worry about?</summary>

A weak instrument: large SEs, finite-sample bias toward OLS, and big inconsistency from any small validity violation.
</details>

---

[← Heteroskedasticity](09-heteroskedasticity.md) · [Map](../README.md) · [Next: Time series foundations →](11-time-series-foundations-distributed-lags.md)
