# Limiting Consumption Function Inherits MPC Bounds and Is Strictly Positive

*Short form: **cStatStrctPos***

## Defining equation

Anchor: [`remark-cStatStrctPos`](../../BufferStockTheory.md#remark-cStatStrctPos)

$$
\MPCmax\,\mNrm \geq \cFunc(\mNrm) \geq \MPCmin\,\mNrm \quad\text{and}\quad \cFunc(\mNrm)>0 \ \text{for}\ \mNrm>0.
$$

*The pointwise limit $\cFunc$ of the finite-horizon consumption functions stays sandwiched between the same minimal and maximal MPC rays that bound every finite-horizon consumption function, and it is strictly positive on the positive reals.*

## Gloss

This remark records two regularity properties that the limiting (infinite-horizon) consumption function $\cFunc$ inherits once the existence argument has produced it as the pointwise limit of the finite-horizon consumption functions $\cFunc_{T-n}$. It *assumes* the conclusions of the non-degenerate existence theorem [nondegenerate-solution-existence](#nondegenerate-solution-existence): that $\cFunc_{T-n}\to\cFunc$ pointwise on $\Reals_{++}$, that the limit $\cFunc$ satisfies the stationary Bellman equation [](#eq-stationarybellman), and that the associated value function lies in the weighted-norm space $\vFunc\in\mathcal{C}_{\boundFunc}(\Reals_{++},\Reals)$.

The first half is an order-limit argument. Every finite-horizon consumption function is trapped between two linear rays in market resources with *horizon-specific* slopes, $\MPCmax_{T-n}\,\mNrm\geq\cFunc_{T-n}(\mNrm)\geq\MPCmin_{T-n}\,\mNrm\geq\MPCmin\,\mNrm$ (Equation [](#eq-cBounds)). Here $\MPCmax_{T-n}\to\MPCmax$ and $\MPCmin_{T-n}\downarrow\MPCmin$, the limiting maximal and minimal marginal propensities to consume (Lemma [](#lemm-MPC)). The bound with the *limiting* $\MPCmax$ does not hold at a finite horizon, since $\MPCmax_{T-n}>\MPCmax$. Because pointwise limits preserve weak inequalities, the sandwich $\MPCmax\,\mNrm\geq\cFunc(\mNrm)\geq\MPCmin\,\mNrm$ holds in the limit. The lower ray is only informative when $\MPCmin>0$ (which holds under full [return impatience](#RIC)); under merely [weak return impatience](#WRIC), $\MPCmin$ can be zero, so the lower bound alone does not deliver strict positivity, which is why the second statement is needed.

The second half establishes strict positivity, $\cFunc(\mNrm)>0$ for every $\mNrm>0$, and it does *not* rely on the lower ray. It follows instead from the level of utility at zero. Because $\CRRA>1$, $\uFunc(0^{+})=-\infty$. The value $\vFunc(\mNrm)$ is finite, since $\vFunc$ is $\boundFunc$-bounded. With $\cNrm=0$ the continuation is finite too, since next period's resources satisfy $\mNrm^{\nxt}\geq\RNrmByGRnd\mNrm>0$ almost surely. So if $\cFunc(\mNrm)=0$, the stationary Bellman equation [](#eq-stationarybellman) would force $\vFunc(\mNrm)=-\infty$. This rules out the degenerate corner $\cFunc\equiv0$ that the weak-impatience lower bound leaves open. (The existence proof's own part (iii) also bounds $\cFunc(\mNrm)$ below by a positive number, through the compact consumption band on which it applies the argmax-convergence result `fact-xnconvgf`.)

The remark is a small but load-bearing step in the analysis of the converged solution. The proof of [mpc-bounds-convergence](#mpc-bounds-convergence) (Lemma [](#lemma-MPCBoundsConvg)) cites it three times. It uses $\cFunc(\mNrm)>0$ to license the monotonicity argument that $\cFunc(\mNrm)/\mNrm$ is non-increasing, and to bound the zero-income integrand in the maximal-MPC step. It uses the upper ray $\cFunc(\mNrm)/\mNrm\leq\MPCmax<1$ to supply a dominating constant in the minimal-MPC step. And it uses $\MPCminmin\geq\MPCmin>0$ when return impatience holds. Together these pin down the limiting MPCs $\MPCmaxmax=\MPCmax$ and $\MPCminmin=\MPCmin$.

## Relations

- **implied-by** [nondegenerate-solution-existence](nondegenerate-solution-existence.md) — Both halves use the existence theorem's outputs: pointwise convergence $\cFunc_{T-n}\to\cFunc$ for the inherited MPC sandwich, and the stationary Bellman equation eq-stationarybellman plus $\vFunc\in\mathcal{C}_{\boundFunc}$ for strict positivity.
- **requires** [`eq-stationarybellman`](../../BufferStockTheory.md#eq-stationarybellman) — Strict positivity $\cFunc(\mNrm)>0$ follows because $\cFunc$ satisfies the stationary Bellman equation, $\uFunc(0^{+})=-\infty$ under $\CRRA>1$, and the value and the continuation at $\cNrm=0$ are finite — not from the lower MPC ray.
- **requires** [limiting-mpcs-lemma](limiting-mpcs-lemma.md) — The inherited sandwich passes the time-indexed bounds $\MPCmax_{T-n}\mNrm\geq\cFunc_{T-n}(\mNrm)\geq\MPCmin_{T-n}\mNrm$ to the limit, using $\MPCmax_{T-n}\to\MPCmax$ and $\MPCmin_{T-n}\geq\MPCmin$ from Lemma lemm-MPC.
- **assumed-by** [consumption-ratio-nondecreasing](consumption-ratio-nondecreasing.md) — Reciprocal edge: applying the convex-negative ratio claim to $\fFunc=-\cFunc$ needs $\cFunc>0$ on $\Reals_{++}$, the strict positivity this remark supplies.
- **assumed-by** [mpc-bounds-convergence](mpc-bounds-convergence.md) — Reciprocal edge: the proof of lemma-MPCBoundsConvg uses strict positivity $\cFunc(\mNrm)>0$ from this remark to make the share $\cFunc(\mNrm)/\mNrm$ non-increasing, and the upper ray $\cFunc(\mNrm)\leq\MPCmax\mNrm$ with $\MPCmax<1$ for a dominating constant, before identifying its one-sided limits.
- **contrasts-with** [return-impatience-condition](return-impatience-condition.md) — Under RIC the minimal MPC $\MPCmin>0$, so the inherited lower ray $\cFunc(\mNrm)\geq\MPCmin\mNrm$ already gives positivity; under only WRIC, $\MPCmin=0$ and the separate Bellman-equation argument is needed for strict positivity.
- **requires** [`eq-cBounds`](../../BufferStockTheory.md#eq-cBounds) — The MPC-sandwich half is the limit of the finite-horizon bounds of Equation eq-cBounds; this remark is the statement that those bounds pass to the pointwise limit.

## Sources

- [BufferStockTheory.md#remark-cStatStrctPos](../../BufferStockTheory.md#remark-cStatStrctPos)
- [BufferStockTheory.md#eq-stationarybellman](../../BufferStockTheory.md#eq-stationarybellman)
- [BufferStockTheory.md#lemma-MPCBoundsConvg](../../BufferStockTheory.md#lemma-MPCBoundsConvg)

## bellman-ddsl correspondence

> *Reserved field — the bellman-ddsl perch/stage mapping is **deferred** for every concept in this atlas; the cross-repo bridge has not been authored. This is not a delivered correspondence.*

- perch: `(deferred)`
- stage: `(deferred)`
