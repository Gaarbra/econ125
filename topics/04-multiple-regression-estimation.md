# 04 · Multiple Regression: Estimation, Bias & Variance

> Lectures 9–11 · Wooldridge Ch. 3 · [Back to the map](../README.md)

$$y=\beta_0+\beta_1x_1+\beta_2x_2+\cdots+\beta_kx_k+u$$

Adding regressors lets us hold other observed factors fixed. $\beta_j$ is the effect of $x_j$ **ceteris paribus**.

---

## Partialling out (Frisch–Waugh–Lovell)

Multiple regression isolates the part of each regressor that the others cannot explain.

1. **Control regression:** regress $x_1$ on the other $x$'s; keep residual $e_1$ ("experimental variation" in $x_1$).
2. **Predictive regression:** regress $y$ on the other $x$'s; keep residual $v$ ("valid uncontrolled variation" in $y$).
3. **Causal regression:** regress $v$ on $e_1$.

$$\hat\beta_1=\frac{\operatorname{Cov}(e_1,v)}{\operatorname{Var}(e_1)}=\frac{\sum\hat e_{i1}y_i}{\sum\hat e_{i1}^2}$$

The slope and residuals from step 3 are identical to the full regression. Variation in $x_1$ that is shared with the controls is thrown away.

![Partialling out](../assets/04_partialling_out.png)

The same logic explains why detrending or seasonally adjusting data first gives the same slope as including trend and season dummies ([topic 12](12-trends-persistence-spurious-regression.md#seasonality)).

## MLR assumptions (Gauss–Markov)

| | Assumption | Buys |
|---|---|---|
| MLR.1 | Linear in parameters | |
| MLR.2 | Random sample | |
| MLR.3 | No perfect collinearity | |
| MLR.4 | $E[u\mid x_1,\dots,x_k]=0$ | 1–4: **unbiased** and consistent |
| MLR.5 | $\operatorname{Var}(u\mid\mathbf x)=\sigma^2$ | 1–5: **BLUE**, usual SE formula valid |
| MLR.6 | $u\sim N(0,\sigma^2)$ | 1–6: **exact** t and F distributions |

- For consistency alone, the weaker MLR.4′ suffices: $E[u]=0$ and $\operatorname{Cov}(x_j,u)=0$.
- **Perfect collinearity examples:** all category dummies plus an intercept (dummy trap), $x$ and $2x$, shares that sum to 100. Nonlinear functions like $x$ and $x^2$ are fine.

## Omitted variable bias

True model $y=\beta_0+\beta_1x_1+\beta_2x_2+u$, but you regress $y$ on $x_1$ only:

$$E[\tilde\beta_1]=\beta_1+\beta_2\tilde\delta_1 \qquad \tilde\delta_1=\frac{\operatorname{Cov}(x_1,x_2)}{\operatorname{Var}(x_1)}$$

| | $\operatorname{Corr}(x_1,x_2)>0$ | $\operatorname{Corr}(x_1,x_2)<0$ |
|---|---|---|
| $\beta_2>0$ | **positive** bias (too big) | **negative** bias (too small) |
| $\beta_2<0$ | negative bias | positive bias |

```mermaid
flowchart LR
  Z[Omitted variable, e.g. ability] -->|beta2| Y[Outcome: wage]
  Z -->|delta1| X[Regressor: education]
  X -->|beta1, what we want| Y
```

Bias sign = sign($\beta_2$) × sign(corr). No bias if either link is zero. The same term gives inconsistency: more data does **not** fix it.

**Answer template:** "The omitted variable is ___. It is (+/−) correlated with y and (+/−) correlated with x, so $\hat\beta_1$ is biased (up/down)."

### Other sources of bias

- **Measurement error in $x$:** attenuation bias toward zero.
- **Measurement error in $y$:** no bias, just more noise.
- **Simultaneity / reverse causality:** $y$ affects $x$. Needs IV ([topic 10](10-instrumental-variables.md)).
- **Bad controls:** controlling for a *mechanism* of $x$ (a mediator) removes part of the effect you want; controlling for another measure of $y$ is also wrong.

## Variance of OLS and multicollinearity

$$\operatorname{Var}(\hat\beta_j)=\frac{\sigma^2}{SST_j(1-R_j^2)}=\frac{\sigma^2}{n\operatorname{Var}(e_j)} \qquad VIF_j=\frac{1}{1-R_j^2}$$

$R_j^2$ comes from regressing $x_j$ on the other regressors. Three pieces drive precision: noise $\sigma^2$, spread $SST_j$ (grows with $n$), and collinearity $R_j^2$.

![VIF](../assets/04_vif.png)

- Multicollinearity raises variance; it **never** causes bias.
- An irrelevant variable: no bias, but possibly higher variance.
- **Good controls** predict $y$ but are uncorrelated with $x$: they shrink $\sigma^2$ without shrinking $\operatorname{Var}(e_j)$.

$$\hat\sigma^2=\frac{SSR}{n-k-1} \qquad se(\hat\beta_j)=\sqrt{\frac{\hat\sigma^2}{SST_j(1-R_j^2)}}$$

**Gauss–Markov theorem:** under MLR.1–5, OLS has the smallest variance among all linear unbiased estimators (BLUE).

---

## Worked examples

**1. Wage equation (Wooldridge Ex. 3.2).**

$$\widehat{\log(wage)}=0.284+0.092\,educ+0.0041\,exper+0.022\,tenure \qquad R^2=0.316$$

Holding experience and tenure fixed, one more year of education predicts about 9.2% higher wages. Compare 8.3% in the simple regression ([topic 03](03-simple-regression.md#worked-examples)): the controls changed the estimate.

**2. Signing OVB (Gillen practice finals).**

- Score on Sleep, omitting study hours: study raises scores (+) and prepared students sleep more (+) → $\hat\beta$ is **too big**.
- Health on doctor visits, omitting diet quality: diet improves health (+), frequent visitors have worse diets (−) → $\hat\beta$ is **too small**, so a helpful effect can look harmful.

**3. Numeric OVB (Gillen practice midterm).** $\beta_1=1$, $\beta_2=2$, $\operatorname{Cov}(x_1,x_2)=1$, $\operatorname{Var}(x_1)=4$. Then $\tilde\delta_1=1/4$ and $E[\tilde\beta_1]=1+2(0.25)=1.5$. The slope is the omitted variable regressed **on** the included one, so divide by $\operatorname{Var}(x_1)$.

---

## Practice

<details><summary>Adding a control positively related to both x and y. What happens to β̂₁?</summary>

It falls. The short regression had positive OVB, which the control removes.
</details>

<details><summary>Two regressors have correlation 0.95. What is the VIF?</summary>

$1/(1-0.95^2)=10.26$. SEs are inflated by $\sqrt{10.26}\approx3.2$ relative to uncorrelated regressors.
</details>

---

[← Simple regression](03-simple-regression.md) · [Map](../README.md) · [Next: Inference in MLR →](05-multiple-regression-inference.md)
