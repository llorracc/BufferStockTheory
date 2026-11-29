# Existence of the Perfect Foresight Constrained Solution

## Defining equation

Anchor: [`prop-PFCExist`](../../BufferStockTheory.md#prop-PFCExist)

$$
\RPFac < 1 \implies \text{nondegenerate}; \quad \text{if } \RPFac \geq 1, \text{ then nondegenerate} \iff \DiscFac\PermGroFac^{1-\CRRA} < 1
$$

*For the liquidity-constrained perfect foresight problem, return impatience suffices for a limiting solution that is non-degenerate in the sense of def-nondegeneracy; if return impatience fails, such a solution exists if and only if the perfect-foresight finite value of autarky condition holds, which then implies growth impatience.*

## Gloss

This proposition characterizes when the *normalized perfect foresight problem with a liquidity constraint* ($\cNrm_t \leq \mNrm_t$) has a non-degenerate limiting solution. "Non-degenerate" means Definition `def-nondegeneracy`, including its value clause $\cnstr{\vFunc}\colon\Reals_{++}\to\Reals$. The result has two regimes. If [return impatience](#RIC) (RIC, $\RPFac<1$) holds, a non-degenerate solution always exists. If RIC fails ($\RPFac\geq 1$), a non-degenerate solution exists if and only if the [perfect-foresight finite value of autarky condition](#PFFVAC) (PF-FVAC, $\DiscFac\PermGroFac^{1-\CRRA}<1$) holds. Without RIC the PF-FVAC implies [growth impatience](#GICRaw) (GIC, $\GPFacRaw<1$) and is strictly stronger than it: $\Rfree\leq\APFac$ and $\APFac^{\CRRA}<\Rfree\PermGroFac^{\CRRA-1}$ give $\APFac<\PermGroFac$.

GIC matters here because it is exactly the condition under which the constraint is *relevant*. At the lowest resource level, $\mNrm_t=1$, the constraint binds iff $1^{-\CRRA} > \Rfree\DiscFac\PermGroFac^{-\CRRA}1^{-\CRRA}$ (Equation `eq-LiqConstrBinds`), which is a restatement of GIC. Sufficiency is the three-case analysis of Section `subsec-PFCon`, with the algebra in Appendix `sec-ApndxLiqConstr`. The most striking case is RIC failing ($\Rfree\leq\APFac$) while GIC holds ($\APFac<\PermGroFac$): then FHWC also fails ($\Rfree\leq\PermGroFac$), yet the constraint prevents borrowing against unbounded human wealth, so the consumption function remains finite, strictly positive and strictly increasing, with the MPC limiting to zero as $\mNrm\to\infty$. In that case the consumer runs resources down to $\bNrm=0$ in finitely many periods and consumes permanent income forever after, so the value is finite exactly when autarky's is: that is the PF-FVAC. When RIC and GIC both hold the PF-FVAC holds automatically, since $\DiscFac\PermGroFac^{1-\CRRA}=\GPFacRaw^{\CRRA-1}\RPFac<1$; without RIC it is a further requirement.

Necessity (RIC and the PF-FVAC both fail implies degeneracy) has two cases. If $\GPFacRaw>1$, the constraint never binds at $\mNrm\geq1$, so the solution there is the unconstrained one. Since $\APFac>\PermGroFac$, the MPC falls faster than human wealth grows, so consumption limits to $0$ and the consumption clause fails. If $\GPFacRaw\leq1$, the consumer at $\mNrm=1$ consumes $1$ forever (constrained under GIC, by choice on the knife-edge $\GPFacRaw=1$), and its value $\uFunc(1)\sum_{k}(\DiscFac\PermGroFac^{1-\CRRA})^{k}$ diverges because the PF-FVAC fails. Consumption stays finite and positive there ($\min[\mNrm,1]$ on the knife-edge), so only the value clause shows the degeneracy. When GIC and RIC both fail the PF-FVAC necessarily fails, since $\DiscFac\PermGroFac^{1-\CRRA}=\GPFacRaw^{\CRRA-1}\RPFac\geq1$; the [no-RIC-no-GIC claim](#claim-noRICGIC) is the version with uncertainty.

The paper makes this argument after the proposition. It also covers the boundary $\RPFac=1$ of the RIC: there the geometric sums in the appendix's construction equal $n+1$, the level of resources at which the constraint stops binding still goes to infinity, and the consumption function is non-degenerate as when $\RPFac>1$. Two examples mark the edges. Autarky having infinite value does not make the optimal value infinite when RIC holds: with $\Rfree=1.04$, $\DiscFac=0.96$, $\CRRA=2$, $\PermGroFac=0.5$, the PF-FVAC fails, but RIC holds and the solution is non-degenerate. And GIC does not make the value finite when RIC fails: with $\Rfree=0.9$, $\DiscFac=0.95$, $\CRRA=2$, $\PermGroFac=0.94$, GIC holds, RIC and the PF-FVAC fail, the consumption function converges and the value diverges. The paper's own example for this case (its figure with $\CRRA=2$, $\Rfree=0.98$, $\DiscFac=1$, $\PermGroFac=0.99$) is of this second kind.

## Relations

- **implied-by** [return-impatience-condition](return-impatience-condition.md) — RIC alone is sufficient for a non-degenerate constrained solution (first clause); existence does not, however, require RIC, since the PF-FVAC can substitute when RIC fails.
- **implied-by** [pf-finite-value-of-autarky](pf-finite-value-of-autarky.md) — When RIC fails, the PF-FVAC is necessary and sufficient for a non-degenerate constrained solution (second clause); when RIC and GIC both hold it holds automatically.
- **contrasts-with** [growth-impatience-condition](growth-impatience-condition.md) — When RIC fails, GIC is necessary (the PF-FVAC implies it) but not sufficient: it makes the limiting consumption function non-degenerate, while the value is finite only under the PF-FVAC.
- **requires** [nondegenerate-limiting-solution](nondegenerate-limiting-solution.md) — Stated in the sense of def-nondegeneracy; when RIC and the PF-FVAC fail with $\GPFacRaw\leq1$, only the value clause detects degeneracy.
- **requires** [no-ric-no-gic-implies-no-fvac](no-ric-no-gic-implies-no-fvac.md) — The version with uncertainty of the fact used in the necessity argument: joint failure of RIC and GIC forces the finite value of autarky to fail.
- **contrasts-with** [pf-unconstrained-requires-fhwc](pf-unconstrained-requires-fhwc.md) — In the unconstrained PF problem (prop-pfUCFHWC) a non-degenerate solution requires both RIC and FHWC (iff); here RIC suffices and, failing RIC, the PF-FVAC restores existence even though FHWC fails.
- **contrasts-with** [finite-human-wealth-condition](finite-human-wealth-condition.md) — Existence holds here even when FHWC fails ($\Rfree\leq\PermGroFac$), because the liquidity constraint blocks borrowing against unbounded human wealth.

## Sources

- [BufferStockTheory.md#prop-PFCExist](../../BufferStockTheory.md#prop-PFCExist)
- [BufferStockTheory.md#subsec-PFCon](../../BufferStockTheory.md#subsec-PFCon)
- [BufferStockTheory.md#eq-LiqConstrBinds](../../BufferStockTheory.md#eq-LiqConstrBinds)
- [BufferStockTheory.md#sec-ApndxLiqConstr](../../BufferStockTheory.md#sec-ApndxLiqConstr)

## bellman-ddsl correspondence

> *Reserved field — the bellman-ddsl perch/stage mapping is **deferred** for every concept in this atlas; the cross-repo bridge has not been authored. This is not a delivered correspondence.*

- perch: `(deferred)`
- stage: `(deferred)`
