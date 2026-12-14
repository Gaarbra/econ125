# 04 · Multiple Regression: Estimation, Bias & Variance

> Lectures 9–11 · Wooldridge Ch. 3 · [Back to the map](../README.md)
>
> Format: **Start from** → **Predict** (commit first) → **Resolve** → **Check** on a changed case → **Diagnose** if you miss. Full explanation on [page 01](01-probability-and-distributions.md).

$$y=\beta_0+\beta_1x_1+\beta_2x_2+\cdots+\beta_kx_k+u$$

Adding regressors lets us hold other *observed* factors fixed. $\beta_j$ is the effect of $x_j$ **ceteris paribus**.

---

## Partialling out (Frisch–Waugh–Lovell)

**Start from:** simple regression (page 03). The slope is $\widehat{\mathrm{Cov}}(x,y)/\widehat{\mathrm{Var}}(x)$, and residuals are uncorrelated with whatever you regressed on.

### Step 1: the problem

**Move.** You want the effect of education ($x_1$) on wages, but education moves together with experience ($x_2$). If you compare people with different education, you also compare people with different experience. You need the part of education that experience *can't* account for.

> **Predict.** You regress education on experience and keep the residual $e_1$. What is the correlation between $e_1$ and experience, and what does $e_1$ represent in words?

<details><summary>Resolve</summary>

**Zero**, by construction (page 03: residuals are uncorrelated with the regressor). $e_1$ is the variation in education that experience can't predict: people with more or less schooling *than you'd expect given their experience*. Gillen calls this the **experimental variation** in $x_1$, since it acts as if education were assigned independently of experience.
</details>

### Step 2: the three regressions

**Move.** Use only that clean variation to estimate the slope:

1. **Control regression:** regress $x_1$ on the other $x$'s; keep residual $e_1$ ("experimental variation" in $x_1$).
2. **Predictive regression:** regress $y$ on the other $x$'s; keep residual $v$ ("valid uncontrolled variation" in $y$).
3. **Causal regression:** regress $v$ on $e_1$.

$$\hat\beta_1=\frac{\mathrm{Cov}(e_1,v)}{\mathrm{Var}(e_1)}=\frac{\sum\hat e_{i1}y_i}{\sum\hat e_{i1}^2}$$

The slope and residuals from step 3 are **identical** to the full multiple regression. That's the Frisch–Waugh–Lovell theorem.

![Partialling out](../assets/04_partialling_out.png)

> **Predict.** Step 2 (partialling the controls out of $y$) is optional for getting $\hat\beta_1$. Why does regressing raw $y$ on $e_1$ give the same slope?

<details><summary>Resolve</summary>

$e_1$ is uncorrelated with the controls, so the part of $y$ explained by the controls is also uncorrelated with $e_1$ and contributes nothing to $\mathrm{Cov}(e_1,y)$. That's why the right-hand formula uses $y_i$ directly. Step 2 still matters for the residuals and the SE.
</details>

> **Check (changed case).** Experience explains 90% of the variation in education ($R^2=0.9$ in the control regression). Compared with a case where it explains 10%, does that bias $\hat\beta_1$ or make it noisier?

<details><summary>Answer and diagnose</summary>

**Noisier, not biased.** Only 10% of education's variation survives in $e_1$, so the slope is estimated from little variation. That's the multicollinearity result below.

**If you said biased:** you are treating "the controls explain $x_1$" as a problem with what's left out. Bias comes from what's in $u$, not from what's in the controls.
</details>

The same logic explains why detrending or seasonally adjusting data first gives the same slope as including trend and season dummies ([topic 12](12-trends-persistence-spurious-regression.md#seasonality)).

### Four observations: partialling out by hand

**Smallest example.** Four people. $x_1$ is hours of tutoring, $x_2$ is a control (1 if in the honors section), $y$ is the exam score.

| Person | $x_1$ | $x_2$ | $y$ |
|---|---|---|---|
| A | 1 | 0 | 2 |
| B | 2 | 0 | 3 |
| C | 3 | 1 | 5 |
| D | 4 | 1 | 6 |

**Step 1: residuals of $x_1$ on the control.** Regressing $x_1$ on the dummy $x_2$ fits each group's mean: 1.5 for $x_2=0$, 3.5 for $x_2=1$. Residuals: $e_1=(-0.5,\ 0.5,\ -0.5,\ 0.5)$. This is tutoring *relative to others in the same section*.

**Step 2: regress $y$ on $e_1$.** $\hat\beta_1=\dfrac{\sum e_{i1}y_i}{\sum e_{i1}^2}=\dfrac{-1+1.5-2.5+3}{1}=$ **1.0** point per hour.

**Check.** The full regression of $y$ on $x_1$ and $x_2$ fits exactly: $y=1+1.0\,x_1+1.0\,x_2$. Same 1.0.

**Compare.** Regress $y$ on $x_1$ alone: slope $=7/5=$ **1.4**. The extra 0.4 is the honors effect, credited to tutoring because honors students also tutor more. That's the OVB formula below: $\beta_2\tilde\delta_1=1.0\times0.4=0.4$, where $\tilde\delta_1=0.4$ is the slope of $x_2$ on $x_1$.

**Name it.** Partialling out = keep the **residuals of $x$ on the controls**, then regress $y$ on those residuals. Only within-group variation in $x$ is used.

> **Exact problem (F2025 II.3).** Explain $e_j$ and $v_j$ in $\hat\beta_j=\mathrm{Cov}(e_j,v_j)/\mathrm{Var}(e_j)$ and how each is calculated.

<details><summary>Answer</summary>

$e_j$: the experimental variation in $x_j$, the part uncorrelated with the other $x$'s. It's the residual from the control regression of $x_j$ on all the other $x$'s. $v_j$: the valid uncontrolled variation in $y$, the part uncorrelated with the other $x$'s. It's the residual from the predictive regression of $y$ on all the other $x$'s.
</details>

> **Variant.** Change D's tutoring to 5 hours. What is $e_1$ now, and does the multiple-regression slope use the fact that honors students tutor more?

<details><summary>Answer</summary>

Group means: 1.5 and 4. $e_1=(-0.5,\ 0.5,\ -1,\ 1)$. No: only gaps *within* each section are used, so the honors-vs-regular difference in tutoring is thrown away.
</details>

---

## MLR assumptions (Gauss–Markov)

**Start from:** the SLR assumptions (page 03), which you already know buy unbiasedness (1–4) and the variance formula (1–5).

**Move.** Generalize each one to many regressors and add one for exact small-sample inference:

| | Assumption | Buys |
|---|---|---|
| MLR.1 | Linear in parameters | |
| MLR.2 | Random sample | |
| MLR.3 | No perfect collinearity | |
| MLR.4 | $E[u\mid x_1,\dots,x_k]=0$ | 1–4: **unbiased** and consistent |
| MLR.5 | $\mathrm{Var}(u\mid\mathbf x)=\sigma^2$ | 1–5: **BLUE**, usual SE formula valid |
| MLR.6 | $u\sim N(0,\sigma^2)$ | 1–6: **exact** t and F distributions |

For consistency alone, the weaker MLR.4′ suffices: $E[u]=0$ and $\mathrm{Cov}(x_j,u)=0$.

### Perfect collinearity

**Move.** MLR.3 replaces SLR.3. In FWL terms: if the other regressors explain $x_1$ *exactly*, then $e_1=0$ for everyone and the slope divides by zero.

> **Predict.** Which of these violate MLR.3? (a) $x$ and $x^2$. (b) A dummy for every region plus an intercept. (c) Income in dollars and income in thousands of dollars. (d) Shares of time spent in work, sleep and leisure that add up to 24 hours, all three included.

<details><summary>Resolve</summary>

**(b), (c) and (d).**
- (b) The region dummies sum to 1, which equals the intercept column (the dummy trap).
- (c) One is exactly 1000 times the other.
- (d) Any one share equals 24 minus the other two.
- (a) is fine. $x^2$ is a *non-linear* function of $x$, and MLR.3 only rules out exact *linear* relationships.

If you picked (a): you are thinking "related" equals "collinear." Only exact linear dependence breaks OLS.
</details>

---

## Omitted variable bias

**Start from:** FWL. A slope is computed from the variation in $x_1$ that the *included* regressors can't explain.

### Step 1: derive the bias

**Move.** Suppose the truth is $y=\beta_0+\beta_1x_1+\beta_2x_2+u$, but you leave out $x_2$. Then $x_2$ moves into the error. Whatever part of $x_2$ moves with $x_1$ gets credited to $x_1$. Writing $x_2$'s regression on $x_1$ as $x_2=\delta_0+\tilde\delta_1x_1+r$ and substituting:

$$E[\tilde\beta_1]=\beta_1+\beta_2\tilde\delta_1 \qquad \tilde\delta_1=\frac{\mathrm{Cov}(x_1,x_2)}{\mathrm{Var}(x_1)}$$

The bias is (effect of the omitted variable on $y$) × (how much it moves with $x_1$).

```mermaid
flowchart LR
  Z[Omitted variable, e.g. ability] -->|beta2| Y[Outcome: wage]
  Z -->|delta1| X[Regressor: education]
  X -->|beta1, what we want| Y
```

> **Predict.** $\beta_1=1$, $\beta_2=2$, $\mathrm{Cov}(x_1,x_2)=1$, $\mathrm{Var}(x_1)=4$, $\mathrm{Var}(x_2)=9$. Name the quantity, then compute $E[\tilde\beta_1]$.

<details><summary>Resolve</summary>

Quantity: the expected slope from the short regression of $y$ on $x_1$ alone.

$\tilde\delta_1=1/4$ (divide by the variance of the **included** variable), so $E[\tilde\beta_1]=1+2(0.25)=1.5$. The bias is **+0.5**, so the estimate is too big.

If you divided by 9: you regressed $x_1$ on $x_2$. The auxiliary regression is the omitted variable *on* the included one, because you're asking how much $x_2$ moves per unit of $x_1$.
</details>

> **Check (changed case).** Same, but $\beta_2=-2$. Direction and size of the bias?

<details><summary>Answer and diagnose</summary>

Bias $=-2(0.25)=-0.5$, so the slope is **too small**: $E[\tilde\beta_1]=0.5$.

**If you kept +0.5:** you are remembering the last answer instead of multiplying the two signs. Bias sign = sign($\beta_2$) × sign(corr).
</details>

### The sign rule as two facts

For an omitted variable $z$, answer two yes/no-and-sign questions:

1. **Does $z$ affect $y$?** Sign of $\beta_z$: + or −.
2. **Is $z$ related to $x$?** Sign of $\mathrm{Corr}(x,z)$: + or −.

**Bias sign = (sign 1) × (sign 2).** If either answer is "no," there's no bias.

> **Exact problem (F2024 I.B.1).** Women's labor-force participation on education. Omitted: how progressive local attitudes to women's rights are.

<details><summary>Answer</summary>

1. Progressive attitudes raise participation: **+**.
2. Progressive places also educate women more: **+**.

$(+)(+)=+$: the education coefficient is **too big**.
</details>

> **Variant (F2023 I.A.1).** Health score on doctor visits. Omitted: diet quality.

<details><summary>Answer</summary>

1. Better diet raises health: **+**.
2. People with better diets visit the doctor less: **−** (the key's choice; it could be argued either way).

$(+)(-)=-$: the visits coefficient is **too small**, so it can make doctor visits look harmful.
</details>

### Step 2: sign it without numbers

| | $\mathrm{Corr}(x_1,x_2)>0$ | $\mathrm{Corr}(x_1,x_2)<0$ |
|---|---|---|
| $\beta_2>0$ | **positive** bias (too big) | **negative** bias (too small) |
| $\beta_2<0$ | negative bias | positive bias |

No bias if either link is zero. More data does **not** fix it: the same term gives inconsistency.

**Answer template:** "The omitted variable is ___. It is (+/−) correlated with y and (+/−) correlated with x, so $\hat\beta_1$ is biased (up/down)."

> **Predict.** Health regressed on number of doctor visits, omitting diet quality. Diet improves health, and people who visit the doctor often tend to have worse diets. Which direction is the bias, and what's the danger?

<details><summary>Resolve</summary>

$\beta_2>0$ (diet helps health) and $\mathrm{Corr}<0$ (visits and diet move oppositely), so the bias is **negative**: the visits coefficient is too small. A truly helpful effect of doctor visits can show up as *harmful*.
</details>

> **Check (changed case).** Test score regressed on hours of sleep, omitting hours of study. Study raises scores, and better-prepared students also sleep more. Direction?

<details><summary>Answer and diagnose</summary>

$(+)\times(+)$: **positive** bias, so the sleep effect is overstated.

**If you got this wrong but the health case right:** you are pattern-matching "omitted variable means estimate too small." Rebuild both signs from the story each time.
</details>

### Other sources of bias

> **Predict.** Income is measured with random error. Is the coefficient biased if the error is in income as a *regressor*? As the *dependent variable*?

<details><summary>Resolve</summary>

- **Error in $x$:** biased **toward zero** (attenuation). Part of the variation in measured $x$ is pure noise unrelated to $y$, which dilutes the slope.
- **Error in $y$:** **no bias**, just more noise in $u$ and bigger SEs.
</details>

The rest of the list:
- **Simultaneity or reverse causality:** $y$ affects $x$. Needs IV ([topic 10](10-instrumental-variables.md)).
- **Bad controls:** controlling for a *mechanism* of $x$ (a mediator) removes part of the effect you want. Controlling for another measure of $y$ is also wrong.

> **Check.** You estimate the effect of a job-training program on wages and control for the worker's current job title. Good or bad control?

<details><summary>Answer and diagnose</summary>

**Bad.** Training likely raises wages *partly by* getting people better job titles. Holding the title fixed removes that channel and understates the program's effect.

**If you said good, since "more controls reduce OVB":** that only holds for variables determined *before* $x$. A variable that $x$ itself changes is an outcome, not a control.
</details>

---

## Variance of OLS and multicollinearity

**Start from:** simple regression variance $\sigma^2/SST_x$ (page 03), and FWL: the multiple-regression slope is a simple regression on $e_j$.

**Move.** Apply the simple formula to $e_j$ instead of $x_j$. The variation in $e_j$ is the part of $SST_j$ that the other regressors can't explain, which is a share $(1-R_j^2)$:

$$\mathrm{Var}(\hat\beta_j)=\frac{\sigma^2}{SST_j(1-R_j^2)}=\frac{\sigma^2}{n\mathrm{Var}(e_j)} \qquad VIF_j=\frac{1}{1-R_j^2}$$

$R_j^2$ comes from regressing $x_j$ on the other regressors. Three pieces drive precision: noise $\sigma^2$, spread $SST_j$ (grows with $n$) and collinearity $R_j^2$.

![VIF](../assets/04_vif.png)

> **Predict.** Two regressors have correlation 0.95. By what factor is the *standard error* inflated compared with uncorrelated regressors?

<details><summary>Resolve</summary>

$R_j^2=0.95^2=0.9025$, $VIF=1/(1-0.9025)=10.26$. That's the inflation of the **variance**. The SE is inflated by $\sqrt{10.26}\approx$ **3.2**.

If you said 10.26: right VIF, wrong quantity. The question asked about the SE.
</details>

> **Check (changed case).** You add a control that strongly predicts $y$ but is uncorrelated with $x_1$. What happens to $se(\hat\beta_1)$?

<details><summary>Answer and diagnose</summary>

It **falls**. The control soaks up variation in $y$, shrinking $\sigma^2$, while $R_1^2$ stays at zero, so no variation in $x_1$ is lost. That's a **good control**.

**If you said it rises because "more variables means more variance":** that's only true for controls correlated with $x_1$ that don't explain $y$.
</details>

Summary:
- Multicollinearity raises variance; it **never** causes bias.
- An irrelevant variable: no bias, but possibly higher variance.
- **Good controls** predict $y$ but are uncorrelated with $x$: they shrink $\sigma^2$ without shrinking $\mathrm{Var}(e_j)$.

$$\hat\sigma^2=\frac{SSR}{n-k-1} \qquad se(\hat\beta_j)=\sqrt{\frac{\hat\sigma^2}{SST_j(1-R_j^2)}}$$

**Gauss–Markov theorem:** under MLR.1–5, OLS has the smallest variance among all linear unbiased estimators (BLUE).

> **Predict.** Which Gauss–Markov conclusion fails under heteroskedasticity: unbiasedness or "best"?

<details><summary>Resolve</summary>

**"Best."** Unbiasedness only needs MLR.1–4. Heteroskedasticity breaks MLR.5, so OLS is no longer the minimum-variance estimator and the usual SE formula is wrong ([topic 09](09-heteroskedasticity.md#consequences)).
</details>

---

## How this connects

- OVB, partialling out, detrending and IV are one story about exogeneity: [chain 4](14-connecting-the-dots.md#chain-4-exogeneity-by-subtraction-or-by-construction).
- The VIF formula and the IV variance formula say the same thing about discarded variation: [chain 4, step 6](14-connecting-the-dots.md#chain-4-exogeneity-by-subtraction-or-by-construction).

---

## When you see this

| Trigger in the question | What it means | What to do | Common miss |
|---|---|---|---|
| "identify an omitted variable that would bias $\beta_1$" | OVB | name one that affects $y$ **and** is related to $x$ | naming one that affects only $y$ |
| "greater than, less than, or the same as if included" | bias sign | sign($\beta_z$) × sign(corr($x,z$)); + means the short estimate is bigger | flipping the comparison |
| "explain what $e_j$ represents" | FWL | residual of $x_j$ on the other $x$'s: experimental variation | describing $v_j$ |
| "two regressors correlated 0.95" | multicollinearity | bigger SEs, **no bias**; VIF $=1/(1-R_j^2)$ | saying biased |
| "control explains y but not x" | good control | include it: smaller SE, same slope | leaving it out |
| "control is caused by x" | bad control (mediator) | leave it out | including it "to be safe" |
| "Kelley Blue Book value", "another forecast of y" | bad control | leave it out | including it for fit |
| "more data will fix the bias" | OVB is inconsistency | false | agreeing |

---

## Worked examples

**1. Wage equation (Wooldridge Ex. 3.2).**

$$\widehat{\log(wage)}=0.284+0.092\,educ+0.0041\,exper+0.022\,tenure \qquad R^2=0.316$$

> **Predict.** The simple regression gave 0.083. Will adding experience and tenure move the education coefficient? Direction?

<details><summary>Solution</summary>

Holding experience and tenure fixed, one more year of education predicts about **9.2%** higher wages, up from 8.3% ([topic 03](03-simple-regression.md#worked-examples)). In this sample, education is negatively related to experience (more schooling means fewer years working at a given age), and experience raises wages, so the simple regression had negative OVB.
</details>

**2. Signing OVB (F2025 I.A.1 and F2023 I.A.1).**

<details><summary>Solution</summary>

- Score on sleep, omitting study hours: study raises scores (+), and prepared students sleep more (+), so $\hat\beta$ is **too big**.
- Health on doctor visits, omitting diet quality: diet improves health (+), frequent visitors have worse diets (−), so $\hat\beta$ is **too small**, and a helpful effect can look harmful.
</details>

**3. Numeric OVB (Gillen practice midterm).** $\beta_1=1$, $\beta_2=2$, $\mathrm{Cov}(x_1,x_2)=1$, $\mathrm{Var}(x_1)=4$.

<details><summary>Solution</summary>

$\tilde\delta_1=1/4$ and $E[\tilde\beta_1]=1+2(0.25)=1.5$. Divide by $\mathrm{Var}(x_1)$, the included variable.
</details>

> **Source check.** Some texts write the OVB formula with $\mathrm{Corr}(x_1,x_2)$ in place of $\tilde\delta_1$. That's fine for the **sign** but wrong for the **size**: the size needs the regression slope $\mathrm{Cov}/\mathrm{Var}(x_1)$. If a key gets a different number from the same inputs, check which one it used.

---

## Practice

<details><summary>You add a control positively related to both x and y. What happens to the slope on x?</summary>

It falls. The short regression had positive OVB, which the control removes.
</details>

<details><summary>Two regressors have correlation 0.95. What is the VIF?</summary>

$1/(1-0.95^2)=10.26$. SEs are inflated by $\sqrt{10.26}\approx3.2$ relative to uncorrelated regressors.
</details>

<details><summary>Adding a control leaves the slope on x unchanged but shrinks its SE. What does that tell you about the control?</summary>

It's (nearly) uncorrelated with $x$, so there was no OVB, and it explains part of $y$, which reduces $\hat\sigma^2$.
</details>

### Three levels

**(a) Same as lecture.** Exam score on sleep. Name an omitted variable, sign both links and the bias. (F2025 I.A.1)

<details><summary>Answer</summary>

Study hours. It raises scores (+) and well-prepared students sleep more (+), so the bias is $(+)(+)=+$: the sleep coefficient is **greater** than it would be with study hours included.
</details>

**(b) Numbers changed.** $\beta_1=2$, $\beta_2=-1$, $\mathrm{Cov}(x_1,x_2)=3$, $\mathrm{Var}(x_1)=6$. Expected short-regression slope?

<details><summary>Answer</summary>

$\tilde\delta_1=3/6=0.5$; bias $=-1\times0.5=-0.5$; $E[\tilde\beta_1]=1.5$, **too small**.
</details>

**(c) Reworded.** "Cities with more police have more crime. A council member concludes police cause crime." What's going on, in OVB terms?

<details><summary>Answer</summary>

Omitted: underlying crime risk (or city size). It raises crime (+) and cities with high risk hire more police (+). The bias is positive, so the police coefficient is pushed up and can turn a crime-reducing effect positive. Reverse causality is also present, which needs IV.
</details>

**Real exam questions:** F2025 I.A.1 (sleep and study hours), F2024 I.B.1 (education and progressive attitudes), F2023 I.A.1 (doctor visits and diet), F2025 II.3 (partialling out: $e_j$ and $v_j$).

---

[← Simple regression](03-simple-regression.md) · [Map](../README.md) · [Next: Inference in MLR →](05-multiple-regression-inference.md)
