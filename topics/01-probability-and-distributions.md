# 01 · Probability, Distributions & Sampling

> Lectures 1–4 · Wooldridge Appendices B–C · [Back to the map](../README.md)

**How these pages work.** Each idea is built in small steps from something you already accept.
1. Read the **Start from** line. If you don't accept it, stop and go back a page.
2. Answer the **Predict** prompt *before* opening **Resolve**. Commit to a number with its direction and units.
3. Do the **Check**. It changes the case on purpose, so repeating the last answer won't work.
4. If you miss the check, open **Diagnose**. It names the wrong model you are probably using and re-teaches in smaller steps. Don't move on until the check works.

**Source check** boxes flag places where a textbook, slide or answer key may be wrong or use a different convention.

```mermaid
flowchart LR
  RV[Random variable] --> E[Expectation E X]
  RV --> V[Variance and covariance]
  E --> CE[Conditional expectation E Y given X]
  CE --> LIE[Law of iterated expectations]
  V --> SD[Sampling distribution of x-bar]
  SD --> LLN[Law of large numbers]
  SD --> CLT[Central limit theorem]
  CLT --> INF[Inference: t, CI, tests]
```

---

## Expectation and its rules

**Start from:** an average is a sum divided by a count. If outcomes repeat, you can group them: the average of 10, 10, 10, 20 is $0.75(10)+0.25(20)=12.5$.

### Step 1: expectation is a weighted average

**Move.** A random variable is a list of possible outcomes with probabilities. "Average outcome in the long run" is the same grouped average, with probabilities as the weights:

$$E[X]=\sum_x x\,P(X=x)$$

> **Predict.** A lottery ticket pays 100 dollars with probability 0.02 and 0 otherwise. Name the quantity first, then give its value and units.

<details><summary>Resolve</summary>

Quantity: the expected payout per ticket. $E[X]=0.02(100)+0.98(0)=2$ **dollars per ticket**.

If you said "0, because you usually win nothing," you gave the most likely outcome (the mode), not the expected value. The expected value is the long-run average over many tickets, and it doesn't have to be a possible outcome.
</details>

> **Check (changed case).** Same ticket, but every payout is doubled and then a 1-dollar fee is subtracted. What is the expected net payout? Do it without recomputing from the probabilities.

<details><summary>Answer and diagnose</summary>

New payout $Y=2X-1$. Doubling every outcome doubles the average; subtracting 1 from every outcome subtracts 1 from the average. $E[Y]=2(2)-1=3$ **dollars per ticket**.

**If you recomputed from scratch and got 3:** right number, but you missed the shortcut, which is the whole point of the next step.
**If you got 4 or 1:** you applied only one of the two operations.
</details>

### Step 2: the linearity rules

**Move.** The check just showed that scaling and shifting pass straight through an average. Writing that down gives the rules:

$$E[aX+b]=aE[X]+b \qquad E[X+Y]=E[X]+E[Y]$$

The second rule holds because the average of a sum is the sum of the averages, whether or not $X$ and $Y$ are related.

> **Predict.** Does $E[XY]=E[X]E[Y]$ always hold? Yes or no, and give one case that decides it.

<details><summary>Resolve</summary>

**No.** Let $X$ be $+1$ or $-1$ with equal probability and $Y=X$. Then $E[X]E[Y]=0\cdot0=0$, but $XY=X^2=1$ always, so $E[XY]=1$.

Products don't pass through averages, because when $X$ and $Y$ move together, large values multiply large values. The gap is exactly the covariance: $E[XY]=E[X]E[Y]+\mathrm{Cov}(X,Y)$. So the product rule holds only when the covariance is zero.
</details>

> **Check (changed case).** $X$ is $+1$ or $-1$ with equal probability, and $Y=-X$. Find $E[XY]$ and say what sign that implies for the covariance.

<details><summary>Answer and diagnose</summary>

$XY=-X^2=-1$ always, so $E[XY]=-1$. Since $E[X]E[Y]=0$, $\mathrm{Cov}=-1$, which is **negative**: they move in opposite directions.

**If you said 0:** you are still treating $E[XY]$ as $E[X]E[Y]$. Compute $XY$ outcome by outcome first, then average.
</details>

---

## Variance, covariance, correlation

**Start from:** expectation is linear (previous section).

### Step 1: measuring spread

**Move.** We want a single number for "how far from the center $\mu$ outcomes typically land." Signed distances $X-\mu$ average to zero (linearity), so square them first, which makes them non-negative and penalizes big misses more:

$$\mathrm{Var}(X)=E[(X-\mu)^2]$$

Expand the square and apply linearity: $E[X^2-2\mu X+\mu^2]=E[X^2]-2\mu^2+\mu^2$, so

$$\mathrm{Var}(X)=E[X^2]-\mu^2$$

> **Predict.** $X$ is a wage in dollars per hour with variance 16. What are the units of the variance, and what is the standard deviation with its units?

<details><summary>Resolve</summary>

The variance is in **squared dollars per hour squared** (dollars²/hour²), which has no intuitive meaning. That's why we take the square root: $\sigma=4$ **dollars per hour**, back in the units of $X$.

If you said the variance is 16 dollars per hour, you forgot that squaring the deviations squares the units too.
</details>

### Step 2: variance of a scaled variable

> **Predict.** Wages are converted from dollars to cents ($Y=100X$). By what factor does the variance change? By what factor does the SD change?

<details><summary>Resolve</summary>

Every deviation from the mean is multiplied by 100, so every squared deviation is multiplied by $100^2$. **Variance × 10,000; SD × 100.** In general $\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)$, and the $+b$ disappears because shifting everything doesn't change spread.

If you said "variance × 100": you scaled the deviation but not its square.
</details>

### Step 3: variance of a sum needs covariance

**Move.** Expand $\mathrm{Var}(aX+bY)=E[(a(X-\mu_X)+b(Y-\mu_Y))^2]$. The square produces two squared terms and one cross term, and the cross term is a new quantity, the covariance $\mathrm{Cov}(X,Y)=E[(X-\mu_X)(Y-\mu_Y)]$:

$$\mathrm{Var}(aX+bY)=a^2\mathrm{Var}X+b^2\mathrm{Var}Y+2ab\,\mathrm{Cov}(X,Y)$$

$$\mathrm{Cov}(X,Y)=E[XY]-E[X]E[Y] \qquad \mathrm{Corr}(X,Y)=\frac{\mathrm{Cov}(X,Y)}{\sigma_X\sigma_Y}\in[-1,1]$$

Correlation divides out the units, so it's comparable across problems.

> **Predict.** $\mathrm{Var}X=4$, $\mathrm{Var}Y=9$, $\mathrm{Cov}(X,Y)=-2$. Will $\mathrm{Var}(2X-Y)$ be larger or smaller than $4(4)+9=25$? Decide the direction before computing.

<details><summary>Resolve</summary>

**Larger.** The cross term is $2ab\,\mathrm{Cov}=2(2)(-1)(-2)=+8$, so $\mathrm{Var}=16+9+8=33$.

The intuition: $X$ and $Y$ move in opposite directions, and you are *subtracting* $Y$, so the two parts of $2X-Y$ move in the same direction and reinforce each other. If you said smaller, you saw "negative covariance" and stopped, without multiplying through the sign of $b$.
</details>

> **Check (changed case).** Same numbers, but find $\mathrm{Var}(X+Y)$. Direction relative to $4+9$ first, then the value.

<details><summary>Answer and diagnose</summary>

Smaller: $4+9+2(1)(1)(-2)=9$. Now the parts move in opposite directions and partly cancel.

**If you got 17 or 33:** you are fixing the cross term's sign by habit instead of computing $2ab\,\mathrm{Cov}$. Write $a$, $b$ and $\mathrm{Cov}$ out separately every time, then multiply.
</details>

### Step 4: zero correlation is not independence

> **Predict.** $X\sim N(0,1)$ and $Y=X^2$. $Y$ is completely determined by $X$. What is $\mathrm{Corr}(X,Y)$?

<details><summary>Resolve</summary>

**Zero.** $\mathrm{Cov}(X,X^2)=E[X^3]-E[X]E[X^2]=0-0=0$, because a symmetric distribution has $E[X^3]=0$. Correlation measures only the *linear* part of a relationship, and a U-shape has no linear part.

So independence implies zero covariance, but the reverse is false. This matters later: a regressor can have zero correlation with the error and still be related to it non-linearly.
</details>

---

## Conditional expectation

**Start from:** expectation is a weighted average.

### Step 1: averages within groups

**Move.** Prediction usually uses information. If you know someone's education, you average wages only among people with that education. That average is $E[Y\mid X=x]$, and as a function of $x$ it is $E[Y\mid X]$. Regression is an attempt to estimate this function.

### Step 2: the law of iterated expectations

> **Predict.** The average wage is 30 dollars per hour for college graduates (40% of workers) and 20 dollars per hour for everyone else. What is the overall average wage? Is it closer to 30 or to 20, and why?

<details><summary>Resolve</summary>

Quantity: the unconditional mean $E[\text{wage}]$. $0.4(30)+0.6(20)=24$ **dollars per hour**, closer to 20 because more workers are in that group.

This is the law of iterated expectations: $E[Y]=E\big[E[Y\mid X]\big]$. The overall mean is the share-weighted average of the group means. If you said 25, you averaged the two group means without weighting by group size.
</details>

> **Check (changed case).** The overall average is 26 dollars per hour, the group means are still 30 and 20, and you don't know the share of graduates. Find the share.

<details><summary>Answer and diagnose</summary>

$30p+20(1-p)=26\Rightarrow 10p=6\Rightarrow p=0.6$. **60% are graduates.**

**If you couldn't set it up:** you are memorizing the formula as a recipe instead of reading it as "the overall mean is a weighted average." Write the weighted average with an unknown weight $p$, then solve.
</details>

### Step 3: why this matters for regression

**Move.** Apply the law to the regression error $u$ under the assumption $E[u\mid x]=0$ ("the error averages to zero in every $x$ group").

> **Predict.** If $E[u\mid x]=0$ for every $x$, what are $E[u]$ and $\mathrm{Cov}(x,u)$?

<details><summary>Resolve</summary>

Both are **zero**.
- $E[u]=E\big[E[u\mid x]\big]=E[0]=0$.
- $E[xu]=E\big[x\,E[u\mid x]\big]=E[x\cdot0]=0$, so $\mathrm{Cov}(x,u)=E[xu]-E[x]E[u]=0$.

That's why the zero-conditional-mean assumption (MLR.4) delivers unbiased OLS: it rules out any relationship between $x$ and what's left out. The reverse doesn't hold (zero covariance doesn't imply $E[u\mid x]=0$), by the same logic as $Y=X^2$ above.
</details>

---

## The distributions you need

**Start from:** the standard normal $N(0,1)$, and the fact that a sum of independent normals is normal.

Every test distribution in the course is built from standard normals by one motivated move:

| Distribution | Built from | Why you would build it | Used for |
|---|---|---|---|
| Normal $N(\mu,\sigma^2)$ | (baseline) | errors under MLR.6 | large-sample approximations |
| Chi-square $\chi^2_q$ | sum of $q$ squared $N(0,1)$ | to add up several squared, standardized distances | LM and LR tests |
| $t_{df}$ | $Z/\sqrt{\chi^2_{df}/df}$ | to standardize when $\sigma$ is *estimated* instead of known | single-coefficient tests and CIs |
| $F_{q,df}$ | $(\chi^2_q/q)/(\chi^2_{df}/df)$ | to compare two averaged squared quantities | joint tests of several restrictions |

![t and chi-square distributions](../assets/01_distributions.png)

> **Predict.** Compare the 97.5% quantile of $t_{10}$ with that of $N(0,1)$, which is 1.96. Bigger or smaller, and why?

<details><summary>Resolve</summary>

**Bigger** (2.228). The $t$ divides by an *estimated* SD, which adds extra randomness and gives fatter tails. You have to go further out to leave 2.5% in each tail. As $df\to\infty$ the estimate becomes exact and $t\to N(0,1)$.
</details>

> **Check (changed case).** A one-restriction $F$ statistic is $F_{1,50}=6.25$. What is the equivalent $t$ statistic, and is it significant at 5% (critical $t\approx2.01$)?

<details><summary>Answer and diagnose</summary>

$F_{1,df}=t_{df}^2$, so $|t|=\sqrt{6.25}=2.5>2.01$: **significant**. The sign of $t$ can't be recovered from $F$.

**If you compared 6.25 with 2.01:** you are mixing scales. An $F$ with one restriction is a squared $t$.
</details>

The other link to know: $q\cdot F_{q,df}\to\chi^2_q$ as $df\to\infty$.

---

## Sampling: estimators are random variables

**Start from:** $\mathrm{Var}(aX+bY)$ from above, with zero covariance for independent draws.

### Step 1: the variance of a sample mean

**Move.** $\bar x=\frac1n(x_1+\dots+x_n)$ is a linear combination of $n$ independent draws, each with variance $\sigma^2$. Apply the variance rule with $a=\frac1n$ for each term and no covariances:

$$\mathrm{Var}(\bar x)=n\cdot\frac{1}{n^2}\sigma^2=\frac{\sigma^2}{n} \qquad E[\bar x]=\mu \qquad se(\bar x)=\frac{s}{\sqrt n}$$

> **Predict.** A survey of 100 people gives $se(\bar x)=3$ dollars. How many people do you need for $se=1.5$ dollars? State the factor before the number.

<details><summary>Resolve</summary>

The SE scales with $1/\sqrt n$. Halving it needs $\sqrt n$ doubled, so **$n$ × 4: 400 people.**

If you said 200, you assumed the SE scales with $1/n$. That's the *variance*.
</details>

> **Check (changed case).** Starting from $n=100$ and $se=3$, you can afford 900 people. What SE will you get?

<details><summary>Answer and diagnose</summary>

$n$ × 9, so $\sqrt n$ × 3, so $se=3/3=1$ **dollar**.

**If you said 1/3:** you divided by the factor on $n$ instead of its square root.
</details>

### Step 2: why divide by n − 1

> **Predict.** If you estimate the variance with $\frac1n\sum(x_i-\bar x)^2$, will it be too big or too small on average?

<details><summary>Resolve</summary>

**Too small.** $\bar x$ is chosen from the same data to sit as close to the points as possible, so deviations from $\bar x$ are smaller than deviations from the true $\mu$. One degree of freedom has been used up estimating $\bar x$. Dividing by $n-1$ corrects this exactly: $s^2=\frac{1}{n-1}\sum(x_i-\bar x)^2$ is unbiased. Its square root $s$ is still slightly biased but consistent. The same logic gives $n-k-1$ in regression.
</details>

### Estimator properties

| Property | Meaning | Question it answers |
|---|---|---|
| **Unbiased** | $E[\hat\theta]=\theta$ for any sample size | Is it centered on the truth? |
| **Efficient** | smallest variance among a class of estimators | Is it the tightest? |
| **Consistent** | $\hat\theta\to\theta$ as $n\to\infty$ ($\mathrm{plim}\hat\theta=\theta$) | Does it get there with enough data? |

> **Check.** IV, FGLS and MLE are usually biased in finite samples. Why are we still willing to use them?

<details><summary>Answer and diagnose</summary>

They are **consistent**: the bias shrinks to zero as $n$ grows. With large samples, consistency is what matters.

**If you said "they're unbiased":** you are treating "consistent" and "unbiased" as the same property. Unbiased is about the average at a fixed $n$; consistent is about the limit as $n$ grows.
</details>

---

## Law of large numbers and the CLT

**Start from:** $E[\bar x]=\mu$ and $\mathrm{Var}(\bar x)=\sigma^2/n$.

### Step 1: LLN

**Move.** A variance that goes to zero means the distribution collapses onto its mean. So $\bar x\to\mu$ as $n$ grows. That's the law of large numbers.

### Step 2: CLT

**Move.** If the spread shrinks like $\sigma/\sqrt n$, zoom in by exactly that factor and look at the shape that remains:

$$\frac{\bar x-\mu}{\sigma/\sqrt n}\to N(0,1)\quad\text{whatever the shape of the original distribution.}$$

![CLT simulation](../assets/01_clt.png)

> **Predict.** Individual incomes are heavily right-skewed. In samples of 500, is the distribution of the *sample mean* skewed or approximately normal?

<details><summary>Resolve</summary>

**Approximately normal.** The CLT is about the average, not the individual draws. That's why $t$- and $F$-tests stay approximately valid when regression errors aren't normal ([topic 05](05-multiple-regression-inference.md#asymptotics)).

If you said skewed, you applied the shape of the data to the shape of the estimator.
</details>

> **Check (changed case).** Same skewed incomes, but samples of size 5. Can you rely on the CLT for a $t$-test?

<details><summary>Answer and diagnose</summary>

**No.** The CLT is a limit. With $n=5$ the skew of the data still shows in $\bar x$, so exact $t$ inference requires normal data (MLR.6), which incomes are not.

**If you said yes:** you are treating the CLT as true at any $n$. It describes what happens as $n$ grows.
</details>

---

## How this connects

- The variance rule here is the root of every SE in the course: [chain 2](14-connecting-the-dots.md#chain-2-one-variance-rule-six-standard-errors).
- The law of iterated expectations (overall mean = share-weighted group means) is what a dummy regression exploits: [chain 1](14-connecting-the-dots.md#chain-1-from-an-average-to-difference-in-differences).
- The CLT is why $t$, $F$ and LM tests work with non-normal errors: [chain 3](14-connecting-the-dots.md#chain-3-t-f-chow-lr-lm-df-one-testing-idea).

---

## When you see this

| Trigger in the question | What it means | What to do | Common miss |
|---|---|---|---|
| "Var(2X − Y)" | variance of a combination | $a^2\mathrm{Var}X+b^2\mathrm{Var}Y+2ab\,\mathrm{Cov}$ | dropping $ab$ or its sign |
| "SE of 4 × the coefficient" | scaled estimate | SE × 4 (variance × 16) | multiplying the SE by 16 |
| "average across groups" | law of iterated expectations | weight group means by group shares | an unweighted average |
| "correlation is zero, so independent?" | only linear | not necessarily ($Y=X^2$) | yes |
| "non-normal residuals, which critical values?" | CLT | still use $t$ (a finite-sample refinement) | switching to normal |
| "quadruple the sample" | SE $\propto1/\sqrt n$ | SE halves | SE quarters |
| "biased but consistent" | the bias vanishes as $n$ grows | acceptable in large samples (IV, FGLS, MLE) | treating it as unbiased |

---

## Worked examples

**1. Variance of a portfolio (Wooldridge App. B style).** $X$ and $Y$ have variances 4 and 9 and covariance −2. Find $\mathrm{Var}(2X-Y)$.

> **Predict** the sign of the cross term before reading on.

<details><summary>Solution</summary>

$a=2$, $b=-1$: $2ab\,\mathrm{Cov}=2(2)(-1)(-2)=+8$.

$$4(4)+1(9)+8=33$$
</details>

**2. Standard error and sample size (Gillen, Lecture 4).** A survey of 100 people gives $se(\bar x)=3$. How many people are needed for $se=1.5$?

<details><summary>Solution</summary>

Halving the SE needs 4× the data: **400 people**.
</details>

> **Source check.** Sources disagree on the divisor for the sample variance. Wooldridge and Stata's `summarize` use $n-1$. Maximum likelihood formulas and numpy's default `np.var` use $n$. If a key's answer is off by a factor of $n/(n-1)$, this is why. In small samples, check which one the question wants.

---

## Practice

<details><summary>If Corr(X, Y) = 0, are X and Y independent?</summary>

Not necessarily. Zero correlation only rules out a *linear* relationship. $Y=X^2$ with $X\sim N(0,1)$ has zero correlation but is completely determined by $X$.
</details>

<details><summary>Why does E[u | x] = 0 imply Cov(x, u) = 0?</summary>

By iterated expectations, $E[xu]=E\big[x\,E[u\mid x]\big]=E[x\cdot0]=0$, and $E[u]=0$, so $\mathrm{Cov}(x,u)=E[xu]-E[x]E[u]=0$.
</details>

<details><summary>Wages measured in thousands of dollars have SD 2. What is the SD in dollars, and the variance in dollars squared?</summary>

SD: $2\times1000=2000$ dollars. Variance: $2000^2=4{,}000{,}000$ dollars squared.
</details>

### Three levels

**(a) Same as lecture.** $\mathrm{Var}X=4$, $\mathrm{Var}Y=9$, $\mathrm{Cov}=-2$. Find $\mathrm{Var}(2X-Y)$.

<details><summary>Answer</summary>

$16+9+2(2)(-1)(-2)=33$.
</details>

**(b) Numbers changed.** $\mathrm{Var}X=1$, $\mathrm{Var}Y=4$, $\mathrm{Cov}=1.5$. Find $\mathrm{Var}(X-2Y)$.

<details><summary>Answer</summary>

$1+4(4)+2(1)(-2)(1.5)=1+16-6=11$.
</details>

**(c) Reworded.** "A wage regression gives an education coefficient of 0.08 with SE 0.01. What is the SE of the predicted effect of 4 more years?" (F2025 II.6.b)

<details><summary>Answer</summary>

That's $\mathrm{Var}(4\hat\beta)=16\,\mathrm{Var}(\hat\beta)$, so SE $=4\times0.01=0.04$.
</details>

**Real exam questions:** F2025 II.5 (CLT and $t$ vs normal critical values), F2025 II.6.b (SE of a scaled coefficient), F2023 II.1.a (consistency of residuals uses plim rules).

---

[← Map](../README.md) · [Next: Statistical inference →](02-statistical-inference.md)
