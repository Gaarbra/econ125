# 06 · Functional Form, Interactions & Prediction

> Lectures 15–16 · Wooldridge Ch. 6 · [Back to the map](../README.md)

"Linear regression" means linear in the **parameters**. Logs, squares and products of $x$'s are all allowed, and they change what each coefficient means.

---

## Logs

See the interpretation table in [topic 03](03-simple-regression.md#units-and-functional-form).

- Use logs for positive, right-skewed, dollar-type variables (wages, sales, prices).
- Don't log variables that can be zero or negative, or that are already rates/percent/years.
- Rescaling inside a log ($\log(c\cdot x)$) only shifts the intercept.
- Predicting $y$ from a $\log y$ model: $\exp(\widehat{\log y})$ underpredicts; multiply by $\frac1n\sum\exp(\hat u_i)$ (or $e^{\hat\sigma^2/2}$).

## Quadratics

$$y=\beta_0+\beta_1x+\beta_2x^2+u \qquad \frac{\partial y}{\partial x}=\beta_1+2\beta_2x \qquad x^*=-\frac{\beta_1}{2\beta_2}$$

![Quadratic](../assets/06_quadratic.png)

- $\beta_2<0$: diminishing returns, maximum at $x^*$. Check that $x^*$ is inside the data range.
- $\beta_1$ is the slope **at $x=0$**.
- Exact change from $x_0$ to $x_0+h$: $(\beta_1+2\beta_2x_0)h+\beta_2h^2$.
- **SE of the slope at $x_0$:** regress on $x$ and $(x-x_0)^2$. The coefficient on $x$ is then $\beta_1+2\beta_2x_0$, with its SE printed.
- **Test a turning point at 5:** $H_0:\beta_1+10\beta_2=0$.

## Interactions

$$y=\beta_0+\beta_1x+\beta_2z+\beta_3xz+u \qquad \frac{\partial y}{\partial x}=\beta_1+\beta_3z$$

![Interaction](../assets/06_interaction.png)

- $\beta_1$ is the effect of $x$ **when $z=0$**, which is often meaningless.
- Center $z$ (use $z-\bar z$ or $z-c$ in the interaction) to read the effect at a useful value, with its SE.
- "Does $z$ matter at all?" tests $\beta_2=\beta_3=0$ jointly with an F test.
- Always keep the main effects when an interaction is included.

### SE of an effect

$$se(\Delta x\cdot\hat\beta_j)=\lvert\Delta x\rvert\,se(\hat\beta_j)$$

For combinations like $\hat\beta_1+30\hat\beta_3$: either use the covariance formula, or replace $x\cdot z$ with $x\cdot(z-30)$ and read the SE on $x$.

## Average partial effects

With quadratics or interactions, each observation has its own slope:

$$APE=\frac1n\sum_i(\hat\beta_1+\hat\beta_3z_i)$$

For linear-in-x models like these, APE equals the partial effect at the average (PEA). In probit/logit they differ ([topic 08](08-binary-response-models.md#partial-effects-pea-and-ape)).

## Prediction and prediction intervals

To predict at $x=c$: plug in. For the SE, regress $y$ on $(x_1-c_1),\dots,(x_k-c_k)$; the **intercept** is the prediction and its SE is printed.

$$\text{Mean of }y:\ \hat y\pm c\cdot se(\hat y) \qquad \text{One new }y:\ \hat y\pm c\sqrt{se(\hat y)^2+\hat\sigma^2}$$

The second interval is much wider because a single outcome includes its own error $u$, which more data cannot shrink.

---

## Worked examples

**1. Wage and experience (Wooldridge §6.2).**

$$\widehat{wage}=3.73+0.298\,exper-0.0061\,exper^2$$

Marginal effect $=0.298-0.0122\,exper$. The first year adds about 30 cents; the turning point is $0.298/(2\cdot0.0061)=24.4$ years.

**2. House prices and rooms (Wooldridge Ex. 6.2, hprice2).** $\widehat{\log(price)}=\dots-0.545\,rooms+0.062\,rooms^2$. Turning point $=0.545/(2\cdot0.062)=4.4$ rooms, below most of the data, so for typical houses more rooms raise price. Centered at 6 rooms the slope is $-0.545+2(0.062)(6)=0.202$.

**3. Log income in a quadratic (Gillen practice final).** Home ownership on $linc=\log(income)$ with income in thousands of dollars and $linc^2$, with $\hat\beta_1=0.3$, $\hat\beta_2=-0.05$:

- $\beta_1$ is the effect at $linc=0$, i.e. income = **1,000 dollars**.
- A 10% income rise at $linc=4$: $0.1(0.3+2(-0.05)(4))=-0.01$.
- For its SE: regress on $linc$ and $(linc-4)^2$; the coefficient on $linc$ equals $\beta_1+8\beta_2$.

**4. Prediction interval (Gillen practice final).** Prediction 0.7 with SE 0.1, MSR 0.25: 95% interval for a realized value $=0.7\pm2\sqrt{0.1^2+0.25}$.

---

## Practice

<details><summary>Effect of Δprestige = 15 at income 30 in happy = … + β₁prest + β₄inc·prest. Give the effect and an easy route to its SE.</summary>

Effect $=15(\hat\beta_1+30\hat\beta_4)$. Replace $inc\cdot prest$ with $(inc-30)\cdot prest$; then SE $=15\cdot se(\hat\beta_{prest})$.
</details>

<details><summary>Mean-prediction SE is 3 and σ̂ = 4. What SE do you use for an individual prediction?</summary>

$\sqrt{9+16}=5$.
</details>

---

[← MLR inference](05-multiple-regression-inference.md) · [Map](../README.md) · [Next: Binary regressors →](07-binary-regressors-and-model-selection.md)
