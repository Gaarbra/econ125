# 03 · Simple Regression

> Lectures 7–8 · Wooldridge Ch. 2 · [Back to the map](../README.md)
>
> Format: **Start from** → **Predict** (commit first) → **Resolve** → **Check** on a changed case → **Diagnose** if you miss. Full explanation on [page 01](01-probability-and-distributions.md).

$$y=\beta_0+\beta_1x+u$$

$\beta_1$ is the change in $y$ from a one-unit change in $x$, **holding the unobserved factors in $u$ fixed**. Everything on this page and the next hinges on whether $x$ is related to $u$.

---

## The OLS estimator

**Start from:** the facts you accepted on page 01. An average is a sum divided by a count, squares are never negative, and squaring makes big misses cost much more than small ones.

### Step 1: the best single guess

**Move.** Before using $x$ at all, ask the simplest version: guess every $y$ with one number $c$, paying the squared miss.

> **Predict.** Hourly wages are 12, 15 and 30 dollars. Which $c$ minimizes $(12-c)^2+(15-c)^2+(30-c)^2$: the median (15), the mean (19), or something else? Give the units and the direction the outlier pulls you.

<details><summary>Resolve</summary>

**The mean, 19 dollars per hour.** Set the derivative to zero: $-2[(12-c)+(15-c)+(30-c)]=0$, so $3c=57$ and $c=19$.

The condition you just solved says **the misses sum to zero**: $(12-19)+(15-19)+(30-19)=-7-4+11=0$. Remember that; it comes back as a residual property.

Direction and size: the outlier pulls the guess **up by 4 dollars per hour** relative to the median. Squared loss punishes the 15-dollar miss on the 30 heavily, so the guess moves toward it.

If you picked the median: the median minimizes the sum of *absolute* misses, not squared misses. Different loss, different answer.
</details>

> **Check (changed case).** Wages are 12, 15 and 60. Without recomputing in full: does the best guess move, and by how much? Does the median move?

<details><summary>Answer and diagnose</summary>

The mean becomes $87/3=29$, so it moves **up 10 dollars per hour**. The median stays at 15.

**If you said nothing moves:** you are still using the median model. Under squared loss every dollar of the outlier pulls the guess up by $1/n$ dollars: 30 extra dollars divided by 3 people is 10.
</details>

### Step 2: let the guess depend on x

**Move.** Now allow the guess to be a line, $\hat y_i=b_0+b_1x_i$, and minimize the same thing, $\sum(y_i-b_0-b_1x_i)^2$. Two unknowns give two first-order conditions:

$$\sum\hat u_i=0 \qquad \sum x_i\hat u_i=0$$

The first is the "misses sum to zero" condition from Step 1. The second is new: the misses must be unrelated to $x$, or else tilting the line would reduce them. Solving the two conditions gives

$$\hat\beta_1=\frac{\sum(x_i-\bar x)(y_i-\bar y)}{\sum(x_i-\bar x)^2}=\frac{\widehat{\mathrm{Cov}}(x,y)}{\widehat{\mathrm{Var}}(x)} \qquad \hat\beta_0=\bar y-\hat\beta_1\bar x$$

![OLS fit with residuals](../assets/03_ols_fit.png)

> **Predict.** In some sample, $\widehat{\mathrm{Cov}}(x,y)=6$ and $\widehat{\mathrm{Var}}(x)=2$, with $x$ in years of schooling and $y$ in dollars per hour. Give the slope with its units and sign.

<details><summary>Resolve</summary>

$\hat\beta_1=6/2=3$ **dollars per hour per year of schooling**, positive. The units of a slope are always (units of $y$) per (unit of $x$): the covariance carries units of $x$ times $y$, and the variance carries units of $x$ squared.
</details>

> **Check (changed case).** Same data, but schooling is recorded in *months*. Give the new covariance, variance and slope.

<details><summary>Answer and diagnose</summary>

$x$ is multiplied by 12. The covariance × 12 = 72, the variance × 144 = 288, so the slope is $72/288=0.25$ dollars per hour **per month**, which is 3/12 as expected.

**If you said the slope is unchanged:** you are treating a slope as a pure number. It changes whenever the units of $x$ or $y$ change.
</details>

### Algebraic properties (always true, by construction)

**Move.** Everything below follows from the two first-order conditions, so it holds in *every* sample:

- $\sum\hat u_i=0$ and $\sum x_i\hat u_i=0$ (the conditions themselves)
- $\sum\hat y_i\hat u_i=0$, because $\hat y_i$ is a combination of $1$ and $x_i$
- $\sum y_i\hat u_i=\sum\hat u_i^2$, because $y_i=\hat y_i+\hat u_i$
- $(\bar x,\bar y)$ lies on the line, and $\bar{\hat y}=\bar y$ (divide the first condition by $n$)

> **Predict.** You run OLS and find that the residuals are exactly uncorrelated with $x$. Is that evidence that SLR.4 ($E[u\mid x]=0$) holds?

<details><summary>Resolve</summary>

**No evidence at all.** OLS *forces* $\sum x_i\hat u_i=0$ in every sample, including samples where the true error $u$ is strongly related to $x$. The residuals are built to look uncorrelated with $x$. Whether the *true* error is unrelated to $x$ is an assumption you argue for with economics, not something you can check with residuals.
</details>

---

## Goodness of fit

**Start from:** $y_i=\hat y_i+\hat u_i$ and $\sum\hat y_i\hat u_i=0$.

**Move.** Subtract $\bar y$ from both sides, square and sum. The cross term vanishes by the property above, so the total variation splits cleanly into an explained part and a residual part:

$$SST=\sum(y_i-\bar y)^2 \quad SSE=\sum(\hat y_i-\bar y)^2 \quad SSR=\sum\hat u_i^2 \quad SST=SSE+SSR$$

Dividing by $SST$ gives the share explained:

$$R^2=\frac{SSE}{SST}=1-\frac{SSR}{SST}=\mathrm{Corr}(y,\hat y)^2$$

![R-squared](../assets/03_r_squared.png)

> **Predict.** A regression of log wage on education has $R^2=0.186$. Does that mean the estimated return to education is probably biased?

<details><summary>Resolve</summary>

**No.** $R^2$ measures how much of the variation in $y$ the line explains. Bias depends on whether $u$ is *related to* $x$, not on how *big* $u$ is. A large $u$ makes the slope noisier (bigger SE), not biased. A high $R^2$ doesn't make a slope causal either.
</details>

> **Check (changed case).** You add irrelevant noise to $y$ (pure randomness, unrelated to $x$). What happens to $R^2$, to $E[\hat\beta_1]$ and to $se(\hat\beta_1)$?

<details><summary>Answer and diagnose</summary>

$R^2$ **falls**, $E[\hat\beta_1]$ is **unchanged** (the noise is unrelated to $x$, so no bias), and $se$ **rises** (bigger $\sigma^2$).

**If you said the slope becomes biased:** you are linking fit and bias. Separate them: relatedness to $x$ causes bias; size of $u$ affects precision.
</details>

> **Source check.** Wooldridge and Gillen use **SSE = explained** and **SSR = residual**. Many other textbooks and websites use the *opposite* (SSE = "sum of squared errors" = residual). Stata avoids the problem with "Model SS" and "Residual SS." If a key's $R^2$ formula looks inverted, it's probably using the other convention.

---

## Units and functional form

**Start from:** a slope is (change in $y$)/(change in $x$), and for small changes $\Delta\log z\approx$ (proportional change in $z$).

**Move.** Replace "change in $y$" or "change in $x$" with "proportional change" wherever there's a log:

| Model | Interpretation of $\beta_1$ |
|---|---|
| $y$ on $x$ | $\Delta y=\beta_1\Delta x$ |
| $\log y$ on $x$ | $\%\Delta y\approx100\beta_1\Delta x$ |
| $y$ on $\log x$ | $\Delta y\approx(\beta_1/100)\%\Delta x$ |
| $\log y$ on $\log x$ | elasticity: $\%\Delta y=\beta_1\%\Delta x$ |

> **Predict.** $\widehat{\log(wage)}=0.584+0.083\,educ$. What is the predicted effect of one more year of school? Direction, size and units.

<details><summary>Resolve</summary>

Wages **rise by about 8.3% per year** of schooling ($100\times0.083$). It's a percent, not dollars, because the left side is in logs.

The approximation is good for small coefficients. The exact change is $100(e^{0.083}-1)=8.7\%$. Use the exact formula for big coefficients or dummy variables.
</details>

> **Check (changed case).** $\widehat{wage}=-0.90+2.4\log(\text{tenure})$, with wage in dollars per hour. Tenure rises 10%. Predicted change in the wage?

<details><summary>Answer and diagnose</summary>

$\Delta\widehat{wage}\approx(2.4/100)(10)=0.24$ **dollars per hour** (up).

**If you said 24% or 2.4 dollars:** you used the log-level rule on a level-log model. Ask which side has the log. A log on the $x$ side means "per 1% change in $x$, $y$ changes by $\beta/100$ in its own units."
</details>

### The habit: effect is prediction after minus prediction before

**Smallest example.** $\widehat{\log(wage)}=0.584+0.083\,educ$. Effect of going from 12 to 16 years:

- Before: $0.584+0.083(12)=1.580$.
- After: $0.584+0.083(16)=1.912$.
- After minus before: $0.332$ log points.

With $\log y$ on the left, multiply by 100 for an approximate percent: **about +33%**. The exact change is $100(e^{0.332}-1)=39\%$. For a change this big, the approximation is off by 6 points.

**Name it.** For any model, **effect = $\hat y$(after) − $\hat y$(before)**. In a straight line it collapses to $\hat\beta\,\Delta x$. In curved models (page 06) it's the only safe method.

**Percent changes in $x$.** When $x$ is in logs, type a 10% change as $\Delta\log x=0.10$ (exactly $\log1.1=0.0953$). Not 10, and not 0.05.

> **Exact problem (F2025 II.6.a).** $\widehat{\ln wage}=1.20+0.08\,educ$. Education rises from 12 to 16. State the quantity, then compute.

<details><summary>Answer</summary>

Quantity: the percent change in hourly wages. After minus before: $0.08(16)-0.08(12)=0.32$ log points, about **+32%** (exactly 37.7%).
</details>

> **Variant.** $\widehat{wage}=-0.90+2.4\log(tenure)$, wage in dollars per hour. Tenure rises 10%. Effect?

<details><summary>Answer</summary>

After minus before $=2.4[\log(1.1\,tenure)-\log(tenure)]=2.4\log1.1=2.4(0.0953)=0.229$: about **+0.23 dollars per hour**. The rule-of-thumb $2.4\times0.10=0.24$ is close.
</details>

### Rescaling

> **Predict.** In a level-level wage regression, wage switches from dollars to cents. What happens to $\hat\beta_1$, its SE, its $t$ and $R^2$?

<details><summary>Resolve</summary>

$\hat\beta_1$ and its SE are both **× 100**, so $t$ is **unchanged**. $R^2$ is **unchanged** (it's a ratio of sums of squares in the same units).

General rule: multiplying $y$ by $c$ multiplies all coefficients and SEs by $c$. Multiplying $x$ by $c$ divides its coefficient and SE by $c$. $t$-statistics and $R^2$ never change. With logs, rescaling only shifts the intercept.
</details>

---

## SLR assumptions and what they buy

**Start from:** $E[u\mid x]=0$ implies $\mathrm{Cov}(x,u)=0$ (page 01).

### Step 1: unbiasedness

**Move.** Substitute $y_i=\beta_0+\beta_1x_i+u_i$ into the formula for $\hat\beta_1$:

$$\hat\beta_1=\beta_1+\frac{\sum(x_i-\bar x)u_i}{SST_x}$$

The estimate equals the truth plus a noise term. Taking expectations conditional on the $x$'s, the noise term averages to zero exactly when $E[u\mid x]=0$.

| | Assumption | |
|---|---|---|
| SLR.1 | Linear in parameters | |
| SLR.2 | Random sample | |
| SLR.3 | Sample variation in $x$ | |
| SLR.4 | $E[u\mid x]=0$ | 1–4 ⇒ **unbiased** |
| SLR.5 | $\mathrm{Var}(u\mid x)=\sigma^2$ | 1–5 ⇒ variance formula below |

> **Predict.** Which assumption is needed just to *compute* $\hat\beta_1$ at all?

<details><summary>Resolve</summary>

**SLR.3.** If every $x_i$ is the same, $SST_x=0$ and the formula divides by zero. Everything else is about whether the computed number is any good.
</details>

### Step 2: variance

**Move.** Take the variance of the noise term $\sum(x_i-\bar x)u_i/SST_x$ with constant error variance $\sigma^2$ (SLR.5):

$$\mathrm{Var}(\hat\beta_1)=\frac{\sigma^2}{SST_x} \qquad \hat\sigma^2=\frac{SSR}{n-2} \qquad se(\hat\beta_1)=\frac{\hat\sigma}{\sqrt{SST_x}}$$

The divisor is $n-2$ because two parameters were estimated (same logic as $n-1$ on page 01).

> **Predict.** You double the spread of $x$ in your sample (every $x_i-\bar x$ doubles), with the same $n$ and $\sigma$. What happens to $se(\hat\beta_1)$?

<details><summary>Resolve</summary>

$SST_x$ is multiplied by 4, so $se$ is **halved**. More spread in $x$ gives the data more leverage to pin down the slope.
</details>

> **Check (changed case).** Instead, you keep the spread per observation but quadruple $n$. What happens to the SE?

<details><summary>Answer and diagnose</summary>

$SST_x$ is a *sum*, so it also quadruples, and the SE again **halves**. That's the familiar $1/\sqrt n$.

**If you said it doesn't change:** you are treating $SST_x$ as a variance. It's a sum, so it grows with $n$.
</details>

---

## How this connects

- OLS with only an intercept is the mean, the first step of [chain 1](14-connecting-the-dots.md#chain-1-from-an-average-to-difference-in-differences).
- $\mathrm{Var}(\hat\beta_1)=\sigma^2/SST_x$ is the starting point for robust, WLS and IV variances: [chain 2](14-connecting-the-dots.md#chain-2-one-variance-rule-six-standard-errors), [chain 5](14-connecting-the-dots.md#chain-5-unequal-noise-from-detection-to-fix).

---

## When you see this

| Trigger in the question | What it means | What to do | Common miss |
|---|---|---|---|
| "log(wage) on educ, coefficient 0.083" | log-level | about $100\times0.083=8.3\%$ per year; exact $100(e^{\beta}-1)$ for big changes | "0.083 dollars" |
| "effect of going from 12 to 16 years" | a 4-unit change | after minus before: $4\hat\beta$, SE $=4\,se$ | using one year |
| "10% increase in x" with $\log x$ | $\Delta\log x=0.10$ | multiply $\hat\beta$ by 0.10 | typing 10 or 0.05 |
| "residuals are uncorrelated with x" | OLS forces it | says nothing about $E[u\mid x]$ | treating it as evidence of exogeneity |
| "R-squared is only 0.05" | low fit | can still be unbiased; affects precision only | "the estimate is biased" |
| "salary in thousands of dollars" | units | multiply coefficients by 1,000 to state dollars | reporting 18.5 dollars |
| "SSE" or "SSR" | naming conventions | Wooldridge/Gillen: SSE explained, SSR residual | swapping them |

---

## Worked examples

**1. CEO salary and return on equity (Wooldridge Ex. 2.3).**

$$\widehat{salary}=963.191+18.501\,roe \qquad n=209$$

Salary is in thousands of dollars and roe is in percentage points.

> **Predict** the dollar effect of a 1-point rise in roe before opening.

<details><summary>Solution</summary>

$18.501$ thousand = **18,501 dollars** higher predicted salary. At roe = 0 the predicted salary is 963,191 dollars.
</details>

**2. Return to education in logs (Wooldridge Ex. 2.10).**

$$\widehat{\log(wage)}=0.584+0.083\,educ \qquad n=526,\ R^2=0.186$$

<details><summary>Solution</summary>

Each extra year of school predicts about **8.3%** higher wages (exactly $100(e^{0.083}-1)=8.7\%$). Education explains only 18.6% of wage variation, which says nothing about whether 0.083 is causal.
</details>

**3. Elasticity (Wooldridge Ex. 2.11).** $\widehat{\log(salary)}=4.822+0.257\log(sales)$.

<details><summary>Solution</summary>

A 1% increase in firm sales predicts a **0.257%** increase in CEO salary.
</details>

---

## Practice

<details><summary>If wage is measured in cents instead of dollars, what happens to the slope and its t-stat in a level-level wage regression?</summary>

$\hat\beta_1$ and its SE are multiplied by 100. The $t$-stat and $R^2$ are unchanged.
</details>

<details><summary>Why can't we conclude the 8.3% return to education is causal?</summary>

Ability, family background and so on sit in $u$ and are likely correlated with education, violating SLR.4. See [omitted variable bias](04-multiple-regression-estimation.md#omitted-variable-bias).
</details>

<details><summary>Residuals from an OLS regression sum to 0.4. What went wrong?</summary>

Either the regression has no intercept (only the intercept's first-order condition forces $\sum\hat u_i=0$) or it's rounding error. With an intercept, the residuals sum to exactly zero.
</details>

### Three levels

**(a) Same as lecture.** $\widehat{\ln wage}=1.20+0.08\,educ$, SE 0.01. Effect of 4 more years of school, and its SE. (F2025 II.6.a–b)

<details><summary>Answer</summary>

$4\times0.08=0.32$, about **+32%**. SE $=4\times0.01=0.04$.
</details>

**(b) Numbers changed.** $\widehat{\ln wage}=0.90+0.06\,educ$, SE 0.015. Effect of going from 16 down to 13 years, with SE.

<details><summary>Answer</summary>

$-3\times0.06=-0.18$, about **18% lower** (exactly 16.5% lower). SE $=3\times0.015=0.045$.
</details>

**(c) Reworded.** "A firm's CEO pay is in thousands of dollars, and return on equity is in percentage points. The slope is 18.501. A board member says one point of ROE is worth 18.5 dollars." Correct the statement.

<details><summary>Answer</summary>

One more point of ROE predicts **18,501 dollars** more salary: the coefficient is in thousands of dollars per percentage point.
</details>

**Real exam questions:** F2025 II.6 (scaled effect, its SE and the 99% CI in a log-level model), F2024 III.B.1 (interpreting a coefficient on log income), F2023 III.B.1.a (interpreting a slope when another variable is 0).

---

[← Inference](02-statistical-inference.md) · [Map](../README.md) · [Next: Multiple regression →](04-multiple-regression-estimation.md)
