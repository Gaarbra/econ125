# 06 · Functional Form, Interactions & Prediction

> Lectures 15–16 · Wooldridge Ch. 6 · [Back to the map](../README.md)
>
> Format: **Start from** → **Predict** (commit first) → **Resolve** → **Check** on a changed case → **Diagnose** if you miss. Full explanation on [page 01](01-probability-and-distributions.md).

"Linear regression" means linear in the **parameters**. Logs, squares and products of $x$'s are all allowed, and they change what each coefficient means.

---

## Logs

**Start from:** the interpretation table on [page 03](03-simple-regression.md#units-and-functional-form).

> **Predict.** Which of these should usually be logged: annual sales, the unemployment rate in percent, years of education, firm profits (which can be negative)?

<details><summary>Resolve</summary>

**Only sales.**
- Log positive, right-skewed, dollar-type variables (wages, sales, prices). Their effects are naturally proportional.
- Don't log rates, percents or years: they're already in interpretable units, and a log of a percent produces a "percent of a percent" that confuses everyone.
- You can't log zero or negative values, which rules out profits.
</details>

### Rescaling inside a log

> **Predict.** Sales switch from dollars to thousands of dollars in $\log(wage)=\beta_0+\beta_1\log(sales)$. What changes?

<details><summary>Resolve</summary>

Only the **intercept**. $\log(sales/1000)=\log(sales)-\log(1000)$, so the change is absorbed by $\beta_0$. The elasticity $\beta_1$ is unit-free and doesn't move.
</details>

### Predicting y from a log model

**Move.** $\exp(\widehat{\log y})$ predicts the *median*, not the mean, because the average of $e^{u}$ is bigger than $e^{\text{average of }u}$ (the exponential is convex). To correct, multiply by $\frac1n\sum\exp(\hat u_i)$, or by $e^{\hat\sigma^2/2}$ under normal errors.

> **Check.** Does $\exp(\widehat{\log y})$ under-predict or over-predict the average $y$?

<details><summary>Answer and diagnose</summary>

**Under-predicts**, so the correction factor is greater than 1.

**If you said over:** check with two errors, $+1$ and $-1$. $\frac12(e^1+e^{-1})=1.54>e^0=1$. Averaging after exponentiating gives more.
</details>

---

## Quadratics

**Start from:** a slope is a derivative, and the derivative of $x^2$ is $2x$.

### Step 1: the slope depends on x

**Move.** Add $x^2$ to let the effect of $x$ change as $x$ grows:

$$y=\beta_0+\beta_1x+\beta_2x^2+u \qquad \frac{\partial y}{\partial x}=\beta_1+2\beta_2x \qquad x^*=-\frac{\beta_1}{2\beta_2}$$

![Quadratic](../assets/06_quadratic.png)

> **Predict.** $\widehat{wage}=3.73+0.298\,exper-0.0061\,exper^2$, with wage in dollars per hour. What's the effect of one more year of experience at 10 years? Direction, size and units.

<details><summary>Resolve</summary>

Slope $=0.298-2(0.0061)(10)=0.298-0.122=$ **+0.176 dollars per hour per year**.

If you said 0.298: that's the slope at **zero** experience. In a quadratic, $\beta_1$ alone is only the effect at $x=0$.
</details>

> **Check (changed case).** Where does the slope hit zero, and what's the effect at 30 years?

<details><summary>Answer and diagnose</summary>

Turning point: $0.298/(2\times0.0061)=24.4$ years. At 30: $0.298-0.0122(30)=-0.068$ **dollars per hour per year**, so wages are predicted to *fall* slightly.

**Before believing a turning point, check it's inside the data.** If almost nobody has 30 years of experience, the downturn is just the curve's shape extrapolated.
</details>

### Step 2: exact changes for big steps

**Move.** For a step $h$ from $x_0$, the derivative is only an approximation. Compute the difference directly:

$$\Delta y=(\beta_1+2\beta_2x_0)h+\beta_2h^2$$

**The habit: prediction after minus prediction before.** You don't need the formula above if you plug in twice.

$\widehat{wage}=3.73+0.298\,exper-0.0061\,exper^2$. From 10 to 15 years:
- Before: $3.73+2.98-0.61=6.10$.
- After: $3.73+4.47-1.3725=6.8275$.
- After minus before: **+0.73 dollars per hour**.

The slope at 10 times 5 gives $0.176\times5=0.88$, which **overstates** because the curve flattens over those 5 years.

> **Exact problem (F2024 III.B.3).** $\widehat{own}=\dots+0.3\,linc-0.05\,linc^2$, with $linc=\log(\text{income in thousands})=4$. Income rises 10%. Effect on the probability of owning?

<details><summary>Answer</summary>

Quantity: the change in ownership probability, in percentage points. 10% means $\Delta linc=0.10$, so $linc$ goes from 4 to 4.1.

After minus before: $0.3(0.1)-0.05(4.1^2-4^2)=0.03-0.05(0.81)=-0.0105$: **about 1 percentage point lower**. The key's derivative shortcut, $0.1(0.3-0.4)=-0.01$, agrees to rounding.
</details>

> **Variant.** Same model, $linc=2$ (income of about 7.4 thousand dollars). Effect of a 10% rise?

<details><summary>Answer</summary>

$0.3(0.1)-0.05(2.1^2-2^2)=0.03-0.05(0.41)=0.0095$: **about +1 percentage point**. The sign flips because $linc=2$ is below the turning point $0.3/(2\times0.05)=3$.
</details>

### Step 3: the SE of the slope at a point

**Start from:** reparameterization (page 05).

**Move.** You want $se(\hat\beta_1+2\hat\beta_2x_0)$. Rewrite the model so that combination is a single coefficient: regress on $x$ and $(x-x_0)^2$. Expanding, $(x-x_0)^2=x^2-2x_0x+x_0^2$, so the coefficient on $x$ becomes $\beta_1+2\beta_2x_0$, and its SE is printed.

> **Predict.** How would you test whether the turning point is at $x=5$?

<details><summary>Resolve</summary>

The turning point is at 5 when the slope at 5 is zero: $H_0:\beta_1+2\beta_2(5)=\beta_1+10\beta_2=0$. Regress on $x$ and $(x-5)^2$ and $t$-test the coefficient on $x$.
</details>

---

## Interactions

**Start from:** the quadratic idea. A slope that depends on a variable. Now the variable is a *different* regressor.

$$y=\beta_0+\beta_1x+\beta_2z+\beta_3xz+u \qquad \frac{\partial y}{\partial x}=\beta_1+\beta_3z$$

![Interaction](../assets/06_interaction.png)

> **Predict.** $happy=\dots+0.02\,prest+0.01\,inc+0.001\,inc\cdot prest$, with income in thousands of dollars. What's the effect of 1 point of prestige at an income of 30 thousand? What does 0.02 alone mean?

<details><summary>Resolve</summary>

Effect $=0.02+0.001(30)=$ **0.05 happiness points per prestige point**. The 0.02 alone is the effect when income is **zero**, which is outside any real sample and meaningless.
</details>

> **Check (changed case).** How do you get the effect at income 30 *and its SE* from a single regression?

<details><summary>Answer and diagnose</summary>

Replace $inc\cdot prest$ with $(inc-30)\cdot prest$. The coefficient on $prest$ is now the effect at income 30, and its SE is printed. This is **centering**.

**If you proposed adding the two SEs:** that ignores the covariance (page 05). Reparameterize instead.
</details>

Rules:
- Center $z$ (use $z-\bar z$ or $z-c$ in the interaction) to read the effect at a useful value, with its SE.
- "Does $z$ matter at all?" tests $\beta_2=\beta_3=0$ jointly with an $F$ test, since $z$ enters in two places.
- Always keep the main effects when an interaction is included.

**Plug in twice here too.** $\widehat{happy}=\dots+0.02\,prest+0.01\,inc+0.001\,inc\cdot prest$. Prestige rises from 10 to 25 at income 30:

$$\text{after}-\text{before}=0.02(25-10)+0.001(30)(25-10)=0.30+0.45=0.75\ \text{points}$$

The $0.01\,inc$ term is the same before and after, so it cancels. Every term without prestige in it drops out.

> **Variant.** At prestige 20, income rises from 30 to 50 thousand dollars. Effect on happiness?

<details><summary>Answer</summary>

$0.01(20)+0.001(20)(20)=0.20+0.40=$ **+0.60 points**. Now the $0.02\,prest$ term cancels.
</details>

### SE of an effect

**Start from:** $\mathrm{Var}(aX)=a^2\mathrm{Var}X$ (page 01).

$$se(\Delta x\cdot\hat\beta_j)=\lvert\Delta x\rvert\,se(\hat\beta_j)$$

For combinations like $\hat\beta_1+30\hat\beta_3$: use the covariance formula, or replace $x\cdot z$ with $x\cdot(z-30)$ and read the SE on $x$.

> **Check.** Effect of $\Delta prestige=15$ at income 30. Give the effect and an easy route to its SE.

<details><summary>Answer and diagnose</summary>

Effect $=15(\hat\beta_1+30\hat\beta_4)$. Replace $inc\cdot prest$ with $(inc-30)\cdot prest$; then SE $=15\cdot se(\hat\beta_{prest})$.

**If you multiplied the SE by 15 squared:** that's the *variance* rule. The SE scales by $|\Delta x|$.
</details>

---

## Average partial effects

**Move.** With quadratics or interactions, each observation has its own slope. One summary is the average of everyone's slope:

$$APE=\frac1n\sum_i(\hat\beta_1+\hat\beta_3z_i)$$

> **Predict.** In this linear-in-$x$ model, is the APE different from the slope evaluated at $\bar z$ (the PEA)?

<details><summary>Resolve</summary>

**No, they're equal.** The slope is linear in $z$, so averaging the slopes equals the slope at the average $z$: $\hat\beta_1+\hat\beta_3\bar z$. In probit and logit the slope is non-linear, so they differ ([topic 08](08-binary-response-models.md#partial-effects-pea-and-ape)).
</details>

---

## Prediction and prediction intervals

**Start from:** reparameterization and the variance of a sum of independent pieces.

### Step 1: the SE of a predicted mean

**Move.** To predict at $x=c$, plug in. To get its SE, make the prediction the *intercept*: regress $y$ on $(x_1-c_1),\dots,(x_k-c_k)$. The intercept is then the fitted value at $c$, and its SE is printed.

### Step 2: predicting one new outcome

**Move.** A new $y^0=\hat y^0+(\text{estimation error})+u^0$. The two error pieces are independent, so their variances add:

$$\text{Mean of }y:\ \hat y\pm c\cdot se(\hat y) \qquad \text{One new }y:\ \hat y\pm c\sqrt{se(\hat y)^2+\hat\sigma^2}$$

> **Predict.** Mean-prediction SE is 3 and $\hat\sigma=4$. What SE do you use for one individual's prediction? Is it closer to 3 or 4?

<details><summary>Resolve</summary>

$\sqrt{9+16}=$ **5**, closer to (and bigger than) 4. With large $n$, the estimation error shrinks to zero, but $\hat\sigma$ doesn't, so the individual interval never gets narrower than about $\pm2\hat\sigma$.

If you said 7: you added SEs. Variances add, not SEs.
</details>

> **Check (changed case).** $n$ quadruples. What happens to each interval's width, roughly?

<details><summary>Answer and diagnose</summary>

The mean interval **halves** (its SE is $\propto1/\sqrt n$). The individual interval barely shrinks, since it's dominated by $\hat\sigma$.

**If you said both halve:** you're forgetting that a single outcome carries its own $u$, which no amount of data removes.
</details>

---

## How this connects

- The quadratic-slope SE and the prediction interval are both the variance rule: [chain 2](14-connecting-the-dots.md#chain-2-one-variance-rule-six-standard-errors).
- Interactions with a dummy become separate regressions and then the Chow test: [chain 1](14-connecting-the-dots.md#chain-1-from-an-average-to-difference-in-differences).

---

## When you see this

| Trigger in the question | What it means | What to do | Common miss |
|---|---|---|---|
| "$x$ and $x^2$ both in the model" | slope changes with $x$ | slope $=\beta_1+2\beta_2x$; effect = after minus before | reading $\beta_1$ as the effect |
| "interpret $\beta_1$" in a quadratic or interaction | effect when the other term is 0 | say "when $x=0$" or "when $z=0$" | giving it as the average effect |
| "decreasing returns to scale in income" | $\beta_2<0$ | concave; check the turning point is in range | sign of $\beta_1$ |
| "SE of the effect at $x_0$" | a combination | regress on $x$ and $(x-x_0)^2$, or interact with $(z-c)$ | adding SEs |
| "10% increase" with a log regressor | $\Delta\log x=0.10$ | plug 4 and 4.1, subtract | using 10 |
| "realized value" or "for one person" | prediction interval | $\hat y\pm c\sqrt{se(\hat y)^2+\hat\sigma^2}$ | leaving out $\hat\sigma^2$ |
| "MSR" or "Residual MS" vs "Root MSE" | $\hat\sigma^2$ vs $\hat\sigma$ | square Root MSE before adding | adding $\hat\sigma$ to a variance |
| "4 years × coefficient", "SE of that" | scaled effect | SE $\times\lvert\Delta x\rvert$ | SE $\times(\Delta x)^2$ |

---

## Worked examples

**1. Wage and experience (Wooldridge §6.2).**

$$\widehat{wage}=3.73+0.298\,exper-0.0061\,exper^2$$

<details><summary>Solution</summary>

Marginal effect $=0.298-0.0122\,exper$. The first year adds about 30 cents per hour; the turning point is $0.298/(2\cdot0.0061)=24.4$ years.
</details>

**2. House prices and rooms (Wooldridge Ex. 6.2, hprice2).** $\widehat{\log(price)}=\dots-0.545\,rooms+0.062\,rooms^2$.

> **Predict.** Is more rooms good or bad for price at 6 rooms?

<details><summary>Solution</summary>

Turning point $=0.545/(2\cdot0.062)=4.4$ rooms, below most of the data, so for typical houses more rooms raise price. At 6 rooms the slope is $-0.545+2(0.062)(6)=0.199$: one more room raises price by about **19.9%**.
</details>

**3. Log income in a quadratic (F2024 III.B.1–4).** Home ownership (a 0/1 outcome) on $linc=\log(income)$, with income in thousands of dollars, and $linc^2$; $\hat\beta_1=0.3$, $\hat\beta_2=-0.05$.

<details><summary>Solution</summary>

- $\beta_1$ is the effect at $linc=0$, i.e. income = **1,000 dollars**.
- A 10% income rise means $\Delta linc\approx0.1$. At $linc=4$: $0.1(0.3+2(-0.05)(4))=-0.01$, a **1 percentage point lower** ownership probability.
- For its SE: regress on $linc$ and $(linc-4)^2$; the coefficient on $linc$ equals $\beta_1+8\beta_2$.
</details>

**4. Prediction interval (F2025 III.B.1).** Prediction 0.7 with SE 0.1, residual mean square (MSR) 0.25.

<details><summary>Solution</summary>

95% interval for a realized value $=0.7\pm2\sqrt{0.1^2+0.25}=0.7\pm1.02$.
</details>

> **Source check.** Stata prints both "Residual MS" (this is $\hat\sigma^2$) and "Root MSE" (this is $\hat\sigma$). In example 4, 0.25 is used as $\hat\sigma^2$. If a problem gives Root MSE = 0.25 instead, you must **square** it ($0.0625$), which changes the interval to $0.7\pm2\sqrt{0.0725}=0.7\pm0.54$. Check which one the problem gives before trusting either answer. Also, recompute slopes at a point yourself: $2(0.062)(6)=0.744$, so the 6-room slope in example 2 is **0.199**. Rounded intermediate steps in solutions often give 0.20 or 0.202.

---

## Practice

<details><summary>Effect of Δprestige = 15 at income 30 in happy = … + β₁prest + β₄inc·prest. Give the effect and an easy route to its SE.</summary>

Effect $=15(\hat\beta_1+30\hat\beta_4)$. Replace $inc\cdot prest$ with $(inc-30)\cdot prest$; then SE $=15\cdot se(\hat\beta_{prest})$.
</details>

<details><summary>Mean-prediction SE is 3 and σ̂ = 4. What SE do you use for an individual prediction?</summary>

$\sqrt{9+16}=5$.
</details>

<details><summary>In y = β0 + β1x + β2x², the estimate of β2 is positive. Is the turning point a maximum or a minimum?</summary>

A minimum (U-shape). The slope starts negative if $\beta_1<0$ and rises as $x$ grows.
</details>

### Three levels

**(a) Same as lecture.** $\widehat{own}=\dots+0.3\,linc-0.05\,linc^2$. Interpret $\beta_1$, and write the regression that gives the SE of the effect at $linc=4$. (F2024 III.B.1, III.B.4)

<details><summary>Answer</summary>

$\beta_1$: the change in ownership probability per unit of $linc$ for a household with $linc=0$ (income of 1,000 dollars). Regression: $own$ on $linc$, $(linc-4)^2$, age and lavgprice; the coefficient on $linc$ is $\beta_1+8\beta_2$.
</details>

**(b) Numbers changed.** $\widehat{avgpts}=10+1.4\,exper-0.1\,exper^2$. Effect of going from 3 to 4 years, and where points peak. (F2025 Midterm II, Section III)

<details><summary>Answer</summary>

After minus before: $1.4(1)-0.1(16-9)=1.4-0.7=$ **+0.7 points per game**. Peak at $1.4/(2\times0.1)=7$ years.
</details>

**(c) Reworded.** "Quarterly GDP growth has intercept 0.70 and MSR 0.25. Forecast SE for the mean is 0.10. Give a 95% band for what *actually* happens next quarter with no climate shocks." (F2025 III.B.1)

<details><summary>Answer</summary>

$0.70\pm2\sqrt{0.10^2+0.25}=0.70\pm2(0.51)=[-0.32,\ 1.72]$ percent.
</details>

**Real exam questions:** F2024 III.B.1–4 (quadratic in log income: interpretation, returns to scale, 10% effect, SE regression), F2025 III.A.1 (interpreting $\beta_1$ in a quadratic LPM), F2025 II.6 (scaled effect, SE and CI), F2025 III.B.1 (prediction interval for a realized value), F2023 III.B.1.a (main effect in an interaction).

---

[← MLR inference](05-multiple-regression-inference.md) · [Map](../README.md) · [Next: Binary regressors →](07-binary-regressors-and-model-selection.md)
