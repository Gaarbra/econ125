# 08 · Binary Outcomes: LPM, Probit & Logit

> Lectures 17–18 · Wooldridge Ch. 7.5, 17.1 · [Back to the map](../README.md)
>
> Format: **Start from** → **Predict** (commit first) → **Resolve** → **Check** on a changed case → **Diagnose** if you miss. Full explanation on [page 01](01-probability-and-distributions.md).

![Binary curves](../assets/08_binary_curves.png)

---

## Linear probability model (LPM)

**Start from:** regression estimates $E[y\mid\mathbf x]$ (page 01), and the mean of a 0/1 variable is the share of 1s.

### Step 1: a regression of a 0/1 outcome models a probability

**Move.** If $y$ is 0 or 1, then $E[y\mid\mathbf x]=1\cdot P(y=1\mid\mathbf x)+0\cdot P(y=0\mid\mathbf x)=P(y=1\mid\mathbf x)$. So ordinary OLS on a 0/1 outcome directly models a probability:

$$P(y=1\mid\mathbf x)=\beta_0+\beta_1x_1+\cdots+\beta_kx_k$$

> **Predict.** In an LPM for being employed, the coefficient on years of education is 0.03. Interpret it, with units.

<details><summary>Resolve</summary>

Each extra year of education raises the probability of employment by **3 percentage points**.

If you said 3%: "percent" is ambiguous. Going from 50% to 53% is 3 *percentage points* but a 6 *percent* increase. LPM coefficients are always percentage points.
</details>

> **Check (changed case).** $\hat p=0.10+0.04\,exper$. Predict for $exper=30$. What's wrong?

<details><summary>Answer and diagnose</summary>

$\hat p=0.10+1.20=1.30$, a **130% probability**, which is impossible. A straight line eventually leaves [0, 1]. That's the LPM's main weakness, and why probit and logit exist.

**If you reported 1.30 without comment:** always sanity-check fitted probabilities.
</details>

### Step 2: the LPM is always heteroskedastic

> **Predict.** For a 0/1 variable with $P(y=1)=p$, what is $\mathrm{Var}(y)$? Does it depend on $\mathbf x$ in an LPM?

<details><summary>Resolve</summary>

$\mathrm{Var}(y)=E[y^2]-p^2=p-p^2=p(1-p)$, since $y^2=y$ for 0/1 values. In an LPM, $p$ depends on $\mathbf x$, so the variance does too: **always heteroskedastic**. Always use robust SEs with an LPM.
</details>

### The variance of a 0/1 outcome, from 10 people

**Smallest example.** 10 people, 3 own a home. So $y$ is 1 three times and 0 seven times, and $\bar y=0.3$.

Variance = average squared distance from the mean:
- The 3 owners: $(1-0.3)^2=0.49$ each, total $1.47$.
- The 7 non-owners: $(0-0.3)^2=0.09$ each, total $0.63$.
- Average: $(1.47+0.63)/10=$ **0.21**.

And $0.3\times0.7=0.21$. **Name it:** for a 0/1 variable, $\mathrm{Var}(y)=p(1-p)$. In an LPM, $p$ changes with $\mathbf x$, so the variance changes with $\mathbf x$. That's why the LPM is always heteroskedastic.

> **Exact problem.** 10 people, 5 own. Variance?

<details><summary>Answer</summary>

$0.5\times0.5=$ **0.25**. Check by hand: every person is 0.5 away from the mean, so each squared distance is 0.25.
</details>

> **Variant.** 20 people, 1 owns. Variance? Is this group noisier or quieter than the 5-of-10 group?

<details><summary>Answer</summary>

$p=0.05$: $0.05\times0.95=$ **0.0475**. Much **quieter**.
</details>

**The trap: a low p̂ is not noisy.** Noise peaks at $p=0.5$ (0.25) and falls toward 0 at both ends. A group where almost nobody owns is very predictable: you guess 0 and you're nearly always right. So in WLS, observations with fitted probabilities near 0 or 1 get the **most** weight, not the least.

Pros: easy, and coefficients are marginal effects. Cons: predictions can leave [0, 1], and effects are forced to be constant.

### Efficient LPM with weighted least squares

**Move.** You *know* the form of the heteroskedasticity, $p(1-p)$, so you can weight by it (WLS, [topic 09](09-heteroskedasticity.md#weighted-least-squares)):

1. Estimate the LPM, get $\hat y$.
2. Censor $\hat y$ to [0.01, 0.99] so that no variance is zero or negative.
3. $\hat h=\hat y(1-\hat y)$.
4. Divide every term, including the intercept, by $\sqrt{\hat h}$; run OLS with no constant.

> **Predict.** Two observations have fitted probabilities 0.2 and 0.5. Which one gets more weight, and by how much?

<details><summary>Resolve</summary>

$h=0.16$ and $0.25$, so weights $1/h=6.25$ and $4$. **The 0.2 observation gets more weight** (about 1.56 times as much), because outcomes near the middle of [0, 1] are the noisiest.

If you said the 0.5 one: you weighted by the variance instead of its inverse. Noisier observations count *less*.
</details>

### Why the trim step exists

**Smallest example.** One applicant has $\hat y=1.10$. Then $\hat h=1.10\times(1-1.10)=1.10\times(-0.10)=$ **−0.11**. A variance can't be negative, and $\sqrt{-0.11}$ doesn't exist, so the transformed regression can't be built.

**Fix (Lecture 20, slide 12).** Censor to $[0.01,\ 0.99]$ first: $\hat y=0.99$ gives $\hat h=0.99\times0.01=0.0099$. That observation gets a large weight ($1/0.0099\approx101$), but a finite one.

Gillen's rule on when to do this: **if fitted values outside [0, 1] are rare, bound them to 0.01/0.99. If they're common, use OLS with robust SEs instead of WLS.**

> **Exact problem.** Fitted values 0.20, −0.05 and 0.97. Compute $\hat h$ for each after censoring.

<details><summary>Answer</summary>

- 0.20: $0.2\times0.8=0.16$.
- −0.05 → 0.01: $0.01\times0.99=0.0099$.
- 0.97 (inside the bounds, no change): $0.97\times0.03=0.0291$.
</details>

> **Variant.** Out of 2,000 fitted values, 600 fall outside [0, 1]. WLS or OLS with robust SEs?

<details><summary>Answer</summary>

**OLS with robust SEs.** 30% outside the unit interval isn't rare. Censoring that many would make the weights mostly made up.
</details>

---

## Probit and logit

**Start from:** a CDF $G$ goes from 0 to 1 and is S-shaped.

**Move.** To keep probabilities inside [0, 1], pass the linear index through a CDF:

$$P(y=1\mid\mathbf x)=G(\beta_0+\beta_1x_1+\cdots)=G(\mathbf x\boldsymbol\beta)$$

| | $G(z)$ | $g(z)=G'(z)$ | $g(0)$ |
|---|---|---|---|
| Probit | $\Phi(z)$ | $\phi(z)$ | 0.399 |
| Logit | $\dfrac{e^z}{1+e^z}$ | $p(1-p)$ | 0.25 |

Latent-variable view: $y^*=\mathbf x\boldsymbol\beta+u$, and $y=1$ if $y^*>0$.

> **Predict.** A probit index is $-2+0.25\,exper$. What's the change in probability from 4 to 8 years of experience? Is it 4 × 0.25 = 1.0?

<details><summary>Resolve</summary>

Quantity: the change in $P(y=1)$, in percentage points.

Index at 4: $-1$. Index at 8: $0$. $\Phi(0)-\Phi(-1)\approx0.500-0.159=$ **+34.1 percentage points**.

Not 1.0: 0.25 moves the **index** per year, not the probability. You must pass the index through $\Phi$ before comparing.
</details>

> **Check (changed case).** Same index, from 12 to 16 years. Bigger or smaller change than from 4 to 8? Decide the direction before computing.

<details><summary>Answer and diagnose</summary>

**Smaller.** Indices 1 and 2: $\Phi(2)-\Phi(1)\approx0.977-0.841=0.136$, so +13.6 pp. The S-curve flattens near the top, so the same index change moves the probability less.

**If you said the same 34.1:** you are treating probit as linear. Effects in probit depend on where you start.
</details>

> **Predict.** In probit, what is the null hypothesis for "a 50% chance when all $x$'s are zero"?

<details><summary>Resolve</summary>

$G(\beta_0)=0.5$, and $G(0)=0.5$, so $H_0:\beta_0=0$. In an LPM the same question is $H_0:\beta_0=0.5$. The sign of a probit coefficient gives the direction of an effect, but its size isn't a marginal effect.
</details>

---

## Partial effects: PEA and APE

**Start from:** the chain rule.

**Move.** Differentiate $G(\mathbf x\boldsymbol\beta)$ with respect to $x_j$:

$$\frac{\partial P(y=1\mid\mathbf x)}{\partial x_j}=g(\mathbf x\boldsymbol\beta)\,\beta_j$$

The scale factor $g(\cdot)$ differs for each person, so you need a summary:

$$PEA_j=g(\bar{\mathbf x}\hat{\boldsymbol\beta})\,\hat\beta_j \qquad APE_j=\frac1n\sum_i g(\mathbf x_i\hat{\boldsymbol\beta})\,\hat\beta_j$$

> **Predict.** A logit coefficient is 0.4 and the predicted probability is 0.75. Give the marginal effect in percentage points.

<details><summary>Resolve</summary>

$g=p(1-p)=0.75\times0.25=0.1875$, so the effect is $0.1875\times0.4=0.075$: **7.5 percentage points**.

If you said 40 pp: you read the logit coefficient as a probability change.
</details>

> **Check (changed case).** Same logit coefficient, but at $p=0.5$. Bigger or smaller effect, and how much?

<details><summary>Answer and diagnose</summary>

$g=0.25$, effect $=0.10$: **10 pp**, bigger. Effects are largest at $p=0.5$, where the curve is steepest.

**If you reused 0.1875:** $g$ must be recomputed at each probability.
</details>

Rules:
- With a quadratic index $\beta_1x+\beta_2x^2$, replace $\hat\beta_j$ with $\hat\beta_1+2\hat\beta_2x$.
- Dummy or discrete change: $G(\eta_1)-G(\eta_0)$, not $g\cdot\beta$.
- PEA/APE are usually close to the LPM coefficient. Rough scaling: logit $\beta\approx4\times$ LPM, probit $\beta\approx2.5\times$ LPM. These come from $1/g(0)$: $1/0.25=4$ and $1/0.399\approx2.5$.

### Two students, one coefficient, two effects

**Smallest example.** Probit index $z=-2+0.25\,exper$ (Class Exercise 24). Effect of one more year of experience $=\beta\cdot G'(z)=0.25\,\phi(z)$.

| Student | exper | $z$ | $\phi(z)$ | Effect $=0.25\,\phi(z)$ |
|---|---|---|---|---|
| A | 8 | 0 | 0.399 | 0.0997 ≈ **+10.0 pp per year** |
| B | 0 | −2 | 0.054 | 0.0135 ≈ **+1.35 pp per year** |

Same $\beta$, effects 7 times apart. A is in the steep middle of the S-curve; B is in the flat tail.

**Check every time: $\lvert\text{effect}\rvert<\lvert\beta\rvert$.** $\phi(z)\le0.399$ and the logistic $g(z)=p(1-p)\le0.25$, so a probit effect is at most 40% of $\beta$ and a logit effect at most 25%. If your "effect" is bigger than the coefficient, you skipped the $G'(z)$ step.

> **Exact problem.** Logit coefficient 0.8 on $x$. Student C has $p=0.5$; student D has $p=0.9$. Effect of a one-unit increase for each, in percentage points.

<details><summary>Answer</summary>

Quantity: the change in probability per unit of $x$.
- C: $g=0.5\times0.5=0.25$, effect $=0.8\times0.25=0.20$: **+20 pp**.
- D: $g=0.9\times0.1=0.09$, effect $=0.8\times0.09=0.072$: **+7.2 pp**.

Check: both are below 0.8.
</details>

> **Variant.** A probit coefficient is $-0.5$ and the index is 1. Effect, direction and the check.

<details><summary>Answer</summary>

$\phi(1)=0.242$, effect $=-0.5\times0.242=-0.121$: **12.1 pp lower** probability per unit. Check: $0.121<0.5$.
</details>

---

## Maximum likelihood

**Start from:** for one 0/1 outcome, the probability of what you observed is $p$ if $y=1$ and $1-p$ if $y=0$.

**Move.** Choose $\boldsymbol\beta$ to make the observed data as probable as possible. With independent observations, the probabilities multiply, so their logs add:

$$\log\mathcal L(\boldsymbol\beta)=\sum_i\Big[y_i\log G(\mathbf x_i\boldsymbol\beta)+(1-y_i)\log\big(1-G(\mathbf x_i\boldsymbol\beta)\big)\Big]$$

> **Predict.** True or false: probit needs weighted estimation to be efficient, just like the LPM.

<details><summary>Resolve</summary>

**False.** MLE uses the full distribution, including the $p(1-p)$ variance, so it's already **asymptotically efficient**. It's consistent and asymptotically normal, but can be biased in small samples.
</details>

---

## Testing and fit

- Single coefficient: $z$-statistic with normal critical values.
- Several restrictions: $LR=2(\log\mathcal L_{ur}-\log\mathcal L_r)\sim\chi^2_q$. Stata's "LR chi2(k)" tests all slopes = 0.
- Pseudo-$R^2=1-\log\mathcal L_{ur}/\log\mathcal L_0$.
- **Percent correctly predicted:** predict 1 if $\hat p\ge0.5$, then (correct 1s + correct 0s)/n.

> **Predict.** $\log\mathcal L_{ur}=-410$, $\log\mathcal L_r=-415$, 2 restrictions ($\chi^2_2$ 5% critical value 5.99). Reject?

<details><summary>Resolve</summary>

$LR=2(-410+415)=$ **10** $>5.99$: reject.

If you got $-10$: unrestricted minus restricted. The unrestricted log-likelihood is always higher (less negative), so LR is never negative.
</details>

> **Check (changed case).** 90% of the sample has $y=0$. A model predicts 0 for everyone. What is its percent correctly predicted, and what does that tell you about the measure?

<details><summary>Answer and diagnose</summary>

**90%**, while explaining nothing. Percent correctly predicted can look great for rare outcomes. Check the share correct within each outcome separately.
</details>

---

## How this connects

- Share → LPM → $p(1-p)$ → probit → $\beta\,G'(z)$ → APE: [chain 6](14-connecting-the-dots.md#chain-6-binary-outcomes-from-a-share-to-an-s-curve).
- The LPM's WLS is FGLS with a known $h$: [chain 5](14-connecting-the-dots.md#chain-5-unequal-noise-from-detection-to-fix).
- LR is the likelihood version of the $F$ test: [chain 3](14-connecting-the-dots.md#chain-3-t-f-chow-lr-lm-df-one-testing-idea).

---

## When you see this

| Trigger in the question | What it means | What to do | Common miss |
|---|---|---|---|
| "y = 1 if …, regress by OLS" | linear probability model | coefficients are **percentage-point** changes; use robust SEs | saying "percent" |
| "fitted probability 1.10" or "−0.05" | outside [0, 1] | censor to 0.01/0.99 before computing $h$; if common, use OLS with robust SEs | computing a negative $h$ |
| "which observation gets more weight" | WLS weight $=1/[\hat y(1-\hat y)]$ | probabilities near 0 or 1 get the most weight | thinking low $\hat p$ is noisy |
| "interpret the probit coefficient 0.25" | index units, not probability | multiply by $\phi(z)$, or compare $\Phi$ before and after | "25 percentage points" |
| "equal chance when x = 0" | $G(\beta_0)=0.5$ | probit/logit: $H_0:\beta_0=0$; LPM: $H_0:\beta_0=0.5$ | testing $\beta_0=0.5$ in probit |
| "LR chi2(k) = …" | all slopes jointly zero | compare with $\chi^2_k$ | using an $F$ table |
| "does probit need weights" | MLE is already efficient | no | copying the LPM's WLS step |
| "classical p = 0.03, robust p = 0.08" | LPM is heteroskedastic | trust robust: fail to reject at 5% | trusting classical |

---

## Worked examples

**1. Probability vs index (Class Exercise 24).** Interview probability for uncertified applicants.

<details><summary>Solution</summary>

- LPM $\hat p=0.10+0.04\,exper$: from 4 to 8 years, 0.26 → 0.42, **+16 pp**.
- Probit index $-2+0.25\,exper$: $\Phi(0)-\Phi(-1)\approx0.500-0.159=$ **+34.1 pp**.

![LPM vs probit example](../assets/08_lpm_vs_probit_example.png)

The 0.25 moves the *index* per year, not the probability. With a certification dummy (0.04) and an interaction 0.02·$exper$, the certified gap is $0.04+0.02\,exper$: 12 pp at 4 years and 24 pp at 10.
</details>

**2. Which SEs to trust (Class Exercise 24).** A joint test has p = 0.03 with classical SEs and p = 0.08 with robust SEs.

<details><summary>Solution</summary>

The LPM is heteroskedastic, so trust the robust result: fail to reject at 5%.
</details>

**3. WLS weights (Class Exercise 24).** Fitted probabilities 0.2 and 0.5.

<details><summary>Solution</summary>

$h=0.16$ and $0.25$, so weights $1/h=6.25$ and 4. The first observation is less noisy, so it counts more.
</details>

**4. Equal market leadership at equal prices (Gillen practice final).** Probit intercept −0.50 (SE 0.25).

<details><summary>Solution</summary>

$z=-2$, $p=0.046$, reject at 5%. In the LPM version the test is $H_0:\beta_0=0.5$: $t=(0.435-0.5)/0.035=-1.86$, so don't reject at 5%.
</details>

**5. Women's labor force participation (Wooldridge Ex. 7.12).**

<details><summary>Solution</summary>

In the LPM, each young child (under 6) lowers the participation probability by about 26 percentage points, holding other factors fixed. Extrapolating linearly eventually predicts negative probabilities, which probit and logit avoid.
</details>

> **Source check.** "WLS weight" is used two ways. Some sources call $1/h$ the weight (what Stata's `[aweight=1/h]` takes). Others call $1/\sqrt h$ the weight, because that's what you multiply each variable by. In example 3, 6.25 and 4 are the $1/h$ version. If a key gives 2.5 and 2, it's using $1/\sqrt h$; both describe the same estimator.

> **Source check: F2024 III.B (home ownership).** Two things in the printed numbers don't hold together.
> 1. The summary table lists `own` with mean 0.350 and SD 0.150. A 0/1 variable with mean 0.35 must have SD $\sqrt{0.35\times0.65}=0.477$. Use $p(1-p)$, not the printed SD.
> 2. III.B.8 asks whether the logit PEA for `age` is about the same as the LPM coefficient (0.020), and the key says yes. That's the right general rule. But plugging in the printed logit numbers gives an index of $-5.75+2.25(4)-0.25(20)+0.04(45)-0.6(5)=-2.95$, so $p=0.050$, $g=0.047$ and $PEA=0.047\times0.04\approx0.002$: **a tenth of 0.020**. The stylized logit output is inconsistent with a sample mean of 0.35. On the exam, give the general rule, and say what the numbers imply if asked to compute.
>
> Also in F2024 III.B.1, "a 100% increase in income" for a one-unit change in log income is the rough approximation. Exactly, $\Delta\log inc=1$ means income is multiplied by $e\approx2.72$ (a 172% increase).

---

## Practice

<details><summary>A logit coefficient is 0.4 and the predicted probability is 0.75. What is the marginal effect?</summary>

$g=p(1-p)=0.75\times0.25=0.1875$, so the effect is $0.1875\times0.4=0.075$, i.e. 7.5 percentage points.
</details>

<details><summary>True or false: probit needs weighted estimation to be efficient.</summary>

False. MLE is already asymptotically efficient.
</details>

<details><summary>A probit coefficient on a dummy is 0.5 and the index without the dummy is 0. What is the effect of switching the dummy on?</summary>

$\Phi(0.5)-\Phi(0)=0.691-0.500=0.191$, i.e. 19.1 percentage points. Use the difference in $G$, not $g\cdot\beta$.
</details>

### Three levels

**(a) Same as lecture.** LPM $\hat p=0.435+0.625\,xpriceT$ (SE on the intercept 0.035). Test whether Target and Walmart are equally likely to lead when prices are equal. Three lines. (F2025 III.A.2)

<details><summary>Answer</summary>

Null: $\beta_0=0.5$. Decision: $t=(0.435-0.5)/0.035=-1.86$; $\lvert t\rvert<1.96$, fail to reject at 5%. Meaning: equal prices are consistent with an even playing field.
</details>

**(b) Numbers changed.** Same question in a probit: intercept $-0.50$, SE 0.25. (F2025 III.A.7)

<details><summary>Answer</summary>

Null: $\beta_0=0$ (because $\Phi(0)=0.5$). Decision: $z=-2.00$, $p=0.046$, reject at 5%. Meaning: Target is less likely than Walmart to lead at equal prices. Note the LPM and probit reach different 5% conclusions on similar data.
</details>

**(c) Reworded.** "Among 2,000 adults, 700 own a home. A model predicts ownership for 900 people, 500 of whom do own." Percent correctly predicted? Why is it a weak model-choice tool? (F2024 III.B.9)

<details><summary>Answer</summary>

Correct 1s: 500. Correct 0s: $1{,}300-(900-500)=900$. PCP $=(500+900)/2{,}000=70\%$. Weak because predicting 0 for everyone already scores 65% here.
</details>

**Real exam questions:** F2025 III.A.1–3 (LPM interpretation, $\beta_0=0.5$ test, WLS index), F2025 III.A.6–7 (APE/PEA formula, probit intercept test), F2024 III.B.1–10 (LPM with a quadratic in log income, White test, LPM WLS steps, logit PEA, PCP), F2024 II.4 (probit needs no weights).

---

[← Binary regressors](07-binary-regressors-and-model-selection.md) · [Map](../README.md) · [Next: Heteroskedasticity →](09-heteroskedasticity.md)
