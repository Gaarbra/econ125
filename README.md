# Econometrics Concept Map

Everything I learned in **Econ 125: Econometrics** (Claremont McKenna, Fall 2026, Prof. Ben Gillen; textbook: Wooldridge, *Introductory Econometrics*). Each topic links to a page with the key formulas, diagrams, simulated plots and worked examples from the textbook, Gillen's lectures and practice exams.

**Want the flow first?** [Page 14](topics/14-connecting-the-dots.md) walks seven chains (an average becomes a dummy becomes DiD; an AR(1) with ρ = 1 becomes a random walk becomes a spurious regression), each with one small example carried through every step.

**How to use this:** find the concept below, click it, and you land on the exact section. Every section is a short lesson built from something you already know:

1. **Start from**: a fact you can accept as given.
2. **Predict**: commit to an answer (direction, size, units) *before* opening **Resolve**.
3. **Check**: the same idea on a changed case, so repeating the last answer won't work.
4. **Diagnose**: if you miss the check, it names the wrong model you're probably using and re-teaches in smaller steps.

**Source check** boxes flag places where a textbook, slide or answer key may be wrong or use a different convention. Start at [page 01](topics/01-probability-and-distributions.md) for the full explanation.

---

## The big picture

```mermaid
flowchart TD
  A[01 Probability and sampling] --> B[02 Statistical inference]
  A --> C[03 Simple regression]
  B --> C
  C --> D[04 Multiple regression: estimation]
  D --> E[05 Multiple regression: inference]
  E --> F[06 Functional form and prediction]
  E --> G[07 Binary regressors and model selection]
  G --> H[08 Binary outcomes: LPM, probit, logit]
  D --> I[09 Heteroskedasticity, WLS, FGLS]
  H --> I
  D --> J[10 Instrumental variables]
  E --> K[11 Time series foundations]
  K --> L[12 Trends, unit roots, serial correlation]
  I --> L
  F --> M[13 Problem-solving playbook]
  J --> M
  L --> M
  M --> N[14 Connecting the dots]
```

**The one question behind the whole course:** *does $x$ cause $y$, and how sure are we?* Topics 03–07 build the regression machine, 08–10 handle cases where its standard assumptions fail (binary $y$, unequal variance, endogenous $x$), and 11–12 adapt everything to data ordered in time.

---

## Concept index

### 1. [Probability, Distributions & Sampling](topics/01-probability-and-distributions.md)
*Lectures 1–4 · Wooldridge App. B–C*
- [Expectation and its rules](topics/01-probability-and-distributions.md#expectation-and-its-rules)
- [Variance, covariance, correlation](topics/01-probability-and-distributions.md#variance-covariance-correlation)
- [Conditional expectation and the law of iterated expectations](topics/01-probability-and-distributions.md#conditional-expectation)
- [Normal, t, chi-square and F distributions](topics/01-probability-and-distributions.md#the-distributions-you-need)
- [Sampling distributions and standard errors](topics/01-probability-and-distributions.md#sampling-estimators-are-random-variables)
- [Unbiased, efficient, consistent](topics/01-probability-and-distributions.md#estimator-properties)
- [Law of large numbers and central limit theorem](topics/01-probability-and-distributions.md#law-of-large-numbers-and-the-clt)
- [When you see this (triggers and misses)](topics/01-probability-and-distributions.md#when-you-see-this)

### 2. [Statistical Inference](topics/02-statistical-inference.md)
*Lectures 5–6 · Wooldridge App. C*
- [Null, alternative, Type I and II errors, power](topics/02-statistical-inference.md#hypothesis-testing-framework)
- [t statistics and one- vs two-sided tests](topics/02-statistical-inference.md#the-t-statistic)
- [p-values](topics/02-statistical-inference.md#the-t-statistic)
- [Confidence intervals and the 99.5% quantile trap](topics/02-statistical-inference.md#confidence-intervals)
- [Tests about means and differences in means](topics/02-statistical-inference.md#tests-about-means)
- [When you see this (triggers and misses)](topics/02-statistical-inference.md#when-you-see-this)

### 3. [Simple Regression](topics/03-simple-regression.md)
*Lectures 7–8 · Wooldridge Ch. 2*
- [OLS estimator](topics/03-simple-regression.md#the-ols-estimator)
- [Algebraic properties of residuals](topics/03-simple-regression.md#algebraic-properties-always-true-by-construction)
- [SST, SSE, SSR and R²](topics/03-simple-regression.md#goodness-of-fit)
- [Log interpretations and rescaling](topics/03-simple-regression.md#units-and-functional-form)
- [SLR assumptions, unbiasedness, variance of the slope](topics/03-simple-regression.md#slr-assumptions-and-what-they-buy)
- [Effect = prediction after minus before (log examples, 10% as 0.10)](topics/03-simple-regression.md#the-habit-effect-is-prediction-after-minus-prediction-before)
- [When you see this (triggers and misses)](topics/03-simple-regression.md#when-you-see-this)

### 4. [Multiple Regression: Estimation, Bias & Variance](topics/04-multiple-regression-estimation.md)
*Lectures 9–11 · Wooldridge Ch. 3*
- [Partialling out (Frisch–Waugh–Lovell)](topics/04-multiple-regression-estimation.md#partialling-out-frischwaughlovell)
- [MLR.1–6 and what each buys](topics/04-multiple-regression-estimation.md#mlr-assumptions-gaussmarkov)
- [Perfect collinearity and the dummy trap](topics/04-multiple-regression-estimation.md#mlr-assumptions-gaussmarkov)
- [Omitted variable bias and its sign](topics/04-multiple-regression-estimation.md#omitted-variable-bias)
- [Measurement error, simultaneity, bad controls](topics/04-multiple-regression-estimation.md#other-sources-of-bias)
- [Variance of OLS, multicollinearity, VIF](topics/04-multiple-regression-estimation.md#variance-of-ols-and-multicollinearity)
- [Gauss–Markov theorem (BLUE)](topics/04-multiple-regression-estimation.md#variance-of-ols-and-multicollinearity)
- [Partialling out by hand with four observations](topics/04-multiple-regression-estimation.md#four-observations-partialling-out-by-hand)
- [OVB sign rule as two facts](topics/04-multiple-regression-estimation.md#the-sign-rule-as-two-facts)
- [When you see this (triggers and misses)](topics/04-multiple-regression-estimation.md#when-you-see-this)

### 5. [Inference in Multiple Regression](topics/05-multiple-regression-inference.md)
*Lectures 12–14 · Wooldridge Ch. 4–5*
- [Sampling distributions of the OLS estimators](topics/05-multiple-regression-inference.md#sampling-distributions)
- [t tests and confidence intervals in MLR](topics/05-multiple-regression-inference.md#t-tests-and-confidence-intervals)
- [Testing linear combinations by reparameterizing](topics/05-multiple-regression-inference.md#testing-a-linear-combination)
- [F tests for multiple restrictions](topics/05-multiple-regression-inference.md#f-tests-for-multiple-restrictions)
- [General linear restrictions](topics/05-multiple-regression-inference.md#general-linear-restrictions)
- [Chow test](topics/05-multiple-regression-inference.md#chow-test-do-two-groups-share-one-regression)
- [Consistency, asymptotic normality, LM test](topics/05-multiple-regression-inference.md#asymptotics)
- [Chow degrees-of-freedom check](topics/05-multiple-regression-inference.md#degrees-of-freedom-check-for-chow)
- [When you see this (triggers and misses)](topics/05-multiple-regression-inference.md#when-you-see-this)

### 6. [Functional Form, Interactions & Prediction](topics/06-functional-form-interactions-prediction.md)
*Lectures 15–16 · Wooldridge Ch. 6*
- [When to use logs](topics/06-functional-form-interactions-prediction.md#logs)
- [Quadratics, turning points, slope SE by re-centering](topics/06-functional-form-interactions-prediction.md#quadratics)
- [Interaction terms and centering](topics/06-functional-form-interactions-prediction.md#interactions)
- [SE of an effect](topics/06-functional-form-interactions-prediction.md#se-of-an-effect)
- [Average partial effects](topics/06-functional-form-interactions-prediction.md#average-partial-effects)
- [Prediction and prediction intervals](topics/06-functional-form-interactions-prediction.md#prediction-and-prediction-intervals)
- [When you see this (triggers and misses)](topics/06-functional-form-interactions-prediction.md#when-you-see-this)

### 7. [Binary Regressors, Group Differences & Model Selection](topics/07-binary-regressors-and-model-selection.md)
*Lectures 16–17 · Wooldridge Ch. 6.3, 7*
- [A dummy as a difference in means](topics/07-binary-regressors-and-model-selection.md#a-single-dummy-is-a-difference-in-means)
- [Category dummies and ordinal variables](topics/07-binary-regressors-and-model-selection.md#dummies-for-categories)
- [Intercept vs slope shifts](topics/07-binary-regressors-and-model-selection.md#intercept-shifts-vs-slope-shifts)
- [Dummy × dummy interactions](topics/07-binary-regressors-and-model-selection.md#dummy--dummy)
- [Fully interacted models and the Chow test](topics/07-binary-regressors-and-model-selection.md#full-interactions-and-the-chow-test)
- [Difference-in-differences](topics/07-binary-regressors-and-model-selection.md#difference-in-differences)
- [Adjusted R², good and bad controls](topics/07-binary-regressors-and-model-selection.md#model-selection)
- [Group-dummy plug-in table](topics/07-binary-regressors-and-model-selection.md#the-plug-in-table-set-the-dummy-collect-terms)
- [When you see this (triggers and misses)](topics/07-binary-regressors-and-model-selection.md#when-you-see-this)

### 8. [Binary Outcomes: LPM, Probit & Logit](topics/08-binary-response-models.md)
*Lectures 17–18 · Wooldridge Ch. 7.5, 17.1*
- [Linear probability model](topics/08-binary-response-models.md#linear-probability-model-lpm)
- [Efficient LPM with WLS](topics/08-binary-response-models.md#efficient-lpm-with-weighted-least-squares)
- [Probit and logit](topics/08-binary-response-models.md#probit-and-logit)
- [Partial effects: PEA and APE](topics/08-binary-response-models.md#partial-effects-pea-and-ape)
- [Maximum likelihood](topics/08-binary-response-models.md#maximum-likelihood)
- [LR tests, pseudo R², percent correctly predicted](topics/08-binary-response-models.md#testing-and-fit)
- [Variance of a 0/1 outcome from 10 people; low p is not noisy](topics/08-binary-response-models.md#the-variance-of-a-01-outcome-from-10-people)
- [The trim step (fitted value 1.10)](topics/08-binary-response-models.md#why-the-trim-step-exists)
- [Same coefficient, two students, two effects](topics/08-binary-response-models.md#two-students-one-coefficient-two-effects)
- [When you see this (triggers and misses)](topics/08-binary-response-models.md#when-you-see-this)

### 9. [Heteroskedasticity, Robust SEs, WLS & FGLS](topics/09-heteroskedasticity.md)
*Lectures 19–20 · Wooldridge Ch. 8*
- [Consequences of heteroskedasticity](topics/09-heteroskedasticity.md#consequences)
- [Robust (White–Huber–Eicker) standard errors](topics/09-heteroskedasticity.md#robust-whitehubereicker-standard-errors)
- [Breusch–Pagan and White tests](topics/09-heteroskedasticity.md#testing-for-heteroskedasticity)
- [Weighted least squares](topics/09-heteroskedasticity.md#weighted-least-squares)
- [Feasible GLS](topics/09-heteroskedasticity.md#feasible-gls-fgls)
- [FGLS by hand with four observations](topics/09-heteroskedasticity.md#fgls-by-hand-with-four-observations)
- [Three observations: where the noise sits decides the SE](topics/09-heteroskedasticity.md#three-observations-where-the-noise-sits-decides-the-se)
- [Why WLS divides by the square root of h](topics/09-heteroskedasticity.md#why-divide-by-the-square-root-of-h-not-by-h)
- [When you see this (triggers and misses)](topics/09-heteroskedasticity.md#when-you-see-this)

### 10. [Instrumental Variables & 2SLS](topics/10-instrumental-variables.md)
*Lecture 20 · Wooldridge Ch. 15*
- [Relevance, validity and the exclusion restriction](topics/10-instrumental-variables.md#the-two-conditions)
- [The IV (Wald) estimator](topics/10-instrumental-variables.md#the-estimator)
- [Two-stage least squares](topics/10-instrumental-variables.md#two-stage-least-squares)
- [Consistency, larger SEs, weak instruments](topics/10-instrumental-variables.md#properties)
- [Coin-flip lottery and the Wald estimate](topics/10-instrumental-variables.md#start-here-a-coin-flip-that-moves-education)
- [First stage with controls (distance, age)](topics/10-instrumental-variables.md#a-first-stage-with-controls)
- [Why IV is biased but consistent](topics/10-instrumental-variables.md#why-iv-is-biased-but-consistent)
- [Why IV standard errors are larger](topics/10-instrumental-variables.md#why-iv-standard-errors-are-larger)
- [When you see this (triggers and misses)](topics/10-instrumental-variables.md#when-you-see-this)

### 11. [Time Series Foundations & Distributed Lags](topics/11-time-series-foundations-distributed-lags.md)
*Lectures 21–22 · Wooldridge Ch. 10–11*
- [Static and finite distributed lag models](topics/11-time-series-foundations-distributed-lags.md#static-vs-distributed-lag-models)
- [Impulse vs cumulative responses, steady state](topics/11-time-series-foundations-distributed-lags.md#static-vs-distributed-lag-models)
- [Long-run propensity and its SE](topics/11-time-series-foundations-distributed-lags.md#long-run-propensity-and-its-standard-error)
- [TS.1–TS.6 vs the cross-section assumptions](topics/11-time-series-foundations-distributed-lags.md#time-series-assumptions-vs-cross-section)
- [Lagged dependent variables and strict exogeneity](topics/11-time-series-foundations-distributed-lags.md#time-series-assumptions-vs-cross-section)
- [Read each lag one period at a time](topics/11-time-series-foundations-distributed-lags.md#read-each-lag-coefficient-one-period-at-a-time)
- [SE of the long-run effect needs covariances](topics/11-time-series-foundations-distributed-lags.md#the-se-of-the-long-run-effect-needs-covariances)
- [When you see this (triggers and misses)](topics/11-time-series-foundations-distributed-lags.md#when-you-see-this)

### 12. [Trends, Persistence, Spurious Regression & Serial Correlation](topics/12-trends-persistence-spurious-regression.md)
*Lectures 22–23 · Wooldridge Ch. 10.5, 11, 12, 18*
- [Linear and exponential trends](topics/12-trends-persistence-spurious-regression.md#trends)
- [Seasonality and seasonal adjustment](topics/12-trends-persistence-spurious-regression.md#seasonality)
- [Stationarity, MA, AR and random walks](topics/12-trends-persistence-spurious-regression.md#stationarity-and-persistence)
- [Differencing](topics/12-trends-persistence-spurious-regression.md#stationarity-and-persistence)
- [Spurious regression and cointegration](topics/12-trends-persistence-spurious-regression.md#spurious-regression)
- [Dickey–Fuller unit root test](topics/12-trends-persistence-spurious-regression.md#the-dickeyfuller-test)
- [Serial correlation, AR(1) test, Newey–West SEs](topics/12-trends-persistence-spurious-regression.md#serial-correlation)
- [Forecasting with autoregressive models](topics/12-trends-persistence-spurious-regression.md#forecasting-with-autoregressive-models)
- [Monthly dummies read as percents](topics/12-trends-persistence-spurious-regression.md#monthly-dummies-read-as-percents)
- [Leaving out the trend is OVB](topics/12-trends-persistence-spurious-regression.md#leaving-out-the-trend-is-omitted-variable-bias)
- [One shock: AR(1) vs MA(1) vs random walk](topics/12-trends-persistence-spurious-regression.md#one-shock-three-processes)
- [Serial correlation as repeated information](topics/12-trends-persistence-spurious-regression.md#why-positive-serial-correlation-makes-the-usual-se-too-small)
- [When you see this (triggers and misses)](topics/12-trends-persistence-spurious-regression.md#when-you-see-this)

### 13. [Problem-Solving Playbook](topics/13-problem-solving-playbook.md)
- [Reading Stata output](topics/13-problem-solving-playbook.md#reading-stata-regression-output)
- [Which assumptions do you need?](topics/13-problem-solving-playbook.md#which-assumptions-do-you-need)
- [Answer templates](topics/13-problem-solving-playbook.md#answer-templates)
- [Classic traps](topics/13-problem-solving-playbook.md#classic-traps)
- [True / false bank](topics/13-problem-solving-playbook.md#true--false-bank)
- [Null, decision, meaning (every test)](topics/13-problem-solving-playbook.md#null-decision-meaning)
- [Before you submit checklist](topics/13-problem-solving-playbook.md#before-you-submit)
- [When you see this (triggers and misses)](topics/13-problem-solving-playbook.md#when-you-see-this)
- [Answer-key problems in the 2023–2025 finals](topics/13-problem-solving-playbook.md#practice)


### 14. [Connecting the Dots](topics/14-connecting-the-dots.md)
*Seven chains, each carrying one small example through every step*
- [From an average to difference-in-differences](topics/14-connecting-the-dots.md#chain-1-from-an-average-to-difference-in-differences)
- [One variance rule, six standard errors](topics/14-connecting-the-dots.md#chain-2-one-variance-rule-six-standard-errors)
- [t, F, Chow, LR, LM, DF: one testing idea](topics/14-connecting-the-dots.md#chain-3-t-f-chow-lr-lm-df-one-testing-idea)
- [Exogeneity, by subtraction or by construction](topics/14-connecting-the-dots.md#chain-4-exogeneity-by-subtraction-or-by-construction)
- [Unequal noise, from detection to fix](topics/14-connecting-the-dots.md#chain-5-unequal-noise-from-detection-to-fix)
- [Binary outcomes, from a share to an S-curve](topics/14-connecting-the-dots.md#chain-6-binary-outcomes-from-a-share-to-an-s-curve)
- [Time, from lags to unit roots (AR(1) with ρ = 1 is a random walk)](topics/14-connecting-the-dots.md#chain-7-time-from-lags-to-unit-roots)
- [The "X is Y" list](topics/14-connecting-the-dots.md#the-x-is-y-list)

---

## Quick decision guides

**Which standard errors?**

| Situation | Use |
|---|---|
| Cross-section, homoskedastic | Classical (robust is still safe) |
| Cross-section, any heteroskedasticity (LPM always) | Robust (WHE): `, robust` |
| After WLS or FGLS | Still robust |
| Time series, possible serial correlation | Newey–West (HAC) |
| Endogenous regressor | 2SLS SEs from one command |
| Probit / logit | MLE SEs with normal critical values |

**Which test?**

| Question | Tool | Page |
|---|---|---|
| One coefficient equals a value | t test | [05](topics/05-multiple-regression-inference.md#t-tests-and-confidence-intervals) |
| A combination of coefficients | reparameterize, then t | [05](topics/05-multiple-regression-inference.md#testing-a-linear-combination) |
| Several restrictions at once | F test | [05](topics/05-multiple-regression-inference.md#f-tests-for-multiple-restrictions) |
| Groups share one regression | Chow F | [05](topics/05-multiple-regression-inference.md#chow-test-do-two-groups-share-one-regression) |
| Several restrictions in probit/logit | LR χ² | [08](topics/08-binary-response-models.md#testing-and-fit) |
| Unequal error variance | Breusch–Pagan / White | [09](topics/09-heteroskedasticity.md#testing-for-heteroskedasticity) |
| Instrument is relevant | first-stage t or F | [10](topics/10-instrumental-variables.md#two-stage-least-squares) |
| Unit root / spurious regression | Dickey–Fuller on residuals | [12](topics/12-trends-persistence-spurious-regression.md#the-dickeyfuller-test) |
| Serial correlation | AR(1) residual regression, Breusch–Godfrey | [12](topics/12-trends-persistence-spurious-regression.md#serial-correlation) |

---

## About the figures

All plots are generated by [`scripts/make_figures.py`](scripts/make_figures.py) from simulated data with fixed seeds. To regenerate: `python scripts/make_figures.py` (needs numpy, scipy, matplotlib). Diagrams are Mermaid, which GitHub renders automatically.
