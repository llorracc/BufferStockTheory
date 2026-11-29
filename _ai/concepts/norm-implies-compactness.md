# Weighted-Norm Convergence Implies Uniform Convergence on Compact Sets

## Defining equation

Anchor: [`fact-normimpliescompact`](../../BufferStockTheory.md#fact-normimpliescompact)

$$
\Vert \fFunc \Vert_\gFunc := \sup_{x \in X} \frac{\vert \fFunc(x)\vert }{\gFunc(x)}.
$$

*The weighted supremum norm of $\fFunc$ rescales its absolute value pointwise by a strictly positive continuous weight $\gFunc$; convergence to zero in this norm is the hypothesis whose consequence — uniform convergence on every compact subset of the domain — the fact delivers.*

## Gloss

This fact is a piece of real-analysis plumbing that licenses the move from convergence in a *weighted* supremum norm to ordinary *uniform* convergence on compact sets. Let $X\subseteq\Reals^{n}$ be open and convex, let $\gFunc:X\to\Reals_{++}$ be continuous and strictly positive, and define the weighted norm $\Vert\fFunc\Vert_{\gFunc}=\sup_{x\in X}\vert\fFunc(x)\vert/\gFunc(x)$. The claim is that if $\Vert\fFunc_{n}-\fFunc^{\star}\Vert_{\gFunc}\to0$ then $\fFunc_{n}\to\fFunc^{\star}$ uniformly on every compact $K\subseteq X$. It *assumes* only continuity and strict positivity of the weight; strict positivity is what makes $\Vert\cdot\Vert_{\gFunc}$ well defined, and the convexity and openness of $X$ play no role in the argument.

The proof is one line, and it uses only an *upper* bound on the weight. On a compact $K$ the continuous weight $\gFunc$ attains a finite maximum $M_{K}$. So $\sup_{x\in K}\vert\fFunc_{n}(x)-\fFunc^{\star}(x)\vert\leq M_{K}\sup_{x\in K}\vert\fFunc_{n}(x)-\fFunc^{\star}(x)\vert/\gFunc(x)\leq M_{K}\,\Vert\fFunc_{n}-\fFunc^{\star}\Vert_{\gFunc}$. The right-hand side vanishes by hypothesis, so the unweighted supremum over $K$ vanishes too, which is uniform convergence on $K$. No lower bound on $\gFunc$ is needed. (An earlier version of the proof also asserted $\min_{K}\gFunc>0$ while declaring $\gFunc:X\to\Reals_{+}$; 2f07eb54 removed that paragraph and changed the codomain to $\Reals_{++}$.) The restriction to compact sets is sharp. For the model weight $\boundFunc(x)=\zeta+x^{1-\CRRA}$, which is unbounded as $x\downarrow0$, $\boundFunc$-norm convergence does not imply uniform convergence on all of $\Reals_{++}$.

The fact is used to interchange limit and expectation in the convergence half of the existence theorem [nondegenerate-solution-existence](#nondegenerate-solution-existence). There the value-function iterates $\vFunc_{t_{n(i)}+1}$ converge in the model's $\boundFunc$-norm, the weighted norm in which the Bellman operator is a contraction. This fact upgrades that to uniform convergence on compact subsets of $\Reals_{++}$, and the [moving-evaluation-point fact](#compactness-preserved) then gives almost-sure convergence of $\vFunc_{t_{n(i)}+1}(\mNrm_{t_{n(i)}+1})$ along the sampled sequence, after which the Dominated Convergence Theorem passes the limit through $\Ex\PermGroFacRnd^{1-\CRRA}\vFunc_{t_{n(i)}+1}(\cdot)$. It is a small but load-bearing link in establishing that the limiting value function solves the stationary Bellman equation.

## Relations

- **implies** [compactness-preserved](compactness-preserved.md) — Uniform convergence on compact sets (this fact) is the hypothesis of compactness-preserved (fact-compactnt), which then yields convergence of $\fFunc_{n}(x_{n})$ along any convergent sequence $x_{n}\to x$; the two facts are applied in tandem in the convergence half of the proof of thm-convgtobellman, just before eq-convgcvftni.
- **assumed-by** [nondegenerate-solution-existence](nondegenerate-solution-existence.md) — The convergence half of thm-convgtobellman invokes this fact explicitly to turn $\boundFunc$-norm convergence of $\vFunc_{t_{n}+1}$ into uniform convergence on compact subsets of $\Reals_{++}$, enabling the limit to be passed through the expectation $\Ex\PermGroFacRnd^{1-\CRRA}\vFunc_{t_{n}+1}(\cdot)$.
- **requires** [boyd-weighted-contraction](boyd-weighted-contraction.md) — The relevant instance uses the model $\boundFunc$-norm — the weighted supremum norm with weight $\boundFunc(x)=\zeta+x^{1-\gamma}$ — in which the Bellman operator is a Boyd-style weighted contraction; this fact is what makes contraction-derived $\boundFunc$-norm convergence usable as ordinary uniform convergence on compacta.

## Sources

- [BufferStockTheory.md#fact-normimpliescompact](../../BufferStockTheory.md#fact-normimpliescompact)
- [BufferStockTheory.md#sec-realanalysis](../../BufferStockTheory.md#sec-realanalysis)
- [BufferStockTheory.md#thm-convgtobellman](../../BufferStockTheory.md#thm-convgtobellman)

## bellman-ddsl correspondence

> *Reserved field — the bellman-ddsl perch/stage mapping is **deferred** for every concept in this atlas; the cross-repo bridge has not been authored. This is not a delivered correspondence.*

- perch: `(deferred)`
- stage: `(deferred)`
