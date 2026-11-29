# Continuity Under Uniform-on-Compacts Convergence

*Short form: **Fact (moving evaluation point)***

## Defining equation

Anchor: [`fact-compactnt`](../../BufferStockTheory.md#fact-compactnt)

$$
\fFunc_n \to \fFunc \text{ uniformly on compact sets},\ \ x_n \to x \ \Longrightarrow\ \fFunc_n(x_n) \to \fFunc(x).
$$

*If continuous functions converge uniformly on compact sets and the evaluation points converge, then the function values evaluated along the moving points converge to the limit function evaluated at the limit point.*

## Gloss

This is a standard real-analysis fact (Appendix [](#sec-realanalysis), Additional Standard Results). Let $\{\fFunc_n\}$ be a sequence of continuous functions on a subset of the real line that converges uniformly to $\fFunc$ on every compact set, and let $\{x_n\}$ be a convergent sequence with limit $x$; then $\fFunc_n(x_n) \to \fFunc(x)$. The point is that the evaluation argument is allowed to *move* with $n$. Ordinary pointwise convergence would give only $\fFunc_n(x) \to \fFunc(x)$ at a fixed argument, whereas here both the function and the point at which it is evaluated change at once. The paper's proof (supplied in 2f07eb54, replacing a block copied from the neighboring fact) takes the compact set $K=\{x\}\cup\{x_n:n\geq N_0\}$. On $K$ the limit $\fFunc$ is continuous, as a uniform-on-compacts limit of continuous functions. The proof then splits $|\fFunc_n(x_n)-\fFunc(x)| \leq |\fFunc_n(x_n)-\fFunc(x_n)| + |\fFunc(x_n)-\fFunc(x)|$. The first term is at most $\sup_{K}|\fFunc_n-\fFunc|\to0$ by uniform convergence on $K$, and the second vanishes by continuity of $\fFunc$ at $x$.

The fact *assumes* continuity of the $\fFunc_n$, convergence that is uniform on compact sets (not merely pointwise), and convergence of the arguments. Implicitly, $x$ and a tail of $\{x_n\}$ must lie in the common domain, so that $K$ is a compact subset of it. The statement leaves this unsaid, and the proof does not say how $N_0$ is chosen. Pointwise convergence alone would not do: a bump of fixed height moving toward $1$ converges to zero pointwise, yet its values along the bump's peak stay at the height. In this paper the uniform-on-compacts hypothesis is supplied by the companion result [weighted-norm convergence implies uniform convergence on compacts](#norm-implies-compactness), so the two facts are used as a pair. The companion upgrades $\boundFunc$-norm convergence to uniform convergence on compact subsets of $\Reals_{++}$, and this fact transports that convergence through a moving evaluation point.

Its role is purely instrumental inside the existence argument for the stochastic problem. In the proof of the limiting-solution theorem ([nondegenerate-solution-existence](#nondegenerate-solution-existence)), the value-function subsequence $\vFunc_{t_{n(i)}+1}$ is known to converge in the $\boundFunc$-norm, hence uniformly on compact subsets. The random next-period resources $\mNrm_{t_{n(i)}+1}$ converge for each realization of the shocks and stay in $\Reals_{++}$. This fact then yields $\vFunc_{t_{n(i)}+1}(\mNrm_{t_{n(i)}+1}) \to \vFunc(\mNrm^{\nxt})$ almost surely (Equation [](#eq-convgcvftni) and surrounding text). That almost-sure convergence is what the Dominated Convergence Theorem needs to pass the limit inside the expectation $\Ex\PermGroFacRnd^{1-\CRRA}\vFunc_{t_{n(i)}+1}(\mNrm_{t_{n(i)}+1})$, completing the verification that the limiting $\vFunc$ satisfies the stationary Bellman equation. It carries no economic content of its own.

## Relations

- **requires** [norm-implies-compactness](norm-implies-compactness.md) — The uniform-on-compacts hypothesis is delivered in this paper by norm-implies-compactness (Fact fact-normimpliescompact), which converts weighted $\boundFunc$-norm convergence into uniform convergence on compact subsets of $\Reals_{++}$; the two facts are applied together. (As a statement of real analysis, this fact needs only the hypothesis, not the companion result.)
- **contrasts-with** [sequence-convergence-fact](sequence-convergence-fact.md) — Both are standard results used in the existence proof (thm-convgtobellman). This fact carries uniform-on-compacts convergence of functions through a moving evaluation point; sequence-convergence-fact (fact-xnconvgf) carries uniform convergence of strictly concave objectives through to convergence of their maximizers.
- **assumed-by** [nondegenerate-solution-existence](nondegenerate-solution-existence.md) — Used in the existence proof (thm-convgtobellman): combined with $\boundFunc$-norm convergence of $\vFunc_{t_{n(i)}+1}$ and convergence of $\mNrm_{t_{n(i)}+1}$, it gives almost-sure convergence $\vFunc_{t_{n(i)}+1}(\mNrm_{t_{n(i)}+1})\to\vFunc(\mNrm^{\nxt})$, enabling the Dominated Convergence step (eq-convgcvftni).

## Sources

- [BufferStockTheory.md#fact-compactnt](../../BufferStockTheory.md#fact-compactnt)
- [BufferStockTheory.md#sec-realanalysis](../../BufferStockTheory.md#sec-realanalysis)
- [BufferStockTheory.md#eq-convgcvftni](../../BufferStockTheory.md#eq-convgcvftni)

## bellman-ddsl correspondence

> *Reserved field — the bellman-ddsl perch/stage mapping is **deferred** for every concept in this atlas; the cross-repo bridge has not been authored. This is not a delivered correspondence.*

- perch: `(deferred)`
- stage: `(deferred)`
