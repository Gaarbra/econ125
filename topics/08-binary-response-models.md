# 08 · Binary Outcomes: LPM, Probit & Logit

> Lectures 17–18 · Wooldridge Ch. 7.5, 17.1 · [Back to the map](../README.md)

When $y\in\{0,1\}$, a regression models $P(y=1\mid\mathbf x)$.

![Binary curves](../assets/08_binary_curves.png)

---

## Linear probability model (LPM)

$$P(y=1\mid\mathbf x)=\beta_0+\beta_1x_1+\cdots+\beta_kx_k$$

- $\beta_j$ = change in the probability (in **percentage points**) from a one-unit increase in $x_j$.
- **Always heteroskedastic:** $\operatorname{Var}(y\mid\mathbf x)=p(\mathbf x)[1-p(\mathbf x)]$. Always use robust SEs.
- Pros: easy, coefficients are marginal effects. Cons: predictions can leave [0, 1]; effects are constant.

### Efficient LPM with weighted least squares

1. Estimate the LPM, get $\hat y$.
2. Censor $\hat y$ to [0.01, 0.99].
3. $\hat h=\hat y(1-\hat y)$.
4. Divide every term, including the intercept, by $\sqrt{\hat h}$; run OLS with no constant.

Background on WLS in [topic 09](09-heteroskedasticity.md#weighted-least-squares).

## Probit and logit

$$P(y=1\mid\mathbf x)=G(\beta_0+\beta_1x_1+\cdots)=G(\mathbf x\boldsymbol\beta)$$

| | $G(z)$ | $g(z)=G'(z)$ | $g(0)$ |
|---|---|---|---|
| Probit | $\Phi(z)$ | $\phi(z)$ | 0.399 |
| Logit | $\dfrac{e^z}{1+e^z}$ | $p(1-p)$ | 0.25 |

- Latent-variable view: $y^*=\mathbf x\boldsymbol\beta+u$, and $y=1$ if $y^*>0$.
- The **sign** of $\beta_j$ gives the direction of the effect; its size is **not** a marginal effect.
- $G(0)=0.5$, so "equal chance when $x=0$" means $H_0:\beta_0=0$ (not 0.5 as in the LPM).

## Partial effects: PEA and APE

$$\frac{\partial P(y=1\mid\mathbf x)}{\partial x_j}=g(\mathbf x\boldsymbol\beta)\,\beta_j$$

$$PEA_j=g(\bar{\mathbf x}\hat{\boldsymbol\beta})\,\hat\beta_j \qquad APE_j=\frac1n\sum_i g(\mathbf x_i\hat{\boldsymbol\beta})\,\hat\beta_j$$

- With a quadratic index $\beta_1x+\beta_2x^2$, replace $\hat\beta_j$ with $\hat\beta_1+2\hat\beta_2x$.
- Dummy or discrete change: $G(\eta_1)-G(\eta_0)$, not $g\cdot\beta$.
- PEA/APE are usually close to the LPM coefficient. Rough scaling: logit $\beta$ ≈ 4 × LPM, probit $\beta$ ≈ 2.5 × LPM.

## Maximum likelihood

$$\log\mathcal L(\boldsymbol\beta)=\sum_i\Big[y_i\log G(\mathbf x_i\boldsymbol\beta)+(1-y_i)\log\big(1-G(\mathbf x_i\boldsymbol\beta)\big)\Big]$$

MLE is consistent, asymptotically normal and **asymptotically efficient**, so no weighting is needed. It can be biased in small samples.

## Testing and fit

- Single coefficient: z-statistic with normal critical values.
- Several restrictions: $LR=2(\log\mathcal L_{ur}-\log\mathcal L_r)\sim\chi^2_q$. Stata's "LR chi2(k)" tests all slopes = 0.
- Pseudo-$R^2=1-\log\mathcal L_{ur}/\log\mathcal L_0$.
- **Percent correctly predicted:** predict 1 if $\hat p\ge0.5$, then (correct 1s + correct 0s)/n.

---

## Worked examples

**1. Probability vs index (Class Exercise 24).** Interview probability for uncertified applicants:

- LPM $\hat p=0.10+0.04\,exper$: from 4 to 8 years, 0.26 → 0.42, **+16 pp**.
- Probit index $-2+0.25\,exper$: $\Phi(0)-\Phi(-1)\approx0.500-0.159=$ **+34.1 pp**.

![LPM vs probit example](../assets/08_lpm_vs_probit_example.png)

The 0.25 moves the *index* per year, not the probability. With a certification dummy (0.04) and interaction 0.02·$exper$, the certified gap is $0.04+0.02\,exper$: 12 pp at 4 years and 24 pp at 10.

**2. Which SEs to trust (Class Exercise 24).** A joint test has p = 0.03 with classical SEs and p = 0.08 with robust SEs. The LPM is heteroskedastic, so trust the robust result: fail to reject at 5%.

**3. WLS weights (Class Exercise 24).** Fitted probabilities 0.2 and 0.5 give $h=0.16$ and $0.25$, so weights $1/h=6.25$ and 4. The first observation is less noisy, so it counts more.

**4. Equal market leadership at equal prices (Gillen practice final).** Probit intercept −0.50 (SE 0.25): $z=-2$, p = 0.046, reject at 5%. In the LPM version the test is $H_0:\beta_0=0.5$: $t=(0.435-0.5)/0.035$.

**5. Women's labor force participation (Wooldridge Ex. 7.12).** In the LPM, each young child (under 6) lowers the participation probability by about 26 percentage points, holding other factors fixed. Extrapolating linearly eventually predicts negative probabilities, which probit/logit avoid.

---

## Practice

<details><summary>A logit coefficient is 0.4 and the predicted probability is 0.75. What is the marginal effect?</summary>

$g=p(1-p)=0.75\times0.25=0.1875$, so the effect is $0.1875\times0.4=0.075$, i.e. 7.5 percentage points.
</details>

<details><summary>True or false: probit needs weighted estimation to be efficient.</summary>

False. MLE is already asymptotically efficient.
</details>

---

[← Binary regressors](07-binary-regressors-and-model-selection.md) · [Map](../README.md) · [Next: Heteroskedasticity →](09-heteroskedasticity.md)
