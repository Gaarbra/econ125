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

## Start here: a coin flip that moves education

**Smallest example.** 200 people enter a lottery. A coin flip gives half of them a college tuition voucher. Ten years later:

| Group | Average education | Average log wage |
|---|---|---|
| Won the voucher ($z=1$) | 14.0 years | 2.62 |
| Lost ($z=0$) | 13.0 years | 2.52 |

The coin is random, so winners and losers have the same ability, family background and motivation on average. The **only** systematic difference is the voucher.

- The voucher raised education by $14.0-13.0=1.0$ year. (**First stage**)
- The voucher raised log wages by $2.62-2.52=0.10$. (**Reduced form**)
- If the voucher affects wages *only* through education, all 0.10 of the wage gain came from that 1.0 year.

Effect of one year of education $=0.10/1.0=0.10$ log points, about **+10% wages per year**.

**Name it.** That ratio is the **Wald estimator**, the simplest IV estimate:

$$\hat\beta_{IV}=\frac{\bar y_1-\bar y_0}{\bar x_1-\bar x_0}=\frac{\text{reduced form}}{\text{first stage}}$$

The coin did the job a control variable can't: it created variation in education that is unrelated to ability by construction.

> **Exact problem.** Winners average 12.5 years of education and log wage 2.40. Losers average 12.0 years and 2.36. Effect of a year of education?

<details><summary>Answer</summary>

Quantity: the causal effect of one year of education on wages, in percent.
First stage $0.5$ years. Reduced form $0.04$ log points. $0.04/0.5=0.08$: about **+8% per year**, positive.
</details>

> **Variant.** The voucher raised education by only 0.1 years, and log wages by 0.03. Compute the estimate. What worries you?

<details><summary>Answer</summary>

$0.03/0.1=0.30$, a **30% return per year**: implausibly large. The first stage is tiny, so the denominator is near zero, and any direct effect of the voucher on wages (say, the winners also got career counseling) gets multiplied by 10. That's a weak instrument.
</details>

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

### A first stage with controls

**Smallest example.** Use distance to the nearest college (in miles) as the instrument for education, with age as a control:

$$educ=\alpha_0+\alpha_1\,dist+\alpha_2\,age+v$$

**Expected sign of $\alpha_1$: negative.** Living farther from a college makes attending more costly, so education falls with distance. $\alpha_1$ is in years of education per mile.

**Relevance test:** $H_0:\alpha_1=0$ against $H_1:\alpha_1\ne0$. You must **reject**. Gillen's rule of thumb (Lecture 20): the first-stage $F$ should be **at least 12**. Many textbooks say 10.

> **Exact problem.** $\hat\alpha_1=-0.02$ years per mile (SE 0.005). Interpret it, and test relevance.

<details><summary>Answer</summary>

Every extra mile from a college lowers predicted education by **0.02 years**, holding age fixed (100 miles: 2 fewer years). $t=-0.02/0.005=-4$, so $F=t^2=16\ge12$. Relevant.
</details>

> **Variant.** $\hat\alpha_1=+0.001$ (SE 0.002). What do you conclude?

<details><summary>Answer</summary>

$t=0.5$, $F=0.25$. Not relevant. Also the sign is the opposite of what theory predicts. Distance can't be used as the instrument.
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
- **Weak instruments** (small $R^2_{x,z}$): huge SEs, and even a tiny violation of exogeneity causes large inconsistency. Rule of thumb: first-stage $F\ge12$ (Gillen, Lecture 20; textbooks often say 10).

### Why IV is biased but consistent

**Smallest example.** $\hat\beta_{IV}$ is a ratio of two sample covariances: $\widehat{\mathrm{Cov}}(z,y)/\widehat{\mathrm{Cov}}(z,x)$. Both are noisy. Suppose in repeated samples the denominator comes out as 0.5 or 1.5 with equal chance, and the numerator is always 1. The average ratio is $\tfrac12(1/0.5+1/1.5)=\tfrac12(2+0.67)=1.33$, not $1/1=1$.

**Name it.** The average of a ratio isn't the ratio of the averages, so $E[\hat\beta_{IV}]\ne\beta$ in a finite sample: **biased**. As $n$ grows, both sample covariances settle on their population values, so the ratio settles on $\mathrm{Cov}(z,y)/\mathrm{Cov}(z,x)=\beta$: **consistent**. The bias is worst when the denominator is near zero, which is the weak-instrument case.

### Why IV standard errors are larger

**Smallest example.** OLS uses all the variation in education. IV uses only the part of education that the instrument moves: in the lottery, 1.0 year of gap between two groups. If distance explains 4% of the variation in education ($R^2_{x,z}=0.04$), IV works with 4% of the variation OLS had.

**Name it.**

$$\mathrm{Var}(\hat\beta_{IV})=\frac{\sigma^2}{SST_x\,R^2_{x,z}}$$

With $R^2_{x,z}=0.04$, the variance is 25 times larger and the SE 5 times larger. F2024 I.B.3.b says this in words: the first stage leaves "substantially lower variation in the fitted values of Educ."
- If $x$ is actually exogenous, OLS is better: same target, smaller variance.

> **Check.** True or false: a valid instrument makes IV unbiased.

<details><summary>Answer and diagnose</summary>

**False.** IV is consistent, but biased in finite samples, and the bias toward OLS is worse when the instrument is weak.

**If you said true:** "valid" buys consistency, not unbiasedness (page 01).
</details>

---

## How this connects

- Subtracting a confounder (controls) vs building exogeneity (IV): [chain 4](14-connecting-the-dots.md#chain-4-exogeneity-by-subtraction-or-by-construction).
- With a binary instrument, the first stage and reduced form are both differences in means: [chain 1](14-connecting-the-dots.md#chain-1-from-an-average-to-difference-in-differences).

---

## When you see this

| Trigger in the question | What it means | What to do | Common miss |
|---|---|---|---|
| "randomly assigned", "lottery", "alarm went off", "built essentially at random" | a candidate instrument | check relevance (first stage) and argue validity | treating it as a control variable |
| "what condition makes z relevant" | first stage | $H_0:\pi_1=0$ must be **rejected**; $F\ge12$ | writing a condition on $u$ |
| "what condition makes z valid" | exogeneity | $\mathrm{Corr}(z,\text{omitted variable})=0$, named explicitly | saying "testable with the first stage" |
| "is IV unbiased? consistent?" | ratio of noisy covariances | not unbiased; consistent | "valid means unbiased" |
| "IV vs OLS standard errors" | IV uses only $z$-driven variation | IV larger (almost surely with a binary $z$) | "same" or "smaller" |
| "interpret $\pi_0$, $\pi_1$ with a binary instrument" | group means | $\pi_0$ = mean $x$ when $z=0$; $\pi_1$ = difference | reading them as causal effects on $y$ |
| "should you add control W" | precision | yes if W explains $y$ and is unrelated to $z$ | worrying it biases IV |
| "first-stage F = 3" | weak instrument | IV is unreliable; find a stronger instrument | reporting the IV estimate as is |

---

## Worked examples

**1. College proximity and wages (Wooldridge Ex. 15.4, Card 1995).** Growing up near a four-year college instruments for education.

> **Predict.** Will the IV return be bigger or smaller than OLS? What about its SE?

<details><summary>Solution</summary>

The IV return is about **13%** versus about **7.5%** from OLS, with a much larger SE (about 0.055 vs 0.003). Validity is debatable.

**One reason exogeneity fails:** families who live near colleges are more often urban and higher-income, and those traits raise children's earnings directly, not only through education.
</details>

**2. Sleep and exam scores (F2025 I.A).** A dorm fire alarm at 2 a.m. instruments for sleep.

<details><summary>Solution</summary>

- First stage $Sleep=\pi_0+\pi_1Alarm$: test $H_0:\pi_1=0$ vs $\pi_1\ne0$.
- Validity requires $\mathrm{Corr}(Alarm,\text{study hours})=0$.
- Exclusion could fail if the alarm causes stress that hurts scores directly.
- IV SEs will almost surely exceed OLS SEs with a binary instrument.
- The key's $\beta_0$: average sleep of students without an alarm. $\beta_1$: the difference in sleep for students with an alarm.

**One reason exogeneity fails:** the alarm causes stress or panic that hurts scores directly, not only through lost sleep (exclusion fails). Or the affected dorms house a different mix of students, such as first-years.
</details>

**3. Doctor visits and health (F2023 I.A).** Distance to the nearest doctor instruments for visits.

<details><summary>Solution</summary>

Relevance: distance must predict visits. Validity: distance must be uncorrelated with diet quality (the omitted variable). Controls that explain health but are unrelated to distance (like exercise) are worth including: they shrink SEs.

**One reason exogeneity fails:** people far from doctors are more often rural, with different jobs, diets and activity levels that affect health directly.
</details>

**4. School construction in Indonesia (Duflo 2001, F2024 I.B).** New schools built in a woman's district at ages 2–5 instrument for her education.

<details><summary>Solution</summary>

First stage: $Educ=\pi_0+\pi_1age+\pi_2Schools+v$; test $\pi_2=0$. Expected sign of $\pi_2$: positive (more schools nearby, more schooling). Validity: $\mathrm{Corr}(Schools,\ Attitude)=0$, where Attitude is the progressiveness of local attitudes to women's rights (the key's omitted variable). IV here is consistent but not unbiased, with bigger SEs than OLS (F2024 I.B.3).

**One reason exogeneity fails:** the exam says locations were "essentially at random." If the government instead built more schools where enrollment was low, schools would correlate with poverty, which also lowers labor-force participation directly.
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

### Three levels

**(a) Same as lecture.** Fire alarm as an instrument for sleep. Write the relevance null, the validity condition if study hours is the only omitted variable, and say whether IV is consistent. (F2025 I.A.2–3)

<details><summary>Answer</summary>

Relevance: $H_0:\pi_1=0$ vs $H_1:\pi_1\ne0$; reject. Validity: $\mathrm{Corr}(Alarm,Study)=0$. Consistent: yes, if both hold.
</details>

**(b) Numbers changed.** Alarm students slept 2.0 fewer hours and scored 5 points lower. Wald estimate, direction and units?

<details><summary>Answer</summary>

$(-5)/(-2.0)=+2.5$ **points per hour of sleep**.
</details>

**(c) Reworded.** "Judges are randomly assigned to defendants. Some judges are much harsher. You want the effect of sentence length on future employment." Name the instrument, the first stage and one way validity could fail. (Lecture 20, slide 23)

<details><summary>Answer</summary>

Instrument: the assigned judge's average sentence. First stage: $sentence=\pi_0+\pi_1\,judgeHarshness+v$; reject $\pi_1=0$. Validity could fail if harsh judges also affect employment another way, for example by imposing extra probation conditions (exclusion fails).
</details>

**Real exam questions:** F2025 I.A.2–3 (sleep, fire alarm), F2024 I.B.2–3 (Duflo schools), F2023 I.A.2–3 (doctor distance; whether to add Exercise).

---

[← Heteroskedasticity](09-heteroskedasticity.md) · [Map](../README.md) · [Next: Time series foundations →](11-time-series-foundations-distributed-lags.md)
