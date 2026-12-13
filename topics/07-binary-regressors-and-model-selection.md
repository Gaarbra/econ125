# 07 · Binary Regressors, Group Differences & Model Selection

> Lectures 16–17 · Wooldridge Ch. 6.3, Ch. 7 · [Back to the map](../README.md)

---

## A single dummy is a difference in means

$$y=\beta_0+\beta_1D+u \quad\Rightarrow\quad \hat\beta_0=\bar y_{D=0},\qquad \hat\beta_1=\bar y_{D=1}-\bar y_{D=0}$$

With controls, $\beta_1$ is the group gap **holding the controls fixed**.

## Dummies for categories

- With $g$ categories include $g-1$ dummies plus an intercept. Including all $g$ is the **dummy trap** (perfect collinearity).
- The omitted category is the **base group**; each coefficient is a difference from it.
- In a $\log y$ model, the exact percent gap is $100(e^{\hat\delta}-1)$.

### Ordinal variables

A credit rating or Michelin stars (1, 2, 3) can enter as one number or as dummies. The single-number version assumes equal steps, which you can test:

$$price=\beta_0+\delta_2\,TwoStar+\delta_3\,ThreeStar+u \qquad H_0:\delta_3=2\delta_2$$

## Intercept shifts vs slope shifts

![Dummy shifts](../assets/07_dummy_shifts.png)

$$\log(wage)=\beta_0+\delta_0\,female+\beta_1\,educ+\delta_1\,female\cdot educ+u$$

- Men: $\beta_0+\beta_1educ$. Women: $(\beta_0+\delta_0)+(\beta_1+\delta_1)educ$.
- Same slope: $H_0:\delta_1=0$ (t test). No difference at all: $H_0:\delta_0=\delta_1=0$ (F test).
- $\delta_0$ alone is the gap at $educ=0$. To get the gap at $educ=c$ with its SE, replace $female\cdot educ$ with $female\cdot(educ-c)$.

### Dummy × dummy

$$y=\beta_0+\beta_1F+\beta_2M+\beta_3(F\cdot M)+u$$

| Group | $E[y]$ |
|---|---|
| F = 0, M = 0 (base) | $\beta_0$ |
| F = 1, M = 0 | $\beta_0+\beta_1$ |
| F = 0, M = 1 | $\beta_0+\beta_2$ |
| F = 1, M = 1 | $\beta_0+\beta_1+\beta_2+\beta_3$ |

$\beta_3$ is a difference-in-differences: how much the F effect changes when M = 1.

## Full interactions and the Chow test

Interact a group dummy with **every** regressor:

$$y=\beta_0+\beta_1x_1+\beta_2x_2+\delta_0D+\delta_1Dx_1+\delta_2Dx_2+u$$

- Base group coefficients = $\beta$'s. Other group = $\beta+\delta$.
- So **δ = (group 1 estimate) − (group 0 estimate)** when the groups are fit separately.
- Fitting each group separately gives the same coefficients, and $SSR_{ur}=SSR_A+SSR_B$.
- Test $H_0:$ all $\delta=0$ with the [Chow F test](05-multiple-regression-inference.md#chow-test-do-two-groups-share-one-regression).

## Difference-in-differences

$$DiD=(\bar y_{T,post}-\bar y_{T,pre})-(\bar y_{C,post}-\bar y_{C,pre})$$

Requires parallel trends: without treatment, both groups would have changed by the same amount.

## Model selection

$$\bar R^2=1-\frac{SSR/(n-k-1)}{SST/(n-1)}$$

- $R^2$ never falls when you add a variable; $\bar R^2$ rises **only if** the added variable's $\lvert t\rvert>1$ (a group's $F>1$).
- Use $\bar R^2$ to compare **non-nested** models with the **same** $y$ and sample. Use F tests for nested models.
- Never compare $R^2$ across $y$ and $\log y$.

```mermaid
flowchart TD
  C[Candidate control] --> Q1{Is it caused by x, a mechanism?}
  Q1 -->|yes| BAD1[Leave out: removes part of the effect]
  Q1 -->|no| Q2{Is it another measure or forecast of y?}
  Q2 -->|yes| BAD2[Leave out: bad control]
  Q2 -->|no| Q3{Related to both x and y?}
  Q3 -->|yes| GOOD1[Include: fixes OVB]
  Q3 -->|no, predicts y only| GOOD2[Include: smaller SEs]
```

---

## Worked examples

**1. Recovering interaction coefficients (Gillen practice final).** A model is fit separately for urban and non-urban markets. Intercepts are 0.465 and 0.405; slopes on price are 0.650 and 0.600. In the pooled interacted model, $\hat\delta_0=0.465-0.405=0.06$ and $\hat\delta_1=0.650-0.600=0.05$.

**2. Consumer-goods CEOs (Gillen practice final).** Base coefficients (3.50, 0.25, 0.01), interactions with $cons$ (0.50, −0.05, −0.005). A regression on consumer firms only would give (4.00, 0.20, 0.005).

**3. Choosing a car-price model (Gillen practice final).** Including Kelley Blue Book value as a regressor is a bad control: it is itself a prediction of the outcome. Among the remaining models with the same $y$, pick the higher $\bar R^2$.

---

## Practice

<details><summary>Three categories (single, married, divorced) plus an intercept. How many dummies?</summary>

Two. The omitted category is the base group.
</details>

<details><summary>Adjusted R² went up when you added two variables, but neither is significant. Contradiction?</summary>

No. $\bar R^2$ rises whenever their joint $F>1$, far below any significance threshold.
</details>

---

[← Functional form](06-functional-form-interactions-prediction.md) · [Map](../README.md) · [Next: Binary outcomes →](08-binary-response-models.md)
