# 12 · Trends, Persistence, Spurious Regression & Serial Correlation

> Lectures 22–23 · Wooldridge Ch. 10.5, 11, 12, 18.2–18.3 · [Back to the map](../README.md)
>
> Format: **Start from** → **Predict** (commit first) → **Resolve** → **Check** on a changed case → **Diagnose** if you miss. Full explanation on [page 01](01-probability-and-distributions.md).

```mermaid
flowchart TD
  P[Plot the series] --> TR{Trend?}
  TR -->|linear| T1[Add t]
  TR -->|exponential| T2[Use log y and add t]
  P --> SE{Seasonal?}
  SE -->|yes| S1[Add Q2, Q3, Q4 dummies]
  T1 --> DF[Dickey-Fuller test on residuals]
  T2 --> DF
  S1 --> DF
  DF -->|fail to reject: unit root| DIFF[Spurious risk: first-difference the data]
  DF -->|reject: stationary| AR[Test residuals for serial correlation]
  DIFF --> AR
  AR --> NW[Report Newey-West HAC standard errors]
```

---

## Trends

**Start from:** omitted variable bias (page 04). A variable related to both $x$ and $y$ that you leave out biases the slope.

**Move.** Time itself can be that variable. If both series grow over time for unrelated reasons, $t$ is correlated with both, so leaving it out creates a spurious relationship. Add $t$ as a control:

$$\text{Linear: } y_t=\beta_0+\beta_1x_t+\beta_2t+u_t \qquad \text{Exponential: } \log y_t=\beta_0+\beta_1\log x_t+\beta_2t+u_t$$

> **Predict.** A series grows from 100 to 110 to 121 to 133. Linear or exponential trend? What's $\beta_2$ in the right model, with units?

<details><summary>Resolve</summary>

**Exponential:** the increments grow (10, 11, 12), but the *percent* growth is constant at 10%. Use $\log y$ with $t$: $\beta_2\approx0.095$ ($=\log1.1$), about **10% growth per period**.

If you said linear: a linear trend means constant *increments*, and these increments rise.
</details>

> **Check (changed case).** Electricity use and computing power both grow exponentially. You regress $\log(Electric)$ on $\log(Compute)$ without a trend and get a huge, significant elasticity. What's the problem, and what's the first fix?

<details><summary>Answer and diagnose</summary>

Both share an upward trend, so the slope picks up "both grew over time." First fix: **add $t$**. If the residuals are still non-stationary, the regression may be spurious (below).

**If you said "it's fine because $t$ is huge":** a big $t$ with trending data is exactly the warning sign.
</details>

---

## Seasonality

**Start from:** category dummies (page 07) and FWL (page 04).

![Trend and seasonality](../assets/12_trend_season.png)

**Move.** Seasons are categories, so they get dummies, with one season omitted as the base:

$$y_t=\beta_0+\beta_1x_t+\beta_2t+\beta_3Q2_t+\beta_4Q3_t+\beta_5Q4_t+u_t$$

> **Predict.** Monthly data: how many seasonal dummies?

<details><summary>Resolve</summary>

**11** with an intercept. Including all 12 is the dummy trap.
</details>

> **Predict.** You seasonally adjust and detrend both $y$ and $x$ first, then regress one on the other. Compared with including $t$ and the dummies, is the slope on $x$ the same or different?

<details><summary>Resolve</summary>

**The same.** Detrending and seasonally adjusting *is* partialling out $t$ and the dummies, which is FWL ([topic 04](04-multiple-regression-estimation.md#partialling-out-frischwaughlovell)). Only the intercept can differ.
</details>

Controlling for trend and seasonality does **not** guarantee stationary residuals: a random walk stays non-stationary.

### Monthly dummies, read as percents

**Smallest example.** Monthly log sales with January as the base month:

$$\widehat{\log sales}_t=\dots+0.18\,Dec_t-0.06\,Feb_t+\dots$$

- December: sales are about $100\times0.18=$ **18% higher than January**, holding the other regressors fixed (exactly $100(e^{0.18}-1)=19.7\%$).
- February: about **6% lower than January**.
- Every month coefficient is a gap from the **dropped** month. Twelve months means 11 dummies plus the intercept.

> **Exact problem (F2024 II.3).** Quarterly car sales and gas prices, both seasonal. Write the regression with seasonal controls.

<details><summary>Answer</summary>

$cars_t=\beta_0+\beta_1gas_t+\delta_2Q2_t+\delta_3Q3_t+\delta_4Q4_t+u_t$, with Q1 as the base. (The printed key writes $cars$ on both sides; the regressor should be $gas$.) Seasonally adjusted data would give the same $\hat\beta_1$; only the intercept could change.
</details>

> **Variant.** In a monthly $\log y$ model with **March** as the base, the July coefficient is $-0.10$. Interpret it.

<details><summary>Answer</summary>

July is about **10% lower than March** (exactly 9.5% lower), holding the rest fixed. Not "10% lower than average."
</details>

### Leaving out the trend is omitted variable bias

**Smallest example.** Four periods. Sales are pure trend: $y=(2,4,6,8)$, which is $2t$. Advertising has nothing to do with sales but also drifts up: $x=(1,3,2,4)$.

Regress $y$ on $x$ alone. Deviations: $x-\bar x=(-1.5,\ 0.5,\ -0.5,\ 1.5)$ and $y-\bar y=(-3,-1,1,3)$. Slope $=\dfrac{4.5-0.5-0.5+4.5}{5}=\dfrac{8}{5}=$ **1.6**.

Add $t$: $y=2t$ exactly, so the coefficient on $x$ drops to **0**. The 1.6 was time, credited to advertising. That's OVB (page 04) with $t$ as the omitted variable: $t$ raises $y$, and $t$ is positively related to $x$, so the bias is positive.

---

## Stationarity and persistence

**Start from:** the LLN and CLT (page 01) need the data to come from one fixed distribution and to not be too strongly connected.

**Move.** Time series replaces "random sample" with two properties that keep averages well-behaved:
- **Stationary:** the distribution doesn't shift over time (constant mean and variance; covariances depend only on the gap between periods).
- **Weakly dependent:** $\mathrm{Corr}(x_t,x_{t+h})\to0$ as $h\to\infty$. Far-apart observations are nearly independent.

![MA, AR, random walk](../assets/12_processes.png)

| Process | Form | Behavior |
|---|---|---|
| MA(1) | $y_t=e_t+\alpha e_{t-1}$ | stationary; memory of one period |
| AR(1) | $y_t=\rho y_{t-1}+e_t,\ \lvert\rho\rvert<1$ | stationary; $\mathrm{Corr}(y_t,y_{t+h})=\rho^h$; shocks decay |
| Random walk | $y_t=y_{t-1}+e_t$ | **unit root**; $\mathrm{Var}(y_t)=t\sigma^2$; shocks are permanent |
| Random walk + drift | $y_t=\alpha+y_{t-1}+e_t$ | trend plus unit root |

> **Predict.** AR(1) with $\rho=0.8$. What is the correlation between $y_t$ and $y_{t+3}$? What about $\rho=1$?

<details><summary>Resolve</summary>

$0.8^3=$ **0.512**. Each period passes on a fraction 0.8 of the last, so after 3 periods the share is $0.8^3$.

At $\rho=1$ nothing decays: today's value carries every past shock at full strength forever. That's a **random walk** (a unit root), and it isn't weakly dependent.
</details>

> **Check (changed case).** Random walk starting at $y_0=0$ with $\mathrm{Var}(e)=4$. What is $\mathrm{Var}(y_{25})$? Does the variance settle down?

<details><summary>Answer and diagnose</summary>

$y_{25}=e_1+\dots+e_{25}$, a sum of 25 independent shocks: $\mathrm{Var}=25\times4=$ **100**. It grows without bound, so the series is **not stationary**.

**If you said 4:** you treated $y_t$ as one shock. A random walk accumulates all of them.
</details>

### One shock, three processes

**Smallest example.** A single shock $e_1=1$ hits in period 1, then no more shocks. Compare AR(1) with $\rho=0.5$, MA(1) with $\alpha=0.5$, and a random walk ($\rho=1$).

| Period | AR(1), $\rho=0.5$: $y_t=0.5y_{t-1}+e_t$ | MA(1), $\alpha=0.5$: $y_t=e_t+0.5e_{t-1}$ | Random walk: $y_t=y_{t-1}+e_t$ |
|---|---|---|---|
| 1 | 1 | 1 | 1 |
| 2 | 0.5 | 0.5 | 1 |
| 3 | 0.25 | 0 | 1 |
| 4 | 0.125 | 0 | 1 |

- **AR(1):** the shock fades by half each period but never reaches exactly zero. Memory is long but fading.
- **MA(1):** the shock lasts exactly one extra period, then it's gone. Memory is one period.
- **Random walk:** the shock never fades: 1, 1, 1, 1. Permanent. That's the unit root.

> **Exact problem.** AR(1) with $\rho=0.8$ and a shock of 2 in period 1. Effect in periods 1 to 4?

<details><summary>Answer</summary>

$2,\ 1.6,\ 1.28,\ 1.024$. Each period keeps 80% of the last.
</details>

> **Variant.** MA(1) with $\alpha=-0.4$ and a shock of 2. Effect in periods 1 to 4?

<details><summary>Answer</summary>

$2,\ -0.8,\ 0,\ 0$. The shock reverses sign for one period, then disappears.
</details>

**Fix for a unit root: first-difference.** $\Delta y_t=y_t-y_{t-1}=e_t$. A random walk becomes white noise. Logs then differences give growth rates: $100\Delta\log y_t\approx\%\Delta y_t$.

---

## Spurious regression

**Start from:** random walks wander far from their start, with variance growing like $t$.

**Move.** Two *independent* random walks each wander. Over any finite stretch, one may happen to drift up while the other drifts up too. OLS sees co-movement and reports it, and the usual $t$ distribution doesn't apply because the data violate the stationarity part of TS.1.

![Spurious regression](../assets/12_spurious.png)

> **Predict.** You regress one independent random walk on another, 100 periods. Roughly how often will the slope be "significant at 5%" using the usual $t$?

<details><summary>Resolve</summary>

**Far more than 5%**, typically well over half the time. The residuals inherit the random walks' persistence, so the classical SE is much too small.
</details>

Warning signs: residuals that wander and rarely cross zero, and a suspiciously high $R^2$ with trending data.

Exception: **cointegration**, when two unit-root series share a common stochastic trend, so a combination of them (the residual) is stationary. Then the levels regression is meaningful.

---

## The Dickey–Fuller test

**Start from:** a unit root is $\rho=1$ in $u_t=\rho u_{t-1}+\varepsilon_t$.

**Move.** Subtract $u_{t-1}$ from both sides so the null becomes "a coefficient equals 0":

$$\Delta\hat u_t=\alpha+\theta\,\hat u_{t-1}+\varepsilon_t,\qquad\theta=\rho-1$$

$$H_0:\theta=0\ \text{(unit root, non-stationary)}\qquad H_1:\theta<0\ \text{(stationary)}$$

> **Predict.** Why can't you use the usual normal critical value (−1.645 at 5%)?

<details><summary>Resolve</summary>

Under $H_0$ the regressor $\hat u_{t-1}$ is a random walk, so the CLT doesn't apply and the $t$ statistic has a different, left-shifted distribution. You need **Dickey–Fuller critical values**, which are more negative.

| | 10% | 5% | 1% |
|---|---|---|---|
| Intercept only | −2.57 | −2.86 | −3.43 |
| Intercept + trend | −3.12 | −3.41 | −3.96 |
| (Normal, for comparison) | −1.28 | −1.645 | −2.33 |
</details>

- **Fail to reject** ⇒ non-stationary ⇒ the levels regression is likely spurious ⇒ difference the data.
- **Reject** ⇒ stationary ⇒ less worry about spuriousness.
- **Augmented DF** adds lags of $\Delta\hat u$ to absorb serial correlation.

> **Check (changed case).** DF statistic $-2.5$ with intercept only. Conclusion at 10%? At 5%? Watch the direction of the comparison.

<details><summary>Answer and diagnose</summary>

$-2.5>-2.57$, so **fail to reject at 10%** (and therefore at 5%). The series looks non-stationary.

**If you rejected because 2.5 > 2.57 "in size":** it isn't, and the test is one-sided to the left. You reject only when the statistic is *more negative* than the critical value.
</details>

**DF on a series vs DF on residuals: one line each.**
- **On a series** (is GDP a random walk?): regress $\Delta y_t$ on $y_{t-1}$ and compare the $t$ with the DF table. Reject means the series is stationary.
- **On residuals** (is my levels regression spurious?): regress $\Delta\hat u_t$ on $\hat u_{t-1}$. Reject means the residuals are stationary, so the regression is not spurious.

> **Source check: which critical values for residuals.** Gillen's Lecture 23 (slide 29) shows only the plain DF table above and says Stata computes the values for you. Wooldridge (§18.4, Table 18.4) uses slightly more negative **Engle–Granger** values for regression residuals: with two variables and an intercept, −3.04 (10%), −3.34 (5%), −3.90 (1%). On the exam, **use whatever table the exam gives** (or the p-value it prints). The exam keys only give p-values (0.60, 0.63), which are far from any cutoff, so the conclusions don't depend on the choice.

---

## Serial correlation

**Start from:** the SE formulas assume the errors are uncorrelated across observations (TS.5).

$\mathrm{Corr}(u_t,u_s)\ne0$: TS.5 fails.

> **Predict.** Under strict exogeneity, serial correlation makes OLS (a) biased, (b) inconsistent, (c) have wrong SEs. Which?

<details><summary>Resolve</summary>

**(c) only.** Unbiasedness and consistency don't use TS.5. Classical **and** robust (WHE) SEs are wrong: with $\rho>0$ and a persistent $x$, usually too small, because consecutive errors repeat information, so you have less independent data than $n$ suggests.

Exception: with a lagged $y$ regressor **and** serially correlated errors, OLS is inconsistent, since $y_{t-1}$ contains $u_{t-1}$, which is correlated with $u_t$.
</details>

### Why positive serial correlation makes the usual SE too small

**Smallest example.** You have 50 independent observations. By mistake, every row is copied, so the file has 100 rows. Each copy's error equals the original's, which is the extreme case of positive serial correlation.

- The usual formula sees $n=100$, so its SE shrinks like $1/\sqrt{100}$.
- The real information is $n=50$, so the true SE shrinks like $1/\sqrt{50}$.
- The usual SE is too small by a factor of $\sqrt2\approx1.41$, so every $t$ is 1.41 times too big.

With $\rho$ between 0 and 1, it's the same story in a milder form. Each period partly repeats the last one's error, so the data carry less independent information than $n$ suggests.

**Name it.** Positive serial correlation means the usual SE is **too small**, $t$ is **too big**, and you **over-reject**: you find "significant" effects too often. Strict exogeneity still gives unbiased slopes, so only inference is wrong.

**Big n doesn't help.** Copy 5,000 observations into 10,000 rows and the usual SE is still too small by $\sqrt2$. The formula's error is a ratio, and it doesn't shrink with $n$. The fix is a different formula: **Newey–West (HAC)**, which adds the covariances between nearby errors back in (Lecture 22: "expanding rings" of lags).

> **Exact problem (Class Exercise 24, F2023 III.A.3).** Residual autocorrelation 0.60, SE 0.10. Is there serial correlation? Which SEs?

<details><summary>Answer</summary>

$t=6>2$: yes. Slopes are still unbiased under strict exogeneity. Use Newey–West SEs, not WHE: WHE fixes heteroskedasticity only.
</details>

> **Variant.** A colleague says, "We have 40 years of monthly data, $n=480$, so serial correlation doesn't matter." Respond in one line.

<details><summary>Answer</summary>

False: with positive serial correlation the usual SE stays too small however large $n$ gets. Use Newey–West.
</details>

**AR(1) test:**
1. Run OLS, save $\hat u_t$.
2. Regress $\hat u_t=\rho_0+\rho_1\hat u_{t-1}+v_t$.
3. Test $H_0:\rho_1=0$ with $t=\hat\rho_1/se(\hat\rho_1)$.

Alternatives: Durbin–Watson ($DW\approx2(1-\hat\rho)$, so 2 means none); Breusch–Godfrey (regress $\hat u_t$ on all $x$'s and several lagged residuals, $F$ test; needed when lagged $y$ is a regressor).

> **Check.** $DW=0.8$. What is $\hat\rho$ roughly, and which direction is the serial correlation?

<details><summary>Answer and diagnose</summary>

$0.8\approx2(1-\hat\rho)$ ⇒ $\hat\rho\approx0.6$: **positive** serial correlation.

**If you said negative because 0.8 is below 2:** DW below 2 means positive correlation; above 2 means negative.
</details>

**What to do:** keep the OLS point estimates and use **Newey–West (HAC)** SEs, which are robust to both heteroskedasticity and autocorrelation. GLS for AR(1) errors (transform $y_t-\rho y_{t-1}$, $x_t-\rho x_{t-1}$) can add efficiency.

```mermaid
flowchart LR
  Q{What can go wrong with u?} -->|nothing| C[Classical SEs]
  Q -->|heteroskedasticity only| W[Robust WHE SEs]
  Q -->|serial correlation possible| N[Newey-West HAC SEs]
```

> **Check.** True or false: HAC standard errors fix a spurious regression.

<details><summary>Answer and diagnose</summary>

**False.** HAC fixes inference for serial correlation in *stationary* data. A spurious regression is a unit-root problem and needs differencing (or cointegration).

**If you said true:** you're grouping "persistent residuals" into one problem. A stationary AR(1) with $\rho=0.6$ and a random walk with $\rho=1$ need different fixes.
</details>

---

## Forecasting with autoregressive models

**Start from:** the steady state of an FDL (page 11) and the AR(1) decay $\rho^h$.

**Move.** Put a lagged $y$ in the model and solve for the level where nothing changes ($y_t=y_{t-1}=y^*$):

$$y_t=a+\rho y_{t-1}+bx_t+u_t \qquad y^*=\frac{a+b\bar x}{1-\rho}\ \ (\lvert\rho\rvert<1)$$

> **Predict.** $\hat y_t=4+2\,gas_t+0.5\,y_{t-1}$, with the last actual $y=24$. Gas will be 6, then 4, then 4. Forecast three periods.

<details><summary>Resolve</summary>

- Period 1: $4+2(6)+0.5(24)=28$.
- Period 2: $4+2(4)+0.5(28)=26$.
- Period 3: $4+2(4)+0.5(26)=25$.

Each step uses the *previous forecast* in place of $y_{t-1}$, with future shocks set to 0. The path heads back to the steady state $(4+2\cdot4)/(1-0.5)=24$.

![ADL forecast](../assets/12_adl_forecast.png)
</details>

> **Check (changed case).** Same model, but gas rises permanently from 4 to 6. What's the long-run change in $y$? Compare it with the immediate change.

<details><summary>Answer and diagnose</summary>

Immediate: $b\,h=2(2)=4$. Long run: $bh/(1-\rho)=4/0.5=$ **8**. The lagged $y$ keeps passing part of each increase forward.

**If you said 4:** that's the impact effect. With a lagged $y$, effects accumulate as $bh(1+\rho+\rho^2+\cdots)$.
</details>

- A one-time change $h$ in $x$ gives responses $bh,\ \rho bh,\ \rho^2bh,\dots$ that fade but never reach exactly zero (unlike an FDL).
- AR(1) forecast: $E[y_{t+h}\mid y_t]=\rho^hy_t$.

---

## How this connects

- AR(1) with $\rho=1$ is a random walk → spurious regression → Dickey–Fuller → differencing; $\rho<1$ in the errors → HAC: [chain 7](14-connecting-the-dots.md#chain-7-time-from-lags-to-unit-roots).
- Leaving out a trend is OVB, and seasonal adjustment is partialling out: [chain 4](14-connecting-the-dots.md#chain-4-exogeneity-by-subtraction-or-by-construction).
- Dickey–Fuller is a $t$ test with special critical values: [chain 3](14-connecting-the-dots.md#chain-3-t-f-chow-lr-lm-df-one-testing-idea).

---

## When you see this

| Trigger in the question | What it means | What to do | Common miss |
|---|---|---|---|
| "both series grow exponentially" | exponential trend | $\log y$ on $\log x$ plus $t$ | adding $t$ to levels |
| "high R-squared with two trending series" | spurious regression warning | DF test on the residuals; if not stationary, difference both and regress changes | trusting the R-squared |
| "residuals cross zero only twice" | non-stationary residuals | likely spurious; confirm with DF | calling it serial correlation and using HAC |
| "DF statistic −1.3, critical value −2.86" | above the critical value: fail to reject | unit root plausible; difference the series | saying the series is stable |
| "DF p-value 0.60" | fail to reject the unit root | residuals non-stationary: regression spurious | rejecting because $p$ is "big" |
| "seasonally adjusted vs dummies" | FWL | same slope; only the intercept can differ | expecting a different slope |
| "controls for trend and season, so residuals are stationary" | false | a random walk survives | agreeing |
| "residual autocorrelation 0.6, SE 0.1" | $t=6$: serial correlation | slopes fine (strict exogeneity); Newey–West SEs | switching to WHE |
| "unrelated variable has 5 million obs" or "n = 480" | more data doesn't fix the SE formula or a spurious regression | Newey–West, or difference | "big n fixes it" |
| "monthly dummy coefficient 0.18 in log y" | gap from the base month | about 18% vs the dropped month | "18% vs average" |

---

## Worked examples

**1. Computing power and electricity (F2024 I.A).** Both series grow exponentially.

<details><summary>Solution</summary>

Regress $\log(Electric)$ on $\log(Compute)$ and a time trend. A Dickey–Fuller test on the residuals gives $p=0.60$: fail to reject the unit root, so the residuals are non-stationary and the regression is spurious.
</details>

**2. Mortgage debt and house prices (F2025 I.B).** The residual plot crosses zero only twice in 50 years.

<details><summary>Solution</summary>

A visual sign of non-stationarity. DF $p=0.63$ confirms it. The fix is $\Delta\ln debt_t=\beta_0+\beta_1\Delta\ln hpi_t+u_t$, where $\beta_1$ is the elasticity of debt growth with respect to house-price growth.
</details>

**3. Serial correlation test (F2024 II.7).** Regressing $\hat u_t$ on $\hat u_{t-1}$ gives 0.10 (SE 0.10).

<details><summary>Solution</summary>

$t=1$, $p=0.32$. Not significant, but Newey–West SEs are still the safe choice, since they're valid either way.
</details>

**4. Transit forecast (Class Exercise 24).** $\hat y_t=4+2\,gas_t+0.5\,y_{t-1}$, starting from 24 with gas = 6, 4, 4.

<details><summary>Solution</summary>

Forecasts 28, 26, 25, returning toward the steady state $(4+2\cdot4)/0.5=24$. The residual autocorrelation is 0.60 with SE 0.10: $t=6$, clear serial correlation, so slopes are still unbiased (under strict exogeneity) but inference needs HAC SEs.
</details>

**5. Phillips curve (Wooldridge Ex. 10.1, 11.5).**

<details><summary>Solution</summary>

A static regression of inflation on unemployment in levels has serially correlated, persistent residuals. Rewriting in changes of inflation gives the expectations-augmented Phillips curve with much better-behaved errors.
</details>

---

## Practice

<details><summary>True or false: HAC standard errors fix a spurious regression.</summary>

False. HAC fixes inference for serial correlation in stationary data. A spurious regression needs differencing (or cointegration).
</details>

<details><summary>Your DF statistic is −3.1 with an intercept only, on an observed series. Conclusion at 5%? What if it's on regression residuals?</summary>

Observed series: $-3.1<-2.86$, so reject the unit root at 5%; the series looks stationary. Regression residuals: use the table the exam gives. With the plain DF table (Gillen's slide) you'd reject at 5%. With Wooldridge's Engle–Granger value of $-3.34$ you'd fail to reject. A statistic this close to both cutoffs is a borderline case, and saying so earns credit.
</details>

<details><summary>AR(1) with ρ = 0.9 and y today = 10 (mean zero). Forecast for 2 periods ahead?</summary>

$0.9^2\times10=8.1$.
</details>

### Three levels

**(a) Same as lecture.** Debt and house prices both grow exponentially. Write the trend regression, say which SEs to use, and give the DF null and the conclusion if $p=0.63$. (F2025 I.B.1–4)

<details><summary>Answer</summary>

$\ln debt_t=\beta_0+\beta_1\ln hpi_t+\beta_2t+u_t$. Newey–West SEs. Null: residuals have a unit root. $p=0.63$: fail to reject, so the residuals are non-stationary and the regression is spurious.
</details>

**(b) Numbers changed.** You run DF on the residuals and get $-3.6$ with an intercept only. Three lines, using Gillen's table.

<details><summary>Answer</summary>

Null: unit root in the residuals. Decision: $-3.6<-3.43$, reject even at 1%. Meaning: residuals are stationary, so the levels regression is not spurious. With Wooldridge's Engle–Granger table you'd reject at 5% ($-3.6<-3.34$) but not at 1% ($-3.6>-3.90$).
</details>

**(c) Reworded.** "Farm loan delinquencies and input prices are detrended and seasonally adjusted, then found to be non-stationary. What regression do you run now?" (F2023 I.B.4)

<details><summary>Answer</summary>

Difference both adjusted series and regress changes on changes: $\Delta sa\_Delin_t=\beta_0+\beta_1\Delta sa\_ACPI_t+u_t$.
</details>

**Real exam questions:** F2024 I.A (computing and electricity: exponential trend, spurious regression, DF on residuals), F2025 I.B (mortgage debt: trend, Newey–West, DF, differencing), F2023 I.B (trend, quarterly dummies, seasonal adjustment = partialling out, differencing), F2024 II.3 (seasonal dummies), F2023 II.7 (true/false: trend and season don't guarantee stationarity), F2024 II.7.b–e and F2025 III.B.3 (AR(1) residual test, Newey–West), F2023 III.A.3–4 (autocorrelation 0.6; spurious regression via DF).

---

[← Time series foundations](11-time-series-foundations-distributed-lags.md) · [Map](../README.md) · [Next: Problem-solving playbook →](13-problem-solving-playbook.md)
