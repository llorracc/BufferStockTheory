# Perfect Foresight Unconstrained Solution Requires FHWC

## Defining equation

Anchor: [`prop-pfUCFHWC`](../../BufferStockTheory.md#prop-pfUCFHWC)

$$
\text{Non-degenerate limiting solution exists} \iff \RNrmByG^{-1}<1 \text{ (FHWC) and } \RPFac<1 \text{ (RIC)}
$$

*In the unconstrained perfect-foresight problem, a limiting solution that is non-degenerate in the sense of def-nondegeneracy (consumption strictly positive and finite, value finite) exists if and only if both finite human wealth and return impatience hold.*

## Gloss

This proposition characterizes when the perfect-foresight problem *without* liquidity constraints (Assumption `ass-pfincome` in force) has a well-behaved limiting solution as the horizon recedes. "Non-degenerate" is meant in the sense of Definition `def-nondegeneracy`: the finite-horizon consumption functions must converge to a strictly positive, real-valued limit *and* the finite-horizon value functions must converge to a real-valued limit. That happens exactly when both the finite human wealth condition (FHWC, $\RNrmByG^{-1} = \PermGroFac/\Rfree < 1$) and the return impatience condition (RIC, $\RPFac < 1$) hold. Neither condition alone suffices.

The proof (Appendix `subsec-ApndxUCPF`) writes the finite-horizon rule as $\cFunc_{T-n}(\mNrm)=\MPCmin_{T-n}(\mNrm-1+\hNrm_{T-n})$, with $\MPCmin_{T-n}=(1-\RPFac)/(1-\RPFac^{n+1})$ and $\hNrm_{T-n}=(1-(\PermGroFac/\Rfree)^{n+1})/(1-\PermGroFac/\Rfree)$. If the RIC fails while the FHWC holds, the MPC goes to zero and consumption to $0$. If the FHWC fails while the RIC holds, human wealth is unbounded and consumption goes to $\infty$. Under both conditions the limit is $\bar{\cFunc}(\mNrm) = (\mNrm + \hNrm - 1)\MPCmin$ with $\MPCmin = 1 - \RPFac$, and the value converges to $\uFunc(\bar{\cFunc}(\mNrm))/(1-\RPFac)$, which is finite.

When both conditions fail, the product $\MPCmin_{T-n}\hNrm_{T-n}$ tends to $0$ or to $\infty$, except on the locus $\APFac=\PermGroFac$, where it equals $1$ at every horizon. On that locus $\cFunc_{T-n}(\mNrm)\to1$ for every $\mNrm$: in levels, the consumer spends permanent income. This limit is strictly positive and real-valued, so degeneracy shows only in the value: $\vFunc_{T-n}(\mNrm)=\uFunc(\cFunc_{T-n}(\mNrm))/\MPCmin_{T-n}\to-\infty$, because $1/\MPCmin_{T-n}=\sum_{k=0}^{n}\RPFac^{k}$ diverges. The "only if" direction therefore needs the value clause of the definition; with consumption alone it would be false on this locus. The proof in the appendix treats the case, but the paper's informal descriptions of non-degeneracy, in `sec-intro` and `subsec-Setup`, still mention only consumption (an open item in the audit of this proposition).

FHWC is *necessary* here because there are no constraints: in the unconstrained problem only finite human wealth can prevent infinite borrowing in the limit. This is the sharp point of contrast with the liquidity-constrained sibling result (proposition `prop-PFCExist`). There the constraint prevents infinite borrowing, so RIC alone suffices (or growth impatience, if RIC fails), and FHWC can be dispensed with.

## Relations

- **requires** [return-impatience-condition](return-impatience-condition.md) — RIC is one of the two jointly necessary-and-sufficient hypotheses; it keeps $\MPCmin = 1-\RPFac > 0$, ruling out the degenerate $\bar{\cFunc}=0$, and makes the limiting value $\uFunc(\bar{\cFunc})/(1-\RPFac)$ finite.
- **requires** [finite-human-wealth-condition](finite-human-wealth-condition.md) — FHWC is the other jointly necessary-and-sufficient hypothesis; it keeps $\hNrm$ finite, ruling out the degenerate $\bar{\cFunc}=\infty$.
- **requires** [nondegenerate-limiting-solution](nondegenerate-limiting-solution.md) — The proposition is stated in the sense of def-nondegeneracy; its value clause is what makes the knife-edge $\APFac=\PermGroFac\geq\Rfree$ (consumption limit $\equiv1$, value $\to-\infty$) degenerate.
- **contrasts-with** [pf-constrained-solution-exists](pf-constrained-solution-exists.md) — With a liquidity constraint (prop-PFCExist), the binding constraint prevents infinite borrowing, so RIC alone (or, if RIC fails, the PF-FVAC, which then implies GIC) suffices and FHWC is not required.
- **requires** [`ass-pfincome`](../../BufferStockTheory.md#ass-pfincome) — The result is stated for the normalized perfect-foresight income process used to define human wealth.

## Sources

- [BufferStockTheory.md#prop-pfUCFHWC](../../BufferStockTheory.md#prop-pfUCFHWC)
- [BufferStockTheory.md#subsec-ApndxUCPF](../../BufferStockTheory.md#subsec-ApndxUCPF)
- [BufferStockTheory.md#eq-cFuncPFUncAppx](../../BufferStockTheory.md#eq-cFuncPFUncAppx)
- [BufferStockTheory.md#def-nondegeneracy](../../BufferStockTheory.md#def-nondegeneracy)

## bellman-ddsl correspondence

> *Reserved field — the bellman-ddsl perch/stage mapping is **deferred** for every concept in this atlas; the cross-repo bridge has not been authored. This is not a delivered correspondence.*

- perch: `(deferred)`
- stage: `(deferred)`
