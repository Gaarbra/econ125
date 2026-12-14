# 07 · Binary Regressors, Group Differences & Model Selection

> Lectures 16–17 · Wooldridge Ch. 6.3, Ch. 7 · [Back to the map](../README.md)
>
> Format: **Start from** → **Predict** (commit first) → **Resolve** → **Check** on a changed case → **Diagnose** if you miss. Full explanation on [page 01](01-probability-and-distributions.md).

---

## A single dummy is a difference in means

**Start from:** OLS residuals sum to zero within any group you put a dummy for, and with only an intercept, OLS fits the mean (page 03).

**Move.** A dummy $D$ is 1 for one group, 0 for the other. With $y=\beta_0+\beta_1D+u$, the fitted value is $\hat\beta_0$ for $D=0$ and $\hat\beta_0+\hat\beta_1$ for $D=1$. OLS fits each group's mean:

$$y=\beta_0+\beta_1D+u \quad\Rightarrow\quad \hat\beta_0=\bar y_{D=0},\qquad \hat\beta_1=\bar y_{D=1}-\bar y_{D=0}$$

> **Predict.** Average wage is 22 dollars per hour for union workers and 18 for non-union workers. Regress wage on $union$. Give both coefficients with units.

<details><summary>Resolve</summary>

$\hat\beta_0=$ **18 dollars per hour** (the base group's mean). $\hat\beta_1=$ **+4 dollars per hour** (the gap).

If you said $\hat\beta_1=22$: the dummy coefficient is a *difference from the base group*, never a level.
</details>

> **Check (changed case).** Same data, but you code $nonunion=1-union$ and regress wage on $nonunion$. Coefficients?

<details><summary>Answer and diagnose</summary>

Intercept $=22$ (now union is the base), slope $=-4$. Same information, flipped base.

**If you kept 18 and 4:** the intercept is always the mean of whichever group has the dummy equal to 0.
</details>

With controls, $\beta_1$ is the group gap **holding the controls fixed**.

---

## Dummies for categories

> **Predict.** Marital status has three categories (single, married, divorced). With an intercept, how many dummies do you include, and why not three?

<details><summary>Resolve</summary>

**Two.** Three dummies always sum to 1, which equals the intercept column: perfect collinearity, the **dummy trap** (page 04). The omitted category is the **base group**, and each coefficient is the gap from it.
</details>

> **Check (changed case).** In $\log(wage)$, the married dummy (base: single) is 0.40. What's the exact percent gap?

<details><summary>Answer and diagnose</summary>

$100(e^{0.40}-1)=$ **49.2%** higher, not 40%. For a dummy the change is a full jump from 0 to 1, so the small-change approximation is poor when the coefficient is big.

**If you said 40%:** use the exact formula $100(e^{\hat\delta}-1)$ for dummies, especially above about 0.1.
</details>

### Ordinal variables

**Move.** A credit rating or Michelin stars (1, 2, 3) can enter as one number or as dummies. One number assumes every step is worth the same. Dummies let each step differ, which you can then test:

$$price=\beta_0+\delta_2\,TwoStar+\delta_3\,ThreeStar+u \qquad H_0:\delta_3=2\delta_2$$

> **Predict.** Why is the null $\delta_3=2\delta_2$ and not $\delta_3=\delta_2$?

<details><summary>Resolve</summary>

Both are gaps from one star. Equal steps means going 1→3 is two steps, so it should be worth twice going 1→2. $\delta_3=\delta_2$ would mean the third star adds nothing.
</details>

---

## Intercept shifts vs slope shifts

**Start from:** interactions (page 06). A slope that depends on another variable. Here that variable is a dummy.

![Dummy shifts](../assets/07_dummy_shifts.png)

$$\log(wage)=\beta_0+\delta_0\,female+\beta_1\,educ+\delta_1\,female\cdot educ+u$$

> **Predict.** Write the line for men and the line for women. What does $\delta_0$ alone measure?

<details><summary>Resolve</summary>

- Men ($female=0$): $\beta_0+\beta_1educ$.
- Women: $(\beta_0+\delta_0)+(\beta_1+\delta_1)educ$.

$\delta_0$ is the gender gap **at $educ=0$**, where nobody in the sample is. To get the gap at $educ=c$ with its SE, replace $female\cdot educ$ with $female\cdot(educ-c)$ (centering, page 06).
</details>

> **Check (changed case).** Which test answers "same return to education for men and women," and which answers "no gender difference at all"?

<details><summary>Answer and diagnose</summary>

Same slope: $H_0:\delta_1=0$ (**$t$ test**). No difference at all: $H_0:\delta_0=\delta_1=0$ (**$F$ test**, two restrictions).

**If you used a $t$ on $\delta_0$ for "no difference":** a zero intercept gap at $educ=0$ says nothing about the gap at other education levels when the slopes differ.
</details>

### The plug-in table: set the dummy, collect terms

**Smallest example.** $\widehat{\log wage}=0.40-0.20\,female+0.08\,educ-0.01\,female\cdot educ$.

Set the dummy to each value, then collect the intercept terms and the $educ$ terms:

| Group | Set | Intercept | Slope on $educ$ |
|---|---|---|---|
| Men | $female=0$ | $0.40$ | $0.08$ |
| Women | $female=1$ | $0.40-0.20=0.20$ | $0.08-0.01=0.07$ |

The gap at any education level is after minus before: (women's line) − (men's line) $=-0.20-0.01\,educ$. At 12 years: $-0.32$, about **32% lower** (exactly 27% lower).

> **Exact problem (F2023 II.3).** $\widehat{lCEOSal}=3.50+0.25\,lSales+0.01\,roe+0.50\,cons-0.05\,lSales\cdot cons-0.005\,roe\cdot cons$. Coefficients for consumer-goods firms only?

<details><summary>Answer</summary>

Set $cons=1$ and collect: intercept $3.50+0.50=4.00$; $lSales$: $0.25-0.05=0.20$; $roe$: $0.01-0.005=0.005$.
</details>

> **Variant.** Same model. The salary gap between consumer and non-consumer firms with $lSales=10$ and $roe=20$?

<details><summary>Answer</summary>

Consumer minus non-consumer $=0.50-0.05(10)-0.005(20)=0.50-0.50-0.10=-0.10$: about **10% lower** pay at consumer firms (exactly 9.5% lower).
</details>

### Dummy × dummy

$$y=\beta_0+\beta_1F+\beta_2M+\beta_3(F\cdot M)+u$$

> **Predict.** Fill in $E[y]$ for each of the four groups before opening.

<details><summary>Resolve</summary>

| Group | $E[y]$ |
|---|---|
| F = 0, M = 0 (base) | $\beta_0$ |
| F = 1, M = 0 | $\beta_0+\beta_1$ |
| F = 0, M = 1 | $\beta_0+\beta_2$ |
| F = 1, M = 1 | $\beta_0+\beta_1+\beta_2+\beta_3$ |

$\beta_3$ is a difference-in-differences: how much the F effect changes when M = 1.
</details>

> **Check.** Four group means: 10 (base), 13 (F only), 11 (M only), 18 (both). Recover all four coefficients.

<details><summary>Answer and diagnose</summary>

$\beta_0=10$, $\beta_1=3$, $\beta_2=1$, $\beta_3=18-10-3-1=4$.

**If you said $\beta_3=18-10=8$:** the both-group gets the two main effects *plus* the interaction. Subtract all three.
</details>

---

## Full interactions and the Chow test

**Move.** Interact a group dummy with **every** regressor, so the group gets its own intercept *and* its own slopes:

$$y=\beta_0+\beta_1x_1+\beta_2x_2+\delta_0D+\delta_1Dx_1+\delta_2Dx_2+u$$

- Base group coefficients = $\beta$'s. Other group = $\beta+\delta$.
- So **δ = (group 1 estimate) − (group 0 estimate)** when the groups are fit separately.
- Fitting each group separately gives the same coefficients, and $SSR_{ur}=SSR_A+SSR_B$.
- Test $H_0:$ all $\delta=0$ with the [Chow F test](05-multiple-regression-inference.md#chow-test-do-two-groups-share-one-regression).

**Degrees-of-freedom check.** Numerator: $k+1$ (every coefficient that pooling forces to be shared, intercept included). Denominator: $n-2(k+1)$, with $n$ counting **both** groups. The fully interacted model estimates $2(k+1)$ coefficients, which is where the denominator comes from. Gillen's slide (Lecture 17, slide 34) gives the general case: $(k+1)(g-1)$ and $n-(k+1)g$.

> **Exact problem (F2025 III.A.5).** Urban and non-urban markets, each with intercept, $xpriceT$ and $xpriceT^2$ ($k=2$), $n=160$. Null and both df?

<details><summary>Answer</summary>

$H_0:\delta_0=\delta_1=\delta_2=0$. Numerator df $=3$. Denominator $=160-6=154$.
</details>

> **Variant (F2024 III.A.5–8).** Recession and non-recession periods, $k=2$, $n=480$. Null and both df. The statistic is $F=2.10$, and the 10% and 5% critical values are 2.09 and 2.62. Three lines.

<details><summary>Answer</summary>

Null: $\delta_0=\delta_1=\delta_2=0$ (no difference in dynamics). df: 3 and $480-6=474$. Decision: $2.10>2.09$, reject at 10%; $2.10<2.62$, fail to reject at 5%. Meaning: weak evidence that recession dynamics differ; not significant at conventional levels.

> **Source check (F2024 III.A.8.c.ii).** The key concludes "we would reject the null hypothesis that recessions affect housing start dynamics at conventional levels." The null is that recessions **don't** change the dynamics, and at 5% we **fail to reject** it. The key's sentence has the null reversed. The intended meaning matches the answer above. Also III.A.8.c.i: $F>1$ means adding the interactions **raises** $\bar R^2$ (page 07, model selection).
</details>

> **Predict.** Separate regressions give intercepts 0.465 (urban) and 0.405 (non-urban), and price slopes 0.650 and 0.600. Non-urban is the base. What are $\hat\delta_0$ and $\hat\delta_1$ in the pooled interacted model?

<details><summary>Resolve</summary>

$\hat\delta_0=0.465-0.405=$ **0.06**, $\hat\delta_1=0.650-0.600=$ **0.05**.
</details>

> **Check (changed case).** Base coefficients are (3.50, 0.25, 0.01), and interactions with a consumer-goods dummy are (0.50, −0.05, −0.005). What would a regression on consumer firms *only* give?

<details><summary>Answer and diagnose</summary>

Add: (4.00, 0.20, 0.005).

**If you gave the interactions themselves:** the interactions are the *differences*. The group's own coefficients are base plus difference.
</details>

---

## Difference-in-differences

**Start from:** dummy × dummy above, with F = treated group and M = after the policy.

**Move.** A before–after comparison for the treated group mixes the policy with anything else that changed over time. Use the control group's change to estimate "anything else," then subtract it:

$$DiD=(\bar y_{T,post}-\bar y_{T,pre})-(\bar y_{C,post}-\bar y_{C,pre})$$

> **Predict.** Treated employment goes 20 → 21. Control employment goes 23 → 21. What's the DiD estimate, with units "workers per store"? Did the policy raise or lower employment?

<details><summary>Resolve</summary>

$(21-20)-(21-23)=1-(-2)=$ **+3 workers per store**. Employment *fell* in the control group by 2, so the treated group's +1 is 3 better than it would otherwise have been.

If you said +1: that's only the before–after change for the treated group, which ignores the common time trend.
</details>

> **Check.** What assumption makes this causal, and what would break it?

<details><summary>Answer and diagnose</summary>

**Parallel trends**: without treatment, both groups would have changed by the same amount. It breaks if something else hit only one group at the same time, or if the groups were already on different trends before the policy.

**If you said "the groups must have the same level":** levels can differ, since DiD subtracts them out. Only the *changes* must match.
</details>

---

## Model selection

**Start from:** adding any regressor can only lower SSR, so $R^2$ never falls.

**Move.** Penalize each extra parameter by using degrees-of-freedom-corrected variances:

$$\bar R^2=1-\frac{SSR/(n-k-1)}{SST/(n-1)}$$

> **Predict.** You add one variable with $|t|=1.4$. Does $\bar R^2$ rise or fall? With $|t|=0.6$?

<details><summary>Resolve</summary>

$|t|=1.4$: **rises**. $|t|=0.6$: **falls**. $\bar R^2$ rises exactly when the added variable's $|t|>1$ (or for a group, $F>1$). That's far below the 5% threshold of about 2, so $\bar R^2$ is a lenient criterion.
</details>

Rules:
- Use $\bar R^2$ to compare **non-nested** models with the **same** $y$ and sample. Use $F$ tests for nested models.
- Never compare $R^2$ across $y$ and $\log y$: they have different SSTs.

> **Check.** Model A predicts $price$, model B predicts $\log(price)$. B has the higher $R^2$. Is B better?

<details><summary>Answer and diagnose</summary>

**Can't tell from $R^2$.** They explain different variation. Compare them on the same scale, for example by converting B's predictions back to price (with the correction from page 06) and computing the squared correlation with actual price.

**If you said yes:** $R^2$ is a share of *that model's* $y$ variation, so it's only comparable for the same $y$.
</details>

### Which controls belong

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

> **Predict.** You're explaining used-car prices. Is Kelley Blue Book value a good regressor?

<details><summary>Resolve</summary>

**No, it's a bad control.** It's itself a prediction of the outcome, so it soaks up the effect of every car characteristic you care about.
</details>

---

## How this connects

- Dummy = difference in means, dummy × dummy = DiD, full interaction = Chow: [chain 1](14-connecting-the-dots.md#chain-1-from-an-average-to-difference-in-differences).
- Seasonal dummies and seasonal adjustment give the same slope (FWL): [chain 4](14-connecting-the-dots.md#chain-4-exogeneity-by-subtraction-or-by-construction).

---

## When you see this

| Trigger in the question | What it means | What to do | Common miss |
|---|---|---|---|
| "estimate the model separately for each group" | full interaction | $\delta$ = (group-1 estimate) − (base estimate) | reporting the group-1 estimate as $\delta$ |
| "dropped all non-consumer firms" | plug-in table | set the dummy to 1, add main effect + interaction | giving the interaction alone |
| "interpret $\beta_1$ with an interaction" | base group at 0 of the other variable | say which group and which value | calling it the average effect |
| "no difference at all between groups" | all $\delta$'s zero | $F$ (Chow) with $k+1$ restrictions | one $t$ test on the intercept dummy |
| "stars from 1 to 3" | ordinal variable | dummies, then test equal steps | one number assuming equal steps |
| "adjusted R² higher or lower" after adding $q$ variables | $F$ vs 1 | higher if $F>1$ | using significance |
| "Kelley Blue Book value" as a regressor | bad control | leave it out | picking the model with the top $R^2$ |
| "log y with a dummy coefficient 0.40" | big jump | $100(e^{0.40}-1)=49\%$ | "40%" |

---

## Worked examples

**1. Recovering interaction coefficients (F2025 III.A.4).** Separate fits for urban and non-urban markets: intercepts 0.465 and 0.405; price slopes 0.650 and 0.600.

<details><summary>Solution</summary>

In the pooled interacted model, $\hat\delta_0=0.465-0.405=0.06$ and $\hat\delta_1=0.650-0.600=0.05$.
</details>

**2. Consumer-goods CEOs (F2023 II.3).** Base coefficients (3.50, 0.25, 0.01), interactions with $cons$ (0.50, −0.05, −0.005).

<details><summary>Solution</summary>

A regression on consumer firms only would give (4.00, 0.20, 0.005).
</details>

**3. Choosing a car-price model (F2023 II.5).**

<details><summary>Solution</summary>

Kelley Blue Book value is a bad control: it's itself a prediction of the outcome. Among the remaining models with the same $y$, pick the higher $\bar R^2$.
</details>

> **Source check.** Separate-group regressions and the fully interacted model give **identical coefficients**, but their SEs match only if the error variance is the same in both groups. With different variances, the separate regressions are fine and the pooled interacted model's classical SEs are wrong (use robust SEs). Keys sometimes say the two are "identical" without that caveat.

---

## Practice

<details><summary>Three categories (single, married, divorced) plus an intercept. How many dummies?</summary>

Two. The omitted category is the base group.
</details>

<details><summary>Adjusted R² went up when you added two variables, but neither is significant. Contradiction?</summary>

No. $\bar R^2$ rises whenever their joint $F>1$, far below any significance threshold.
</details>

<details><summary>In log(wage), a female dummy is −0.25. Exact percent gap?</summary>

$100(e^{-0.25}-1)=-22.1\%$.
</details>

### Three levels

**(a) Same as lecture.** Separate fits: non-urban intercept 0.405, slope 0.600; urban 0.465 and 0.650. Find $\hat\beta_0$, $\hat\beta_1$, $\hat\delta_0$, $\hat\delta_1$ in the interacted model with non-urban as base. (F2025 III.A.4)

<details><summary>Answer</summary>

$\hat\beta_0=0.405$, $\hat\beta_1=0.600$, $\hat\delta_0=0.06$, $\hat\delta_1=0.05$.
</details>

**(b) Numbers changed.** Michelin prices: one-star mean 150, two-star 230, three-star 400 dollars. With one-star as base, write the dummy coefficients. Do the steps look equal? (F2024 II.6)

<details><summary>Answer</summary>

$\delta_2=80$, $\delta_3=250$. Equal steps would need $\delta_3=2\delta_2=160$. The third star is worth far more than the second, so the single "stars" regressor is a poor fit.
</details>

**(c) Reworded.** "Model A includes KBB value and has $\bar R^2=0.84$. Model B uses miles and MPG in logs, $\bar R^2=0.60$. Model C uses quadratics, $\bar R^2=0.58$. Which is most informative about the v6 engine's value?" (F2023 II.5)

<details><summary>Answer</summary>

Model B (the key's Model III). A's KBB value is a bad control: it already prices in the engine. Between the rest, pick the higher $\bar R^2$.
</details>

**Real exam questions:** F2025 III.A.4–5 (separate fits to interaction coefficients; Chow), F2024 III.A.5–8 (recession interactions; $F$ and $\bar R^2$), F2024 II.6 (star dummies), F2023 II.3 (consumer-goods CEO interactions), F2023 II.5 (KBB bad control; $\bar R^2$), F2023 III.B.4 (white vs minority applicants, Chow).

---

[← Functional form](06-functional-form-interactions-prediction.md) · [Map](../README.md) · [Next: Binary outcomes →](08-binary-response-models.md)
