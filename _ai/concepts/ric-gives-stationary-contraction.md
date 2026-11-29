# Return Impatience Yields a Stationary Contraction (and What Is Lost Without It)

*Short form: **RIC-stationary remark***

## Defining equation

Anchor: [`remark-ricstationary`](../../BufferStockTheory.md#remark-ricstationary)

$$
\text{RIC} \implies \big(\MPCmin_{T-n}\geq \MPCmin>0\ \forall n\big)\ \text{so}\ \exists\,k:\ \TMap^{\MPCmin, \MPCmax_{T-k}}\ \text{is a \emph{stationary} contraction with}\ \vFunc_{T-n}=\TMap^{\MPCmin, \MPCmax_{T-k}}\vFunc_{T-n+1}\ \forall n>k;\quad \neg\text{RIC}\implies \MPCmin=0,\ \text{and}\ \TMap^{\MPCmin, \MPCmax_{T-k}}\ \text{degenerates to}\ \TMap^{0, \MPCmax_{T-k}}
$$

*If the return impatience condition holds, the minimal MPC is bounded away from zero for all horizons, so for large enough $k$ a single fixed (stationary) MPC-bounded Bellman operator $\TMap^{\MPCmin,\MPCmax_{T-k}}$ generates the entire tail of the finite-horizon value-function sequence; if return impatience fails, the minimal MPC is zero, the finite-horizon policies are no longer bracketed away from zero by a single positive lower share, and the paper's Berge-based self-map argument does not apply directly to the degenerate operator $\TMap^{0,\MPCmax_{T-k}}$.*

## Gloss

This remark sits immediately after the existence theorem [nondegenerate-solution-existence](#nondegenerate-solution-existence) (`thm-convgtobellman`) and contrasts the construction used there with what would be available under a stronger impatience assumption. The existence proof deliberately uses only [weak return impatience](#WRIC) (WRIC) together with [finite value of autarky](#FVAC), and as a consequence it must work with a *time-varying* family of MPC-bounded operators $\TMap^{\MPCmin_{T-n},\MPCmax_{T-n}}$ whose lower consumption share $\MPCmin_{T-n}$ can drift toward zero as the horizon recedes. The remark observes that if one instead *assumes* the full [return impatience condition](#RIC) (RIC), the minimal MPC is uniformly bounded below, $\MPCmin_{T-n}\geq\MPCmin>0$ for all $n$, and the analysis simplifies.

Concretely, RIC *implies* that for $k\in\mathbb{N}$ large enough a single *stationary* operator $\TMap^{\MPCmin,\MPCmax_{T-k}}$ — with fixed lower share $\MPCmin$ and fixed upper share $\MPCmax_{T-k}$ — is a contraction satisfying $\vFunc_{T-n}=\TMap^{\MPCmin,\MPCmax_{T-k}}\vFunc_{T-n+1}$ for every $n>k$. In that case the limiting value function is the fixed point of one contraction map and the standard Banach fixed-point picture applies to the tail of the sequence, rather than the Cauchy-sequence argument over operators with an eventually common modulus that the WRIC-only existence proof runs on top of Theorem `thm-cmap` ([contraction-mapping-consumption-bounds](#contraction-mapping-consumption-bounds)).

The second half of the remark says what is lost without RIC. The minimal MPC is then $\MPCmin=0$, so the finite-horizon policies are no longer bracketed away from zero by a single positive lower share, and the candidate stationary operator $\TMap^{\MPCmin,\MPCmax_{T-k}}$ degenerates to $\TMap^{0,\MPCmax_{T-k}}$, whose band of feasible consumption reaches down to zero. The paper's self-map argument, Claim [hiraguchi-continuity](#hiraguchi-continuity), requires a strictly positive lower share, and it no longer applies directly: with the lower share at zero the feasibility correspondence is no longer compact-valued (the obstruction catalogued in Section [](#subsubsec-challengesDP) for $\mNrm\mapsto(0,\mNrm)$), so Berge's Maximum Theorem cannot be invoked as it stands. The remark names the route around this: under $\CRRA>1$ the Inada condition $\uFunc(0^{+})=-\infty$ would have to be invoked to keep the maximizer interior. The remark thus describes a limit of the paper's proof method, not a failure of the operator to be defined. The existence theorem sidesteps the issue by working with the time-varying operators, each of which has a strictly positive lower share at every finite horizon; the stationary-operator route is what RIC would buy, while existence itself needs only WRIC and finite value of autarky.

## Relations

- **requires** [return-impatience-condition](return-impatience-condition.md) — RIC is precisely the hypothesis that forces $\MPCmin_{T-n}\geq\MPCmin>0$ for all $n$, which is what makes the single stationary operator $\TMap^{\MPCmin,\MPCmax_{T-k}}$ a contraction to which the paper's self-map and contraction results apply; the remark is a statement about what RIC adds.
- **contrasts-with** [weak-return-impatience-condition](weak-return-impatience-condition.md) — Under only WRIC the lower share $\MPCmin_{T-n}$ can drift to zero, forcing the time-varying operators of thm-convgtobellman; RIC replaces this with one fixed-share stationary contraction.
- **contrasts-with** [contraction-mapping-consumption-bounds](contraction-mapping-consumption-bounds.md) — thm-cmap proves the WRIC operators are eventually contractions with a common modulus (the basis of a Cauchy-sequence argument); this remark notes that RIC upgrades that to a genuinely stationary contraction $\TMap^{\MPCmin,\MPCmax_{T-k}}$ acting on the whole tail.
- **implied-by** [nondegenerate-solution-existence](nondegenerate-solution-existence.md) — The remark is appended to thm-convgtobellman and qualifies its proof strategy: it explains why the theorem uses WRIC-style time-varying bounded operators rather than the stationary contraction that RIC would permit.
- **requires** [`subsubsec-challengesDP`](../../BufferStockTheory.md#subsubsec-challengesDP) — The remark's account of what is lost without RIC recalls the non-compact-valued feasibility correspondence $\mNrm\mapsto(0,\mNrm)$ documented there: with a zero lower share the Berge-based self-map argument (clm-hiraguchi_cont) no longer applies directly, and the Inada condition $\uFunc(0^{+})=-\infty$ would be needed to keep the maximizer interior.

## Sources

- [BufferStockTheory.md#remark-ricstationary](../../BufferStockTheory.md#remark-ricstationary)
- [BufferStockTheory.md#thm-convgtobellman](../../BufferStockTheory.md#thm-convgtobellman)
- [BufferStockTheory.md#subsubsec-challengesDP](../../BufferStockTheory.md#subsubsec-challengesDP)

## bellman-ddsl correspondence

> *Reserved field — the bellman-ddsl perch/stage mapping is **deferred** for every concept in this atlas; the cross-repo bridge has not been authored. This is not a delivered correspondence.*

- perch: `(deferred)`
- stage: `(deferred)`
