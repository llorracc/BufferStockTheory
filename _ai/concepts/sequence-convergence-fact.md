# Convergence of Maximizers Under Uniform Convergence (Argmax Convergence)

*Short form: **xnconvgf***

## Defining equation

Anchor: [`fact-xnconvgf`](../../BufferStockTheory.md#fact-xnconvgf)

$$
\fFunc^{n} \to \fFunc \text{ uniformly on compact } K,\ \ x^{n} \in \arg\max_{K}\fFunc^{n},\ \ \arg\max_{K}\fFunc=\{x\} \ \Longrightarrow\ x^{n} \to x
$$

*If continuous functions converge uniformly on a compact set and the limit function is strictly concave there with a unique maximizer, then maximizers of the approximating functions converge to that maximizer.*

## Gloss

This is a standalone real-analysis result in the paper's "Additional Standard Results" appendix: a version of Berge's maximum theorem for a unique maximizer. Let $K\subset\Reals_{++}$ be compact and let $\fFunc$ and $\fFunc^{n}$ be continuous functions on $K$ with $\fFunc^{n}\to\fFunc$ uniformly on $K$. Suppose $\fFunc$ is strictly concave on $K$, with unique maximizer $x=\arg\max_{K}\fFunc$, and let $x^{n}\in\arg\max_{K}\fFunc^{n}$. Then $x^{n}\to x$. The proof is a subsequence argument. The sequence $\{x^{n}\}$ lies in the compact $K$, so every subsequence has a further subsequence converging to some $\bar{x}\in K$. Uniform convergence gives $\fFunc(\bar{x})=\lim\fFunc^{n_{j}}(x^{n_{j}})=\lim\max_{K}\fFunc^{n_{j}}=\max_{K}\fFunc$. Uniqueness of the maximizer then forces $\bar{x}=x$. Since every subsequence clusters only at $x$, the whole sequence converges to $x$.

Each hypothesis does work. Compactness supplies the convergent subsequences. Uniform (not merely pointwise) convergence lets the values at the moving points $x^{n_{j}}$ be compared with the limit. Uniqueness of the maximizer, which strict concavity delivers, rules out maximizers drifting across a flat top. Without these hypotheses, convergence of values does not force convergence of arguments: with $\fFunc^{n}=\fFunc=(x-1)^{2}$ and $x^{n}=1/n$, the values $\fFunc(x^{n})\to1=\fFunc(2)$ while $x^{n}\to0\neq2$. An earlier version of the paper stated that false implication under this label; 2f07eb54 (2026-11-05) replaced it with the argmax statement.

Its purpose in the paper is to close the existence argument for the stochastic problem. In part (iii) of the proof of Theorem [](#thm-convgtobellman) (concept [nondegenerate-solution-existence](#nondegenerate-solution-existence)), the result is applied at each $\mNrm>0$ on the compact interval $K(\mNrm)=[\underline{\cNrm}(\mNrm),\MPCmax_{T-k}\mNrm]$. It is applied to the stage objectives $\fFunc^{n}(\cNrm)=\uFunc(\cNrm)+\DiscFac\Ex[\PermGroFacRnd^{1-\CRRA}\vFunc_{t_{n}+1}(\RNrmByGRnd(\mNrm-\cNrm)+\tranShkAll)]$ and to the same objective $\fFunc$ with the limit $\vFunc$ in place of $\vFunc_{t_{n}+1}$. The $\boundFunc$-norm convergence of the value iterates gives $\fFunc^{n}\to\fFunc$ uniformly on $K(\mNrm)$. $\fFunc$ is strictly concave because $\uFunc$ is strictly concave and $\vFunc$, a pointwise limit of concave functions, is concave. And $\cFunc(\mNrm)$ is its unique maximizer by Equation [](#eq-statCbellman). The conclusion $\cFunc_{t_{n}}(\mNrm)\to\cFunc(\mNrm)$ makes the limiting consumption function a pointwise limit of continuous functions, hence measurable, and with $\cFunc\geq\underline{\cNrm}>0$ the solution is non-degenerate.

## Relations

- **assumed-by** [nondegenerate-solution-existence](nondegenerate-solution-existence.md) — Part (iii) of the proof of thm-convgtobellman applies this result on the compact interval K(m) to the stage objectives, giving pointwise convergence of the finite-horizon consumption functions to the limiting consumption function.
- **implies** [nondegenerate-limiting-solution](nondegenerate-limiting-solution.md) — Pointwise convergence of the consumption functions, together with the lower bound c(m) >= c_lower(m) > 0, yields the strictly positive limiting consumption function that defines a non-degenerate limiting solution.
- **contrasts-with** [compactness-preserved](compactness-preserved.md) — Both are standard results used in the same existence proof. compactness-preserved (fact-compactnt) carries uniform-on-compacts convergence of functions through a moving evaluation point; this result carries uniform convergence of objectives through to convergence of their maximizers, which needs a unique maximizer of the limit.
- **requires** [hiraguchi-continuity](hiraguchi-continuity.md) — The stage objectives f^n and f to which the result is applied are continuous by the argument in the proof of clm-hiraguchi_cont, as the use site states.
- **requires** [value-function-c3](value-function-c3.md) — Strict concavity of the limiting stage objective uses concavity of the limiting value function, which inherits it as the pointwise limit of the concave finite-horizon value functions (prop-vfc3).

## Sources

- [BufferStockTheory.md#fact-xnconvgf](../../BufferStockTheory.md#fact-xnconvgf)
- [BufferStockTheory.md#sec-realanalysis](../../BufferStockTheory.md#sec-realanalysis)
- [BufferStockTheory.md#eq-statCbellman](../../BufferStockTheory.md#eq-statCbellman)

## bellman-ddsl correspondence

> *Reserved field — the bellman-ddsl perch/stage mapping is **deferred** for every concept in this atlas; the cross-repo bridge has not been authored. This is not a delivered correspondence.*

- perch: `(deferred)`
- stage: `(deferred)`
