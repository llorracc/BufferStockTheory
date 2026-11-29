# Limiting MPC Bounds (Convergence)

## Defining equation

Anchor: [`lemma-MPCBoundsConvg`](../../BufferStockTheory.md#lemma-MPCBoundsConvg)

$$
\lim\limits_{m\rightarrow \infty} \cFunc (m)/m =\MPCmin \quad\text{and}\quad \lim\limits_{m\rightarrow 0} \cFunc (m)/m =\MPCmax
$$

*Under weak return impatience and finite value of autarky, the limiting (converged) consumption function is concave, and its consumption share is non-increasing and approaches the minimal MPC as market resources grow without bound and the maximal MPC as they shrink to zero.*

## Gloss

This lemma verifies that the limiting non-degenerate consumption function $\cFunc$ has the same limiting marginal propensities to consume as the finite-horizon functions $\cFunc_{T-n}$. If [weak return impatience](#WRIC) (WRIC) and [finite value of autarky](#FVAC) (FVAC) hold, the share $\cFunc(\mNrm)/\mNrm$ tends to the minimal MPC $\MPCmin=\max\{0,1-\APFac/\Rfree\}$ (`eq-MPCminDefn`) as $\mNrm\rightarrow\infty$ and to the maximal MPC $\MPCmax=1-\pZero^{1/\CRRA}\APFac/\Rfree$ (`eq-MPCmaxDefn`) as $\mNrm\downarrow 0$. It is the converged-function counterpart of the finite-horizon "Limiting MPCs" lemma (`lemm-MPC`), which gives the recursions for $\MPCmin_{T-n}$ and $\MPCmax_{T-n}$ and their limits; this lemma carries those limits through the pointwise limit to $\cFunc$ itself.

The proof first establishes that $\cFunc$ is concave on $\Reals_{++}$: under WRIC and FVAC the existence theorem (Theorem [](#thm-convgtobellman)) gives pointwise convergence $\cFunc_{T-n}\rightarrow\cFunc$, and a pointwise limit of concave functions on the open set $\Reals_{++}$ is concave (Theorem 10.8 of [(Rockafellar, 1972)](#cite-Rockafellar1972)). Concavity together with $\cFunc(\mNrm)>0$ (Remark [limiting-consumption-strictly-positive](#limiting-consumption-strictly-positive)) makes the share non-increasing and bounded in $[0,1]$, so the one-sided limits $\MPCmaxmax:=\lim_{\mNrm\downarrow 0}\cFunc(\mNrm)/\mNrm$ and $\MPCminmin:=\lim_{\mNrm\rightarrow\infty}\cFunc(\mNrm)/\mNrm$ exist. Feeding them through the stationary Euler equation (Claim [](#eq-EuelrStatC)) as $\mNrm\rightarrow\infty$ gives $\MPCminmin=1-\APFac/\Rfree$ whenever $\MPCminmin>0$; if [return impatience](#RIC) (RIC) holds, $\MPCminmin\geq\MPCmin>0$, and if it fails, $\MPCminmin>0$ would force $\MPCminmin=1-\APFac/\Rfree\leq0$, a contradiction, so $\MPCminmin=0$. Either way $\MPCminmin=\MPCmin$. The $\mNrm\downarrow 0$ argument follows the finite-horizon maximal-MPC derivation, with a dominating bound for the zero-income term that holds whether or not RIC does, and gives $\MPCmaxmax=\MPCmax$.

Downstream, the proofs of the asymptotic consumption-growth factors, the buffer-stock target and the pseudo-target cite this lemma both for the limiting share and for the concavity (hence continuity and a non-increasing ratio $\cFunc(\mNrm)/\mNrm$) of $\cFunc$, all of which the lemma states. When RIC holds the high-wealth share tends to $\MPCmin>0$, giving the sandwich $0<\MPCmin\leq\cFunc(\mNrm)/\mNrm<1$ on which the target results rely; when RIC fails the same arguments use $\cFunc(\mNrm)/\mNrm\rightarrow 0$.

## Relations

- **requires** [weak-return-impatience-condition](weak-return-impatience-condition.md) — WRIC (Assumption WRIC) is one of the two stated hypotheses; with FVAC it delivers, through the existence theorem, the pointwise convergence $\cFunc_{T-n}\to\cFunc$ from which concavity and the limiting shares are inherited.
- **requires** [finite-value-of-autarky](finite-value-of-autarky.md) — FVAC (Assumption FVAC) is the other stated hypothesis; the existence theorem thm-convgtobellman needs it for the limiting $\cFunc$ that this lemma characterizes.
- **implied-by** [nondegenerate-solution-existence](nondegenerate-solution-existence.md) — The proof builds on the existence theorem thm-convgtobellman, which under WRIC and FVAC gives the pointwise limit $\cFunc_{T-n}\to\cFunc$ that this lemma characterizes.
- **contrasts-with** [`lemm-MPC`](../../BufferStockTheory.md#lemm-MPC) — lemm-MPC ("Limiting MPCs") gives the finite-horizon recursions for $\MPCmin_{T-n}$ and $\MPCmax_{T-n}$ and their limits; this lemma is its converged-function counterpart, verifying that the limiting $\cFunc$ has the same limiting MPCs.
- **contrasts-with** [return-impatience-condition](return-impatience-condition.md) — Under WRIC and FVAC alone $\MPCmin$ may be $0$; RIC makes $\MPCmin>0$, giving the sandwich $0<\MPCmin\leq\cFunc(\mNrm)/\mNrm<1$ (eq-MPCminDef together with this lemma). The proof handles both cases.
- **assumed-by** [buffer-stock-target-existence](buffer-stock-target-existence.md) — The proof of thm-target uses this lemma for concavity and continuity of $\cFunc$ and for $\lim_{\mNrm\to\infty}\cFunc(\mNrm)/\mNrm=\MPCmin$ (RIC holds) or $0$ (RIC fails); concavity is shown in the lemma's proof but not listed in its statement.
- **assumed-by** [pseudo-target-existence](pseudo-target-existence.md) — The pseudo-target proof (subsubsec-AppxPseudoSS) uses the same converged-function properties: concavity and the limiting consumption share underpin the asymptotic growth-factor argument.

## Sources

- [BufferStockTheory.md#lemma-MPCBoundsConvg](../../BufferStockTheory.md#lemma-MPCBoundsConvg)
- [BufferStockTheory.md#sec-ApndxConcaveCFunc](../../BufferStockTheory.md#sec-ApndxConcaveCFunc)
- [BufferStockTheory.md#remark-cStatStrctPos](../../BufferStockTheory.md#remark-cStatStrctPos)

## bellman-ddsl correspondence

> *Reserved field — the bellman-ddsl perch/stage mapping is **deferred** for every concept in this atlas; the cross-repo bridge has not been authored. This is not a delivered correspondence.*

- perch: `(deferred)`
- stage: `(deferred)`
