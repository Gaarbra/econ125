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

---

[← Binary regressors](07-binary-regressors-and-model-selection.md) · [Map](../README.md) · [Next: Heteroskedasticity →](09-heteroskedasticity.md)
