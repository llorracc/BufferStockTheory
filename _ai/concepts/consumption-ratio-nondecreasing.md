# Convex-Negative Function Has Non-Decreasing Ratio (Consumption-Ratio Monotonicity)

## Defining equation

Anchor: [`claim-rationondec`](../../BufferStockTheory.md#claim-rationondec)

$$
\fFunc\ \text{convex and}\ \fFunc<0\ \text{on}\ (0,\lambda)\ \implies\ \frac{\fFunc(s)}{s}\ \text{is increasing (non-decreasing) on}\ (0,\lambda)
$$

*If a function is convex and strictly negative on an interval starting at the origin, then its ray-slope $\fFunc(s)/s$ is non-decreasing in $s$; applied to $-\cFunc$ this makes the consumption ratio $\cFunc(\mNrm)/\mNrm$ non-increasing.*

## Gloss

This claim is a self-contained real-analysis lemma whose only job is to convert a curvature-plus-sign hypothesis into monotonicity of a ray-slope. It *assumes* that $\fFunc$ is convex and that $\fFunc<0$ throughout an interval $(0,\lambda)$ anchored at the origin. It *implies* that the ratio $\fFunc(s)/s$, the slope of the chord from the origin to $(s,\fFunc(s))$, is non-decreasing on that interval. Only the weak form holds: $\fFunc(x)=-x$ is convex and negative with $\fFunc(s)/s\equiv-1$. The argument has two pieces. Because $\fFunc$ is convex and negative, the limit $\fFunc(0^{+})$ exists, is finite (a convex function is bounded below near $0$ by a supporting line) and is $\leq0$. For convex $\fFunc$ the chord slope from that endpoint, $(\fFunc(s)-\fFunc(0^{+}))/s$, is non-decreasing. And $\fFunc(0^{+})/s$ is non-decreasing because $\fFunc(0^{+})\leq0$. So $\fFunc(s)/s$, the sum of the two, is non-decreasing.

The paper's proof reaches this through a shifted function $F(x)=\fFunc(x)-\fFunc(\alpha)$ for a fixed $\alpha\in(0,x_{1})$. Convexity gives $F(x_{1})\le(1-t)F(x_{2})$, which (since $x_{1}-\alpha=(1-t)(x_{2}-\alpha)$) says that the chord slope *from $\alpha$*, $F(s)/(s-\alpha)$, is non-decreasing; it does *not* say that $F(s)/s$ is. The proof states that chord-slope fact, lets $\alpha\downarrow0$, and ends on the sum of the two non-decreasing pieces above. The limit matters: for a fixed $\alpha$ the ratio $F(s)/s$ need not be monotone ($\fFunc(x)=-x$, $\alpha=1$ gives $F(2)/2=-0.5>F(3)/3\approx-0.667$).

The lemma is stated abstractly so it can be applied to the *negated* consumption function. The limiting consumption function $\cFunc$ is concave on $\Reals_{++}$, so $-\cFunc$ is convex; it is strictly positive there, so $-\cFunc<0$, with strict positivity supplied by Remark [limiting-consumption-strictly-positive](#limiting-consumption-strictly-positive). Instantiating the claim with $\fFunc=-\cFunc$ makes the consumption ratio $\cFunc(\mNrm)/\mNrm$ non-increasing in market resources. Combined with feasibility ($\cFunc(\mNrm)\le\mNrm$, Equation [](#eq-statCbellman)), this pins the ratio inside $[0,1]$. Economically, the average propensity to consume falls as a household grows wealthier, the natural counterpart of a concave consumption function passing through the origin.

Two places use this monotonicity. First, in the proof of the MPC-bounds lemma [mpc-bounds-convergence](#mpc-bounds-convergence): because $\cFunc(\mNrm)/\mNrm$ is non-increasing and bounded in $[0,1]$, the one-sided limits $\MPCmaxmax=\lim_{\mNrm\downarrow0}\cFunc(\mNrm)/\mNrm$ and $\MPCminmin=\lim_{\mNrm\to\infty}\cFunc(\mNrm)/\mNrm$ exist, and they are then identified with the limiting MPCs $\MPCmax$ and $\MPCmin$. Second, in the monotonicity steps of the proofs of the [buffer stock target](#buffer-stock-target-existence) and [pseudo-target](#pseudo-target-existence) theorems. There a ratio that falls with $\mNrm$ gives $\Delta_{\epsilon}\cFunc(\mNrm_{t})/\epsilon\le\cFunc(\mNrm_{t})/\mNrm_{t}<1$: a finite forward difference of consumption never exceeds the ratio. The lower bound $\Delta_{\epsilon}\cFunc/\epsilon\ge\MPCmin$ that those steps actually need when return impatience holds comes not from this claim but from concavity and the Mean Value Theorem.

## Relations

- **requires** [limiting-consumption-strictly-positive](limiting-consumption-strictly-positive.md) — When applied to $\fFunc=-\cFunc$, the hypothesis $\fFunc<0$ on $(0,\lambda)$ is exactly strict positivity of $\cFunc$ on $\Reals_{++}$, supplied by Remark remark-cStatStrctPos.
- **requires** [consumption-function-c2-concave](consumption-function-c2-concave.md) — The convexity hypothesis on $\fFunc$ is met by taking $\fFunc=-\cFunc$; this needs the limiting $\cFunc$ concave on $\Reals_{++}$, which the proof of lemma-MPCBoundsConvg obtains as the pointwise limit of the concave finite-horizon consumption functions of prop-cfuncprop.
- **assumed-by** [mpc-bounds-convergence](mpc-bounds-convergence.md) — The proof of Lemma lemma-MPCBoundsConvg invokes this claim to make $\cFunc(\mNrm)/\mNrm$ non-increasing and bounded, then defines $\MPCmaxmax,\MPCminmin$ as its limits at $0$ and $\infty$.
- **assumed-by** [buffer-stock-target-existence](buffer-stock-target-existence.md) — The monotonicity step of the proof of thm-target uses $\Delta_{\epsilon}\cFunc(\mNrm_{t})/\epsilon\le\cFunc(\mNrm_{t})/\mNrm_{t}<1$, which holds because this claim makes the ratio non-increasing.
- **assumed-by** [pseudo-target-existence](pseudo-target-existence.md) — The monotonicity step of the proof of thm-MSSBalExists uses the same bound $\Delta_{\epsilon}\cFunc(\mNrm_{t})/\epsilon\le\cFunc(\mNrm_{t})/\mNrm_{t}<1$.
- **requires** [`eq-statCbellman`](../../BufferStockTheory.md#eq-statCbellman) — Feasibility $\cFunc(\mNrm)\le\mNrm$ from Equation eq-statCbellman combines with the claim's monotonicity to confine the ratio to $[0,1]$.

## Sources

- [BufferStockTheory.md#claim-rationondec](../../BufferStockTheory.md#claim-rationondec)
- [BufferStockTheory.md#sec-realanalysis](../../BufferStockTheory.md#sec-realanalysis)
- [BufferStockTheory.md#lemma-MPCBoundsConvg](../../BufferStockTheory.md#lemma-MPCBoundsConvg)

## bellman-ddsl correspondence

> *Reserved field — the bellman-ddsl perch/stage mapping is **deferred** for every concept in this atlas; the cross-repo bridge has not been authored. This is not a delivered correspondence.*

- perch: `(deferred)`
- stage: `(deferred)`
