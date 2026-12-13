# 03 · Simple Regression

> Lectures 7–8 · Wooldridge Ch. 2 · [Back to the map](../README.md)

$$y=\beta_0+\beta_1x+u$$

$\beta_1$ is the change in $y$ from a one-unit change in $x$, **holding the unobserved factors in $u$ fixed**. Everything hinges on whether $x$ is related to $u$.

---

## The OLS estimator

OLS chooses $\hat\beta_0,\hat\beta_1$ to minimize $\sum\hat u_i^2$.

$$\hat\beta_1=\frac{\sum(x_i-\bar x)(y_i-\bar y)}{\sum(x_i-\bar x)^2}=\frac{\widehat{\operatorname{Cov}}(x,y)}{\widehat{\operatorname{Var}}(x)} \qquad \hat\beta_0=\bar y-\hat\beta_1\bar x$$

![OLS fit with residuals](../assets/03_ols_fit.png)

### Algebraic properties (always true, by construction)

- $\sum\hat u_i=0$ and $\sum x_i\hat u_i=0$ (these are the first-order conditions)
- $\sum\hat y_i\hat u_i=0$, but $\sum y_i\hat u_i=\sum\hat u_i^2$
- $(\bar x,\bar y)$ lies on the regression line, and $\bar{\hat y}=\bar y$

These hold in *every* sample. That is why "the residuals are uncorrelated with x" says nothing about whether the true error $u$ is.

## Goodness of fit

$$SST=\sum(y_i-\bar y)^2 \quad SSE=\sum(\hat y_i-\bar y)^2 \quad SSR=\sum\hat u_i^2 \quad SST=SSE+SSR$$

$$R^2=\frac{SSE}{SST}=1-\frac{SSR}{SST}=\operatorname{Corr}(y,\hat y)^2$$

![R-squared](../assets/03_r_squared.png)

A low $R^2$ does not mean a bad estimate of $\beta_1$. Causal questions hold $u$ fixed, so the *size* of $u$ affects precision, not bias.

> Notation warning: Wooldridge and Gillen use **SSE = explained** and **SSR = residual**. Stata calls them "Model SS" and "Residual SS."

## Units and functional form

| Model | Interpretation of $\beta_1$ |
|---|---|
| $y$ on $x$ | $\Delta y=\beta_1\Delta x$ |
| $\log y$ on $x$ | $\%\Delta y\approx100\beta_1\Delta x$ |
| $y$ on $\log x$ | $\Delta y\approx(\beta_1/100)\%\Delta x$ |
| $\log y$ on $\log x$ | elasticity: $\%\Delta y=\beta_1\%\Delta x$ |

Exact percent change in a log-level model: $100(e^{\beta_1\Delta x}-1)$. Use it for big changes or dummy variables.

**Rescaling:** multiplying $y$ by $c$ multiplies all coefficients and SEs by $c$. Multiplying $x$ by $c$ divides its coefficient and SE by $c$. t-statistics and $R^2$ never change.

## SLR assumptions and what they buy

| | Assumption | |
|---|---|---|
| SLR.1 | Linear in parameters | |
| SLR.2 | Random sample | |
| SLR.3 | Sample variation in $x$ | |
| SLR.4 | $E[u\mid x]=0$ | 1–4 ⇒ **unbiased** |
| SLR.5 | $\operatorname{Var}(u\mid x)=\sigma^2$ | 1–5 ⇒ variance formula below |

$$\operatorname{Var}(\hat\beta_1)=\frac{\sigma^2}{SST_x} \qquad \hat\sigma^2=\frac{SSR}{n-2} \qquad se(\hat\beta_1)=\frac{\hat\sigma}{\sqrt{SST_x}}$$

More spread in $x$ (bigger $SST_x$) and less noise (smaller $\sigma^2$) both give more precise slopes.

---

## Worked examples

**1. CEO salary and return on equity (Wooldridge Ex. 2.3).**

$$\widehat{salary}=963.191+18.501\,roe \qquad n=209$$

Salary is in \$1,000s and roe is in percentage points. A 1-point rise in roe predicts an \$18,501 higher salary. At roe = 0 the predicted salary is \$963,191.

**2. Return to education in logs (Wooldridge Ex. 2.10).**

$$\widehat{\log(wage)}=0.584+0.083\,educ \qquad n=526,\ R^2=0.186$$

Each extra year of school predicts about **8.3%** higher wages (exactly $100(e^{0.083}-1)=8.7\%$). Education explains only 18.6% of wage variation, which says nothing about whether 0.083 is causal.

**3. Elasticity (Wooldridge Ex. 2.11).** $\widehat{\log(salary)}=4.822+0.257\log(sales)$. A 1% increase in firm sales predicts a 0.257% increase in CEO salary.

---

## Practice

<details><summary>If wage is measured in cents instead of dollars, what happens to β̂₁ and its t-stat in a level-level wage regression?</summary>

$\hat\beta_1$ and its SE are multiplied by 100. The t-stat and $R^2$ are unchanged.
</details>

<details><summary>Why can't we conclude the 8.3% return to education is causal?</summary>

Ability, family background, etc. sit in $u$ and are likely correlated with education, violating SLR.4. See [omitted variable bias](04-multiple-regression-estimation.md#omitted-variable-bias).
</details>

---

[← Inference](02-statistical-inference.md) · [Map](../README.md) · [Next: Multiple regression →](04-multiple-regression-estimation.md)
