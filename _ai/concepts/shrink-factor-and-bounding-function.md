# Shrink Factor and Bounding Function (Contraction-Modulus Parametrization)

## Defining equation

Anchor: [`rem-shnkrdef`](../../BufferStockTheory.md#rem-shnkrdef)

$$
\Shrinker \in \left(\max\{\pZero \DiscFac {(\Rfree (1-\MPCmax_{T-k}))}^{1-\CRRA},\ \beta\Ex\PermGroFacRnd^{1-\CRRA}\},\ 1\right), \qquad \zeta = \frac{\DiscFac \Ex \PermGroFacRnd^{1-\CRRA }\pNotZero^{\CRRA}\underline{\tranShkEmp}^{1-\CRRA}}{\Shrinker(1- \Shrinker^{-1}\DiscFac \Ex \PermGroFacRnd^{1-\CRRA })}, \qquad \boundFunc(x) = \zeta + x^{1-\CRRA}
$$

*Under finite value of autarky and for a large-enough horizon index $k$, the shrink factor $\Shrinker$ is fixed anywhere strictly between one and the larger of the maximal-MPC discounting term and the value-of-autarky factor (both below one); it determines the finite positive constant $\zeta$ and the bounding function $\boundFunc(x)=\zeta+x^{1-\CRRA}$ that define the weighted-norm space for the contraction argument.*

## Gloss

This remark fixes, in one place, the numerical ingredients on which the weighted-norm contraction machinery runs: the contraction modulus $\Shrinker$ and the bounding (weight) function $\boundFunc$. The first argument of the max, $\pZero\DiscFac(\Rfree(1-\MPCmax_{T-k}))^{1-\CRRA}$, is the discounting term attached to the zero-income event when the consumption share is capped at the maximal MPC $\MPCmax_{T-k}$ of the period $k$ steps before the terminal one; Claim [maximal-mpc-at-most-one](#maximal-mpc-at-most-one) (where WRIC enters) puts it below one for $k$ large enough. The second argument, $\DiscFac\Ex\PermGroFacRnd^{1-\CRRA}$, is exactly the [finite value of autarky](#finite-value-of-autarky) quantity, below one by Assumption [](#ass-FVAC). Both arguments being below one, the open interval between their maximum and one is non-empty, and the remark fixes $\Shrinker$ anywhere in it (Equation [](#eq-shnkrdef)). Because $\Shrinker$ exceeds the value-of-autarky factor strictly, $\Shrinker(1-\Shrinker^{-1}\DiscFac\Ex\PermGroFacRnd^{1-\CRRA})=\Shrinker-\DiscFac\Ex\PermGroFacRnd^{1-\CRRA}>0$ (Equation [](#eq-shrnkrCond)); the remark then defines $\zeta$ as the ratio of $\DiscFac\Ex\PermGroFacRnd^{1-\CRRA}\pNotZero^{\CRRA}\underline{\tranShkEmp}^{1-\CRRA}$ to that positive quantity (Equation [](#eq-Mbarddef)), so $\zeta$ is a finite positive number, and sets $\boundFunc(x)=\zeta+x^{1-\CRRA}$.

These objects are consumed throughout the existence argument. The main text introduces $\zeta$ as "a constant derived from the model primitives and the upper and lower bound on the consumption share", deferring the parametrization to this remark; as parametrized here, $\zeta$ depends on the share bounds only through the upper bound $\MPCmax_{T-k}$ that enters the choice of $\Shrinker$. The main text uses $\boundFunc$ as the weight defining the space $\mathcal{C}_{\boundFunc}(\Reals_{++},\Reals)$ of $\boundFunc$-bounded continuous functions ([boundfunc-weighted-space](#boundfunc-weighted-space)); the self-map claim [hiraguchi-continuity](#hiraguchi-continuity) is stated relative to this $\boundFunc$. In the proof of the contraction theorem [contraction-mapping-consumption-bounds](#contraction-mapping-consumption-bounds), Boyd's condition (2) needs $\TMap^{\MPCminInf,\MPCmaxInf}\mathbf{0}=\uFunc(\MPCmaxInf\mNrm)$ to be $\boundFunc$-bounded, which holds for the additive form $\zeta+x^{1-\CRRA}$. Condition (3), the discounting requirement, reduces to the key inequality $\zeta>\bar{\bar{M}}$ (Equation [](#eq-KeyCondition)). The numerator of $\bar{\bar{M}}$ is bounded above, uniformly in $\mNrm$, by $\zeta$'s numerator, and strictly so, because the zero-income term enters multiplied by $\pZero\DiscFac(\Rfree(1-\MPCmaxInf))^{1-\CRRA}-\Shrinker<0$ (every admissible upper share satisfies $\MPCmaxInf\leq\MPCmax_{T-k}$). So the remark's $\zeta$ closes the discounting verification with modulus $\Shrinker$. Economically, the shrink factor must exceed both of the model's discounting channels: the zero-income-event channel, where continuation scales with the return on the unconsumed share, and the value-of-autarky channel, the growth-adjusted discounting of continuation utility.

The choice is strict on purpose. If $\Shrinker$ were set equal to the value-of-autarky factor, the $\zeta$ terms would cancel from Boyd's condition (3) and the denominator of $\zeta$ would be zero, so the additive constant could do no work. That case is not remote: at the paper's baseline calibration the value-of-autarky factor is $0.941$ (the calibration table's $\DiscAltuAdj$), while the first argument approaches its WRIC limit $\pZero^{1/\CRRA}\RPFac\approx0.068$ as $k$ grows, so the value-of-autarky factor is the larger of the two. Taking $\Shrinker$ strictly above both arguments gives Boyd's condition (3) genuine slack on both channels, and the theorem needs only some modulus below one. The appendix on a positive minimum income repeats the same open-interval construction, with the probability of its worst income event in place of $\pZero$ and its own constant in place of $\zeta$.

## Relations

- **requires** [finite-value-of-autarky](finite-value-of-autarky.md) — The remark opens "By the finite value of autarky ... fix $\Shrinker$": FVAC puts the second argument $\DiscFac\Ex\PermGroFacRnd^{1-\CRRA}$ of the max strictly below one, so the interval from the max to one is non-empty and $\Shrinker<1$.
- **implied-by** [maximal-mpc-at-most-one](maximal-mpc-at-most-one.md) — Mirror edge: claim-MPCMAXKleq1 (under WRIC) supplies the horizon $k$ for which the first argument $\pZero\DiscFac(\Rfree(1-\MPCmax_{T-k}))^{1-\CRRA}$ is below one, which is what makes the interval for $\Shrinker$ non-empty.
- **assumed-by** [hiraguchi-continuity](hiraguchi-continuity.md) — Mirror edge: the self-map claim clm-hiraguchi_cont is stated relative to the bounding function $\boundFunc(x)=\zeta+x^{1-\CRRA}$ fixed here.
- **assumed-by** [contraction-mapping-consumption-bounds](contraction-mapping-consumption-bounds.md) — The proof of thm-cmap defines $\Shrinker$ by eq-shnkrdef for Boyd's discounting condition (3) and uses $\zeta$ via the key inequality eq-KeyCondition; $\Shrinker$ is the contraction modulus obtained.
- **assumed-by** [nondegenerate-solution-existence](nondegenerate-solution-existence.md) — The existence theorem thm-convgtobellman states its eventual-contraction conclusion with modulus $\Shrinker<1$, the quantity parametrized here.
- **requires** [boundfunc-weighted-space](boundfunc-weighted-space.md) — The remark's $\boundFunc$ instantiates the generic weight in the $\boundFunc$-norm space definition (def-boundfuncspace / eq-phinorm); without that space the parametrization has nothing to act on.

## Sources

- [BufferStockTheory.md#rem-shnkrdef](../../BufferStockTheory.md#rem-shnkrdef)
- [BufferStockTheory.md#eq-Mbarddef](../../BufferStockTheory.md#eq-Mbarddef)
- [BufferStockTheory.md#sec-Tcontractionmapping](../../BufferStockTheory.md#sec-Tcontractionmapping)

## bellman-ddsl correspondence

> *Reserved field — the bellman-ddsl perch/stage mapping is **deferred** for every concept in this atlas; the cross-repo bridge has not been authored. This is not a delivered correspondence.*

- perch: `(deferred)`
- stage: `(deferred)`
