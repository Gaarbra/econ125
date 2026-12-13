"""Generate every figure used in the topic pages.

Run from the repo root:  python scripts/make_figures.py
Outputs PNGs into assets/. Simulations use fixed seeds so figures are reproducible.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

BLUE, RED, GRAY, GREEN, ORANGE = "#2b6cb0", "#c53030", "#718096", "#2f855a", "#dd6b20"
plt.rcParams.update({
    "figure.dpi": 120, "savefig.dpi": 120, "font.size": 10,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.titleweight": "bold", "axes.titlesize": 11,
})


def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / name, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", name)


rng = np.random.default_rng(125)

# ---------------------------------------------------------------- 01 probability
fig, axes = plt.subplots(1, 2, figsize=(9, 3.2))
x = np.linspace(-4, 4, 400)
ax = axes[0]
ax.plot(x, stats.norm.pdf(x), color=BLUE, lw=2, label="N(0,1)")
ax.plot(x, stats.t.pdf(x, 3), color=RED, lw=1.5, ls="--", label="t, df=3")
ax.plot(x, stats.t.pdf(x, 10), color=ORANGE, lw=1.5, ls=":", label="t, df=10")
ax.set_title("t has fatter tails, approaches N(0,1)")
ax.legend(frameon=False)
ax = axes[1]
for k, c in [(1, BLUE), (3, RED), (6, GREEN)]:
    xx = np.linspace(0.01, 15, 400)
    ax.plot(xx, stats.chi2.pdf(xx, k), color=c, lw=1.8, label=f"chi-square, df={k}")
ax.set_ylim(0, 0.5)
ax.set_title("Chi-square (sum of squared normals)")
ax.legend(frameon=False)
save(fig, "01_distributions.png")

# CLT: means of skewed (exponential) draws
fig, axes = plt.subplots(1, 3, figsize=(9.5, 2.8), sharey=False)
for ax, n in zip(axes, [1, 5, 50]):
    means = rng.exponential(1, size=(20000, n)).mean(axis=1)
    ax.hist(means, bins=60, density=True, color=BLUE, alpha=0.75)
    grid = np.linspace(means.min(), means.max(), 200)
    ax.plot(grid, stats.norm.pdf(grid, 1, 1 / np.sqrt(n)), color=RED, lw=1.5)
    ax.set_title(f"mean of n={n} skewed draws")
    ax.set_yticks([])
fig.suptitle("Central Limit Theorem: sample means become normal (red = normal approx.)", y=1.04, fontsize=10)
save(fig, "01_clt.png")

# ---------------------------------------------------------------- 02 inference
fig, ax = plt.subplots(figsize=(8, 3))
x = np.linspace(-4, 4, 400)
ax.plot(x, stats.norm.pdf(x), color="black", lw=1.5)
c = 1.96
ax.fill_between(x, stats.norm.pdf(x), where=np.abs(x) >= c, color=RED, alpha=0.5, label="rejection region (5% two-sided)")
t_obs = 1.75
ax.axvline(t_obs, color=BLUE, lw=2)
ax.fill_between(x, stats.norm.pdf(x), where=np.abs(x) >= t_obs, color=BLUE, alpha=0.18, label="p-value area for |t| = 1.75")
ax.text(t_obs + 0.05, 0.33, "t = 1.75", color=BLUE)
ax.text(2.05, 0.06, "c = 1.96", color=RED)
ax.set_title("Two-sided test: reject if |t| > c; p = 2[1 - F(|t|)] = 0.08 here")
ax.legend(frameon=False, loc="upper left", fontsize=8.5)
ax.set_yticks([])
save(fig, "02_two_sided_test.png")

# CI coverage simulation
fig, ax = plt.subplots(figsize=(8, 3.6))
mu, sigma, n = 5, 2, 30
miss = 0
for i in range(40):
    s = rng.normal(mu, sigma, n)
    m, se = s.mean(), s.std(ddof=1) / np.sqrt(n)
    lo, hi = m - 2.045 * se, m + 2.045 * se
    hit = lo <= mu <= hi
    miss += not hit
    ax.plot([i, i], [lo, hi], color=BLUE if hit else RED, lw=2)
    ax.plot(i, m, "o", color="black", ms=2.5)
ax.axhline(mu, color="black", ls="--", lw=1)
ax.set_title(f"40 samples, 95% CIs: about 95% contain the true mean (red = miss, {miss} here)")
ax.set_xlabel("sample")
save(fig, "02_ci_coverage.png")

# ---------------------------------------------------------------- 03 simple regression
fig, ax = plt.subplots(figsize=(6.5, 4))
x = rng.uniform(8, 18, 40)
y = -1 + 0.6 * x + rng.normal(0, 1.4, 40)
b1, b0 = np.polyfit(x, y, 1)
grid = np.linspace(7.5, 18.5, 2)
for xi, yi in zip(x, y):
    ax.plot([xi, xi], [yi, b0 + b1 * xi], color=GRAY, lw=0.8)
ax.scatter(x, y, color=BLUE, s=18, zorder=3)
ax.plot(grid, b0 + b1 * grid, color=RED, lw=2, label=f"OLS line: y-hat = {b0:.2f} + {b1:.2f}x")
ax.plot(x.mean(), y.mean(), "s", color="black", ms=7, label="(x-bar, y-bar) is on the line")
ax.set_xlabel("x (e.g. years of education)")
ax.set_ylabel("y")
ax.set_title("OLS minimizes the sum of squared residuals (gray)")
ax.legend(frameon=False, fontsize=8.5)
save(fig, "03_ols_fit.png")

# R-squared decomposition
fig, axes = plt.subplots(1, 2, figsize=(9, 3.2), sharey=True)
for ax, noise, ttl in [(axes[0], 0.6, "High R²"), (axes[1], 3.0, "Low R²")]:
    xx = rng.uniform(0, 10, 60)
    yy = 2 + 0.8 * xx + rng.normal(0, noise, 60)
    bb1, bb0 = np.polyfit(xx, yy, 1)
    r2 = np.corrcoef(yy, bb0 + bb1 * xx)[0, 1] ** 2
    ax.scatter(xx, yy, s=12, color=BLUE)
    ax.plot([0, 10], [bb0, bb0 + 10 * bb1], color=RED, lw=2)
    ax.set_title(f"{ttl} = {r2:.2f} (same true slope 0.8)")
fig.suptitle("Low R² does not mean a biased slope; it means more unexplained noise", y=1.03, fontsize=10)
save(fig, "03_r_squared.png")

# ---------------------------------------------------------------- 04 multiple regression
# Partialling out: e1 is x1 purged of x2
n = 300
x2 = rng.normal(0, 1, n)
x1 = 0.8 * x2 + rng.normal(0, 0.6, n)
y = 1 + 1.0 * x1 + 2.0 * x2 + rng.normal(0, 1, n)
d1, d0 = np.polyfit(x2, x1, 1)
e1 = x1 - (d0 + d1 * x2)
a1, a0 = np.polyfit(x2, y, 1)
v = y - (a0 + a1 * x2)
fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.2))
axes[0].scatter(x1, y, s=6, color=GRAY)
s_naive = np.polyfit(x1, y, 1)[0]
axes[0].plot(np.sort(x1), np.polyval(np.polyfit(x1, y, 1), np.sort(x1)), color=RED, lw=2)
axes[0].set_title(f"y on x1 alone: slope {s_naive:.2f} (biased)")
axes[1].scatter(x2, x1, s=6, color=GRAY)
axes[1].plot(np.sort(x2), d0 + d1 * np.sort(x2), color=ORANGE, lw=2)
axes[1].set_title("control reg: x1 on x2 → residual e1")
axes[2].scatter(e1, v, s=6, color=GRAY)
s_fwl = np.polyfit(e1, v, 1)[0]
axes[2].plot(np.sort(e1), np.polyval(np.polyfit(e1, v, 1), np.sort(e1)), color=GREEN, lw=2)
axes[2].set_title(f"v on e1: slope {s_fwl:.2f} (true 1.0)")
for ax, (xl, yl) in zip(axes, [("x1", "y"), ("x2", "x1"), ("e1 (x1 purged of x2)", "v (y purged of x2)")]):
    ax.set_xlabel(xl)
    ax.set_ylabel(yl)
save(fig, "04_partialling_out.png")

# Variance and VIF
fig, ax = plt.subplots(figsize=(6, 3.2))
r2 = np.linspace(0, 0.97, 200)
ax.plot(r2, 1 / (1 - r2), color=BLUE, lw=2)
ax.axhline(10, color=RED, ls="--", lw=1)
ax.text(0.02, 11, "VIF = 10 rule of thumb", color=RED, fontsize=8.5)
ax.set_xlabel("R²_j (how well other x's predict x_j)")
ax.set_ylabel("VIF_j = 1 / (1 - R²_j)")
ax.set_title("Multicollinearity inflates Var(β̂_j), it does not bias it")
save(fig, "04_vif.png")

# ---------------------------------------------------------------- 05 inference MLR: F distribution
fig, ax = plt.subplots(figsize=(7, 3))
xx = np.linspace(0, 6, 400)
dist = stats.f(3, 474)
ax.plot(xx, dist.pdf(xx), color="black", lw=1.5)
for q, col, lab in [(0.90, ORANGE, "10%"), (0.95, RED, "5%"), (0.99, "#742a2a", "1%")]:
    cv = dist.ppf(q)
    ax.axvline(cv, color=col, ls="--", lw=1)
    ax.text(cv + 0.04, 0.6 - 0.12 * ["10%", "5%", "1%"].index(lab), f"{lab} crit = {cv:.2f}", color=col, fontsize=8.5)
ax.fill_between(xx, dist.pdf(xx), where=xx >= 2.10, color=BLUE, alpha=0.3)
ax.axvline(2.10, color=BLUE, lw=2)
ax.text(2.12, 0.75, "F = 2.10", color=BLUE)
ax.set_title("F(3, 474): right-tailed test. F = 2.10 is significant at 10%, not 5%")
ax.set_yticks([])
save(fig, "05_f_test.png")

# ---------------------------------------------------------------- 06 functional form
fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.4))
ex = np.linspace(0, 45, 300)
w = 3.73 + 0.298 * ex - 0.0061 * ex ** 2
axes[0].plot(ex, w, color=BLUE, lw=2)
xs = 0.298 / (2 * 0.0061)
axes[0].axvline(xs, color=RED, ls="--")
axes[0].text(xs + 0.8, 4.0, f"turning point\nx* = {xs:.1f}", color=RED, fontsize=8.5)
axes[0].set_xlabel("experience (years)")
axes[0].set_ylabel("predicted wage")
axes[0].set_title("Quadratic: wage = 3.73 + .298 exper − .0061 exper²")
axes[1].plot(ex, 0.298 - 2 * 0.0061 * ex, color=GREEN, lw=2)
axes[1].axhline(0, color="black", lw=0.8)
axes[1].set_xlabel("experience (years)")
axes[1].set_ylabel("marginal effect")
axes[1].set_title("Slope = β1 + 2β2·exper (falls, then turns negative)")
save(fig, "06_quadratic.png")

fig, ax = plt.subplots(figsize=(6.5, 3.6))
z = np.linspace(0, 10, 50)
for zval, col in [(0, BLUE), (5, ORANGE), (10, RED)]:
    ax.plot(z, 1 + 0.5 * z + 0.2 * zval + 0.08 * z * zval, color=col, lw=2, label=f"z = {zval}: slope = 0.5 + 0.08·{zval}")
ax.set_xlabel("x")
ax.set_ylabel("predicted y")
ax.set_title("Interaction x·z: the effect of x depends on z")
ax.legend(frameon=False, fontsize=8.5)
save(fig, "06_interaction.png")

# ---------------------------------------------------------------- 07 dummies
fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.2), sharey=True)
ed = np.linspace(8, 20, 50)
specs = [
    ("Dummy only: intercept shift", (0.5, 0.08), (0.2, 0.08)),
    ("Dummy × x: slope shift only", (0.3, 0.09), (0.3, 0.06)),
    ("Both: different lines (Chow)", (0.5, 0.09), (0.1, 0.07)),
]
for ax, (ttl, m, f) in zip(axes, specs):
    ax.plot(ed, m[0] + m[1] * ed, color=BLUE, lw=2, label="base group (D=0)")
    ax.plot(ed, f[0] + f[1] * ed, color=RED, lw=2, label="D = 1")
    ax.set_title(ttl)
    ax.set_xlabel("educ")
axes[0].set_ylabel("log(wage)")
axes[0].legend(frameon=False, fontsize=8.5)
save(fig, "07_dummy_shifts.png")

# ---------------------------------------------------------------- 08 binary response
fig, ax = plt.subplots(figsize=(7, 3.8))
eta = np.linspace(-4, 4, 300)
ax.plot(eta, stats.norm.cdf(eta), color=BLUE, lw=2, label="Probit: Φ(η)")
ax.plot(eta, 1 / (1 + np.exp(-1.6 * eta)), color=RED, lw=2, ls="--", label="Logit: Λ(1.6η) (rescaled)")
ax.plot(eta, 0.5 + 0.2 * eta, color=GRAY, lw=1.5, label="LPM: straight line")
ax.axhspan(1, 1.4, color=RED, alpha=0.08)
ax.axhspan(-0.4, 0, color=RED, alpha=0.08)
ax.text(-3.9, 1.15, "LPM predicts impossible probabilities", color=RED, fontsize=8.5)
ax.axhline(0.5, color="black", lw=0.6, ls=":")
ax.axvline(0, color="black", lw=0.6, ls=":")
ax.text(0.1, 0.42, "G(0) = 0.5", fontsize=8.5)
ax.set_ylim(-0.3, 1.3)
ax.set_xlabel("index η = xβ")
ax.set_ylabel("P(y = 1)")
ax.set_title("Probit/logit keep probabilities in (0,1); slope is largest at η = 0")
ax.legend(frameon=False, fontsize=8.5, loc="lower right")
save(fig, "08_binary_curves.png")

fig, ax = plt.subplots(figsize=(6.5, 3.4))
exper = np.linspace(0, 12, 200)
ax.plot(exper, 0.10 + 0.04 * exper, color=GRAY, lw=2, label="LPM: .10 + .04·exper")
ax.plot(exper, stats.norm.cdf(-2 + 0.25 * exper), color=BLUE, lw=2, label="Probit: Φ(−2 + .25·exper)")
for e in (4, 8):
    ax.plot(e, stats.norm.cdf(-2 + 0.25 * e), "o", color=BLUE)
    ax.plot(e, 0.10 + 0.04 * e, "o", color=GRAY)
ax.annotate("probit: .159 → .500\n(+34 pp)", xy=(8, 0.5), xytext=(8.6, 0.25), fontsize=8.5, arrowprops=dict(arrowstyle="->", color=BLUE))
ax.annotate("LPM: .26 → .42 (+16 pp)", xy=(8, 0.42), xytext=(1.0, 0.55), fontsize=8.5, arrowprops=dict(arrowstyle="->", color=GRAY))
ax.set_xlabel("years of experience")
ax.set_ylabel("P(interview)")
ax.set_title("Same 4-year change, different effects (probit is nonlinear)")
ax.legend(frameon=False, fontsize=8.5, loc="upper left")
save(fig, "08_lpm_vs_probit_example.png")

# ---------------------------------------------------------------- 09 heteroskedasticity
fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.3), sharey=True)
xx = rng.uniform(0, 10, 250)
axes[0].scatter(xx, 2 + 0.5 * xx + rng.normal(0, 1, 250), s=6, color=BLUE)
axes[0].set_title("Homoskedastic: constant spread")
axes[1].scatter(xx, 2 + 0.5 * xx + rng.normal(0, 0.25 + 0.35 * xx, 250), s=6, color=RED)
axes[1].set_title("Heteroskedastic: spread grows with x")
for ax in axes:
    ax.set_xlabel("x (e.g. income)")
axes[0].set_ylabel("y (e.g. savings)")
save(fig, "09_hetero_scatter.png")

# Robust vs classical SE ratio intuition
fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.2), sharey=True)
xx = rng.normal(0, 1, 300)
axes[0].scatter(xx, rng.normal(0, 0.4 + 0.6 * np.abs(xx), 300), s=6, color=RED)
axes[0].set_title("Spread largest far from x̄ → robust SE > classical")
axes[1].scatter(xx, rng.normal(0, 1.2 / (1 + np.abs(xx) ** 2), 300), s=6, color=GREEN)
axes[1].set_title("Spread largest near x̄ → robust SE < classical")
for ax in axes:
    ax.set_xlabel("x")
axes[0].set_ylabel("residual û")
save(fig, "09_robust_vs_classical.png")

# ---------------------------------------------------------------- 10 IV
n = 3000
ability = rng.normal(0, 1, n)
z = rng.binomial(1, 0.5, n)
educ = 12 + 2.0 * z + 1.0 * ability + rng.normal(0, 1, n)
lw = 1 + 0.08 * educ + 0.15 * ability + rng.normal(0, 0.3, n)
ols = np.polyfit(educ, lw, 1)[0]
iv = (lw[z == 1].mean() - lw[z == 0].mean()) / (educ[z == 1].mean() - educ[z == 0].mean())
fig, ax = plt.subplots(figsize=(6.8, 3.6))
idx = rng.choice(n, 500, replace=False)
zz, ee, ll = z[idx], educ[idx], lw[idx]
ax.scatter(ee[zz == 0], ll[zz == 0], s=7, color=GRAY, alpha=0.6, label="z = 0")
ax.scatter(ee[zz == 1], ll[zz == 1], s=7, color=ORANGE, alpha=0.6, label="z = 1")
m0, m1 = (educ[z == 0].mean(), lw[z == 0].mean()), (educ[z == 1].mean(), lw[z == 1].mean())
ax.plot(*m0, "s", color="black", ms=9)
ax.plot(*m1, "s", color="black", ms=9)
ax.plot([m0[0], m1[0]], [m0[1], m1[1]], color=GREEN, lw=2.5, label=f"IV (Wald) slope = {iv:.3f}")
g = np.linspace(educ.min(), educ.max(), 2)
ax.plot(g, np.polyval(np.polyfit(educ, lw, 1), g), color=RED, lw=1.5, ls="--", label=f"OLS slope = {ols:.3f} (biased up)")
ax.set_xlabel("education")
ax.set_ylabel("log wage")
ax.set_title("IV uses only the variation in x caused by z (true slope 0.08)")
ax.legend(frameon=False, fontsize=8.5)
save(fig, "10_iv_wald.png")

# ---------------------------------------------------------------- 11 FDL impulse vs cumulative
fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.2), sharey=True)
deltas = np.array([2, 1, 0.5, 0, 0])
h = 2
per = np.arange(5)
axes[0].bar(per, h * deltas, color=BLUE)
axes[0].set_title("Temporary (one-period) shock: impulse response")
axes[1].bar(per, h * np.cumsum(deltas), color=RED)
axes[1].axhline(h * deltas.sum(), color="black", ls="--", lw=1)
axes[1].text(0.1, h * deltas.sum() + 0.2, f"LRP × h = {h * deltas.sum():.0f}", fontsize=8.5)
axes[1].set_title("Permanent shock: cumulative response")
for ax in axes:
    ax.set_xlabel("periods after shock")
    ax.set_xticks(per)
axes[0].set_ylabel("change in y")
fig.suptitle("FDL with δ = (2, 1, 0.5), shock h = 2", y=1.03, fontsize=10)
save(fig, "11_impulse_cumulative.png")

# Housing starts example
fig, ax = plt.subplots(figsize=(7, 3.2))
months = ["Dec", "Jan", "Feb", "Mar", "Apr"]
temp = [17.5, 19.5, 14.5, 17.5, 17.5]
perm = [17.5, 19.5, 16.5, 16.5, 16.5]
ax.plot(months, temp, "o-", color=BLUE, lw=2, label="rate 5 → 7 for one month")
ax.plot(months, perm, "s--", color=RED, lw=2, label="rate 5 → 7 permanently")
ax.axhline(17.5, color=GRAY, lw=0.8)
ax.set_ylabel("predicted housing starts")
ax.set_title("starts = 20 + 1.0·int − 1.5·int(t−1)")
ax.legend(frameon=False, fontsize=8.5)
save(fig, "11_housing_starts.png")

# ---------------------------------------------------------------- 12 time series
T = 200
e = rng.normal(0, 1, (3, T))
ar = np.zeros(T)
rw = np.zeros(T)
for t in range(1, T):
    ar[t] = 0.6 * ar[t - 1] + e[0, t]
    rw[t] = rw[t - 1] + e[1, t]
ma = e[2] + 0.7 * np.r_[0, e[2, :-1]]
fig, axes = plt.subplots(3, 1, figsize=(8.5, 5.4), sharex=True)
axes[0].plot(ma, color=GREEN, lw=1)
axes[0].set_title("MA(1): y = e + 0.7e(t−1)  (stationary, memory 1 period)")
axes[1].plot(ar, color=BLUE, lw=1)
axes[1].set_title("AR(1): y = 0.6y(t−1) + e  (stationary, shocks decay)")
axes[2].plot(rw, color=RED, lw=1)
axes[2].set_title("Random walk: y = y(t−1) + e  (unit root, wanders, shocks permanent)")
for ax in axes:
    ax.axhline(0, color="black", lw=0.5)
save(fig, "12_processes.png")

# Spurious regression: two independent random walks (seed chosen to show a typical high R²)
srng = np.random.default_rng(7)
best = None
for _ in range(200):
    a, b = np.cumsum(srng.normal(0, 1, T)), np.cumsum(srng.normal(0, 1, T))
    rr = np.corrcoef(a, b)[0, 1] ** 2
    if rr > 0.6:
        best = (a, b)
        break
y1, y2 = best
bb1, bb0 = np.polyfit(y2, y1, 1)
res = y1 - (bb0 + bb1 * y2)
r2 = np.corrcoef(y1, bb0 + bb1 * y2)[0, 1] ** 2
fig, axes = plt.subplots(1, 3, figsize=(11, 3))
axes[0].plot(y1, color=BLUE, label="y")
axes[0].plot(y2, color=RED, label="x")
axes[0].set_title("Two INDEPENDENT random walks")
axes[0].legend(frameon=False, fontsize=8.5)
axes[1].scatter(y2, y1, s=6, color=GRAY)
axes[1].set_title(f"Regress y on x: R² = {r2:.2f} (spurious)")
axes[2].plot(res, color=ORANGE)
axes[2].axhline(0, color="black", lw=0.7)
axes[2].set_title("Residuals wander, rarely cross 0 → unit root")
save(fig, "12_spurious.png")

# Trend + seasonality
t = np.arange(80)
season = np.tile([0, 3, 5, -2], 20)
series = 10 + 0.3 * t + season + rng.normal(0, 1, 80)
fig, ax = plt.subplots(figsize=(8, 3))
ax.plot(t, series, color=BLUE, lw=1.2, label="quarterly series")
ax.plot(t, 10 + 0.3 * t + np.mean(season), color=RED, ls="--", lw=1.5, label="linear trend")
ax.set_xlabel("quarter")
ax.set_title("Trend + seasonality: control with t and Q2, Q3, Q4 dummies")
ax.legend(frameon=False, fontsize=8.5)
save(fig, "12_trend_season.png")

# AR forecast example from class exercise
fig, ax = plt.subplots(figsize=(6.5, 3))
wk = [0, 1, 2, 3, 4, 5, 6]
yv = [24]
gas = [4, 6, 4, 4, 4, 4, 4]
for k in range(1, 7):
    yv.append(4 + 2 * gas[k] + 0.5 * yv[-1])
ax.plot(wk, yv, "o-", color=BLUE, lw=2)
ax.axhline(24, color=GRAY, ls="--", lw=1)
for k, val in zip(wk, yv):
    ax.text(k, val + 0.25, f"{val:g}", ha="center", fontsize=8.5)
ax.set_xlabel("week (gas = $6 in week 1 only)")
ax.set_ylabel("forecast rides")
ax.set_title("ADL forecast ŷ = 4 + 2·gas + 0.5·y(t−1): shock fades but never hits 0")
ax.set_ylim(23, 29.5)
save(fig, "12_adl_forecast.png")

print("done")
