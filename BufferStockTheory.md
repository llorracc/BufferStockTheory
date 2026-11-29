---
title: Theoretical Foundations of Buffer Stock Saving
short_title: BufferStockTheory
authors:
- name: Christopher D Carroll
- name: Akshay Shanker
keywords:
- Precautionary saving
- buffer stock saving
- marginal propensity to consume
- permanent income hypothesis
- income fluctuation problem
jel_codes:
- D81
- D91
- E21
abstract: This paper builds foundations for rigorous and intuitive understanding of ‘buffer stock’ saving behaviour that can emerge in {cite:t}`bewleyPIH`-like economies. After describing conditions under which a consumption function exists, the paper articulates stricter ‘Growth Impatience’ conditions sufficient to guarantee the existence of a buffer-stock target — either at the population level, or for individual consumers. Together, these analytical results, along with the included numerical illustrations, constitute a comprehensive toolkit for understanding buffer stock saving.
acknowledgements: The paper’s results [can be automatically reproduced](https://econ-ark.github.io/nbreproduce) using the [Econ-ARK](https://econ-ark.org) toolkit, which can be cited per our references ({cite:t}`carroll_et_al-proc-scipy-2018`); for reference to the toolkit itself see [Acknowledging Econ-ARK](https://econ-ark.org/acknowledging). Thanks to the [Consumer Financial Protection Bureau](https://consumerfinance.gov) for funding the original creation of the [Econ-ARK](https://econ-ark.org) toolkit; and to the [Sloan Foundation](https://sloan.org) for funding Econ-ARK’s [extensive further development](https://sloan.org/grant-detail/8071) that brought it to the point where it could be used for this project. The toolkit can be cited with its digital object identifier, [10.5281/zenodo.1001067](https://doi.org/10.5281/zenodo.1001067), as is done in the paper’s own references as {cite:t}`carroll_et_al-proc-scipy-2018`. Thanks to Will Du, James Feigenbaum, Joseph Kaboski, Miles Kimball, Qingyin Ma, Misuzu Otsuka, Damiano Sandri, John Stachurski, Adam Szeidl, Alexis Akira Toda, Metin Uyanik, Mateo Velásquez-Giraldo, Weifeng Wu, Jiaxiong Yao, and Xudong Zheng for comments on earlier versions of this paper, John Boyd for help in applying his weighted contraction mapping theorem, Ryoji Hiraguchi for extraordinary mathematical insight that improved the paper greatly, David Zervos for early guidance to the literature, and participants in a seminar at the Johns Hopkins University, a presentation at the 2009 meetings of the Society of Economic Dynamics for their insights, and at a presentation at the Australian National University.
---

% Written from the LaTeX by tools/build-myst/tex2myst.py; don't edit it. Edit the .tex
% and run `make myst`. The math keeps its macros, defined in mystmd-math-macros.yml.

(links)=
The paper’s results [can be automatically reproduced](https://llorracc.github.io/nbreproduce) using the [Econ-ARK](https://econ-ark.org) toolkit by executing the [notebook](https://econ-ark.org/materials/bufferstocktheory); for reference to the toolkit itself see [Acknowledging Econ-ARK](https://econ-ark.org/acknowledging). Thanks to the [Consumer Financial Protection Bureau](https://consumerfinance.gov) for funding the original creation of the [Econ-ARK](https://econ-ark.org) toolkit; and to the [Sloan Foundation](https://sloan.org) for funding Econ-ARK’s [extensive further development](https://sloan.org/grant-detail/8071) that brought it to the point where it could be used for this project. The toolkit can be cited with its digital object identifier, [https://doi.org/10.5281/zenodo.1001067](https://doi.org/10.5281/zenodo.1001067), as is done in the paper’s own references as {cite:t}`carroll_et_al-proc-scipy-2018`. Thanks to Will Du, James Feigenbaum, Joseph Kaboski, Miles Kimball, Qingyin Ma, Misuzu Otsuka, Damiano Sandri, John Stachurski, David Stern, Adam Szeidl, Alexis Akira Toda, Metin Uyanik, Mateo Velásquez-Giraldo, Weifeng Wu, Jiaxiong Yao, and Xudong Zheng for comments on earlier versions of this paper, John Boyd for help in applying his weighted contraction mapping theorem, Ryoji Hiraguchi for extraordinary mathematical insight that improved the paper greatly, David Zervos for early guidance to the literature, and participants in a seminar at the Johns Hopkins University, a presentation at the 2009 meetings of the Society of Economic Dynamics for their insights, and at a presentation at the Australian National University. Shanker gratefully acknowledges research support from the Australian Research Council (ARC LP190100732) and ARC Centre of Excellence in Population Ageing Research (CE17010005).

(sec-intro)=
# Introduction

The precautionary motive to save springs from the fact that extra resources improve a consumer’s ability to buffer spending against shocks.
A consumer who, in the absence of shocks, would be impatient enough to plan to spend down their resources, will (when shocks are present) experience an intensifying precautionary motive as their buffering capacity shrinks.
The result of this competition between impatience and ‘prudence’ {cite:p}`kimball:smallandlarge` has been described, starting with {cite:t}`deatonLiqConstr`, as ‘buffer stock saving,’ with a ‘target’ defined[^in-carroll-brookings] as the point where the precautionary motive to accumulate becomes exactly strong enough to counter the impatience motive to decumulate.

The logic of buffer stock saving underpins key findings in heterogeneous-agent (HA) macroeconomics.
For example, it can explain why, during the Great Recession, middle-class consumers cut spending more than the poor or the rich {cite:p}`kmpHandbook`.
Buffer stock saving also can explain why consumption growth tracks income growth over much of the life cycle,[^note-2] rather than being determined solely by preferences and interest rates as Irving {cite:t}`fisherInterestTheory` had proposed.

Buffer stock saving models are neither a subset nor a superset of the closely-related class of {cite:t}`bewleyPIH` models (or, more generically, ‘income fluctuation’ problems {cite:p}`schectman:fluctuation`; we will use the terms ‘Bewley model’ and ‘income fluctuation problem’ interchangeably).
That is, not all Bewley models with fluctuating income exhibit buffer stock saving, and not all models that exhibit buffer stock saving satisfy the mathematical assumptions that guarantee boundedness of marginal marginal utility imposed by Schechtman or Bewley (and inherited by almost all of the subsequent literature through to the recent contributions of {cite:t}`mstIncFluct,maUnboundedDP`).

The purpose of this paper is to provide a comprehensive statement and explanation of the conditions under which buffer stock saving arises in a class of problems broader in important respects than Bewley models. Specifically, we consider the problem of an agent who is subject to a Friedman-Muth(-Zeldes) income process incorporating permanent shocks to noncapital income {cite:p}`friedmanATheory,muthOptimal,zeldesStochastic` in addition to the transitory shocks traditionally examined in the income fluctuation literature,[^it-is-our]
and who does not face an ‘artificial’ borrowing constraint (a constraint that prohibits borrowing even when the loan could certainly be repaid).

In the course of proving our main theoretical results, we define a variety of alternative measures of ‘patience’ – an intuitive term that nonetheless has had multiple interpretations in the literature. Different measures of impatience guarantee two kinds of theoretical results: The existence of a nondegenerate limiting consumption function, and the existence of a buffer stock ‘target’.

#### Patience Requirements for Nondegeneracy

We will define the ‘limiting’ consumption function as the limit of the sequence of consumption rules constructed by iterating backward from a terminal period $T$, and we will say that this limiting function is ‘nondegenerate’ if it exists, is real-valued, and is strictly positive for every reachable circumstance the consumer could be in, and the corresponding limiting value function is finite.

When an artificial borrowing constraint is imposed and noncapital income is stationary – it is subject to no permanent shocks and exhibits no long-term growth – our problem coincides with a standard ‘income fluctuation problem.’ But our new proof methods in this paper’s first main contribution, allows us also to solve models where permanent income is unbounded above and below and there is no artificial constraint.

As noted by {cite:t}`szeidlInvariant`, the impatience condition $(\Rfree \DiscFac) < 1$ that is commonly imposed in Bewley models to guarantee existence and stability of the stochastic distributions is in general not necessary nor sufficient for ensuring the existence of a non-degenerate limiting solution.

For instance, in the unconstrained perfect foresight version of our problem, one type of degeneracy arises if permanent income perpetually grows faster than the rate at which it is discounted: With no limiting upper bound to the PDV of future income and no borrowing constraint, there is no upper bound to limiting consumption. Imposition of a ‘Finite Human Wealth’ condition ($\PermGroFac < \Rfree$), where the growth factor of permanent income ($\PermGroFac$) is strictly dominated by the discount factor ($\Rfree$), is required to prevent this. Another type of degeneracy arises if preferences fail the ‘return impatience’ condition: $\APFacRaw/\Rfree < 1$, where $\CRRA$ is the coefficient of relative risk aversion. Without return impatience, the limiting consumption function is zero everywhere. Thus, both of these conditions are necessary for the existence of a nondegenerate limiting solution (on the knife-edge where $\APFacRaw=\PermGroFac\geq\Rfree$, consumption has a finite positive limit, but the value diverges).

Intuition would suggest that, by activating the precautionary saving motive, introduction of the Friedman-Muth stochastic income process might necessitate a stronger degree of impatience to avoid degeneracy. In fact, we show that the required impatience condition is *weaker*, for reasons that follow from the lack of an artificial borrowing constraint and the presence of a ‘natural’ borrowing constraint,[^the-natural-constraint] (which has the additional effect of eliminating the need to impose the Finite Human Wealth condition). We further demonstrate that the artificial constraint emerges as the limit, as a certain parameter goes to zero, of the natural constraint. This provides an intuitive conceptual bridge between the two.

In the existing literature going all the way back to {cite:t}`fisherInterestTheory`,[^fisherinteresttheory-in-ch] time preference ‘$\DiscFac$’ and patience have often been treated as synonymous.

However, we show that, in the presence of nonstationary permanent income, the corresponding generalized mathematical steps yield a [‘finite value of autarky’](#ass-FVAC) condition that incorporates both $\DiscFac$ and characteristics of the income growth process. The fact that the generalized condition involves terms other than $\DiscFac$ undermines the temptation to identify ‘patience’ solely with the pure time preference factor. We therefore propose that henceforth the literature should deprecate use of the term ‘patience’ unadorned with any adjective identifying precisely which *kind* of patience is under consideration.

One such kind of patience is [absolute patience](#APFacDefn), $\APFacRaw$, which is the rate at which the consumer is willing to move consumption forward without any precautionary saving motive (under perfect foresight). Importantly, we show that for a consumer to have a non-degenerate value function in the limit as the planning horizon recedes, [absolute patience](#APFacDefn) cannot exceed *both* the market return factor $\Rfree$ and the expected income growth factor $\PermGroFac.$
(Growth impatience must hold if return impatience fails and vice-versa.)
When both growth impatience and return impatience fail, the limiting consumption function is either $\cFunc=0$ or $\cFunc=\infty$.

#### Patience Requirements and the Existence of Buffer Stock Targets

Once we have established the existence of a non-degenerate solution, the second (and more important) main result of the paper is to identify conditions under which buffer stock ‘targets’ exist, for individual consumers or in the aggregate.

The appropriate definition of a buffer stock ‘target’ turns out to depend on whether we are interested in the microeconomic behavior of individual consumers, or the aggregate behavior of the entire population of consumers.
The requirement for the existence of an individual target is [‘strong growth impatience,’](#GICMod) ($\Ex[\APFacRaw/\PermGroFacRnd] < 1$) which prevents the ratio of a household’s market resources $(\mLvl)$ to permanent income $(\pLvl)$ (‘normalized market resources’ $\mNrm = \mLvl/\pLvl$) from growing without bound.
Specifically, strong growth impatience guarantees that at some large-enough value $\mNrm = \acute{\mNrm}$ it must be the case that the expectation of next period’s $\mNrm$ is less than this period’s: (if $\mNrm_{t} > \acute{m}$, then $\Ex_{t}[\mNrm_{t+1}] < \mNrm_{t}$).
This turns out to guarantee that normalized market resources eventually revert back toward a target.

A weaker requirement, [‘growth impatience,’](#GICRaw) ensures the existence of an aggregate buffer stock target even when individual target ratios are unbounded.
Growth impatience requires the ratio of [absolute patience](#APFacDefn) to the *expected* growth factor of permanent income to be less than one: $\APFacRaw/\PermGroFac < 1$.

As {cite:t}`harmenbergInvariant` points out, a stationary distribution of market resources, weighted by permanent income still exists under growth impatience.
The trick to understanding how there can be an aggregate target even when there is no individual target is to realize that one reason that $\mLvl/\pLvl$ can grow is that individuals can have negative shocks to $\pLvl$. But the people whose ratio grows because their $\pLvl$ shrinks by definition account for a smaller portion of the *level* of aggregate permanent income. That is, even as their $\mNrm$ rises they become smaller contributors to the aggregate economy.
[^the-papers-insights]

Thus in the aggregate, even with a fixed interest rate that differs from the time preference rate, a small open economy populated by buffer stock consumers has a balanced growth path in which growth rates of consumption, income, and market resources match the exogenous growth rate of aggregate permanent income (equivalent, here, to productivity growth).
In the terms of {cite:t}`schmitt2003closing`, buffer stock saving is an appealing method of ‘closing’ a small open economy model, because it requires no *ad-hoc* assumptions.
Not even borrowing constraints.

(DiffFromLit)=
#### Relationship to Literature

Although the elements of buffer stock saving behavior were informally articulated by {cite:t}`friedmanATheory`, the term was introduced to the literature by {cite:t}`deatonLiqConstr` to describe the behavior of liquidity-constrained impatient consumers with transitory income shocks.[^deatonliqconstr-also-showed] {cite:t}`carroll:brookings` showed (numerically) that buffer stock saving could arise even in the absence of borrowing constraints, and defined the individual buffer stock ‘target’ as the point where a measure of normalized resources is expected to stay the same.

Traditional Bellman approaches to showing existence rely on assumptions that guarantee the boundedness of utility and marginal utility {cite:p}`slpMethods`.[^our-crra-utility]
The results by {cite:t}`mstIncFluct,maUnboundedDP` are the most general we are aware of that tackle income fluctuation problems, and can be specialized to show existence in a model one step away from our normalized model with a stochastic rate of return and stochastic effective discount factor. The discrepant step is that they impose an artificial constraint and positive minimum value of income; this bounds utility from below (it can never be lower than the marginal utility of consumption) and thus cannot be applied here.

Our approach to constructing the weighted-norm space of value functions uses results on unbounded dynamic programming by {cite:p}`jboydWeighted`.[^ashomogeneous-showed-how] Our approach differs from previous approaches in its use of limiting marginal propensities to consume to construct per-period bounds on the Bellman operator.
Moreover, our patience restrictions are grounded in intuitive economic ideas (rather than abstract mathematical assumptions) that arise naturally in the presence of permanent income uncertainty and growth.
To the best of our knowledge, these economic mechanisms have not been explored elsewhere.

Our discussion of aggregate results builds on {cite:t}`szeidlInvariant` and {cite:t}`harmenbergInvariant` who give results on the existence and convergence of stationary wealth distributions that apply to the model presented here.
While their conditions for stationarity relate to [growth impatience](#GICRaw) and [strong growth impatience,](#GICMod) our objective is to establish existence of stable buffer stock targets, which is relatively easily tested empirically, rather than to establish stationarity of distributions, which is much harder to imagine testing with empirical data.

(sec-Theory)=
# Theoretical Foundations

This section formalizes the consumer income fluctuation problem and proves the existence of a limiting non-degenerate solution. In doing so, we also introduce our consumer patience conditions and use them to derive the consumer’s MPCs. The MPCs are formulae, for any period $t$ earlier than the terminal period $T$, for the maximum and minimum MPCs as wealth approaches zero and infinity. If the environment is that of an infinite-horizon ‘income fluctuation problem,’ our formulae yield the limiting upper and lower bounds of the limiting non-degenerate solution.

We first state the finite horizon problem and then define the limiting solution as the limit of finite horizon solutions as the terminal period becomes arbitrarily distant. This way, the economic intuition of limiting consumer behaviour can be directly linked to consumer behaviour in life-cycle models (see {cite:t}`gpLifeCycle` for an instance where buffer stock saving is discussed in the context of a life-cycle model). Nonetheless for the class of problems we consider, a non-degenerate limiting solution, if it exists, is mathematically equivalent ({cite:t}`bertsekas2012dynamic`, Ch. 1.) to a stationary solution to an infinite stochastic sequence problem commonly used in the literature (for example, {cite:t}`mstIncFluct`).

(subsec-Setup)=
## Setup

We start by stating the consumer problem with permanent income growth in levels and then normalize by permanent income. The normalized problem then becomes the subject of our formal results in the paper.

Our time index $t$ can take on values in $\{T,T-1,T-2,\dots \}$. We assume that our consumer has a Constant Relative Risk Aversion (CRRA) per-period utility function, $\uFunc(c)=\frac{c^{1-\CRRA}}{1-\CRRA}$, where $\CRRA>1$. The term $\DiscFac$ is the (strictly positive) discount factor. In each period $t$, the consumer faces independently and identically distributed (iid) income shocks, with the permanent shock given by $\permShk_{t} \in \Reals_{++}$ and the transitory shock by $\tranShkAll_{t} \in \Reals_{+}$.[^formally-we-assume]

In each $t$, the finite horizon value function for the problem in levels will be denoted by $\vFuncLvl_{t}$, with $\vFuncLvl_{t}\colon \Reals_{++}^{2}\rightarrow \Reals$. Value, $\vFunc_{t}(\mLvl_{t}, \permLvl_{t})$, depends on two strictly positive state variables: ‘market resources’ $\mLvl_{t}$ and permanent income $\permLvl_{t}$.
After the terminal period, we assume the consumer cannot die in debt:

```{math}
:label: eq-NoDebtAtDeath
:enumerator: 1
\cLvl_{T} \leq  \mLvl_{T} .
```

Letting $\vFuncLvl_{T+1} = 0$, it follows that the value function for the terminal period satisfies $\vFuncLvl_{T} = \uFunc(\mNrm_{T})$.
For $t<T$, the finite-horizon value functions are recursively defined by:

```{math}
:label: eq-levelRecProblem
:enumerated: false
\begin{gathered}\begin{aligned}
\vFuncLvl_{t}(\mLvl_{t}, \permLvl_{t})\colon & = \max_{0 < \cLvl_{t} \leq \mLvl_{t}} \uFunc(\cLvl_{t}) + \DiscFac \Ex_{t}\vFuncLvl_{t+1}(\mLvl_{t+1}, \permLvl_{t+1}), \qquad (\mLvl_{t}, \permLvl_{t})\in \Reals_{++}^{2}
\end{aligned}\end{gathered}
\tag{$\mathscr{P}_{L}$}
```

(DBCparts)=
where i) $\cLvl_{t}$ is the level of consumption at time $t$, ii) $\Ex_{t}$ is the expectation operator over the shocks $\permShk_{t+1}$ and $\tranShkAll_{t+1}$, and iii) $\mLvl_{t+1}$ is determined from this period’s $\mLvl_{t}$ and choice of $\cLvl_{t}$ as follows:[^for-maximal-clarity]

```{math}
:label: eq-DBCparts
:enumerator: 2
\begin{aligned}
\aLvl_{t}     & = \mLvl_{t}-\cLvl_{t}  \\
\kLvl_{t+1}   & = \aLvl_{t} \\
\permLvl_{t+1}  & = \permLvl_{t} \underbrace{\PermGroFac\permShk_{t+1}}_{:= \Rnd{\PermGroFac}_{t+1}} \\
\mLvl_{t+1}  & =   \underbrace{\Rfree \kLvl_{t+1}}_{:= \bLvl_{t+1}}  +\underbrace{\permLvl_{t+1}\tranShkAll_{t+1}}_{:= \Rnd{\yLvl}_{t+1}}.
\end{aligned}
```

The consumer’s assets at the end of $t$, $\aLvl_{t}$, translate one-for-one into capital $\kLvl_{t+1}$ at the beginning of the next period.
In turn, $\kLvl_{t+1}$ is augmented by a fixed interest factor $\Rfree>0$ to become the consumer’s financial (‘bank’) balances $\bLvl_{t+1} = \Rfree \kLvl_{t+1}$. ‘Market resources,’ $\mLvl_{t+1}$, are the sum of financial wealth $\Rfree \kLvl_{t+1}$ and noncapital income $\yLvl_{t+1}=\permLvl_{t+1}\tranShkAll_{t+1}$ (permanent noncapital income $\permLvl_{t+1}$ multiplied by the transitory shock $\tranShkAll_{t+1}$).
Permanent noncapital income $\permLvl_{t+1}$ is derived from $\permLvl_{t}$ by application of a growth factor $\PermGroFac>0$,[^a-time-varying] modified by the permanent income shock $\permShk_{t+1}$,[^while-much-of] and the resulting idiosyncratic growth factor for permanent income is written as $\Rnd{\PermGroFac}_{t+1}$.

Letting $n$ denote the planning horizon, the finite-horizon problems furnish a sequence of value functions $\{\vFuncLvl_{T},\vFuncLvl_{T-1},\ldots,\vFuncLvl_{T-n}\}$ and associated consumption functions $\{\cFuncLvl_{T},\cFuncLvl_{T-1},\ldots,\cFuncLvl_{T-n}\}$.
The limiting consumption function, denoted by $\usual{\cFuncLvl}(\mLvl,\permLvl) = \lim\limits_{n \rightarrow \infty} \cFuncLvl_{T-n}(\mLvl,\permLvl)$, will be called a ‘non-degenerate limiting solution’ if neither $\usual{\cFuncLvl}=0$ everywhere (for all $(\mLvl,\permLvl)$) nor $\usual{\cFuncLvl}=\infty$ everywhere, and the limiting value function is finite; Definition [1](#def-nondegeneracy) states this precisely for the normalized problem.

Before turning to the normalized problem, we present the income process and its implications for the consumer problem.
The following assumption defines the income process.

:::{prf:assumption} Friedman-Muth Income Process
:label: ass-shocks
:enumerator: I.1

For each $t$:

1. The permanent shock, $\permShk_{t}$, satisfies $\Ex[{\permShk}_{t}]=1$ and $\permShk_{t}\in [\permShkIndMin,\permShkIndMax]$ s.t. $0 < \permShkIndMin \leq 1$ and $1 \leq \permShkIndMax < \infty$.

2. The transitory shock, $\tranShkAll_{t}$, satisfies:

   ```{math}
   :label: eq-TranShkDef
   :enumerator: 3
   \tranShkAll_{t}=
   \begin{cases}
   0\phantom{_{t+1}/\pNotZero} & \text{with probability $\pZero > 0$} \\
   \tranShkEmp_{t}/\pNotZero      & \text{with probability $\pNotZero  $}, \end{cases}
   ```

   for iid random variable $\tranShkEmp_{t}$, with $\Ex[{\tranShkEmp}_{t}]=1$ and $\tranShkEmp_{t} \in [\Min{\tranShkEmp}, \bar{\tranShkEmp}]$ s.t.
   $\tranShkEmpMin >0$ and $\Min{\tranShkEmp} \leq 1 \leq \Max{\tranShkEmp} < \infty$.

3. The sequence $\{\permShk_{t},\tranShkAll_{t}\}$ is iid, and $\permShk_{t}$ and $\tranShkAll_{t}$ are independent of each other.
:::

#### Bounded support.

The constraints $0 < \permShkIndMin \leq \permShkIndMax < \infty$ and $0 < \tranShkEmpMin \leq \Max{\tranShkEmp} < \infty$ in Assumption [I.1](#ass-shocks) imply that both shocks have *bounded support*: $\permShk$ is supported on the compact interval $[\permShkIndMin,\permShkIndMax]\subset\Reals_{++}$, and (conditional on the consumer being employed) $\tranShkEmp$ is supported on the compact interval $[\tranShkEmpMin,\Max{\tranShkEmp}]\subset\Reals_{++}$.
This excludes lognormal and other unbounded-support specifications studied elsewhere[^rabaultborrowing-and-lsincfluct] but is consistent with all standard discretizations of unbounded distributions onto a finite grid (Gauss–Hermite, equiprobable, etc.).
Boundedness is used in the proofs (in the appendices) as a technical convenience: it bounds the integrands when limits and derivatives are taken inside expectations.
The natural borrowing constraint does not depend on it; it comes from the zero-income event described next.

Following {cite:t}`zeldesStochastic`, the income process incorporates a small probability $\pZero$ that income will be zero (a ‘zero-income event’).
At date $T-1$, the (strictly positive) probability $q$ of zero income in period $T$ will prevent the consumer from spending all resources, because saving nothing would mean arriving in the following period with zero bank balances and thus facing the possibility of being required to consume 0, which would yield utility of $-\infty$.
This logic holds recursively from $T-1$ back, so the consumer will never spend everything, giving rise to what {cite:t}`aiyagari:ge` dubbed a ‘natural borrowing constraint.’[^we-specify-zero] (Thus, the upper-bound constraint on consumption in the problem [($\mathscr{P}_{L}$)](#eq-levelRecProblem) will not bind.)

(PDV)=
The model looks more special than it is.
In particular, a positive probability of zero-income events may seem objectionable (despite empirical support).
However, a nonzero minimum value of $\tranShkAll$ (motivated, say, by the existence of unemployment insurance) can be handled by capitalizing the present discounted value (PDV) of minimum income into current market assets.[^so-long-as]
Without permanent shocks, that transforms the model back into this one.
With permanent shocks it does not, but Appendix [](#sec-ApndxPositiveMinimumIncome) shows that our results still hold, with market resources measured from the resulting natural borrowing limit and with $\pZero$ replaced by the probability that minimum income and the lowest permanent shock occur together (which may be zero, in which case the maximal MPC is one and the borrowing limit can be reached), provided that $\PermGroFac\permShkIndMin<\Rfree$.
And no key results would change if the transitory shocks were persistent but mean-reverting (instead of iid). Also, the assumption of a positive point mass for the worst realization of the transitory shock is inessential, but simplifies the proofs and is a powerful aid to intuition.

(subsubsec-ratio)=
### Normalized Problem

Let nonbold variables be the boldface counterpart normalized by $\permLvl_{t}$, allowing us to reduce the number of states from two ($\mLvl$ and $\permLvl$) to one $(\mNrm = \mLvl/\permLvl)$.
Now, in a one-time deviation from the notational convention established in the last sentence, define nonbold ‘normalized value’ not as $\vLvl_{t}/\permLvl_{t}$ but as $\vNrm_{t} = \vLvl_{t}/\permLvl_{t}^{1-\CRRA}$, because this allows us to write nonbold $\vFunc_{t}$, with $\vFunc_{t}\colon \Reals_{++}\rightarrow \Reals$, to denote the ‘normalized value function’:

```{math}
:label: eq-veqnNrmRecBellman
:enumerated: false
\begin{aligned}
\vFunc_{t}(\mNrm_{t})  & = \max_{0<\cNrm_{t}< \mNrm_{t}}~  \uFunc(\cNrm_{t}) +\DiscFac \Ex_{t}[\Rnd{\PermGroFac}_{t+1}^{1-\CRRA}\vFunc_{t+1}({\mNrm}_{t+1})],\qquad  \mNrm_{t}\in \Reals_{++}\\
& \mbox{s.t.}
\\ {\aNrm}_{t}  & = \mNrm_{t}-c_{t}
\\ {\bNrm}_{t+1} & = \aNrm_{t} \Rfree/\Rnd{\PermGroFac}_{t+1} = ~  \RNrmByGRnd_{t+1}\aNrm_{t} \\ \mNrm_{t+1}  & = \bNrm_{t+1} +\tranShkAll_{t+1} ,
\end{aligned}  \tag{$\mathscr{P}_{N}$}
```

where $\RNrmByGRnd_{t+1}\colon = (\Rfree/\PermGroFacRnd_{t+1})$ is a ‘permanent-income-growth-normalized’ return factor.[^we-omit-from] (Appendix [](#sec-recoverLevels) explains how the solution to the original problem in levels can be recovered from the normalized problem.)

The time $t$ normalized consumption *policy function* for the finite-horizon problem, $\cFunc_{t}$, is defined by:

```{math}
:label: eq-cfunceq1
:enumerator: 4
\begin{aligned}
\cFunc_{t}(\mNrm_{t})\colon & = \argmax_{0<\cNrm_{t}< \mNrm_{t}}~  \uFunc(\cNrm_{t}) +\DiscFac \Ex_{t}[\Rnd{\PermGroFac}_{t+1}^{1-\CRRA}\vFunc_{t+1}(\mNrm_{t+1} )].
\end{aligned}
```

The normalized problem’s first order condition becomes:

```{math}
:label: eq-scaledeuler
:enumerator: 5
\begin{gathered}\begin{aligned}
c_{t}^{-\CRRA}  & = \Rfree \DiscFac \Ex_{t}[ \Rnd{\PermGroFac}_{t+1}^{-\CRRA} \cNrm_{t+1}^{-\CRRA}].
\end{aligned}\end{gathered}
```

(Definition-of-a-Nondegenerate-Solution-and-Bellman)=
Since our main results pertain to the normalized problem, we define the limiting non-degenerate solution to the normalized problem formally.

:::{prf:definition} Non-degenerate Limiting Solution
:label: def-nondegeneracy
:enumerator: 1

[$\mathscr{P}_{N}$](#eq-veqnNrmRecBellman) has a non-degenerate limiting solution if there exists $\usual{\cFunc}$, with $\usual{\cFunc}\colon \Reals_{++}\rightarrow \Reals_{++}$, and $\usual{\vFunc}$, with $\usual{\vFunc}\colon \Reals_{++}\rightarrow \Reals$, such that:

```{math}
:enumerated: false
\begin{gathered}\begin{aligned}
\usual{\cFunc}(\mNrm) =  \lim_{n \rightarrow \infty} \cFunc_{T-n}(\mNrm), \quad \usual{\vFunc}(\mNrm)  =  \lim_{n \rightarrow \infty} \vFunc_{T-n}(\mNrm), \qquad \mNrm \in \Reals_{++} .
\end{aligned}\end{gathered}
```
:::

(Stationary-Bellman-Operator)=
We use $\TMap$ to denote the stationary Bellman operator for the normalized problem.
To define $\TMap$, let $\RNrmByGRnd \colon = \Rfree/\PermGroFacRnd$ and let $\TMap$ denote the mapping $\vFunc_{t+1} \mapsto \vFunc_{t}$ given by Problem [$\mathscr{P}_{N}$](#eq-veqnNrmRecBellman):

```{math}
:label: eq-maintmap
:enumerator: 6
\TMap \vFunc_{t+1}(\mNrm) = \max_{\cNrm \in (0, \mNrm) }  \left\{
\uFunc(c) + \DiscFac\Ex\Rnd{\PermGroFac}^{1-\CRRA}\vFunc_{t+1}(\RNrmByGRnd(m - c) + \tranShkAll)
\right\}, \quad m \in \Reals_{++}.
```

The mapping $\mNrm\mapsto (0, \mNrm)$ defines the feasibility correspondence.
To define $\TMap$, we excluded the boundary of the feasible values that consumption can take ($0$ and $\mNrm$) to ensure the maximand above is real-valued for all feasible values of consumption.
It is straightforward to show (using the Bellman Principle of Optimality) that a finite valued solution, $\vFunc$, to the functional equation $\TMap\vFunc = \vFunc$ defines a [limiting non-degenerate solution](#Definition-of-a-Nondegenerate-Solution-and-Bellman).
However, because the feasibility correspondence does not include the boundary of feasible consumption, existing dynamic programming arguments cannot be used to show that such a solution (a fixed point to $\TMap$) exists.

(subsubsec-challengesDP)=
### Dynamic Programming Challenges

 (challengesDP)=
 Standard dynamic programming {cite:p}`stachurski2022` works by showing that $\TMap$ is a well-defined contraction map on a Banach space, which would allow us to conclude that the sequence of value functions given by Problem [$\mathscr{P}_{N}$](#eq-veqnNrmRecBellman) converges to a fixed point of $\TMap$, a non-degenerate solution.
At first, we must contend with the fact that both $\uFunc$ and $\vFunc$ are unbounded below.
We resolve unboundedness by constructing a weighted-norm (see below).
Setting aside unboundedness, the natural liquidity constraint introduces a more pernicious challenge related to continuity: $\TMap$ will not a be well defined self-map on a vector space of continuous functions.
In particular, we cannot assert $\TMap$ maps continuous functions to continuous functions since the feasiblility correspondence $\mNrm\mapsto (0, \mNrm)$ is not compact-valued.

:::{prf:remark}
:label: remark-notCompact
:enumerator: 1

Since the correspondence $\mNrm\mapsto (0, \mNrm)$ is not compact valued, the conditions of Berge’s Maximum Theorem (Lemma 1, {cite:t}`Jaskiewicz2011`) fail and $\TMap \fFunc$ may not be continuous for continuous $\fFunc$.
:::

If we reintroduce the boundary points $0$ and $\mNrm$ to the feasibility correspondence, the operator $\TMap$ will be able to map upper semicontinuous functions to upper semicontinuous functions (Lemma 1, {cite:t}`Jaskiewicz2011`).
However, $\vFunc$ must now be defined on $\Reals_{+}$ and take on values in $\mathbb{R}_{+}\cup\{-\infty\}$ and spaces of such functions will not be a vector space.
The approach taken by {cite:t}`Ma2022` is to impose an artificial liquidity constraint, which yields a real-valued continuation value, even if $\cNrm= \mNrm$, and forces the value function to be bounded below as a function of end-of-period assets.
This allows {cite:t}`Ma2022` to define a functional operator within which the feasibility correspondence is the compact interval $[0, \mNrm]$.
Without an artificial constraint, no such strategy is possible.[^the-challenge-of]

A related approach, which uses Euler operators is used by {cite:t}`mstIncFluct`.
While {cite:t}`mstIncFluct` also assume an artificial liquidity constraint to bound the marginal utility of consumption, it is useful to consider how the structure of our model relates to theirs once the artificial liquidity constraint is imposed.

:::{prf:remark}
:label: remark-stochdiscMST
:enumerator: 2

If $\pZero=0$, [($\mathscr{P}_{N}$)](#eq-veqnNrmRecBellman) becomes a special case of {cite:t}`mstIncFluct`, with $\RNrmByGRnd_{t+1}=\Rfree/\Rnd{\PermGroFac}_{t+1}$ corresponding to the stochastic rate of return on capital and $\DiscFac \Rnd{\PermGroFac}_{t+1}^{1-\CRRA}$ corresponding to the stochastic discount factor.
:::

Notwithstanding Remark [2](#remark-stochdiscMST), there are important economic consequences relating consumer patience to buffer stock saving due to the fact that in our problem $\RNrmByGRnd_{t+1}=\Rfree/\Rnd{\PermGroFac}_{t+1}$ is tightly tied to the ‘normalized stochastic discount factor,’ $\DiscFac \Rnd{\PermGroFac}_{t+1}^{1-\CRRA}$; these will become apparent as we proceed.

(subsec-GICTheorySetup)=
## Consumer Patience Conditions

In order to have a central reference point for them, we now collect conditions relating consumer discounting and patience to the rate of return and income growth that underpin results in the remainder of the paper.
Assumptions [L.1](#ass-FVAC) - [L.3](#ass-RIC) (finite value of autarky, return impatience and weak return impatience) will be used to prove the existence of limiting solutions in Section [](#subsec-limSolExists), and Assumptions [S.1](#ass-GICRaw) - [S.2](#ass-GICMod) (growth impatience and strong growth impatience) are required for existence of alternative definitions of a stable target buffer stock in Section [](#sec-individStability).

We start by generalizing the standard $\DiscFac<1$ condition to our setting with permanent income growth and uncertainty.[^in-light-of] The updated condition requires that the expected net discounted value of utility from consumption is finite under our definition of ‘autarky’ – where consumption is always equal to permanent income.
A finite value of autarky helps guarantee that as the horizon extends, discounted value remains finite along *any* consumption path the consumer might choose.
(See Appendix [](#sec-ApndxConcaveCFunc)).

:::{prf:assumption} Finite Value of Autarky
:label: ass-FVAC
:enumerator: L.1

$0 < \DiscFac \PermGroFac^{1-\CRRA}\Ex(\permShk^{1-\CRRA}) < 1$.
:::

(APFacDefn)=
We now turn to consumer patience and start with ‘absolute (im)patience.’
We will say that an unconstrained perfect foresight consumer exhibits absolute impatience if they optimally choose to spend so much today that their consumption must decline in the future.
The growth factor for consumption implied by the Euler equation of a perfect foresight model is $\cLvl_{t+1}/\cLvl_{t} = {(\Rfree\DiscFac)}^{1/\CRRA}$,[^see-eqref-eq] which motivates our definition of an ‘absolute patience factor’ whose centrality (to everything that is to come later) justifies assigning to it a special symbol; we have settled on the archaic letter [‘thorn’](https://en.wikipedia.org/wiki/Thorn_(letter)):

```{math}
:label: eq-APFac
:enumerator: 7
\APFac \colon= {(\Rfree\DiscFac)}^{1/\CRRA}.
```

(AIC)=
We will say that (in the perfect foresight problem) ‘an absolutely impatient’ consumer is one for whom $\APFac < 1$; that is an absolutely impatient consumer prefers to consume more today than tomorrow (and vice versa for an ‘absolutely patient’ consumer, whose consumption will grow over time):

:::{prf:assumption} *Absolute Impatience*
:label: ass-AIC
:enumerator: L.2

$\APFac < 1$.
:::

A consumer who is absolutely impatient, $\APFac<1$, satisfies the standard impatience condition commonly used in the income fluctuation literature, $\DiscFac\Rfree<1$, which guarantees the existence of a stable asset distribution when there is no permanent income growth.
However, as pointed out by {cite:t}`szeidlInvariant` and {cite:t}`maUnboundedDP`, $\DiscFac\Rfree<1$ is not necessary for an infinite-horizon solution.

(RPFacDefn)=
Recall now our earlier requirement that the limiting consumption function $\cFunc(\mNrm)$ in our model must be ‘sensible.’
We will show below that for the perfect foresight unconstrained problem this requires

:::{prf:assumption} *Return Impatience*
:label: ass-RIC
:enumerator: L.3

$\RPFac < 1$.
:::

Return impatience can be best understood as the tension between the income effect of capital income and the substitution effect.
As we show below in Section [](#subsec-PFBbenchmark), in the perfect foresight model, it is straightforward to derive the MPC out of overall (human plus nonhuman) wealth that would result in next period’s wealth being identical to the current period’s wealth.
The answer turns out to be an MPC (‘$\MPC$’) of $\MPC=(1-\APFac/\Rfree)$.
The interesting point here is that $\MPC$ depends both on our absolute patience factor $\APFac$ and on the return factor.
This is the manifestation in this context of the interaction of the income effect (higher wealth yields higher interest income if $\Rfree>1$) and the substitution effect (which we have already captured with $\APFac$).

Next, consider the weaker condition of a consumer whose [absolute patience factor](#APFacDefn) is suitably adjusted to take account of the probability of zero income is less than the market return.

:::{prf:assumption} *Weak Return Impatience*
:label: ass-WRIC
:enumerator: L.4

$\underbrace{\frac{(\pZero \Rfree \DiscFac)^{1/\CRRA}}{\Rfree}}_{ = \frac{\pZero^{1/\CRRA} \APFac}{\Rfree}} < 1. \phantom{\text{{\WRIC}:~~}}$
:::

This condition is ‘weak’ (relative to the plain return impatience) because the probability of the zero income events $\pZero$ is strictly less than 1.
The role of $\pZero$ in this equation is related to the fact that a consumer with zero end-of-period assets today has a probability $\pZero$ of having no income and no assets to finance consumption (and $\mNrm_{t+1}=0$ would yield negative infinite utility).
In the case with no artificial constraint, our main results below, in Section [](#subsec-limSolExists), show weak return impatience and finite value of autarky are sufficient to guarantee a sensible (non-degenerate) solution.

Weak return impatience cannot be relaxed further without an artificial liquidity constraint.
Even though $\pZero^{1/\CRRA} \RPFac\rightarrow 0$ as $\pZero\rightarrow 0$ the weak return impatience condition *does not* approach irrelevance as the possibility of the zero income event approaches zero.
Instead, we show below in Section [](#subsubsec-deatonIsLimit) that the limiting consumption function with a natural constraint approaches the solution to a model with an artificial constraint.

(GPFacRawDefn)=
Now that we have finished discussing the requirements for a non-degenerate solution, we turn to assumptions required for stability.

We will call the ratio of the $\APFac$ to the expected growth factor for permanent income $\PermGroFac = \Ex[\PermGroFac \permShk])$
the growth patience factor:

```{math}
:label: eq-GPFacRaw
:enumerator: 8
\GPFacRaw \colon= \APFac/\PermGroFac
```

as exhibiting ‘growth impatience:’

(GICRaw)=
We speak of a consumer whose [absolute patience factor](#APFacDefn) is less than the expected growth factor for their permanent income $\PermGroFac = \Ex[\PermGroFac \permShk])$ as exhibiting ‘growth impatience:’

:::{prf:assumption} *Growth Impatience*
:label: ass-GICRaw
:enumerator: S.1

$\GPFacRaw < 1$.
:::

A final useful definition is ‘strong growth impatience’

```{math}
:label: eq-GPFacMod
:enumerator: 9
\Ex[\APFac/\PermGroFacRnd] < 1
```

(GICMod)=
which holds for a consumer for whom the expectation of the *ratio* of the [absolute patience factor](#APFacDefn) to the (stochastic) growth factor of permanent income is less than one,

:::{prf:assumption} *Strong Growth Impatience*
:label: ass-GICMod
:enumerator: S.2

$\Ex\left[\frac{\APFac}{\PermGroFac \permShk}\right] = \GPFacMod < 1.$
:::

(The difference between growth impatience and strong growth impatience is that the first is the ratio of an expectation to an expectation, while the latter is the expectation of the ratio.
With non-degenerate mean-one stochastic shocks to permanent income, the expectation of the ratio is strictly larger than the ratio of the expectations).

Since $\CRRA>1$, note that strong growth impatience is weaker than the impatience condition $\DiscFac \Rnd{\PermGroFac}_{t+1}^{1-\CRRA}\RNrmByGRnd<1$ used by {cite:t}`mstIncFluct` to guarantee stability. Moreover, while neither growth impatience nor return impatience will by themselves be required for the existence of a limiting solution, the finite value of autarky condition stops individuals from becoming *both* growth and return patient.

:::{admonition} Claim 1
:label: claim-noRICGIC
:class: claim

If [growth impatience](#GICRaw) fails ($\GPFacRaw \geq 1$) and [return impatience](#RPFacDefn) fails ($\RPFac \geq 1$), then [finite value of autarky](#ass-FVAC) fails ($\DiscFac \PermGroFac^{1-\CRRA}\Ex(\permShk^{1-\CRRA})\geq 1$).
:::

:::{prf:proof}

Since $\RPFac \geq 1$, $\RPFac$ satisfies:

```{math}
:enumerator: 10
\RPFac = \frac{\left(\Rfree\DiscFac\right)^{\frac{1}{\CRRA}}}{\Rfree}\geq 1.
```

Multiplying both sides by $\Rfree\PermGroFac^{1-\CRRA}$ gives us:

```{math}
:enumerator: 11
\DiscFac\PermGroFac^{1-\CRRA}\Rfree^{\frac{1}{\CRRA}}\DiscFac^{\frac{1-\CRRA}{\CRRA}}{}\geq\Rfree \PermGroFac^{1-\CRRA} \Rightarrow \DiscFac\PermGroFac^{1-\CRRA}\geq\left(\frac{\APFac}{\PermGroFac}\right)^{\CRRA-1}.
```

Finally, since $\CRRA>1$, applying $\GPFacRaw \geq 1$ gives $\DiscFac\PermGroFac^{1-\CRRA}\geq 1$.
Because $\CRRA>1$ and $\Ex[\permShk]=1$, Jensen’s inequality gives $\Ex[\permShk^{1-\CRRA}]\geq 1$ (equality iff $\permShk$ is degenerate); multiplying yields $\DiscFac\PermGroFac^{1-\CRRA}\Ex(\permShk^{1-\CRRA})\geq 1$, the result.
:::

We discuss further intuition for the consumer patience conditions below when they are used in the main results.

The relationship between the conditions and their implications for consumption behaviour will also be be discussed in detail in Section [](#sec-GICdiscussion).

(subsec-PFBbenchmark)=
## Perfect Foresight Benchmarks

To understand the economic implications of the patience conditions, we begin with the perfect foresight case.

Below, when we say we assume perfect foresight, what we mean mathematically is:

:::{prf:assumption} Perfect Foresight Income Process
:label: ass-pfincome
:enumerator: I.2

$\pZero=0$ and $\tranShkEmpMin=\tranShkEmpMax=\bar{\tranShkEmp}=\permShkIndMin=\permShkIndMax=1$
:::

Throughout this sub-section, we assume Assumption [I.2](#ass-pfincome) remains in force.

(PFFVAC)=
Under perfect foresight, [finite value of autarky](#ass-FVAC) reduces to a ‘perfect foresight finite value of autarky’ condition:

```{math}
:label: eq-PFFVAC
:enumerator: 12
\begin{gathered}\begin{aligned}
\DiscFac \PermGroFac^{1-\CRRA}  & <  1
\quad\Longleftrightarrow\quad
\APFac  <  \Rfree^{1/\CRRA}\PermGroFac^{1-1/\CRRA}.
\end{aligned}\end{gathered}
```

(subsec-PFUncon)=
### Perfect Foresight without Liquidity Constraints

The perfect foresight problem without liquidity constraints is Problem [($\mathscr{P}_{N}$)](#eq-veqnNrmRecBellman) under Assumption [I.2](#ass-pfincome), except that the consumer may borrow against future income: consumption may exceed market resources, so long as the consumer does not die in debt (Equation [(1)](#eq-NoDebtAtDeath)).
Writing $\bar{\vFunc}_{t}$ for its value function, with $\bar{\vFunc}_{T}=\uFunc$, the problem for $t<T$ is:

```{math}
:label: eq-veqnNrmPFUnc
:enumerator: 13
\begin{aligned}
\bar{\vFunc}_{t}(\mNrm_{t})  & = \max_{0<\cNrm_{t}<\mNrm_{t}-1+\hNrm_{t}}~  \uFunc(\cNrm_{t}) +\DiscFac \PermGroFac^{1-\CRRA}\bar{\vFunc}_{t+1}({\mNrm}_{t+1})\\
& \mbox{s.t.}
\\ \mNrm_{t+1}  & = \RNrmByG(\mNrm_{t}-\cNrm_{t}) +1,
\end{aligned}
```

where $\RNrmByG = \Rfree/\PermGroFac$ and $\hNrm_{t}$ is normalized human wealth, defined in [(15)](#eq-HDef) below.
The upper bound on consumption is what not dying in debt requires: total wealth, $\mNrm_{t}-1+\hNrm_{t}$, must remain positive.
Definition [1](#def-nondegeneracy) applies to the finite-horizon consumption and value functions of this problem, $\bar{\cFunc}_{T-n}$ and $\bar{\vFunc}_{T-n}$, on $\mNrm\in\Reals_{++}$.

Consider the familiar analytical solution to the perfect foresight model without liquidity constraints.
In this case, the consumption Euler Equation always holds as an equality; with $\uP(\cLvl)=\cLvl^{-\CRRA}$ and $\uFunc^{\prime}(\cLvl_{t})=\Rfree\DiscFac\uFunc^{\prime}(\cLvl_{t+1})$, we have:

```{math}
:label: eq-cGroFac
:enumerator: 14
\begin{gathered}\begin{aligned}
\cLvl_{t+1}/\cLvl_{t}  & = {(\Rfree\DiscFac)}^{1/\CRRA}.
\end{aligned}\end{gathered}
```

Recalling $\RNrmByG = \Rfree/\PermGroFac$, ‘human wealth’, is the present discounted value of income:

```{math}
:label: eq-HDef
:enumerator: 15
\begin{gathered}\begin{aligned}
\hLvl_{t}  & = \permLvl_{t}+\RNrmByG^{-1} \permLvl_{t} + \RNrmByG^{-2} \permLvl_{t} + \cdots + \RNrmByG^{t-T} \permLvl_{t}
\\  & = \underbrace{\left(\frac{1-\RNrmByG^{-(T-t+1)}}{1-\RNrmByG^{-1}}\right)}_{ = \colon \hNrm_{t}}\permLvl_{t} .
\end{aligned}\end{gathered}
```

For human wealth to have finite value, we must have:

:::{prf:assumption} Finite Human Wealth
:label: ass-FHWC
:enumerator: I.3

```{math}
:label: eq-FHWC2
:enumerator: 16
\begin{gathered}\begin{aligned}
\RNrmByG^{-1} = \PermGroFac/\Rfree  & < 1. \phantom{\text{{\FHWC}:~~}}
\end{aligned}\end{gathered}
```
:::

If $\RNrmByG^{-1}$ is less than one, human wealth will be finite in the limit as $T \rightarrow \infty$ because (noncapital) income growth is smaller than the interest rate at which that income is being discounted.

(MPCminDefn)=
Under these conditions we can define a normalized finite-horizon perfect foresight consumption function (see Appendix [](#subsec-ApndxUCPF) for details) as follows:

```{math}
:enumerator: 17
\begin{gathered}\begin{aligned}
\bar{\cFunc}_{T-n}(\mNrm_{T-n})  & = (\overbrace{\mNrm_{T-n}-1}^{
= \colon  \bNrm_{T-n}}+\hNrm_{T-n})\MPCmin_{T-n}
\end{aligned}\end{gathered}
```

where $\MPCmin_{t}$ is the marginal propensity to consume (MPC) and satisfies:

```{math}
:label: eq-PFMPCminInv
:enumerator: 18
\begin{gathered}\begin{aligned}
\MPCmin_{T-n}^{-1}  = 1+\left(\MPSmax\right) \MPCmin_{T-n+1}^{-1}.
\end{aligned}\end{gathered}
```

Let $\MPCmin = \lim\limits_{n\rightarrow\infty}\MPCmin_{T-n}$.
For $\Min{\MPC}$ to be strictly positive, we must impose [return impatience](#RPFacDefn).
The limiting consumption function then becomes:

```{math}
:label: eq-cFuncPFUnc
:enumerator: 19
\begin{gathered}\begin{aligned}
\bar{\cFunc}(\mNrm)  & = (\mNrm+\hNrm-1)\MPCmin,
\end{aligned}\end{gathered}
```

where, under return impatience, the limiting MPC becomes:

```{math}
:label: eq-MPCminDef
:enumerator: 20
\MPCmin \colon = 1-\RPFac.
```

In order to rule out the degenerate limiting solution in which $\bar{\cFunc}(\mNrm) = \infty$, we also require (in the limit as the horizon extends to infinity) that human wealth remain bounded (that is, we require [‘finite human wealth’](#eq-FHWC2)).
Thus, while [return impatience](#RPFacDefn) prevents a consumer from saving everything in the limit, [‘finite limiting human wealth’](#eq-FHWC2) prevents infinite borrowing (against infinite human wealth) in the limit.

The following two results consider the normalized problem without liquidity constraints and with perfect foresight income (Problem [(13)](#eq-veqnNrmPFUnc), under Assumption [I.2](#ass-pfincome)).

:::{prf:proposition}
:label: prop-pfUCFHWC
:enumerator: 1

A limiting solution that is non-degenerate in the sense of Definition [1](#def-nondegeneracy) exists if and only if [finite limiting human wealth](#eq-FHWC2) ($\RNrmByG^{-1}<1$) and [return impatience](#RPFacDefn) (Assumption [L.3](#ass-RIC)) hold.
:::

:::{prf:proof}

See Appendix [](#subsec-ApndxUCPF) for the proof.
:::

:::{admonition} Claim 2
:label: claim-PFConspC
:class: claim

Assume [finite human wealth](#eq-FHWC2) ($\RNrmByG^{-1}<1$). If [growth impatience](#GICRaw) (Assumption [S.1](#ass-GICRaw)) holds, then [finite value of autarky under perfect foresight](#PFFVAC) (Equation [12](#eq-PFFVAC)) holds. If [finite value of autarky under perfect foresight](#PFFVAC) (Equation [12](#eq-PFFVAC)) holds, then [return impatience](#RPFacDefn) (Assumption [L.3](#ass-RIC)) holds.
:::

:::{prf:proof}

See Appendix [](#subsec-PFBProofs) for the proof.
:::

The claim implies that if we impose [finite limiting human wealth](#eq-FHWC2), then [growth impatience](#GICRaw) is sufficient for nondegeneracy since [finite value of autarky under perfect foresight](#PFFVAC) and [return impatience](#RPFacDefn) follow.
However, there are circumstances under which [return impatience](#RPFacDefn) and [finite limiting human wealth](#eq-FHWC2) can hold while the [finite value of autarky under perfect foresight](#PFFVAC) fails.
For example, if $\PermGroFac=0$, the problem in levels is a standard ‘cake-eating’ problem with a non-degenerate solution under [return impatience](#RPFacDefn). (The normalized problem requires $\PermGroFac>0$, since $\mNrm=\mLvl/\permLvl$ is undefined once permanent income is zero.)

### Perfect Foresight with Liquidity Constraints

Our ultimate interest is in the unconstrained problem with uncertainty.
Here, we show that the perfect foresight constrained solution defines a useful limit for the unconstrained problem with uncertainty.

Consider that if a liquidity constraint requiring $\aNrm_{t} \geq 0$ binds at any $\mNrm_{t}$, it must bind at the lowest possible level of $\mNrm_{t}$, $\mNrm_{t}=1$, defined by the lower bound of having arrived into the period with $\bNrm_{t}=0$ (if the constraint were binding at any higher $\mNrm_{t}$, it would certainly be binding here, because $\uFunc^{\prime\prime}<0$ and $\cFunc^{\prime}>0$).
At $\mNrm_{t}=1$ the constraint binds if the marginal utility from spending all of today’s resources $c_{t}=m_{t}=1$, exceeds the marginal utility from doing the same thing next period, $\cNrm_{t+1}=1$; that is, if such choices would violate the Euler equation, Equation  [(5)](#eq-scaledeuler), yielding

```{math}
:label: eq-LiqConstrBinds
:enumerator: 21
\begin{gathered}\begin{aligned}
1^{-\CRRA}  & > \Rfree \DiscFac \PermGroFac^{-\CRRA}1^{-\CRRA},
\end{aligned}\end{gathered}
```

which is just a restatement of [growth impatience](#GICRaw).
So, the constraint is relevant if and only if [growth impatience](#GICRaw) holds.

For the following result, consider the normalized perfect foresight problem with a liquidity constraint (that is, assume $\cNrm_{t}\leq \mNrm_{t}$ for each $t$.)

:::{prf:proposition}
:label: prop-PFCExist
:enumerator: 2

If [return impatience](#RPFacDefn) (Assumption [L.3](#ass-RIC)) holds, then a non-degenerate solution exists. Moreover, if [return impatience](#RPFacDefn) does not hold, then a non-degenerate solution exists if and only if [finite value of autarky under perfect foresight](#PFFVAC) (Equation [12](#eq-PFFVAC)) holds; [growth impatience](#GICRaw) (Assumption [S.1](#ass-GICRaw)) is then implied.
:::

The proof for the result uses the formal notion of non-degeneracy of Definition [1](#def-nondegeneracy) (including its value clause $\cnstr{\vFunc}\colon\Reals_{++}\to\Reals$). Sufficiency follows from the discussion in Section [](#subsec-PFCon), which outlines three cases. In its Cases 1 and 2 [return impatience](#RPFacDefn) holds, and the limiting consumption and value functions are non-degenerate; in Case 2 the consumer ends up consuming permanent income forever, and that path has finite value because $\DiscFac\PermGroFac^{1-\CRRA}=\GPFacRaw^{\CRRA-1}\RPFac<1$. Without [return impatience](#RPFacDefn), [finite value of autarky under perfect foresight](#PFFVAC) implies [growth impatience](#GICRaw): $\Rfree\leq\APFac$ and $\APFac^{\CRRA}<\Rfree\PermGroFac^{\CRRA-1}$ give $\APFac^{\CRRA-1}<\PermGroFac^{\CRRA-1}$. So Case 3 applies: its limiting consumption function is non-degenerate, the consumer again ends up consuming permanent income forever, and the value of that path is finite, now by assumption.
For necessity (the ‘only if’), suppose that [return impatience](#RPFacDefn) fails ($\RPFac \geq 1$) and [finite value of autarky under perfect foresight](#PFFVAC) fails ($\DiscFac\PermGroFac^{1-\CRRA}\geq 1$).
If $\GPFacRaw>1$, the constraint never binds at $\mNrm\geq1$ (Equation [(115)](#eq-EulerGICRawFailsEnd)), so the solution there is the unconstrained one; and since $\APFac>\PermGroFac$, the return patience factor exceeds $\PermGroFac/\Rfree$, so $\MPCmin_{T-n}\hNrm_{T-n}\to0$ and $\cnstr{\cFunc}_{T-n}(\mNrm)\to0$, which violates the consumption clause of Definition [1](#def-nondegeneracy).
If $\GPFacRaw\leq1$, the consumer with $\mNrm=1$ consumes 1 in every period (constrained under [growth impatience](#GICRaw), by choice when $\GPFacRaw=1$), so $\cnstr{\vFunc}_{T-n}(1)=\uFunc(1)\sum_{k=0}^{n}(\DiscFac\PermGroFac^{1-\CRRA})^{k}$; the sum diverges, and the value clause of Definition [1](#def-nondegeneracy) cannot hold.
In this case the limiting constrained consumption function is finite and positive (it is $\min[\mNrm,1]$ on the knife-edge $\GPFacRaw=1$, where $\DiscFac\PermGroFac^{1-\CRRA}=\RPFac\geq1$, and the function of Case 3 under [growth impatience](#GICRaw)); degeneracy is visible only through $\cnstr{\vFunc}\to-\infty$.
(When [growth impatience](#GICRaw) and [return impatience](#RPFacDefn) both fail, [finite value of autarky under perfect foresight](#PFFVAC) necessarily fails: $\DiscFac\PermGroFac^{1-\CRRA}=\GPFacRaw^{\CRRA-1}\RPFac\geq1$; Claim [1](#claim-noRICGIC) is the version with uncertainty.)

Importantly, if [return impatience](#RPFacDefn) fails ($\Rfree\leq \APFac$) and [growth impatience](#GICRaw) holds ($\APFac<\PermGroFac$), then [finite human wealth](#eq-FHWC2) also fails $(\Rfree \leq \PermGroFac)$.
Despite the unboundedness of human wealth as the horizon extends arbitrarily, for any finite horizon the relevant liquidity constraint prevents borrowing.
Similarly, when uncertainty is present, the natural borrowing constraint plays an analogous role in permitting a finite limiting solution with unbounded limiting human wealth – we discuss the various parametric cases in Section [](#sec-GICdiscussion).

(subsec-limSolExists)=
## Main Results for Problem with Uncertainty

We are now ready to return to our primary interest, the model with permanent and transitory income shocks.
Throughout this section, we assume the Friedman-Muth income process (Assumption [I.1](#ass-shocks) holds) and examine the normalized problem, Problem [$\mathscr{P}_{N}$](#eq-veqnNrmRecBellman).

(subsec-LimitsAsmtToZero)=
### Limiting MPCs

We first establish results regarding the shape of the consumption function.[^ckconcavity-proved-concavity]

:::{prf:proposition}
:label: prop-cfuncprop
:enumerator: 3

For each $t<T$, $\cFunc_{t}$ is twice continuously differentiable, increasing and strictly concave. (In the terminal period, $\cFunc_{T}(\mNrm)=\mNrm$.)
:::

:::{prf:proof}

See Appendix [](#sec-MPCiterproofs) for the proof.
:::

Next, we note that the ratio of optimal consumption to market resources ($\cNrm/\mNrm$) is bounded by the minimal and maximal marginal propensities to consume (MPCs).
Recall that the MPCs answer the question ‘if the consumer had an extra unit of resources, how much more spending would occur?’, The minimal and maximal MPCs are the limits of the MPC as $\mNrm \rightarrow \infty$ and $\mNrm \rightarrow 0$, which we denote by $\MPCmin_{t}$ and $\MPCmax_{t}$ respectively.
Since the consumer spends everything in the terminal period, $\MPCmin_{T}=1$ and $\MPCmax_{T}=1$.
Furthermore, Proposition [3](#prop-cfuncprop) will imply:[^note-is-positive]

```{math}
:label: eq-cBounds
:enumerator: 22
\begin{gathered}\begin{aligned}
\MPCmin_{t} \mNrm_{t} ~ \leq & ~  \usual{\cFunc}_{t}(\mNrm_{t})  \leq  ~ \MPCmax_{t} \mNrm_{t} .
\end{aligned}\end{gathered}
```

(MPCmaxDefn)=
We define:

```{math}
:label: eq-MPCminDefn
:enumerator: 23
\MPCmin \colon = \max\{0,1- \RPFac\},
```

```{math}
:label: eq-MPCmaxDefn
:enumerator: 24
\MPCmax \colon = 1 - \pZero^{1/\CRRA}\RPFac,
```

(cFuncBounds)=
as the ‘limiting minimal and maximal MPCs’.
The following result verifies that the consumption share is bounded each period by the minimal and maximal MPCs, that the consumption function is asymptotically linear and that the MPCs converge to the limiting MPCs as the terminal period recedes.[^benhabibwealth-show-that]

:::{prf:lemma} Limiting MPCs
:label: lemm-MPC
:enumerator: 1

If [weak return impatience](#ass-WRIC) (Assumption [L.4](#ass-WRIC)) holds, then:

(i) For each $n\geq1$:

```{math}
:label: eq-MPCminInv
:enumerator: 25
\MPCmin_{T-n}^{-1}  = 1+\left(\MPSmax\right) \MPCmin_{T-n+1}^{-1}, \qquad \MPCmax_{T-n}^{-1}   = 1+\left(\MPSmin\right) \MPCmax_{T-n+1}^{-1}.
```

Hence, since $\MPCmin_{T}=\MPCmax_{T}=1$, the sequences $\{\MPCmin_{T-n}\}$ and $\{\MPCmax_{T-n}\}$ are non-increasing in $n$.

(ii) We have $\lim\limits_{n \rightarrow \infty }\MPCmax_{T-n} = \MPCmax>0$.
Moreover, if [return impatience](#RPFacDefn) (Assumption [L.3](#ass-RIC)) holds, then $\lim\limits_{n \rightarrow \infty}\MPCmin_{T-n} = \MPCmin = 1- \RPFac>0$.
:::

:::{prf:proof}

See Appendix [](#sec-MPCiterproofs) for the proof.
:::

The MPC bound as market resources approach infinity is easy to understand.
Recall that $\bar{\cFunc}$ from the perfect foresight case will be an upper bound in the problem with uncertainty; analogously, $\MPCmin$ becomes the MPC’s lower bound.
As the *proportion* of consumption that will be financed out of human wealth approaches zero, the proportional difference between the solution to the model with uncertainty and the perfect foresight model shrinks to zero.

To understand the maximal limiting MPC, the essence of the argument is that as market resources approach zero, the overriding consideration that limits consumption is the (recursive) fear of the zero-income events — this is why the probability of the zero income event $\pZero$ appears in the expression for the maximal MPC.
[Weak return impatience](#ass-WRIC) is too weak to guarantee a lower bound on the share of consumption to market resources; it merely prevents the upper bound on the share of consumption to market resources from approaching zero.
Weak return impatience thereby prevents a situation where *everyone* consumes an arbitrarily small share of current market resources as the terminal period recedes.
This insight plays a key role in the proof for the existence of a non-degenerate solution in what follows.

(subsubsec-eventuallyCauchy)=
### Existence of Limiting Non-degenerate Solution

Let $\mathcal{C}(\Reals_{++},\Reals)$ be the space of continuous functions from $\Reals_{++}$ to $\Reals$.
To address the challenges posed by unbounded state-spaces, Boyd {cite:yearpar}`jboydWeighted` provided a weighted contraction mapping theorem.
Our strategy is to use this approach to first show that while the [stationary operator](#Stationary-Bellman-Operator) $\TMap$ may be undefined on a suitable Banach space (recall Remark [1](#remark-notCompact)), operators defining each period’s problem (which we define below) will be contractions on a space of continuous functions with a finite weighted norm.
We then show the sequence of finite horizon value functions given by Problem [($\mathscr{P}_{N}$)](#eq-veqnNrmRecBellman) generates a Cauchy sequence; since the weighted norm space is complete, the sequence of value functions converges to a non-degenerate solution in $\mathcal{C}(\Reals_{++},\Reals)$.

:::{prf:definition}
:label: def-boundfuncspace
:enumerator: 2

Fix $\fFunc$ such that $\fFunc \in \mathcal{C}(\Reals_{++},\Reals)$ and let $\boundFunc$ be a function such that $\boundFunc\in \mathcal{C}(\Reals_{++},\Reals)$ and $\boundFunc >0$. The function $\fFunc$ will be $\boundFunc$-bounded if the $\boundFunc$-norm of $\fFunc$, given by

```{math}
:label: eq-phinorm
:enumerator: 26
\Vert \fFunc\Vert _{\boundFunc }=\sup_{s\in \Reals_{++}}\left[ \frac{|\fFunc(s)|}{\boundFunc (s)}\right],
```

is finite.
We will call $\mathcal{C}_{\boundFunc}(\Reals_{++},\Reals)$ the subspace of functions in $\mathcal{C}(\Reals_{++},\Reals)$ that are $\boundFunc$-bounded.
:::

We define the weighting function as

```{math}
:enumerator: 27
\boundFunc(x) = \zeta + x^{1-\CRRA},
```

where $\zeta \in \Reals_{++}$ is a constant derived from the model primitives and the upper bound on the consumption share (see Remark [5](#rem-shnkrdef) in Appendix [](#sec-Tcontractionmapping) for the parametrization of $\zeta$).

Next, for any lower bound $\MPCminInf$ and upper-bound $\MPCmaxInf$ on the share of consumption to market resources, define the ‘MPC bounded Bellman operator’ $\TMap^{\MPCminInf, \MPCmaxInf}$, with *$\TMap^{\MPCminInf, \MPCmaxInf}:\mathcal{C}_{\boundFunc }\left( \Reals_{++},\Reals\right) \rightarrow \mathcal{C}_{\boundFunc }\left( \Reals_{++},\Reals\right)$*, as:

```{math}
:enumerator: 28
\begin{gathered}
\TMap^{\MPCminInf, \MPCmaxInf} \fFunc(m) \\  = \max_{\cNrm \in
[\MPCminInf \mNrm, \MPCmaxInf \mNrm]
}  \left\{\uFunc(c) + \DiscFac\Ex\Rnd{\PermGroFac}^{1-\CRRA}\fFunc(\RNrmByGRnd(m - c) + \tranShkAll)\right\}, \,\,  \mNrm\in \Reals_{++}, \fFunc\in \mathcal{C}_{\boundFunc }\left(\Reals_{++},\Reals\right).
\end{gathered}
```

The value functions defined by Problem [($\mathscr{P}_{N}$)](#eq-veqnNrmRecBellman) will satisfy $\vFunc_{t} = \TMap^{\MPCmin_{t}, \MPCmax_{t}}\vFunc_{t+1}$ for each period $t<T$, since consumption shares are bounded by the minimal and maximal MPCs (Lemma [1](#lemm-MPC) and Equation [(22)](#eq-cBounds)); because $\vFunc_{T}=\uFunc\in\mathcal{C}_{\boundFunc}(\Reals_{++},\Reals)$ and $0<\MPCmin_{t}\leq\MPCmax_{t}<1$ for $t<T$, backward induction with Claim [5](#clm-hiraguchi_cont) in Appendix [](#sec-Tcontractionmapping) gives $\vFunc_{t}\in\mathcal{C}_{\boundFunc}(\Reals_{++},\Reals)$ for every $t$.
We now show the operator $\TMap^{\MPCminInf, \MPCmaxInf}$ is a contraction on $\mathcal{C}_{\boundFunc }\left( \Reals_{++},\Reals\right)$ for a suitably narrow interval $[\MPCminInf, \MPCmaxInf]$.

:::{prf:theorem} Contraction Mapping Under Consumption Bounds
:label: thm-cmap
:enumerator: 1

If [weak return impatience](#ass-WRIC) (Assumption [L.4](#ass-WRIC)) and [finite value of autarky](#ass-FVAC) (Assumption [L.1](#ass-FVAC)) hold, then there exists $k$ and $\alpha\in (0,1)$ such that for all $[\MPCminInf, \MPCmaxInf]$ with $\MPCmax_{T-k}\geq \MPCmaxInf> \MPCminInf>0$, $\TMap^{\MPCminInf, \MPCmaxInf}$ is a contraction with modulus $\alpha$.
:::

:::{prf:proof}

See Appendix [](#sec-Tcontractionmapping) for the proof.
:::

The theorem says eventually the maximal MPCs will be small enough such that the Bellman operators generating the sequence of finite horizon value functions given by [($\mathscr{P}_{N}$)](#eq-veqnNrmRecBellman) are contraction maps.

We can now relate the sequence of contraction maps to the limiting solution defined in Section [](#subsubsec-ratio).

:::{prf:theorem} Existence of Non-degenerate Solution
:label: thm-convgtobellman
:enumerator: 2

If [weak return impatience](#ass-WRIC) (Assumption [L.4](#ass-WRIC)) and [finite value of autarky](#ass-FVAC) (Assumption [L.1](#ass-FVAC)) hold, then (under the maintained shock assumption [I.1](#ass-shocks) and $\CRRA>1$):

(i) There exists $k\in \mathbb{N}$ such that a) for all $n>k$ and $\MPCminInf$ with $0<\MPCminInf<\MPCmax_{T-n}$, $\TMap^{\MPCminInf, \MPCmax_{T-n}}$ is a contraction with modulus $\Shrinker<1$ and b) the sequence $\left\{\vFunc_{T-n}\right\}_{n=0}^{\infty}$ converges point-wise to $\vFunc \in \mathcal{C}_{\boundFunc}(\Reals_{++},\Reals)$.

(ii) The function $\vFunc$ is a fixed point of $\TMap$ and there exists a measurable policy function, $\cFunc$, such that $\cFunc\colon \Reals_{++}\rightarrow \Reals$ and:

```{math}
:label: eq-stationarybellman
:enumerator: 29
\TMap\vFunc(m) =  \uFunc(\cFunc(m)) + \DiscFac\Ex \Rnd{\PermGroFac}^{1-\CRRA}\vFunc(\RNrmByGRnd(m-\cFunc(m)) + \tranShkAll) , \qquad m\in \Reals_{++}.
```

(iii) The sequence $\left\{\cFunc_{T-n}\right\}_{n=0}^{\infty}$ converges point-wise to $\cFunc$ and $\cFunc$ and $\vFunc$ are a [limiting non-degenerate solution](#def-nondegeneracy).
:::

:::{prf:proof}

Item (i.)(a.) follows from Theorem [1](#thm-cmap), since $0<\MPCminInf<\MPCmax_{T-n}$ and for each $t$, $\MPCmax_{T-n}\leq \MPCmax_{T-k}$ by Lemma [1](#lemm-MPC).
We now prove Item (i.)(b.), that $\left\{\vFunc_{T-n}\right\}_{n=0}^{\infty}$ converges point-wise to a [limiting non-degenerate solution](#def-nondegeneracy) $\vFunc$.
In the proof, to streamline the notation, we define $t_{n}\colon = T - n$.
Now, for all $n>k+2$, $\vFunc_{t_{n}} = \TMap^{\MPCmin_{t_{n}}, \MPCmax_{t_{n}}}\vFunc_{t_{n-1}}$ holds by definition of Problem [($\mathscr{P}_{N}$)](#eq-veqnNrmRecBellman).
Moreover, since $\MPCmax_{t_{n-1}}\geq \MPCmax_{t_{n}}$ by Lemma [1](#lemm-MPC), we have:

```{math}
:enumerated: false
\vFunc_{t_{n}} = \TMap^{\MPCmin_{t_{n}}, \MPCmax_{t_{n-1}}}\vFunc_{t_{n-1}},
```

and since $\MPCmin_{t_{n}}\leq \MPCmin_{t_{n-1}}$, we have:

```{math}
:enumerator: 30
\begin{gathered}\begin{aligned}
\vFunc_{t_{n-1}} &  = \TMap^{\MPCmin_{t_{n-1}}, \MPCmax_{t_{n-1}}}\vFunc_{t_{n-2}}\\ &  = \TMap^{\MPCmin_{t_{n}}, \MPCmax_{t_{n-1}}}\vFunc_{t_{n-2}}.
\end{aligned}\end{gathered}
```

In both steps the wider band leaves the operator’s value unchanged, because the maximizer ($\cFunc_{t_{n}}(\mNrm)$ in the first, $\cFunc_{t_{n-1}}(\mNrm)$ in the second) lies in the narrower band by [(22)](#eq-cBounds).

Next, take the $\boundFunc$-norm distance between $\vFunc_{t_{n}}$ and $\vFunc_{t_{n-1}}$, and note $\TMap^{\MPCmin_{t_{n}}, \MPCmax_{t_{n-1}}}$ is a contraction.
As such, the sequence of finite horizon value functions satisfy:

```{math}
:enumerated: false
\Vert\vFunc_{t_{n}} - \vFunc_{t_{n-1}}\Vert_{\boundFunc} = \Vert\TMap^{\MPCmin_{t_{n}}, \MPCmax_{t_{n-1}}}\vFunc_{t_{n-1}} - \TMap^{\MPCmin_{t_{n}}, \MPCmax_{t_{n-1}}}\vFunc_{t_{n-2}}\Vert_{\boundFunc} \leq \Shrinker \Vert \vFunc_{t_{n-1}} - \vFunc_{t_{n-2}}\Vert_{\boundFunc}.
```

As such, $\Vert \vFunc_{t_{n}} - \vFunc_{t_{n-1}}\Vert_{\boundFunc } \leq \Shrinker \Vert \vFunc_{t_{n-1}} - \vFunc_{t_{n-2}}\Vert_{\boundFunc }$; because $n$ is arbitrary and $\alpha$ holds for all $n$ by Theorem [1](#thm-cmap), this is a sufficient condition for $\left\{\vFunc_{T-n}\right\}_{n=k+2}^{\infty}$ to be a Cauchy sequence.

Since $\mathcal{C}_{\boundFunc }\left(\Reals_{++},\Reals\right)$ is a complete metric space, and $\vFunc_{t_{n-2}} \in \mathcal{C}_{\boundFunc }\left(\Reals_{++},\Reals\right)$ for each $n$, $\vFunc_{t_{n}}$ converges to $v$, with $v\in \mathcal{C}_{\boundFunc }\left(\Reals_{++},\Reals\right)$.
The proof for Item (i) and Item (ii) is continued in Appendix [](#sec-Tcontractionmapping).)
:::

The proof above shows that the sequence of value functions produced by the iteration of the per-period Bellman operators $\TMap^{\MPCmin_{T-n}, \MPCmax_{T-n}}$ will be a Cauchy sequence converging to the limiting solution.
Due to [weak return impatience](#ass-WRIC), the upper bound on the per-period consumption converges to a strictly positive share of market resources, preventing consumption from converging to zero.

:::{prf:remark}
:label: remark-ricstationary
:enumerator: 3

Under [return impatience](#RPFacDefn), $\MPCmin_{T-n}\geq \MPCmin>0$ for all $n$, and thus for $k\in \mathbb{N}$ large enough, $\TMap^{\MPCmin, \MPCmax_{T-k}}$ will be a stationary contraction map and we will have $\vFunc_{T-n} = \TMap^{\MPCmin, \MPCmax_{T-k}}\vFunc_{T-n+1}$ for all $n>k$, because the maximizer $\cFunc_{T-n}(\mNrm)$ lies in $[\MPCmin_{T-n}\mNrm,\MPCmax_{T-n}\mNrm]$, which is inside $[\MPCmin\mNrm,\MPCmax_{T-k}\mNrm]$ by Lemma [1](#lemm-MPC). However, without [return impatience](#RPFacDefn), $\MPCmin = 0$, so the finite-horizon policies are no longer bracketed away from zero by a single positive lower share. The stationary operator $\TMap^{\MPCmin, \MPCmax_{T-k}}$ then degenerates to $\TMap^{0, \MPCmax_{T-k}}$, and our Berge-based self-map argument (Claim [5](#clm-hiraguchi_cont)) no longer applies directly, since the correspondence $\mNrm\mapsto(0,\mNrm)$ is not compact-valued (recall Section [](#subsubsec-challengesDP)); one would instead have to invoke the Inada condition $\uFunc(0^{+})=-\infty$ (which holds under $\CRRA>1$) to keep the maximizer interior.
:::

Finite value of autarky is the second assumption required to show existence of limiting solutions and guarantees the value is finite (in levels) for a consumer who spent exactly their permanent income every period (see Section [](#subsec-TheModelUncertainty)).
The intuition for the finite value of autarky condition is that, with an infinite-horizon, with any strictly positive initial amount of bank balances $\bNrm_{0}$, in the limit your value can always be made greater than you would get by consuming exactly the sustainable amount (say, by consuming $(\rfree/\Rfree)\bNrm_{0}-\epsilon$ for some arbitrarily small $\epsilon>0$).

:::{prf:remark}
:label: remark-cStatStrctPos
:enumerator: 4

Since $\MPCmax_{T-n} m \geq \cFunc_{T-n}(\mNrm)\geq \MPCmin_{T-n} m\geq \MPCmin m$, $\MPCmax_{T-n}\rightarrow\MPCmax$, and $\cFunc_{T-n}$ converges point-wise to $\cFunc$, $\MPCmax m \geq \cFunc(\mNrm)\geq \MPCmin m$. Moreover, since $\cFunc$ satisfies Equation [(29)](#eq-stationarybellman) and $\vFunc \in \mathcal{C}_{\boundFunc }\left(\Reals_{++},\Reals\right)$, $\cFunc(\mNrm)>0$ for $\mNrm>0$: because $\CRRA>1$ gives $\uFunc(0^{+})=-\infty$ while $\vFunc(\mNrm)$ is finite and, with $\cNrm=0$, the continuation is finite ($\mNrm^{\nxt}\geq\RNrmByGRnd\mNrm>0$ a.s.), $\cFunc(\mNrm)=0$ would force $\vFunc(\mNrm)=-\infty$.
:::

Finally, we verify that the converged non-degenerate consumption functions satisfies the same marginal propensities to consume the per-period consumption functions.

:::{prf:lemma}
:label: lemma-MPCBoundsConvg
:enumerator: 2

If [weak return impatience](#ass-WRIC) (Assumption [L.4](#ass-WRIC)) and [finite value of autarky](#ass-FVAC) (Assumption [L.1](#ass-FVAC)) hold, then $\cFunc$ is concave on $\Reals_{++}$, $\cFunc(\mNrm)/\mNrm$ is non-increasing, $\lim\limits_{m\rightarrow \infty} \cFunc (m)/m =\MPCmin$ and $\lim\limits_{m\rightarrow 0} \cFunc (m)/m =\MPCmax$. Because $\cFunc$ is concave, the first limit is also the limit as $\mNrm\rightarrow\infty$ of its one-sided derivatives, which exist everywhere and equal $\cFunc^{\prime}(\mNrm)$ wherever $\cFunc$ is differentiable.
:::

:::{prf:proof}

See Appendix [](#sec-ApndxConcaveCFunc) for the proof.
:::

(subsubsec-deatonIsLimit)=
### The Liquidity Constrained Solution as a Limit

Recall the common assumption {cite:p}`deatonLiqConstr,aiyagari:ge,lsIncFluct,mstIncFluct` of a strictly positive minimum value of income and a non-trivial artificial liquidity constraint, namely $\aNrm_{t}\geq 0$.
We will refer to the set-up from Section [](#subsec-Setup), with Assumption [2](#thm-convgtobellman) modified so $\pZero=0$ as the “liquidity constrained problem.” Let $\cFunc_{t}(\bullet;\pZero)$ be the consumption function for a problem where Assumption [I.1](#ass-shocks) holds for a given fixed $\pZero$, with $\pZero>0$.
Moreover, let $\cnstr{\cFunc}_{t}$ be the limiting consumption function for the liquidity constrained problem (note that the liquidity constraint $\cNrm_{t}\leq \mNrm_{t}$, or $\aNrm_{t}\geq 0$, becomes relevant only when $\pZero= 0$).
The discussion in Appendix [](#sec-LiqConstrAsLimit) shows how an finite-horizon solution to the liquidity constrained problem, $\cnstr{\cFunc}_{t}$ , is the limit of the problems as the probability $\pZero$ of the zero-income event approaches zero.

Intuitively, if we impose the artificial constraint without changing $\pZero$ and maintain $\pZero>0$, it would not affect behavior.
This is because the possibility of earning zero income over the remaining horizon already prevents the consumer from ending the period with zero assets.
For precautionary reasons, the consumer will save something.
However, the *extent* to which the consumer feels the need to make this precautionary provision depends on the *probability* that it will turn out to matter.
As $\pZero \rightarrow 0$, the precautionary saving induced by the zero-income events approaches zero, and “zero” is the amount of precautionary saving that would be induced by a zero-probability event by the impatient liquidity constrained consumer.
Appendix [](#sec-LiqConstrAsLimit) gives the argument in a simplified version of the problem, and Theorem [11](#thm-LiqConstrLimitPositiveMinimum) in Appendix [](#sec-ApndxPositiveMinimumIncome) proves it for the full problem at every horizon and, if [finite value of autarky](#ass-FVAC) holds, for the limiting solutions.

(sec-individStability)=
# Individual Buffer Stock Stability

In this section we analyse two notions of stability which will be useful for studying either an individual or a population of individuals who behave according to the converged consumption rule.
Consider an individual who at time $t$ holds normalized market resources $\mNrm_{t}$, and market resources in levels $\mLvl_{t}$, and follows the converged decision function $\cFunc$.
The time-$t$ consumption for the consumer will be $\cNrm_{t} = \cFunc(\mNrm_{t})$ and normalized market resources in time $t+1$ will be a random variable $\mNrm_{t+1} = \RNrmByGRnd_{t+1}(\mNrm_{t} - \cFunc(\mNrm_{t})) + \tranShkAll_{t+1}$.[^none-of-the]

Our first notion of stability concerns the existence of a unique ‘buffer stock target’ for the individual; we are interested in whether the current level of normalized market resources is above or below a ‘target’ level such that the magnitude of the precautionary motive (which causes a consumer to save) exactly balances the impatience motive (which makes them want to dissave).
At the individual target, expected normalized market resources in the next period, *conditioned on current normalized market resources*, will be the same as in the current period.
The intensifying strength of the precautionary motive with decreasing market resources can ensure stability of the target.
Below the target, the urgency to save due to the precautionary motive leads to an expected rise in market resources.
Conversely, above the target, impatience prevails, leading to an expected reduction of market resources.

Our second, weaker, notion of stability gives conditions for the individual such that an aggregate balanced growth path exists. To motivate this notion, consider Figure [1](#fig-cNrmTargetFig) which shows the expected growth factors for consumption, the level of market resources, and normalized market resources, $\Ex_{t}[\cLvl_{t+1}/\cLvl_{t}]$, $\Ex_{t}[\mLvl_{t+1}/\mLvl_{t}]$, and $\Ex_{t}[\mNrm_{t+1}/\mNrm_{t}]$.[^the-figure-is]
Begin by noting how the figure shows that as $\mNrm_{t} \rightarrow \infty$ the expected consumption growth factor goes to ${\APFac}$, indicated by the lower bound in Figure [1](#fig-cNrmTargetFig).
Moreover, as $\mNrm_{t}$ approaches zero, the consumption growth factor approaches $\infty$.
(Proposition [4](#prop-convgGrowth) in Appendix [](#subsec-AppxCgrowthFac) establishes the asymptotic growth factors formally.)

Next, consider the implications of Figure [1](#fig-cNrmTargetFig) for individual stability.
The figure shows a pseudo-target for normalized market resources, $\mNrm_{t} = \mBalLvl$, at which the expected growth factor of the level of market resources $\mLvl$ matches the expected growth factor of permanent income $\PermGroFac$.
A distinct and larger target ratio, $\mTrgNrm$, also exists.
At this ratio, $\Ex_{t}[\mNrm_{t+1}/\mNrm_{t}]=1$, and the expected growth factor of consumption is less than $\PermGroFac$.
Importantly, conditioned on an individual’s time $t$ state, this model does not have a single $\mNrm$ at which $\permLvl$, $\mLvl$ and $\cLvl$ are all expected to grow at the same rate.
Yet, when we aggregate across individuals, balanced growth paths can exist.
Importantly, balanced growth paths can exist even if a buffer stock target, where $\Ex_{t}[\mNrm_{t+1}/\mNrm_{t}]=1$, does not exist.
What we require for aggregate stability is the weaker notion of a ‘pseudo-target’, namely that there is some ${\mBalLvl}$ such that if $\mNrm_{t}>{\mBalLvl}$, then $\Ex_{t}[\mLvl_{t+1}/\mLvl_{t}] < \PermGroFac$.

```{figure} Figures/cNrmTargetFig.svg
:label: fig-cNrmTargetFig
:enumerator: 1
:width: 80%

Buffer Stock Target and Pseudo-Target
```

(subsec-onetarget)=
## Existence of Target and Pseudo-Target

(TheoremTarget)=
For both results below, consider the problem defined in Section [](#subsec-Setup).
The first stabiltiy result guarantees the existence of a buffer stock target $\mTrgNrm$ such that if $\mNrm_{t}=\mTrgNrm$, then $\Ex_{t}[\mNrm_{t+1}]=\mNrm_{t}$.
Existence of such a target requires [strong growth impatience](#GICMod).

:::{prf:theorem} Buffer Stock Target
:label: thm-target
:enumerator: 3

If [weak return impatience](#ass-WRIC) (Assumption [L.4](#ass-WRIC)), [finite value of autarky](#ass-FVAC) (Assumption [L.1](#ass-FVAC)) and [strong growth impatience](#GICMod) (Assumption [S.2](#ass-GICMod)) hold, then there exists a unique $\mTrgNrm$, with $\mTrgNrm>0$, such that:

```{math}
:label: eq-mTarget
:enumerator: 31
\Ex_t [{\mNrm}_{t+1}/\mNrm_t] = 1 \mbox{~if~} \mNrm_t = \mTrgNrm,
```

and,

```{math}
:label: eq-stability
:enumerator: 32
\begin{aligned}
\forall {\mNrm}_t\in(0,\mTrgNrm),      \,\,& \Ex_t [{\mNrm}_{t+1}] > {\mNrm}_t  \\
\forall {\mNrm}_t\in(\mTrgNrm,\infty), \,\,& \Ex_t [{\mNrm}_{t+1}] < {\mNrm}_t.
\end{aligned}
```
:::

:::{prf:proof}

See Appendix [](#subsubsec-AppxIndividTarget) for the proof.
:::

(mTargImplicit)=
Since $\mNrm_{t+1}= (\mNrm_{t}-\cFunc(\mNrm_{t}))\RNrmByGRnd_{t+1} +\tranShkAll_{t+1}$, the implicit equation for $\mTrgNrm$ becomes:

```{math}
:label: eq-mTargImplicit
:enumerator: 33
\begin{aligned}
\Ex_{t} [(\mTrgNrm-\cFunc(\mTrgNrm))\RNrmByGRnd_{t+1}+\tranShkAll_{t+1}] & = \mTrgNrm     \\   (\mTrgNrm-\cFunc(\mTrgNrm))\underbrace{\RNrmByG\Ex_{t}[\permShk^{-1}]}_{\colon = \bar{\RNrmByGRnd}}+1 & = \mTrgNrm .
\end{aligned}
```

(balgrostableSolve)=
The second, and less restrictive, definition of a target derives from a traditional aggregate question in macro models: whether or not there is a ‘balanced growth’ path in which aggregate variables (income, consumption, market resources) all grow by the same factor $\PermGroFac$.
In particular, if [growth impatience](#GICRaw) holds, the problem will exhibit a ‘pseudo-target’, by which we mean that there is some ${\mBalLvl}$ such that if $\mNrm_{t}>{\mBalLvl}$, then $\Ex_{t}[\mLvl_{t+1}/\mLvl_{t}] < \PermGroFac$.

Conversely if $\mNrm_{t}<{\mBalLvl}$ then $\Ex_{t}[\mLvl_{t+1}/\mLvl_{t}] > \PermGroFac$.
The pseudo-target $\mBalLvl$ will be such that $\mLvl$ growth matches $\PermGroFac$, allowing us to write the implicit equation for $\mBalLvl$ as follows:

```{math}
:label: eq-balgrostable
:enumerator: 34
\begin{aligned}
\Ex_{t}[\mLvl_{t+1}]/\mLvl_{t} & =\Ex_{t}[\permLvl_{t+1}]/\permLvl_{t}
\\  \Ex_{t}[\mNrm_{t+1}\PermGroFac\permShk_{t+1}\permLvl_{t}]/(\mNrm_{t}\permLvl_{t}) & =\Ex_{t}[\permLvl_{t}\PermGroFac\permShk_{t+1}]/\permLvl_{t}
\\ \Ex_{t}\left[\permShk_{t+1}\underbrace{\left((\mNrm_{t}-\usual{\cFunc}(\mNrm_{t})\Rfree/(\PermGroFac\permShk_{t+1}))+\tranShkAll_{t+1}\right)}_{\mNrm_{t+1}}\right]/\mNrm_{t} & = 1
\\
\Ex_{t}\left[(\mBalLvl-\usual{\cFunc}(\mBalLvl))\overbrace{\Rfree/\PermGroFac}^{\RNrmByG}+\permShk_{t+1}\tranShkAll_{t+1}\right] & = \mBalLvl
\\  (\mBalLvl-\usual{\cFunc}(\mBalLvl))\RNrmByG + 1 & = \mBalLvl .
\end{aligned}
```

The only difference between [(34)](#eq-balgrostable) and [(33)](#eq-mTargImplicit) is the substitution of $\RNrmByG$ for $\bar{\RNrmByGRnd}$.[^a-third-stable]$^{,}$

Under the weaker [growth impatience](#GICRaw) condition, we can verify the existence of this pseudo-target, $\mBalLvl$.

:::{prf:theorem} ‘Pseudo-Target’
:label: thm-MSSBalExists
:enumerator: 4

If [weak return impatience](#ass-WRIC) (Assumption [L.4](#ass-WRIC)), [finite value of autarky](#ass-FVAC) (Assumption [L.1](#ass-FVAC)) and [growth impatience](#GICRaw) (Assumption [S.1](#ass-GICRaw)) hold, then there exists a unique $\mBalLvl$, with $\mBalLvl>0$ such that:

```{math}
:label: eq-mBalLvl
:enumerator: 35
\Ex_t [\permShk_{t+1}{\mNrm}_{t+1}/\mNrm_t] = 1 \mbox{~if~} \mNrm_t = \mBalLvl.
```

Moreover,

```{math}
:label: eq-stabilityStE
:enumerator: 36
\begin{aligned}
\forall {\mNrm}_t\in(0,\mBalLvl),      \,\,& \Ex_{t}[\mLvl_{t+1}]/\mLvl_{t} > \PermGroFac \\
\forall {\mNrm}_t\in(\mBalLvl,\infty), \,\,& \Ex_{t}[\mLvl_{t+1}]/\mLvl_{t} < \PermGroFac.
\end{aligned}
```
:::

:::{prf:proof}

See Appendix [](#subsubsec-AppxPseudoSS) for the proof.
:::

## Example With Balanced-Growth $\mBalLvl$ But No Target $\mTrgNrm$

Because the equations defining the buffer stock target and pseudo-target, [(33)](#eq-mTargImplicit) and [(34)](#eq-balgrostable), differ only by substitution of $\RNrmByG$ for $\bar{\RNrmByGRnd}=\RNrmByG \Ex[\permShk^{-1}]$, if there are no permanent shocks ($\permShk \equiv 1$), the conditions are identical.
For many parameterizations (e.g., under the baseline parameter values used for constructing figure [1](#fig-cNrmTargetFig)), $\mTrgNrm$ and $\mBalLvl$ will not differ much.

```{figure} Figures/GICModFailsButGICRawHolds.svg
:label: fig-GICModFailsButGICRawHolds
:enumerator: 3
:width: 100%

Finite value of autarky and growth impatience hold but strong growth impatience fails: No Individaul Target Exists But Aggregate Target Does
```

(PermGroFacAdj)=
An illuminating exception is exhibited in Figure [3](#fig-GICModFailsButGICRawHolds), which modifies the baseline parameter values by quadrupling the variance of the permanent shocks, enough to cause failure of [strong growth impatience](#GICMod); now there is no target level of market resources $\mTrgNrm$.
Nonetheless, the pseudo-target still exists because it turns off realizations of the permanent shock.
It is tempting to conclude that the reason target $\mTrgNrm$ does not exist is that the increase in the size of the shocks induces a precautionary motive that increases the consumer’s effective patience.
The interpretation is not correct because as market resources approach infinity, precautionary saving against noncapital income risk becomes negligible (as the proportion of consumption financed out of such income approaches zero).
The correct explanation is more prosaic: The increase in uncertainty boosts the expected uncertainty-modified rate of return factor from $\RNrmByG$ to $\bar{\RNrmByGRnd}>\RNrmByG$ which reflects the fact that in the presence of uncertainty the expectation of the inverse of the growth factor increases: $\PermGroFacAdj < \PermGroFac$.
That is, in the limit as $\mNrm \rightarrow \infty$ the increase in effective impatience reflected in $\GPFacMod > \GPFacRaw$ is entirely due to the elevation of the expected normalized return factor under uncertainty, not to a (limiting) change in precaution.
In fact, the next section will show that an aggregate balanced growth equilibrium will exist even when realizations of the permanent shock are not turned off: The required condition for aggregate balanced growth is the regular [growth impatience](#GICRaw), which ignores the magnitude of permanent shocks.[^szeidlinvariants-impatience-condition]

Before we get to the formal arguments, the key insight can be understood by considering an economy that starts, at date $t$, with the entire population at $\mNrm_{t}=\mBalLvl$, but then evolves according to the model’s assumed dynamics between $t$ and $t+1$.
Equation [(34)](#eq-balgrostable) will still hold, so for this first period, at least, the economy will exhibit balanced growth: the growth factor for aggregate $\MLvl$ will match the growth factor for permanent income $\PermGroFac$.
It is true that there will be people for whom the financial balances ratio, $\bNrm_{t+1}$, where $\bNrm_{t+1} = \aNrm_{t}\Rfree/(\PermGroFac\permShk_{t+1})$, is boosted by a small draw of $\permShk_{t+1}$.
However, their contribution to the *level* of the aggregate variable is given by $\bLvl_{t+1}=\bNrm_{t+1}\pLvl_{t}\PermGroFac\permShk_{t+1}$, so their $\bNrm_{t+1}$ is reweighted by an amount that exactly unwinds that divisor-boosting.
This means that it is possible for the consumption-to-permanent-income ratio for every consumer to be small enough that their market resources ratio is expected to rise, and yet for the economy as a whole to exhibit a balanced growth equilibrium with a finite aggregate balanced growth steady state $\BalGroFac{\MNrm}$ (this is not numerically the same as the individual [pseudo-target](#balgrostableSolve) ratio $\mBalLvl$ because the problem’s nonlinearities have consequences when aggregated).[^still-the-pseudo]

(The-Aggregate-and-Idiosyncratic-Relationship-Between-Consumption-Growth-and-Income-Growth)=
# Aggregate Invariant Relationships

(GICSdl)=
In this section, we move from characterizing the individual decision rule to properties of a distribution of individuals following the converged non-degenerate consumption rule $\cFunc$.
Assume a continuum of *ex ante* identical buffer-stock households, with constant total mass normalized to one and indexed by $i$.
Szeidl {cite:yearpar}`szeidlInvariant` proved that such a population, following the consumption rule $\cFunc$, will be characterized by invariant distributions of $\mNrm$, $\cNrm$, and $\aNrm$ under the log growth impatience condition:[^szeidlinvariants-equation-9]

```{math}
:label: eq-GICSdl
:enumerator: 38
\begin{gathered}\begin{aligned}
\log~\GPFacRaw & < \Ex [\log \permShk]
\end{aligned}\end{gathered}
```

which is stronger than our [growth impatience](#GICRaw) ($\GPFacRaw < 1$), but weaker than our [strong growth impatience](#GICMod) ($\GPFacMod < 1$).[^take-the-lognormal]

(Growth-Rates-of-Aggregate-Income-and-Consumption)=
{cite:t}`harmenbergInvariant` substitutes a clever change of probability-measure into Szeidl’s proof, with the implication that under [growth impatience](#GICRaw), invariant *permanent-income-weighted* distributions of $\mNrm$ and $\cNrm$ exist (see Section [](#sec-AppxHarmImpGIC) in the Appendix).
In particular, let $\CDF_{\mNrm_{t},\permLvl_{t}}$ be the joint CDF of normalized market resources and permanent income at time $t$.[^in-the-notation] The permanent-income-weighted CDF of $\mNrm_{t}$, $\Harm{\CDF}_{\mNrm_{t}}$, will be:

```{math}
:label: eq-HarmCDF
:enumerator: 39
\Harm{\CDF}_{\mNrm_{t}}(x) = \PermGroFac^{-t}\int_{0}^{x}\int_{0}^{\infty} \permLvl\CDF_{\mNrm_{t},\permLvl_{t}}(d\mNrm,d\permLvl)
```

(test-Harmenbergs-method)=
Simply put, the permanent-income-weighted CDF shows how the total ‘mass’ of permanent income is distributed along normalized market resources. The change of variables allows {cite:t}`harmenbergInvariant` to prove a conjecture from an earlier draft of this paper ({cite:t}`BufferStockTheoryQESubmit`) that under [growth impatience](#GICRaw), aggregate consumption grows at the same rate $\PermGroFac$ as aggregate noncapital income in the long run (with the corollary that aggregate assets and market resources grow at that same rate). {cite:t}`harmenbergInvariant` also shows how the reformulation can reduce costs of calculation by over a factor of 100.[^the-harmenberg-method] The remainder of this section draws out the implications of these points for aggregate balanced growth factors.

(subsec-cGroEqPermGroFacQ)=
## Aggregate Balanced Growth of Income, Consumption, and Wealth

Define $\Mean$ to yield the expected value operator with respect to the empirical distribution of a variable across the population (as distinct from the operator $\Ex$ which represents beliefs about the future for a given individual).[^formally-fix-an] Using boldface capitals for aggregates, the growth factor for aggregate noncapital income becomes:

```{math}
:enumerated: false
\YLvl_{t+1}/\YLvl_{t}  = \Mean\left[\tranShkAll_{t+1}\PermGroFac \permShk_{t+1}\permLvl_{t}\right]/\Mean\left[\permLvl_{t}\tranShkAll_{t}\right] = \PermGroFac
```

because of the independence assumptions we have made about the shocks $\tranShkAll$ and $\permShk$.

Consider an economy that satisfies the Szeidl impatience condition [(38)](#eq-GICSdl) and has existed for long enough by date $t$ that we can consider it as Szeidl-converged.
In such an economy a microeconomist with a population-representative panel dataset could calculate the growth factor of consumption for each individual household, and take the average:

```{math}
:label: eq-MeanDeltaLogC
:enumerator: 40
\begin{aligned}
\Mean\left[\Delta \log \cLvl_{t+1}\right]  & = \Mean\left[ \log {\cNrm}_{t+1}\permLvl_{t+1} - \log c_{t}\permLvl_{t}\right]  \\
& = \Mean\left[ \log \permLvl_{t+1}- \log \permLvl_{t}\right] + \Mean\left[ \log {\cNrm}_{t+1} - \log c_{t}\right].
\end{aligned}
```

Because this economy is Szeidl-converged, distributions of $\cNrm_{t}$ and $\cNrm_{t+1}$ will be identical, so that the second term in [(40)](#eq-MeanDeltaLogC) disappears;[^this-needs-to] hence, mean cross-sectional log growth rates of consumption and permanent income are the same:

```{math}
:label: eq-MeanDeltaLogCeqMeanDeltaLogP
:enumerator: 41
\begin{gathered}\begin{aligned}
\Mean\left[\Delta \log \cLvl_{t+1}\right]  & = \Mean\left[ \Delta \log \permLvl_{t+1}\right] = \log \PermGroFac + \Ex[\log \permShk] .
\end{aligned}\end{gathered}
```

In a Harmenberg-invariant economy (and therefore also any Szeidl-invariant economy), a similar proposition holds in the cross-section as a direct implication of the fact that a constant proportion of total permanent income is accounted for by the successive sets of consumers with any particular $\mNrm$ (recall Equation [(39)](#eq-HarmCDF)).
This fact is one way of interpreting Harmenberg’s definition of the density of the permanent-income-weighted invariant distribution of $\mNrm$; call this density $\Harm{f}$.
To understand $\Harm{f}$, we can see how total aggregate market resources held by people with given $\mNrm$ will be:

```{math}
:enumerator: 42
\MLvl_{t}=\PermLvlAgg_{t}\Harm{f}(m)m
```

Because $\Harm{f}$ is invariant and aggregate permanent income grows by the factor $\PermGroFac$, $\MLvl_{t}$ grows by the same factor.
We will now use this property of $\Harm{f}$ to show that aggregate consumption also grows at rate $\PermGroFac$.
Call $\CLvl_{t}(\mNrm)$ the total amount of consumption at date $t$ by persons with market resources $\mNrm$, and note that in the invariant economy this is given by the converged consumption function $\cFunc(\mNrm)$ multiplied by the amount of permanent income accruing to such people $\Harm{f}(\mNrm)\PermLvlAgg_{t}$.
Since $\Harm{f}(\mNrm)$ is invariant and aggregate permanent income grows according to $\PermLvlAgg_{t+1} = \PermGroFac \PermLvlAgg_{t}$, for any $\mNrm$, the following characterizes the growth of total consumption:

```{math}
:enumerated: false
\begin{aligned}
\log \CLvl_{t+1} - \log \CLvl_{t} &
= \log \cFunc(\mNrm) \Harm{f}(\mNrm)\PermLvlAgg_{t+1} - \log \cFunc(\mNrm)\Harm{f}(\mNrm)\PermLvlAgg_{t} \\
& = \log \PermGroFac.
\end{aligned}
```

(subsec-Covariances)=
## Aggregate Balanced Growth and Idiosyncratic Covariances

Harmenberg shows that the covariance between the individual consumption ratio $\cNrm$ and the idiosyncratic component of permanent income $\permLvl$ does not shrink to zero; thus, covariances are another potential measurement for construction of microfoundations.

Consider a date-$t$ Harmenberg-converged economy, and define the mean value of the consumption ratio as $\avg{\cNrm}_{t+n} \equiv \Mean[\cNrm_{t+n}]$.[^is-finite-at]
Normalizing period-$t$ aggregate permanent income to $\PermLvlAgg_{t}=1$, total consumption at $t+1$ and $t+2$ are

```{math}
:label: eq-atp2vsatp1
:enumerator: 43
\begin{aligned}
\CLvl_{t+1} & = \Mean[\cNrm_{t+1}\permLvl_{t+1}] = \avg{\cNrm}_{t+1}\PermGroFac^{1} + \cov_{t+1}(\cNrm_{t+1}, \permLvl_{t+1})
\\  \CLvl_{t+2} & = \Mean[\cNrm_{t+2}\permLvl_{t+2}] = \avg{\cNrm}_{t+2}\PermGroFac^{2} + \cov_{t+2}(\cNrm_{t+2}, \permLvl_{t+2})
\end{aligned}
```

and Harmenberg’s proof that $\CLvl_{t+2}-\PermGroFac \CLvl_{t+1}=0$ allows us to obtain:

```{math}
:label: eq-cNrmvsCov
:enumerator: 44
\begin{aligned}
\left(\avg{\cNrm}_{t+2} - \avg{\cNrm}_{t+1}\right)\PermGroFac^{2} & = \PermGroFac \cov_{t+1} - \cov_{t+2} .
\end{aligned}
```

In a Szeidl-invariant economy, $\avg{\cNrm}_{t+2} = \avg{\cNrm}_{t+1}$,[^this-needs-to-be] so the economy exhibits balanced growth in the covariance:

```{math}
:enumerator: 45
\begin{gathered}\begin{aligned}
\cov_{t+2} & = \PermGroFac \cov_{t+1}.
\end{aligned}\end{gathered}
```

The more interesting case is when the economy is Harmenberg- but not Szeidl-invariant.
In that case, if the $\cov$ and the $\avg{\cNrm}$ terms have constant growth factors $\GroFac_{\cov}$ and $\GroFac_{\avg{\cNrm}}$,[^this-if-is] an equation corresponding to [(44)](#eq-cNrmvsCov) will hold in $t+n$:

```{math}
:label: eq-aNrmGrovsCovGronm1
:enumerator: 46
\begin{aligned}
(\overbrace{\GroFac_{\avg{\cNrm}}^{n}\avg{\cNrm}_{t}}^{\avg{\cNrm}_{t+n}}-\GroFac^{n-1}_{\avg{\cNrm}}\avg{\cNrm}_{t})\PermGroFac^{n} & = \left(\PermGroFac\GroFac_{\cov}^{n-1} -\GroFac_{\cov}^{n}\right)\cov_{t}
\\ (\GroFac_{\avg{\cNrm}}\PermGroFac)^{n-1} (\GroFac_{\avg{\cNrm}}-1)\avg{\cNrm}_{t}\PermGroFac & = \GroFac_{\cov}^{n-1}(\PermGroFac - \GroFac_{\cov}) \cov_{t}
\end{aligned}
```

so for the LHS and RHS to grow at the same rates we need

```{math}
:label: eq-aNrmGrovscovGro
:enumerator: 47
\begin{gathered}\begin{aligned}
\GroFac_{\cov}  & = \GroFac_{\avg{\cNrm}}\PermGroFac .
\end{aligned}\end{gathered}
```

This is intuitive: In the Szeidl-invariant economy, it just reproduces our result above that the covariance exhibits balanced growth because $\GroFac_{\avg{\cNrm}}=1$.
The revised result just says that in the Harmenberg case where the mean value $\avg{\cNrm}$ of the consumption ratio $\cNrm$ can grow, the covariance must rise in proportion to any ongoing expansion of $\avg{\cNrm}$ (as well as in proportion to the growth in $\permLvl$).

(subsec-microfoundations)=
## Implications for Microfoundations

Thus we have microeconomic propositions, for both growth factors and for covariances of observable variables,[^parallel-results-to] that can be tested in either cross-section or panel microdata to judge (and calibrate) the microfoundations that should hold for any macroeconomic analysis that requires balanced growth for its conclusions.

At first blush, these points are reassuring; one of the most persuasive arguments for the agenda of building microfoundations of macroeconomics is that newly available ‘big data’ allow us to measure cross-sectional covariances with great precision, so that we can use microeconomic natural experiments to disentangle questions that are hopelessly entangled in aggregate time-series data.
Knowing that such covariances ought to be a stable feature of a stably growing economy is therefore encouraging.

But this discussion also highlights an uncomfortable point: In the model as specified, permanent income does not have a limiting distribution; it becomes ever more dispersed as the economy with infinite-horizon consumers continues to exist indefinitely.

A few microeconomic data sources permit direct measurement of ‘permanent income’; among the best (in data quality and span) is data from the Norwegian national registry, which has a long span of well-measured data for millions of Norwegians. Recent work by {cite:t}`crawleyParsimonious` demonstrates that these data point strongly to the presence of a component of income shocks that is either truly permanent, or so extremely highly serially correlated as to be indistinguishable from permanent shocks. Using IRS tax data, {cite:t}`dhprvInequality` similarly find a large permanent (or very nearly permanent) component to income shocks. In quite a different exercise {cite:t}`cstwMPC` show that their calibration of the magnitude of permanent shocks (and mortality; see below) yield a simulated distribution of permanent income that matches answers in the U.S. *Survey of Consumer Finances* (‘SCF’) to a question designed to elicit a direct measure of respondents’ permanent income.
For macroeconomists who want to build microfoundations by comparing the microeconomic implications of their models to micro data (directly – not in ratios to difficult-to-meaure ‘permanent income’), it would be something of a challenge to determine how to construct empirical-data-comparable simulated results from a model with no limiting distribution of permanent income.

Death can solve this problem.

(sec-Mortality)=
## Mortality Yields Invariance

(Blanchard-Lives)=
Most heterogeneous-agent models incorporate a constant positive probability of death, following {cite:t}`blanchardFinite` and {cite:t}`yaari1965uncertain`.
In the Blanchardian model, if the probability of death exceeds a threshold that depends on the size of the permanent shocks, {cite:t}`cstwMPC` show that the limiting distribution of permanent income has a finite variance.
{cite:t}`blanchardFinite` assumes a universal annuitization scheme in which estates of dying consumers are redistributed to survivors in proportion to survivors’ wealth, giving the recipients a higher effective rate of return.
This treatment has considerable analytical advantages, most notably that the effect of mortality on the time preference factor is the exact inverse of its effect on the (effective) interest factor.
That is, if the ‘pure’ time preference factor is $\DiscFacRaw$ and probability of remaining alive (not dead) is $\Alive$, then the assumption that no utility accrues after death makes the effective discount factor $\DiscFacLiv=\DiscFacRaw\Alive$ while the enhancement to the rate of return from the annuity scheme yields an effective interest factor $\RfreeEff=\Rfree/\Alive$ (recall that because of white-noise mortality, the average wealth of the two groups is identical).
Combining these, the effective patience factor in the new economy $\DiscFacLiv \RfreeEff$ is unchanged from its value in the infinite-horizon model:

```{math}
:enumerator: 48
\DiscFacLiv \RfreeEff = {\left(\DiscFac \Alive \Rfree / \Alive\right)}^{1/\CRRA} = {\left(\Rfree \DiscFacRaw\right)}^{1/\CRRA} = \APFac.
```

The only adjustments this requires to the analysis above are therefore to the few elements that involve a role for the interest factor distinct from its contribution to $\APFac$ (principally, the [RIC](#RPFacDefn), which becomes $\APFac/\RfreeEff$).

(Modigliani-Lives)=
{cite:t}`blanchardFinite`’s innovation was valuable not only for the insight it provided but also because when he wrote, the principal alternative, the Life Cycle model of {cite:t}`modiglianiWealth`, was computationally challenging given then-available technologies.
Despite its (considerable) conceptual value, Blanchard’s analytical solution is now rarely used because essentially all modern modeling incorporates uncertainty, constraints, and other features that rule out analytical solutions anyway.
The simplest alternative to Blanchard is to follow Modigliani in constructing a realistic description of income over the life cycle and assuming that any wealth remaining at death occurs accidentally (not implausible, given the robust finding that for the great majority of households, bequests amount to less than 2 percent of lifetime earnings, {cite:t}`hendricksBequests,hendricksSmallBequests`).

Even if bequests are accidental, a macroeconomic model must make some assumption about how they are disposed of: As windfalls to heirs, estate tax proceeds, etc.
We again consider the simplest choice, because it represents something of a polar alternative to Blanchard.
Without a bequest motive, there are no behavioral effects of a 100 percent estate tax; we assume such a tax is imposed and that the revenues are effectively thrown in the ocean: The estate-related wealth effectively vanishes from the economy.

(GICLivModDefn)=
The chief appeal of this approach is the simplicity of the change it makes in the condition required for the economy to exhibit a balanced growth equilibrium (for consumers without a life cycle income profile).
If $\Alive$ is the probability of remaining alive, the condition changes from the plain [growth impatience](#GICRaw) to a looser mortality-adjusted version of [growth impatience](#GICRaw):

```{math}
:label: eq-GICLivMod
:enumerator: 49
\begin{gathered}\begin{aligned}
\Alive  \APFac_{\PermGroFac} & < 1.
\end{aligned}\end{gathered}
```

With no income growth, what is required to prohibit unbounded growth in aggregate wealth is the condition that prevents the per-capita wealth-to-permanent-income ratio of surviving consumers from growing faster than the rate at which mortality diminishes their collective population.
With income growth, the aggregate wealth-to-income ratio will head to infinity only if a cohort of consumers is patient enough to make the desired rate of growth of wealth fast enough to counteract combined erosive forces of mortality and productivity.

(sec-GICdiscussion)=
# Consumer Patience and Limiting Consumption

```{figure} Figures/cFuncsConverge.svg
:label: fig-cFuncsConverge
:enumerator: 4
:width: 100%

Convergence of the Consumption Rules
```

Having established our formal results, we are ready to describe how the various patience conditions determine the characteristics of the limiting consumption function.
To fix ideas, we start with a quantitative example using the familiar benchmark case where [return impatience](#RPFacDefn), [growth impatience](#GICRaw) and [finite human wealth](#eq-FHWC2) all hold, shown by Figure [4](#fig-cFuncsConverge).
The figure depicts the successive consumption rules that apply in the last period of life $(\cFunc_{T})$, the second-to-last period, and earlier periods under parameter values listed in Table [2](#table-Calibration).
(The 45 degree line is $\cFunc_{T}(\mNrm) = m$ because in the last period of life it is optimal to spend all remaining resources.)

Under the same parameter values, Figures [5](#fig-mpclimits)–[6](#fig-cFuncBounds) capture the theoretical bounds and MPCs of the converged consumption rule.
In Figure [5](#fig-mpclimits), as $\mNrm$ rises, the marginal propensity to consume approaches $\MPCmin=(1-\RPFac)$ as $m \rightarrow \infty$, the same as the perfect foresight MPC.
Moreover, as $\mNrm$ approaches zero, the MPC approaches $\MPCmax=(1-\pZero^{1/\CRRA}\RPFac)$.

```{figure} Figures/MPCLimits.svg
:label: fig-mpclimits
:enumerator: 5
:width: 100%

Limiting MPC’s
```

```{figure} Figures/cFuncBounds.svg
:label: fig-cFuncBounds
:enumerator: 6
:width: 100%

Upper and Lower Bounds on the Consumption Function
```

While in the presence of a constraint neither [return impatience](#RPFacDefn) nor [growth impatience](#GICRaw) is individually necessary for nondegeneracy of $\cFunc(m)$, a key conclusion of this section is that if *both* [return impatience](#RPFacDefn) and [growth impatience](#GICRaw) fail, the limiting solution *will* be degenerate: as the horizon recedes, consumption limits to zero, except on the knife-edge $\GPFacRaw=1$, where it limits to $\min[\mNrm,1]$ and the value diverges.
So, for a useful solution, at least one of these conditions must hold.[^recall-claim-ref] The case with [growth impatience](#GICRaw) but [return *patience*](#RPFacDefn) is particularly surprising, because it is not immediately clear what prevents our earlier conclusion (in other circumstances) that return patience leads $\cFunc(m)$ to asymptote to zero.
The trick is to note that if return patience holds, $\Rfree < \APFac$, while growth impatience means $\APFac < \PermGroFac$; together these inequalities tell us that $\Rfree < \PermGroFac$ so (limiting) human wealth is infinite.[^this-logic-holds]
But, if at any $\mNrm$ human wealth is unbounded, what prevents $\cFunc$ from asymptoting to $\cFunc(m)=\infty$ as the horizon gets arbitrarily long?
This is where the natural borrowing constraint comes in.
We will show that [growth impatience](#GICRaw) is sufficient, at any fixed $\mNrm$, to guarantee an upper bound to $\cFunc(m)$.
The insight is best understood by first abstracting from uncertainty and studying the perfect foresight case (with and without constraints).

(subsec-PFBdiscussion)=
## Model with Perfect Foresight

(Autarky-Value-PF)=
Claims [1](#claim-noRICGIC)-[2](#claim-PFConspC) established the relationship between the [finite value of autarky](#PFFVAC), [return impatience](#RPFacDefn) and [growth impatience](#GICRaw) in the context of a model with uncertainty.
The easiest way to grasp the relations among these conditions is by studying Figure [7](#fig-RelatePFGICFHWCRICPFFVAC).
Each node represents a quantity defined above.
The arrow associated with each inequality imposes the condition, which is defined by the originating quantity being smaller than the arriving quantity.
For example, one way we wrote the finite value of autarky (under perfect foresight) in Equation [(12)](#eq-PFFVAC) is $\APFac < \Rfree^{1/\CRRA} \PermGroFac^{1-1/\CRRA}$, so imposition of finite value of autarky is captured by the diagonal arrow connecting $\APFac$ and $\Rfree^{1/\CRRA}\PermGroFac^{1-1/\CRRA}$.
Traversing the boundary of the diagram clockwise starting at $\APFac$ involves imposing first [growth impatience](#GICRaw) ($\APFac < \PermGroFac$) then finite human wealth ($\PermGroFac < \PermGroFac(\Rfree/\PermGroFac)^{1/\CRRA} \longleftrightarrow \PermGroFac < \Rfree$), and the consequent arrival at the bottom right node tells us that these two conditions jointly imply perfect-foresight-finite-value-of-autarky.
Reversal of a condition reverses the arrow’s direction; so, for example, the bottom-most arrow going rightwards to $\Rfree^{1/\CRRA}\PermGroFac^{1-1/\CRRA}$ implies finite human wealth fails; but we can cancel the cancellation and reverse the arrow.
This would allow us to traverse the diagram clockwise from $\APFac$ through $\PermGroFac$ to $\Rfree^{1/\CRRA}\PermGroFac^{1-1/\CRRA}$ to $\Rfree$, revealing that imposition of [growth impatience](#GICRaw) and finite human wealth (and, redundantly, finite human wealth again) let us conclude that [return impatience](#RPFacDefn) holds because the starting point is $\APFac$ and the endpoint is $\Rfree$ (and we have traversed a chain of ‘is greater than’ relations).[^consult-appendix-ref]

```{figure} Figures/RelatePFGICFHWCRICPFFVAC.svg
:label: fig-RelatePFGICFHWCRICPFFVAC
:enumerator: 7
:width: 100%

Perfect Foresight Relation of Consumer Patience Conditions

The acronyms in this figure refer to each of the consumer patience conditions in the perfect foresight case. Refer to Table [3](#table-Comparison) for their definitions. An arrowhead points to the larger of the two quantities being compared; so, following the diagonal arrow imposes that absolute patience is smaller than the limit defined by the finite value of autarky factor, $\APFac < \PermGroFac (\Rfree/\PermGroFac)^{1/\CRRA}$ (this is one way of writing the [PFFVAC](#PFFVAC), equation [(12)](#eq-PFFVAC)
```

In the unconstrained case, [finite human wealth](#eq-FHWC2) was necessary since, without constraints, only this condition could prevent infinite borrowing in the limit (Proposition [1](#prop-pfUCFHWC)).
Looking at Figure [7](#fig-RelatePFGICFHWCRICPFFVAC), following the diagonal from $\APFac$ to the bottom-right corner corresponds to the direct of imposition of the [finite value of autarky](#PFFVAC), which implies that the existence of a non-degenerate solution *requires* [return impatience](#RPFacDefn) to hold.
To see why, if [return impatience](#RPFacDefn) failed, proceeding clockwise from the bottom left node of $\Rfree$ would lead to $\Rfree> \Rfree^{1/\CRRA}\PermGroFac^{1-1/\CRRA}$, (equivalently $(\PermGroFac/\Rfree)^{1-{1/\CRRA}}<1$) which corresponds to failure of [finite human wealth](#eq-FHWC2) (see also Case 3 in Section [](#sec-discussConvergence)).

We can understand how failure of [finite human wealth](#eq-FHWC2) leads to infinite borrowing thinking about [growth impatience](#GICRaw).
From Figure [7](#fig-RelatePFGICFHWCRICPFFVAC), let [finite value of autarky](#PFFVAC) hold (traverse the diagonal from $\APFac$) and then reverse the downward arrow from $\PermGroFac$, signifying the failure of [finite human wealth](#eq-FHWC2), so that as the horizon extends and income grows faster than the rate at which it is discounted, there is no upper bound to the present discounted value of future income (cf. Equation [(21)](#eq-LiqConstrBinds)).
But the cancellation of [finite human wealth](#eq-FHWC2) also indirectly implies that [growth impatience](#GICRaw) holds $\APFac > \Rfree^{1/\CRRA}\PermGroFac^{1-\CRRA} > \PermGroFac$ which tells us that this is a consumer who wants to spend out of their human wealth.
And therefore, at any fixed level of market resources, there is no upper bound to how much the consumer would choose to borrow as the horizon recedes.

Thus, in the perfect foresight unconstrained model, [return impatience](#RPFacDefn) is the only condition at our disposal that can prevent consumption from limiting to zero as the terminal period recedes.
However, when we impose a liquidity constraint, the range of admissible parameters becomes more interesting.

(subsec-PFCon)=
### Perfect Foresight Constrained Solution

We now sketch the perfect foresight constrained solution and demonstrate that a non-degenerate consumption function can exist either under [return impatience](#RPFacDefn) or without [return impatience](#RPFacDefn) but with [growth impatience](#GICRaw); in the latter case its value is finite only if the value of autarky is (Proposition [2](#prop-PFCExist)).
Our discussion proceeds by examining implications of possible configurations of the patience conditions.
(Tables [3](#table-Comparison) and [4](#table-Required) codify.)

#### Case 1: Growth impatience fails and return impatience holds.

If [growth impatience](#GICRaw) fails but [return impatience](#RPFacDefn) holds, Appendix [](#sec-ApndxLiqConstr) shows that, for some $\mNrm_{\#}$, with $0 < \mNrm_{\#} < 1$, an unconstrained consumer behaving according to the perfect foresight solution [(19)](#eq-cFuncPFUnc) would choose $\cNrm < \mNrm$ for all $\mNrm > \mNrm_{\#}$.
In this case the solution to the constrained consumer’s problem is simple; for any $\mNrm \geq \mNrm_{\#}$ the constraint does not bind (and will never bind in the future).
For such $\mNrm$ the constrained consumption function is identical to the unconstrained one.
If the consumer were somehow[^somehow-because-could] to arrive at an $\mNrm_{\#}$ such that $\mNrm < \mNrm_{\#} < 1$ the constraint would bind and the consumer would consume $\cNrm=\mNrm$.
Using $\cnstr{\cFunc}$ for the perfect foresight consumption function in the presence of constraints (and analogously for all other functions):

```{math}
:enumerated: false
\cnstr{\cFunc}(\mNrm)=
\begin{cases}
\mNrm & \text{if $\mNrm < \mNrm_{\#}$} \\
\bar{\cFunc}(\mNrm)  & \text{if $\mNrm \geq \mNrm_{\#}$}
\end{cases}
```

where $\bar{\cFunc}(\mNrm)$ is the unconstrained perfect foresight solution.

#### Case 2: Growth impatience holds and return impatience holds.

When [return impatience](#RPFacDefn) and [growth impatience](#GICRaw) both hold, Appendix [](#sec-ApndxLiqConstr) shows that the limiting constrained consumption function is piecewise linear, with $\cnstr{\cFunc}(\mNrm)=\mNrm$ up to a first ‘kink point’ at $\mNrm_{\#}^{0}>1$, and with discrete declines in the MPC at a set of kink points $\{\mNrm_{\#}^{1},\mNrm_{\#}^{2},\ldots\}$.
As $\mNrm \rightarrow \infty$ the constrained consumption function $\cnstr{\cFunc}(\mNrm)$ becomes arbitrarily close to the unconstrained $\bar{\cFunc}(\mNrm)$, and the marginal propensity to consume, $\cnstr{\cFunc}^{\prime}(\mNrm)$, limits to $\MPCmin$.[^see-chkliqconstr-for]
Similarly, the value function $\cnstr{\vFunc}(\mNrm)$ is non-degenerate and limits to the value function of the unconstrained consumer.

This logic holds even when [finite human wealth fails](#eq-FHWC2), because the constraint prevents the (limiting) consumer[^that-is-one] from borrowing against unbounded human wealth to finance unbounded current consumption.
Under these circumstances, the consumer who starts with any $\bNrm_{t} > 0$ will, over time, run those resources down so that after some finite number of periods $\tau$ the consumer will reach $\bNrm_{t+\tau} = 0$, and thereafter will set $\cLvl = \permLvl$ for eternity (which finite value of autarky says yields finite value).
Using the same steps as for Equation [(111)](#eq-ValuePFAnalyticalAutarky), value of the interim program is also finite:

```{math}
:enumerator: 50
\begin{gathered}\begin{aligned}
\vLvl_{t+\tau}
& = \PermGroFac^{\tau(1-\CRRA)} \uFunc(\permLvl_{t})\left(\frac{1-{(\DiscFac \PermGroFac^{1-\CRRA})}^{T-(t+\tau)+1}}{1-\DiscFac \PermGroFac^{1-\CRRA}}\right).
\end{aligned}\end{gathered}
```

So, even when [finite human wealth fails](#eq-FHWC2), the limiting consumer’s value for any finite $\mNrm$ will be the sum of two finite numbers: One due to the unconstrained choice made over the finite-horizon leading up to $\bNrm_{t+\tau} = 0$, and one reflecting the value of consuming $\permLvl_{t+\tau}$ thereafter.

(RICandFHWCFail)=
#### Case 3: Growth impatience holds and return impatience fails.

The most peculiar possibility occurs only when [return impatience](#RPFacDefn) fails.
As noted above, this possibility is unavailable to us without a constraint.
Without return impatience, [finite human wealth](#eq-FHWC2) must also fail (Appendix [](#sec-ApndxLiqConstr)), and the constrained consumption function is (surprisingly) non-degenerate.
(See appendix Figure [11](#fig-PFGICHoldsFHWCFailsRICFails) for a numerical example).
Even though human wealth is unbounded at any given level of $\mNrm$, since borrowing is ruled out, consumption cannot become unbounded at that $\mNrm$ in the limit as the horizon recedes.
However, the failure of return impatience does have some power: It means that as $\mNrm$ rises without bound, the MPC approaches zero ( $\lim\limits_{m \rightarrow \infty} \cnstr{\cFunc}^{\prime}(\mNrm) = 0$).
Nevertheless $\cnstr{\cFunc}(\mNrm)$ is finite, strictly positive, and strictly increasing in $\mNrm$.
This result reconciles the conflicting intuitions from the unconstrained case, where failure of [return impatience](#RPFacDefn) would suggest a degenerate limit of $\cnstr{\cFunc}(\mNrm)=0$ while failure of [finite human wealth](#eq-FHWC2) would suggest a degenerate limit of $\cnstr{\cFunc}(\mNrm)=\infty$.
The value of this solution is finite only if [finite value of autarky under perfect foresight](#PFFVAC) holds, because (as in Case 2) the consumer ends up consuming permanent income forever; when [return impatience](#RPFacDefn) fails, that condition is stronger than [growth impatience](#GICRaw) (Proposition [2](#prop-PFCExist)).

(subsec-TheModelUncertainty)=
## Model with Uncertainty

(Calibration)=
We now examine the case with uncertainty but without constraints, which we argued was a close parallel to the model with constraints but without uncertainty (recall Section [](#subsubsec-deatonIsLimit)).

```{table} Microeconomic Model Calibration
:label: table-Parameters
:enumerator: 1

| Calibrated Parameters |  |  |  |  |
|---|---|---|---|---|
| Description | Parameter | Value | Source |  |
| Permanent Income Growth Factor | $\PermGroFac$ | 1.03 | PSID: Carroll (1992) |  |
| Interest Factor | $\Rfree$ | 1.04 | Conventional |  |
| Time Preference Factor | $\beta$ | 0.96 | Conventional |  |
| Coefficient of Relative Risk Aversion | $\CRRA$ | 2 | Conventional |  |
| Probability of Zero Income | $\pZero$ | 0.005 | PSID: Carroll (1992) |  |
| Std Dev of Log Permanent Shock | $\sigma_{\permShk}$ | 0.1 | PSID: Carroll (1992) |  |
| Std Dev of Log Transitory Shock | $\sigma_{\theta}$ | 0.1 | PSID: Carroll (1992) |  |
```

```{table} Model Characteristics Calculated from Parameters
:label: table-Calibration
:enumerator: 2

(PermGroFacAdjU)=
|  |  |  |  | Approximate |
|---|---|---|---|---|
|  |  |  |  | Calculated |
| Description | Symbol and Formula |  |  | Value |
| [Finite Human Wealth Factor](#PFRNrmByGRndDefn) | $\RNrmByGRnd^{-1}$ | $\equiv$ | $\PermGroFac/\Rfree$ | 0.990 |
| [PF Value of Autarky Factor](#claim-noRICGIC) | $\beth$ | $\equiv$ | $\DiscFac \PermGroFac^{1-\CRRA}$ | 0.932 |
| [Growth Compensated Permanent Shock](#InvEPermShkEInv) | $\InvEPermShkInv$ | $\equiv$ | $(\EPermShkInv)^{-1}$ | 0.990 |
| [Uncertainty-Adjusted Growth](#PermGroFacAdj) | $\PermGroFacAdj$ | $\equiv$ | $\PermGroFac \InvEPermShkInv$ | 1.020 |
| [Utility Compensated Permanent Shock](#uInvEuPermShk) | $\uInvEuPermShk$ | $\equiv$ | $(\Ex[\permShk^{1-\CRRA}])^{1/(1-\CRRA)}$ | 0.990 |
| [Utility Compensated Growth](#PermGroFacAdjU) | $\PermGroFacAdjU$ | $\equiv$ | $\PermGroFac \uInvEuPermShk$ | 1.020 |
| [Absolute Patience Factor](#APFacDefn) | $\APFac_{\phantom{\Rfree}}$ | $\equiv$ | $(\Rfree \DiscFac)^{1/\CRRA}$ | 0.999 |
| [Return Patience Factor](#RPFacDefn) | $\RPFac$ | $\equiv$ | $\APFac/\Rfree$ | 0.961 |
| [Growth Patience Factor](#GPFacRawDefn) | $\GPFacRaw$ | $\equiv$ | $\APFac/\PermGroFac$ | 0.970 |
| [Modified Growth Patience Factor](#GPFacRawDefn) | $\GPFacMod$ | $\equiv$ | $\APFac/\PermGroFacAdj$ | 0.980 |
| [Value of Autarky Factor](#claim-noRICGIC) | $\DiscAltuAdj$ | $\equiv$ | $\DiscFac \PermGroFac^{1-\CRRA}\uInvEuPermShk^{1-\CRRA}$ | 0.941 |
| [Weak Return Impatience Factor](#ass-WRIC) | $\pZero^{1/\CRRA} \APFac$ | $\equiv$ | $(\pZero \DiscFac \Rfree)^{1/\CRRA}$ | 0.071 |
```

Tables [1](#table-Parameters) and [2](#table-Calibration) present calibrations and values of model conditions in the case with uncertainty, where [return impatience](#RPFacDefn), [growth impatience](#GICRaw) and [finite value of autarky](#ass-FVAC) all hold.
The full relationship among conditions is represented in Figure [8](#fig-Inequalities).
Though the diagram looks complex, it is merely a modified version of the earlier simple diagram (Figure [7](#fig-RelatePFGICFHWCRICPFFVAC)) with further (mostly intermediate) inequalities inserted.
(Arrows with a “because” now label relations that always hold under the model’s assumptions.)[^again-readers-unfamiliar]

```{figure} Figures/Inequalities.svg
:label: fig-Inequalities
:enumerator: 8
:width: 100%

Relation of All Inequality Conditions
```

Beyond [finite value of autarky](#ass-FVAC),
the additional condition sufficient for contraction, [weak return impatience](#ass-WRIC), can be seen to be weak by asking ‘under what circumstances would the [finite value of autarky](#ass-FVAC) hold but the [weak return impatience](#ass-WRIC) fail?’ Algebraically, the requirement becomes:

```{math}
:label: eq-WRICandFVAC
:enumerator: 51
\begin{gathered}\begin{aligned}
\DiscFac \PermGroFac^{1-\CRRA}\uInvEuPermShk^{1-\CRRA} & < ~ 1 ~ <  {(\pZero \DiscFac)}^{1/\CRRA}/\Rfree^{1-1/\CRRA}.
\end{aligned}\end{gathered}
```

(uInvEuPermShk)=
where $\uInvEuPermShk \colon = (\Ex[\permShk^{1-\CRRA}])^{1/(1-\CRRA)} < 1$.
If we require $\Rfree \geq 1$, the [weak return impatience](#ass-WRIC) is ‘redundant’ because now $\DiscFac <1<\Rfree^{\CRRA-1}$, so that (with $\CRRA > 1$ and $\DiscFac<1$) [return impatience](#RPFacDefn) (and [weak return impatience](#ass-WRIC)) must hold.
But neither theory nor evidence demand that $\Rfree \geq 1$.
We can therefore approach the question of the relevance of [weak return impatience](#ass-WRIC) by asking just how low $\Rfree$ must be for the condition to be relevant.
Suppose for illustration that $\CRRA=2$, $\uInvEuPermShk^{1-\CRRA}=1.01$, $\PermGroFac^{1-\CRRA}=1.01^{-1}$ and $\pZero = 0.10$.
In that case [(51)](#eq-WRICandFVAC) reduces to:

```{math}
:enumerator: 52
\begin{gathered}\begin{aligned}
\DiscFac  & < 1 < {(0.1 \DiscFac/\Rfree)}^{1/2},
\end{aligned}\end{gathered}
```

but since $\DiscFac < 1$ by assumption, the binding requirement becomes:

```{math}
:enumerated: false
\begin{gathered}\begin{aligned}
\Rfree  & < \DiscFac/10,
\end{aligned}\end{gathered}
```

so that for example if $\DiscFac=0.96$ we would need $\Rfree < 0.096$ (that is, a perpetual riskfree rate of return of worse than -90 percent a year) in order for [weak return impatience](#ass-WRIC) to be nonredundant.

Perhaps the best way of thinking about this is to note that the space of parameter values for which the [weak return impatience](#ass-WRIC) remains relevant shrinks out of existence as $\pZero \rightarrow 0$, which Section [](#subsubsec-deatonIsLimit) showed was the precise limiting condition under which behavior becomes arbitrarily close to the liquidity constrained solution (in the absence of other risks).
On the other hand, when $\pZero = 1$, the consumer has no noncapital income (so [finite human wealth](#eq-FHWC2) holds) and with $\pZero=1$ [weak return impatience](#ass-WRIC) is identical to [return impatience](#RPFacDefn).
However, [weak return impatience](#ass-WRIC) is the only condition required for a solution to exist for a perfect foresight consumer with no noncapital income.
Thus [weak return impatience](#ass-WRIC) forms a sort of ‘bridge’ between the liquidity constrained and the unconstrained problems as $\pZero$ moves from 0 to 1.

(sec-discussConvergence)=
### Behavior Under Cases of Conditions

(subsubsec-WhenTheRICFails)=
#### Case 1: Return impatience fails and growth impatience holds

In the unconstrained perfect foresight problem (Section [](#subsec-PFBbenchmark)), [return impatience](#RPFacDefn) was necessary for existence of a non-degenerate solution.
It is surprising, therefore, that in the presence of uncertainty, the much weaker [weak return impatience](#ass-WRIC) is sufficient for nondegeneracy (assuming that [finite value of autarky](#ass-FVAC) holds).
Given [finite value of autarky](#ass-FVAC), we can derive the features the problem must exhibit for [return impatience](#RPFacDefn) to fail (that is, $\Rfree < {(\Rfree \DiscFac)}^{1/\CRRA}$) (given that growth impatience holds) as follows:

```{math}
:label: eq-RICimplies
:enumerator: 53
\begin{aligned}
\Rfree   & < {(\Rfree \DiscFac)}^{1/\CRRA} ~ < ~ {(\Rfree {(\PermGroFac \uInvEuPermShk)}^{\CRRA-1})}^{1/\CRRA}
\\ \Rightarrow \Rfree   & < {(\Rfree/\PermGroFac)}^{1/\CRRA}\PermGroFac \uInvEuPermShk^{1-1/\CRRA}
\\  \qquad\qquad\qquad \Rightarrow  \Rfree/\PermGroFac  & < \uInvEuPermShk
\end{aligned}
```

but since $\uInvEuPermShk < 1$ (for $\CRRA>1$ and non-degenerate $\permShk$), this requires $\Rfree/\PermGroFac < 1$.
Thus, given [finite value of autarky](#ass-FVAC), [return impatience](#RPFacDefn) can fail only if human wealth is unbounded and [growth impatience](#GICRaw) holds.[^this-algebraically-complicated]

As in the perfect foresight constrained problem, unbounded limiting human wealth here does not lead to a degenerate limiting consumption function (finite human wealth is not required for Theorem [2](#thm-convgtobellman)).
But, from equation [(18)](#eq-PFMPCminInv) and the discussion surrounding it, an implication of the failure of [return impatience](#RPFacDefn) is that $\lim\limits_{m \rightarrow \infty} \usual{\cFunc}^{\prime}(\mNrm) = 0$.
Thus, interestingly, in this case (unavailable in the perfect foresight unconstrained) model the presence of uncertainty both permits unlimited human wealth (in the $n\rightarrow\infty$ limit) and at the same time prevents unlimited human wealth from resulting in (limiting) infinite consumption (at any finite $\mNrm$).
Intuitively, the utility-imposed ‘natural constraint’ that arises from the possibility of a zero income event prevents infinite borrowing and at the same time allows infinite human wealth to prevent patience from resulting, as it does under other conditions, in the degenerate $\usual{\cFunc}(\mNrm)=0$ as the terminal period recedes.
Thus, in presence of uncertainty of the kind we assume, pathological patience (which in the perfect foresight model results in a limiting consumption function of $\usual{\cFunc}(\mNrm)=0$) plus unbounded human wealth (which the perfect foresight model prohibits because it leads to a limiting consumption function $\usual{\cFunc}(\mNrm)=\infty$ for any finite $\mNrm$) combine to yield a unique finite limiting (as $n \rightarrow \infty$) level of consumption and MPC for any finite value of $\mNrm$.

Note the close parallel to the conclusion in the perfect foresight liquidity constrained model in the case where [return impatience](#RPFacDefn) fails (Case 3 in Section [](#subsec-PFCon)).
There, too, the tension between infinite human wealth and pathological patience was resolved with a non-degenerate consumption function whose limiting MPC was zero.[^matodarich-derive-conditions]

(subsubsec-WhenTheRICHolds)=
#### Case 2: Return impatience holds and growth impatience holds with finite human wealth

This is the benchmark case we presented at the start of the Section.
If [return impatience](#RPFacDefn) and [finite human wealth](#eq-FHWC2) both hold, a perfect foresight solution exists (Section [](#subsec-PFBbenchmark)).
As $\mNrm \rightarrow \infty$ the limiting $\cFunc$ and $\vFunc$ functions become arbitrarily close to those in the perfect foresight model, because human wealth pays for a vanishingly small portion of spending (Section [](#subsec-LimitsAsmtToZero)).

(PFFVAF)=
#### Case 3: Return impatience holds and growth impatience holds with infinite human wealth

The more exotic case is where [finite human wealth](#eq-FHWC2) fails but both [growth impatience](#GICRaw) and [return impatience](#RPFacDefn) also hold.
In the unconstrained perfect foresight model, this is the degenerate case with limiting $\bar{\cFunc}(\mNrm)=\infty$.
Here, [infinite human wealth](#eq-FHWC2) and [finite value of autarky](#ass-FVAC) implies that [(perfect foresight) finite value of autarky](#PFFVAC) holds and that $\APFac < \PermGroFac$.
To see why, traverse Figure [8](#fig-Inequalities) clockwise from $\APFac$ by imposing [perfect foresight finite value of autarky](#PFFVAC) to reach the [PF-FVAF](#PFFVAF) node.
Because the bottom arrow pointing to the right, connecting the $\Rfree$ and [perfect foresight finite value of autarky](#PFFVAC) nodes, imposes the failure of finite human wealth (which is what we are assuming here), we can reverse the bottom arrow and traverse the resulting clockwise path from FVAC to see that

```{math}
:enumerator: 54
\begin{gathered}\begin{aligned}
& \APFac < {(\Rfree/\PermGroFac)}^{1/\CRRA}\PermGroFac \Rightarrow  \APFac < \PermGroFac
\end{aligned}\end{gathered}
```

where the transition from the first to the second lines is justified because failure of [finite human wealth](#eq-FHWC2) implies $\Rightarrow {(\Rfree/\PermGroFac)}^{1/\CRRA}<1$.
So, under [finite value of autarky](#ass-FVAC) with [finite human wealth](#eq-FHWC2) failing, we must have [growth impatience](#GICRaw).

(InvEPermShkEInv)=
However, we are not entitled to conclude that [strong growth impatience](#GICMod) holds: $\APFac < \PermGroFac$ does not imply $\APFac < \InvEPermShkInv \PermGroFac$ where $\InvEPermShkInv<1$.

We have now established the principal points of comparison between the perfect foresight solutions and the solutions under uncertainty; these are codified in the remaining parts of Tables [3](#table-Comparison) and [4](#table-Required).

```{table} Definitions and Comparisons of Patience Conditions
:label: table-Comparison
:enumerator: 3

| Perfect Foresight Versions | Uncertainty Versions |
|---|---|
| Finite Limiting Human Wealth (FHWC) |  |
| $\PermGroFac/\Rfree < 1$ | $\PermGroFac/\Rfree < 1$ |
| The growth factor for permanent income $\PermGroFac$ must be smaller than the discounting factor $\Rfree$ for human wealth to be finite. | The model’s risks are mean-preserving spreads, so the PDV of future income is unchanged by their introduction. |
| Absolute Impatience Condition |  |
| $\APFac < 1$ | $\APFac < 1$ |
| The unconstrained consumer is sufficiently impatient that the level of consumption will be declining over time: | *If wealth is large enough,* the *expectation* of consumption next period will be smaller than this period’s consumption: |
| $\cLvl_{t+1} < \cLvl_{t}$ | $\displaystyle \lim_{m_{t} \rightarrow \infty} \Ex_{t} [\cLvl_{t+1}] < \cLvl_{t}$ |
| Return Impatience |  |
| Return Impatience Condition (RIC) | Weak [RIC](#RPFacDefn) ([WRIC](#ass-WRIC)) |
| $\APFac/\Rfree < 1$ | $\pZero^{1/\CRRA}\APFac/\Rfree < 1$ |
| The growth factor for consumption $\APFac$ must be smaller than the discounting factor $\Rfree$, so that the PDV of current and future consumption will be finite: | If the probability of the zero-income event is $\pZero=1$ then income is always zero and the condition becomes identical to the [RIC](#RPFacDefn). Otherwise, weaker. |
| $\cFunc^{\prime}(m) = 1-\APFac/\Rfree < 1$ | $\cFunc^{\prime}(m) < 1-\pZero^{1/\CRRA}\APFac/\Rfree < 1$ |
| Growth Impatience |  |
| Growth Impatience Condition ([GIC](#GICRaw)) | Strong Growth Impatience ([GIC-Mod](#GICMod)) |
| $\APFac/\PermGroFac < 1$ | $\APFac\Ex[\permShk^{-1}]/\PermGroFac < 1$ |
| For an unconstrained PF consumer, the ratio of $\cLvl$ to $\permLvl$ will fall over time. For constrained, guarantees the constraint eventually binds. Guarantees $\displaystyle \lim_{\mNrm_{t}\uparrow\infty} \Ex_{t}[\permShk_{t+1}\mNrm_{t+1}/\mNrm_{t}] = \GPFacRaw$ | By Jensen’s inequality stronger than [GIC](#GICRaw). Ensures consumers will not expect to accumulate $\mNrm$ unboundedly. |
|  | $\displaystyle \lim_{\mNrm_{t} \rightarrow \infty} \Ex_{t}[\mNrm_{t+1}/\mNrm_{t}] = \GPFacMod$ |
| Finite Value of Autarky |  |
| [PFFVAC](#PFFVAC) | [FVAC](#ass-FVAC) |
| $\beta \PermGroFac^{1-\CRRA} < 1$ | $\beta \PermGroFac^{1-\CRRA}\Ex[\permShk^{1-\CRRA}] < 1$ |
| equivalently $\APFac < \Rfree^{1/\CRRA}\PermGroFac^{1-1/\CRRA}$ |  |
| The discounted utility of constrained consumers who spend their permanent income each period should be finite. | By Jensen’s inequality, stronger than the [PFFVAC](#PFFVAC) because for $\CRRA>1$ and nondegenerate $\permShk$, $\Ex[\permShk^{1-\CRRA}] > 1$. |
```

```{table} Sufficient Conditions for Nondegenerate$^{\ddagger}$ Solution
:label: table-Required
:enumerator: 4

| Consumption Model(s) | Conditions | Comments |
|---|---|---|
| $\bar{\cFunc}(m)$: PF Unconstrained | [RIC](#RPFacDefn), [FHWC](#eq-FHWC2)$^{\circ}$ | [RIC](#RPFacDefn)$\Rightarrow \|\vFunc(\mNrm)\|< \infty$; [FHWC](#eq-FHWC2)$\Rightarrow 0 < \|\vFunc(\mNrm)\|$ |
| $\underline{\cFunc}(m)=\MPCmin \mNrm$ |  | PF model with no human wealth ($h=0$) |
| [Section [](#subsec-PFUncon):](#PF-Unconstrained-Solution) |  | [RIC](#RPFacDefn) prevents $\bar{\cFunc}(\mNrm)=\underline{\cFunc}(\mNrm)=0$ |
| [Section [](#subsec-PFUncon):](#PF-Unconstrained-Solution) |  | [FHWC](#eq-FHWC2) prevents $\bar{\cFunc}(\mNrm)=\infty$ |
| Eq [(57)](#eq-FHWCandPFFVACimplyRIC): |  | [PFFVAC](#PFFVAC)+[FHWC](#eq-FHWC2) $\Rightarrow$ [RIC](#RPFacDefn) |
| Eq [(56)](#eq-GICandFHWCimplyPFFVAC): |  | [GIC](#GICRaw)+[FHWC](#eq-FHWC2) $\Rightarrow$ [PFFVAC](#PFFVAC) |
| $\cnstr{\cFunc}(m)$: PF Constrained | $\cncl{\GICRaw}$, [RIC](#RPFacDefn) | [FHWC](#eq-FHWC2) holds $(\PermGroFac < \APFac < \Rfree \Rightarrow \PermGroFac < \Rfree)$ |
| [Section [](#subsec-PFCon):](#subsec-PFCon) |  | $\cnstr{\cFunc}(\mNrm)=\bar{\cFunc}(\mNrm)$ for $\mNrm > \mNrm_{\#} < 1$ |
|  |  | ($\cncl{\RIC}$ would yield $\mNrm_{\#}=0$ so $\cnstr{\cFunc}(\mNrm)=0$) |
| [Appendix [](#sec-ApndxLiqConstr)](#sec-ApndxLiqConstr): | [GIC](#GICRaw),[RIC](#RPFacDefn) | $\lim_{\mNrm \rightarrow \infty} \cnstr{\cNrm}(\mNrm)=\bar{\cNrm}(\mNrm), \lim_{\mNrm \rightarrow \infty} \cnstr{\MPCFunc}(\mNrm)=\MPCmin$ |
|  |  | kinks where horizon to $b=0$ changes$^{\ast}$ |
| [Appendix [](#sec-ApndxLiqConstr)](#sec-ApndxLiqConstr): | [GIC](#GICRaw),$\cncl{\RIC}$,[PFFVAC](#PFFVAC) | $\lim_{\mNrm \rightarrow \infty} \cnstr{\MPCFunc}(\mNrm)=0$ |
|  |  | kinks where horizon to $b=0$ changes$^{\ast}$ |
| $\usual{\cFunc}(\mNrm)$: [Friedman/Muth](#subsec-GICTheorySetup) | Section [](#subsec-LimitsAsmtToZero), | $\underline{\cFunc}(\mNrm) < \usual{\cFunc}(\mNrm) < \bar{\cFunc}(\mNrm)$ |
|  | Section [](#subsec-LimitsAsmtToZero) | $\underline{\vFunc}(\mNrm) < \usual{\vFunc}(\mNrm) < \bar{\vFunc}(\mNrm)$ |
| Section [1](#thm-cmap): | [FVAC](#ass-FVAC), [WRIC](#ass-WRIC) | Sufficient for Contraction |
| Section [](#sec-discussConvergence): |  | [WRIC](#ass-WRIC) is weaker than [RIC](#RPFacDefn) |
| Figure [8](#fig-Inequalities): |  | [FVAC](#ass-FVAC) is stronger than [PFFVAC](#PFFVAC) |
| Section [](#subsubsec-WhenTheRICHolds): |  | $\cncl{\FHWC}$+[RIC](#RPFacDefn) $\Rightarrow$[GIC](#GICRaw)$, \lim_{\mNrm \rightarrow \infty} \usual{\MPCFunc}(\mNrm)=\MPCmin$ |
| Section [](#subsubsec-WhenTheRICFails): |  | $\cncl{\RIC}$ $\Rightarrow$$\cncl{\FHWC}$$, \lim_{\mNrm \rightarrow \infty} \usual{\MPCFunc}(\mNrm)=0$ |
| Section [](#subsec-onetarget): |  | “Buffer Stock Saving” Conditions |
| Theorem [4](#thm-MSSBalExists): |  | [GIC](#GICRaw) $\Rightarrow \exists\phantom{~}\mBalLvl \phantom{~}\text{s.t.}\phantom{~} 0 < \mBalLvl < \infty$ |
| Theorem [3](#thm-target): |  | [GIC-Mod](#GICMod) $\Rightarrow \exists \phantom{~} \mTrgNrm \phantom{~} \text{s.t.}\phantom{~} 0 < \mTrgNrm < \infty$ |
```

$^{\ddagger}$For feasible $\mNrm$ satisfying $0 < \mNrm < \infty$, a nondegenerate limiting consumption function defines a unique optimal value of $\cNrm$ satisfying $0 < \cNrm(m) < \infty$; a nondegenerate limiting value function defines a corresponding unique value of $-\infty < \vFunc(\mNrm) < 0$ . $^{\circ}$[RIC](#RPFacDefn), [FHWC](#eq-FHWC2) are necessary as well as sufficient for the perfect foresight case. $^{\ast}$That is, the first kink point in $\cNrm(\mNrm)$ is $\mNrm_{\#}$ s.t. for $\mNrm < \mNrm_{\#}$ the constraint will bind now, while for $\mNrm > \mNrm_{\#}$ the constraint will bind one period in the future. The second kink point corresponds to the $\mNrm$ where the constraint will bind two periods in the future, etc. $^{\ast\ast}$In the Friedman/Muth model, the [RIC](#RPFacDefn)+[FHWC](#eq-FHWC2) are sufficient, but *not* necessary for nondegeneracy

(Conclusions)=
# Conclusions

Numerical solutions to optimal consumption problems, in both life cycle and infinite-horizon contexts, have become standard tools since the first reasonably realistic models were constructed in the late 1980s.
One contribution of this paper is to show that finite-horizon (‘life cycle’) versions of the simplest such models, with assumptions about income shocks (transitory and permanent) dating back to {cite:t}`friedmanATheory` and standard specifications of preferences — and without plausible (but computationally and mathematically inconvenient) complications like liquidity constraints — have attractive properties (like continuous differentiability of the consumption function, and analytical limiting MPC’s as resources approach their minimum and maximum possible values).
The main focus of the paper, though, is on the limiting solution of the finite-horizon model as the time horizon approaches infinity.
This simple model has other appealing features: A [‘Finite Value of Autarky’](#ass-FVAC) condition guarantees convergence of the consumption function, under the mild additional requirement of a [‘Weak Return Impatience Condition’](#ass-WRIC) that will never bind for plausible parameterizations, but provides intuition for the bridge between this model and models with explicit liquidity constraints.
The paper also provides a roadmap for the model’s relationships to the perfect foresight model without and with constraints.
The constrained perfect foresight model provides an upper bound to the consumption function (and value function) for the model with uncertainty, which explains why the conditions for the model to have a non-degenerate solution closely parallel those required for the perfect foresight constrained model to have a non-degenerate solution.

The main use of infinite-horizon versions of such models is in heterogeneous-agent macroeconomics.
The paper articulates intuitive ‘Growth Impatience Conditions’ under which populations of such agents, with Blanchardian (tighter) or Modiglianian (looser) mortality will exhibit balanced growth.
Finally, the paper provides the analytical basis for many results about buffer-stock saving models that are so well understood that even without analytical foundations researchers uncontroversially use them as explanations of real-world phenomena like the cross-sectional pattern of consumption dynamics in the Great Recession.

(sec-ApndxConcaveCFunc)=
# Appendix for ‘Theoretical Foundations’

(sec-recoverLevels)=
## Recovering the Non-Normalized Problem

Letting nonbold variables be the boldface counterpart normalized by $\permLvl_{t}$ (as with $\mNrm=\mLvl/\permLvl$), consider the problem in the second-to-last period:

```{math}
:label: eq-vBold
:enumerator: 55
\begin{aligned}
\vFuncLvl_{T-1}(\mLvl_{T-1},\permLvl_{T-1})
& =  \max_{0< \cNrm_{T-1}< \mNrm_{T-1}}~
\uFunc(\permLvl_{T-1}\cNrm_{T-1}) + \DiscFac  \Ex_{t}[\uFunc(\permLvl_{T}{\mNrm}
_{T})]  \\
& = \permLvl_{T-1}^{1-\CRRA}
\left\{\max_{0<\cNrm_{T-1}\leq \mNrm_{T-1}}~ \uFunc(\cNrm_{T-1}) + \DiscFac \Ex_{t}[ \uFunc( {\PermGroFacRnd}_{T}
{\mNrm}_{T}) ] \right\}.
\end{aligned}
```

(The-Related-Problem)=
Since $\vFunc_{T}(\mNrm_{T}) = \uFunc(\mNrm_{T})$, defining $\vFunc_{T-1}(\mNrm_{T-1})$ from Problem  [($\mathscr{P}_{N}$)](#eq-veqnNrmRecBellman), we obtain:

```{math}
:enumerated: false
\begin{aligned}
\vFuncLvl_{T-1}(\mLvl_{T-1},\permLvl_{T-1})  & = \permLvl_{T-1}^{1-\CRRA} \vFunc_{T-1}(\underbrace{\mLvl_{T-1}/\permLvl_{T-1}}_{=\mNrm_{T-1}}).
\end{aligned}
```

This logic induces to earlier periods; if we solve the normalized one-state-variable problem [($\mathscr{P}_{N}$)](#eq-veqnNrmRecBellman), we will have solutions to the original problem for any $t<T$ from:

```{math}
:enumerated: false
\begin{aligned}
\vFuncLvl_{t}(\mLvl_{t},\permLvl_{t})  & = \permLvl_{t}^{1-\CRRA}\vFunc_{t}(\mNrm_{t}),
\\ \cLvl_{t}(\mLvl_{t},\permLvl_{t})  & = \permLvl_{t}\cFunc_{t}(\mNrm_{t}).
\end{aligned}
```

(subsec-PFBProofs)=
## Perfect Foresight Benchmarks

(PFBProofs)=
:::{prf:proof} **Proof of Claim [2](#claim-PFConspC)**

First we show that if [finite limiting human wealth](#eq-FHWC2) (Assumption [I.3](#ass-FHWC)) and [growth impatience](#GICRaw) (Assumption [S.1](#ass-GICRaw)) are both satisfied, [perfect foresight finite value of autarky](#PFFVAC) (Equation [(12)](#eq-PFFVAC)) holds.
In particular, note that:

```{math}
:label: eq-GICandFHWCimplyPFFVAC
:enumerator: 56
\begin{aligned}
\APFac & < \PermGroFac < \Rfree
\\   \RPFac & < \PermGroFac/\Rfree < {(\PermGroFac/\Rfree)}^{1-1/\CRRA} < 1.
\end{aligned}
```

The last line above holds because [finite human wealth](#eq-FHWC2) implies $0 \leq (\PermGroFac/\Rfree) < 1$ and $\CRRA > 1 \Rightarrow 0 < 1-1/\CRRA < 1$.

Next, we show that if [finite limiting human wealth](#eq-FHWC2) is satisfied, [perfect foresight finite value of autarky](#PFFVAC) (Equation [(12)](#eq-PFFVAC)) implies [return impatience](#RPFacDefn) (Assumption [L.3](#ass-RIC)).
To see why, divide both sides of the second inequality in Equation [(12)](#eq-PFFVAC) by $\Rfree$, and after some straightforward algebra, arrive at:

```{math}
:label: eq-FHWCandPFFVACimplyRIC
:enumerator: 57
\begin{gathered}\begin{aligned}
\APFac/\Rfree & < {(\PermGroFac/\Rfree)}^{1-1/\CRRA}  .
\end{aligned}\end{gathered}
```

Due to [finite limiting human wealth](#eq-FHWC2), the RHS above is strictly less than $1$ because $(\PermGroFac/\Rfree) < 1$ (and the RHS is raised to a positive power (because $\CRRA>1$)).
:::

(sec-MPCiterproofs)=
## Properties of the Consumption Function and Limiting MPCs

For the following, a function with $k$ continuous derivatives is called a $\mathbf{C}^{k}$ function.

:::{prf:lemma}
:label: lemm-consC2
:enumerator: 3

Let $t<T$ and suppose $\pZero>0$ (Assumption [I.1](#ass-shocks)).
If $\vFunc_{t+1}$ is strictly negative, strictly increasing, strictly concave, $\mathbf{C}^{3}$ and satisfies $\lim\limits_{\mNrm\rightarrow 0}~\vFunc_{t+1}(\mNrm) =-\infty$, then $\cFunc_{t}$ is $\mathbf{C}^{2}$.
:::

:::{prf:proof}
:label: BoroCnstNat

Start by defining an end-of-period value function $\mathfrak{v}_{t}$ as:

```{math}
:label: eq-vfFrackdefn
:enumerator: 58
\mathfrak{v}_{t}(a)\colon =\DiscFac \Ex_{t}\left[{\PermGroFacRnd}_{t+1}^{1-\CRRA}\vFunc_{t+1}\left({\RNrmByGRnd}_{t+1} a+{\tranShkAll}_{t+1}\right) \right], \qquad a\in \mathbb{R}_{++}.
```

Since there is a positive probability that $\tranShkAll_{t+1}$ will
attain its minimum of zero and since ${\RNrmByGRnd}_{t+1}>0$, we will have that $\lim\limits_{\aNrm \rightarrow 0} \mathfrak{v}_{t}(a) = -\infty$.
Moreover, note that
$\mathfrak{v}_{t}(a)$ is real-valued iff $\aNrm>0$.
As such, by Leibniz Rule, $\mathfrak{v}_{t}$ will be $\mathbf{C}^{3}$. The rule applies because, for $\aNrm$ in a compact interval $[\aNrm_{lo},\aNrm_{hi}]\subset\Reals_{++}$, bounded support (Assumption [I.1](#ass-shocks)) keeps ${\RNrmByGRnd}_{t+1}\aNrm+{\tranShkAll}_{t+1}$ in the compact interval $[\Rfree\aNrm_{lo}/(\PermGroFac\permShkIndMax),\ \Rfree\aNrm_{hi}/(\PermGroFac\permShkIndMin)+\Max{\tranShkEmp}/\pNotZero]\subset\Reals_{++}$, on which the first three derivatives of $\vFunc_{t+1}$ are bounded, and the factors ${\PermGroFacRnd}_{t+1}^{1-\CRRA}{\RNrmByGRnd}_{t+1}^{k}$ are bounded as well; so each derivative of the integrand up to the third is dominated by a constant.

Next, define $\underline{\vFunc}_{t}(\mNrm,\cNrm)$ as:

```{math}
:enumerated: false
\underline{\vFunc}_{t}(\mNrm,\cNrm)\colon =\uFunc(c)+\mathfrak{v}_{t}(\mNrm-c), \qquad (\mNrm,\cNrm)\in \Reals_{++}.
```

Note that for fixed $\mNrm$, $\cNrm \mapsto \underline{\vFunc}_{t}(\mNrm,\cNrm)$ is $\mathbf{C}^{3}$ on $(0, \mNrm)$ since $\mathfrak{v}_{t}$ and $\uFunc$ are both
$\mathbf{C}^{3}$.
Observe that the value function defined
by Problem [($\mathscr{P}_{N}$)](#eq-veqnNrmRecBellman) can be written as:

```{math}
:enumerated: false
\begin{gathered}\begin{aligned}
\vFunc_{t}(\mNrm) & =  \max_{0<\cNrm<\mNrm}~\underline{\vFunc}_{t}(\mNrm,\cNrm), \qquad \mNrm\in \Reals_{++}
\end{aligned}\end{gathered}
```

where the function $\underline{\vFunc}_{t}$ is real-valued if and only if $0<c<m$.
Furthermore,
$\lim\limits_{c \rightarrow 0}\underline{\vFunc}_{t}(\mNrm,\cNrm)=\lim\limits_{c\rightarrow m} \underline{\vFunc}_{t}(\mNrm,\cNrm)=-\infty$, $\frac{\partial ^{2}\underline{\vFunc}_{t}(\mNrm,\cNrm)}{\partial c^{2}}<0$, $\lim\limits_{\cNrm \rightarrow 0}\frac{\partial \underline{\vFunc}_{t}(\mNrm,\cNrm)}{\partial c}=+\infty$, and $\lim\limits_{\cNrm\rightarrow m} \frac{\partial \underline{\vFunc}_{t}(\mNrm,\cNrm)}{\partial c}=-\infty$.

Letting $\underline{\vFunc}_{t}(\mNrm,0) = -\infty$ and $\underline{\vFunc}_{t}(\mNrm,\mNrm) = -\infty$, consider that $\cFunc_{t}(\mNrm)$ is given by:

```{math}
:enumerated: false
\begin{gathered}\begin{aligned}
\cFunc_{t}(\mNrm)  & = \underset{0<c<m}{\arg \max }~\underline{\vFunc}_{t}(\mNrm,\cNrm)= \underset{0\leq c \leq m}{\arg \max }~\underline{\vFunc}_{t}(\mNrm,\cNrm)
\end{aligned}\end{gathered}
```

where the maximizer exists, is unique and an interior solution.
As such, note that $\cFunc_{t}$ satisfies the first order condition:

```{math}
:label: eq-uprimcFOC
:enumerator: 59
\uFunc^{\prime }(\cFunc_{t}(\mNrm))=\mathfrak{v}_{t}^{\prime }(\mNrm-\cFunc_{t}(\mNrm)).
```

By the Implicit Function Theorem, $\cFunc_{t}$ is continuous and differentiable and:

```{math}
:label: eq-derivativeConsFunc
:enumerator: 60
\begin{gathered}\begin{aligned}
\cFunc_{t}^{\prime }(\mNrm)  & = \frac{\mathfrak{v}_{t}^{\prime \prime }({\aFunc}_{t}(\mNrm))  }{\uFunc^{\prime \prime }(\cFunc_{t}(\mNrm))+\mathfrak{v}_{t}^{\prime \prime }({\aFunc}_{t}(\mNrm))},
\end{aligned}\end{gathered}
```

where the function $\aFunc_{t}$ is defined by the evaluation $\aFunc_{t}(\mNrm) = m- \cFunc_{t}(\mNrm)$.
Since both $\uFunc$ and $\mathfrak{v}_{t}$ are
three times continuously differentiable and $\cFunc_{t}$ is continuous, the RHS of the above equation is continuous and we can conclude that
$\cFunc_{t}^{\prime }$ is continuous and $\cFunc_{t}$ is in $\mathbf{C}^{1}$.

Finally, $\cFunc_{t}^{\prime }(\mNrm)$ is differentiable because
$\mathfrak{v}_{t}^{\prime \prime }$ is $\mathbf{C}^{1}$, $\cFunc_{t}(\mNrm)$
is $\mathbf{C}^{1}$ and $\uFunc^{\prime \prime }(\cFunc_{t}(\mNrm))+\mathfrak{v}_{t}^{\prime \prime }\left( {\aFunc}_{t}(\mNrm)\right) <0$.
The second derivative $\cFunc_{t}^{\prime \prime }(\mNrm)$ will then be given by:

```{math}
:enumerated: false
\cFunc_{t}^{\prime \prime }(\mNrm)=\frac{{\aFunc}_{t}^{\prime }(\mNrm)\mathfrak{v}_{t}^{\prime \prime
\prime }({\aNrm}_{t})\left[ \uFunc^{\prime \prime }(c_{t})+\mathfrak{v}_{t}^{\prime \prime }({\aNrm}_{t})
\right] -\mathfrak{v}_{t}^{\prime \prime }({\aNrm}_{t})\left[ \cFunc_{t}^{\prime }(\mNrm)\uFunc^{\prime \prime
\prime }(c_{t})+{\aFunc}_{t}^{\prime }(\mNrm)\mathfrak{v}_{t}^{\prime \prime \prime }({\aNrm}_{t})\right] }{
{\left[ \uFunc^{\prime \prime }(c_{t})+\mathfrak{v}_{t}^{\prime \prime }({\aNrm}_{t})\right]}^{2}},
```

where $\aNrm_{t} = \aFunc_{t}(\mNrm)$ in the equation above.
Since $\mathfrak{v}_{t}^{\prime \prime }({\aFunc}_{t}(\mNrm))$ is continuous,
$\cFunc_{t}^{\prime \prime }(\mNrm)$ is also continuous.
:::

:::{admonition} Claim 3
:label: prop-vfc3
:class: claim

For each $t$, $\vFunc_{t}$ is strictly negative, strictly increasing, strictly concave, $\mathbf{C}^{3}$ and satisfies $\lim\limits_{\mNrm\rightarrow 0}~\vFunc_{t}(\mNrm) =-\infty$.
:::

:::{prf:proof}

We will say a function is ‘nice’ if it satisfies the properties stated in Claim [3](#prop-vfc3).
Assume that for some $t+1$, $\vFunc_{t+1}$ is nice.
Our objective is to show that this
implies $\vFunc_{t}$ is also nice; this is sufficient to establish that
$\vFunc_{t-n}$ is nice by induction for all $n > 0$ because $\vFunc_{T}(\mNrm) =\uFunc(\mNrm)$ and $\uFunc$, where $\uFunc(\mNrm)=\mNrm^{1-\CRRA}/(1-\CRRA)$, is nice by inspection.
By Lemma [3](#lemm-consC2), if $\vFunc_{t+1}$ is nice, $\cNrm_{t}$ is in $\mathbf{C}^{2}$.
Next, since both $\uFunc$ and $\mathfrak{v}_{t}$ are strictly concave, both
$\cFunc_{t}$ and $\aFunc_{t}$, where $\aFunc_{t}(\mNrm)=\mNrm-\cFunc_{t}(\mNrm)$,
are strictly increasing (Recall Equation [(60)](#eq-derivativeConsFunc)).
This implies that
$\vFunc_{t}(\mNrm)$ is nice, since
$\vFunc_{t}(\mNrm)=\uFunc(\cFunc_{t}(\mNrm))+\mathfrak{v}_{t}({\aFunc}_{t}(\mNrm))$.
In particular, the first order condition [(59)](#eq-uprimcFOC) gives the envelope identity $\vFunc_{t}^{\prime}(\mNrm)=\uFunc^{\prime}(\cFunc_{t}(\mNrm))$; since $\uFunc^{\prime}\in\mathbf{C}^{\infty}$ and $\cFunc_{t}\in\mathbf{C}^{2}$, $\vFunc_{t}^{\prime}\in\mathbf{C}^{2}$, hence $\vFunc_{t}\in\mathbf{C}^{3}$, and $\vFunc_{t}^{\prime}$ is strictly decreasing (so $\vFunc_{t}$ strictly concave).
:::

(cFunc-is-Twice-Continuously-Differentiable)=
:::{prf:proof} ***Proof for Proposition [3](#prop-cfuncprop)***

By Claim [3](#prop-vfc3), each $\vFunc_{t}$ is strictly negative, strictly increasing, strictly concave, $\mathbf{C}^{3}$ and satisfies $\lim\limits_{\mNrm\rightarrow 0}~\vFunc_{t}(\mNrm) =-\infty$.
As such, apply Lemma [3](#lemm-consC2) to conclude that $\cFunc_{t}$ is in $\mathbf{C}^{2}$.
To see that $\cFunc_{t}$ is strictly increasing, note [(60)](#eq-derivativeConsFunc).
To see that $\cFunc_{t}$ is strictly concave, see Theorem 1 in {cite:t}`ckConcavity`, whose hypotheses hold here: utility is CRRA, a member of the HARA class the theorem covers; income is genuinely risky, which makes the concavity strict; and the solution is interior, because $\pZero>0$ keeps consumption below market resources.
:::

:::{prf:proof} **Proof of Lemma [1](#lemm-MPC) (Limiting MPCs)**

*Part (1.): Minimal MPCs*

Fix any $t$ and for any $\mNrm_{t}$ with $\mNrm_{t}>0$, we can define $\eFunc_{t}(\mNrm_{t})=\cFunc_{t}(\mNrm_{t})/\mNrm_{t}$ and $\aFunc_{t}(\mNrm_{t})= \mNrm_{t} -\cFunc_{t}(\mNrm_{t})$.
The Euler equation, Equation [(5)](#eq-scaledeuler), can be rewritten as:

```{math}
:label: eq-eFuncEuler
:enumerator: 61
\begin{gathered}\begin{aligned}
\eFunc_{t}{(\mNrm_{t})}^{-\CRRA}  & = \DiscFac \Rfree \Ex_{t}{\left(\eFunc_{t+1}({\mNrm}_{t+1})\left(\frac{\overbrace{\Rfree \aFunc_{t}(\mNrm_{t})+{\PermGroFacRnd}_{t+1}{\tranShkAll}_{t+1}}^{={\mNrm}_{t+1} \PermGroFacRnd_{t+1}}}{\mNrm_{t}}\right)\right)}^{-\CRRA }
\end{aligned}\end{gathered}
```

where ${\mNrm}_{t+1} = \RNrmByGRnd_{t+1}(\mNrm_{t} -\cFunc_{t}(\mNrm_{t})) +\tranShkAll_{t+1}$.
The minimal MPCs are obtained by letting $\mNrm_{t} \rightarrow \infty$.
Note that $\lim\limits_{\mNrm_{t}\rightarrow \infty} \mNrm_{t+1} = \infty$ almost surely and thus $\lim\limits_{\mNrm_{t}\rightarrow \infty}\eFunc_{t+1}({\mNrm}_{t+1}) = \MPCmin_{t+1}$ almost surely.
Turning to the second term inside the marginal utility on the RHS, we can write:

```{math}
:enumerator: 62
\begin{gathered}\begin{aligned}
\lim_{\mNrm_{t}\rightarrow \infty}\frac{\Rfree \aFunc_{t}(\mNrm_{t})+{\PermGroFacRnd}_{t+1}{\tranShkAll}_{t+1}}{\mNrm_{t}} &  = \lim_{\mNrm_{t}\rightarrow \infty}\frac{\Rfree \aFunc_{t}(\mNrm_{t})}{\mNrm_{t}} + \lim_{\mNrm_{t}\rightarrow \infty}\frac{{\PermGroFacRnd}_{t+1}{\tranShkAll}_{t+1}}{\mNrm_{t}} \\
& = \Rfree (1- \MPCmin_{t}) + 0,
\end{aligned}\end{gathered}
```

since ${\PermGroFacRnd}_{t+1}{\tranShkAll}_{t+1}$ is bounded.
Thus, we can assert:

```{math}
:enumerator: 63
\lim_{\mNrm_{t}\rightarrow \infty}{\left(\eFunc_{t+1}({\mNrm}_{t+1})\left(\frac{\Rfree \aFunc_{t}(\mNrm)+{\PermGroFacRnd}_{t+1}{\tranShkAll}_{t+1}}{\mNrm_{t}}\right)\right)}^{-\CRRA } = (\Rfree\MPCmin_{t+1}(1-\MPCmin_{t}))^{-\CRRA},
```

almost surely.
Since each $\cFunc_{s}$ is concave (Proposition [3](#prop-cfuncprop)) with $0<\cFunc_{s}(\mNrm)\leq\mNrm$, each $\eFunc_{s}$ is non-increasing, so $\eFunc_{t+1}\geq\MPCmin_{t+1}$, where $\MPCmin_{t+1}>0$ by backward induction on the recursion [(65)](#eq-MPCminInvApndx) below from $\MPCmin_{T}=1$; and $\eFunc_{t}(\mNrm_{t})\leq\eFunc_{t}(1)<1$ for $\mNrm_{t}\geq 1$, because the optimal choice is interior.
Hence, for $\mNrm_{t}\geq 1$, the term inside the expectation operator at Equation [(61)](#eq-eFuncEuler) is bounded above by the finite constant $\left(\Rfree\MPCmin_{t+1}(1-\eFunc_{t}(1))\right)^{-\CRRA}$.
Thus, by the Dominated Convergence Theorem, we have:

```{math}
:label: eq-eFuncEulerMPCmaxDCT
:enumerator: 64
\lim_{\mNrm_{t}\rightarrow \infty}{\DiscFac \Rfree \Ex_{t}\left(\eFunc_{t+1}({\mNrm}_{t+1})\left(\frac{\Rfree \aFunc_{t}(\mNrm_{t})+{\PermGroFacRnd}_{t+1}{\tranShkAll}_{t+1}}{\mNrm_{t}}\right)\right)}^{-\CRRA } = \DiscFac \Rfree(\Rfree\MPCmin_{t+1}(1-\MPCmin_{t}))^{-\CRRA}.
```

(MPCnvrs)=
Again applying L’Hôpital’s rule to the LHS of Equation [(61)](#eq-eFuncEuler), letting $\lim\limits_{\mNrm \rightarrow \infty} \eFunc_{t}(\mNrm) = \MPCmin_{t}$ and equating limits to the RHS, we arrive at:

```{math}
:enumerated: false
\MPSmax \MPCmin_{t}  =  (1-\MPCmin_{t}) \MPCmin_{t+1}
```

Thus the minimal marginal propensity to consume satisfies the following recursive formula:

```{math}
:label: eq-MPCminInvApndx
:enumerator: 65
\begin{gathered}\begin{aligned}
\MPCmin_{t}^{-1}  & = 1+\MPCmin_{t+1}^{-1}\MPSmax,
\end{aligned}\end{gathered}
```

which implies $\{\MPCmin_{T-n}^{-1}\}_{n=0}^{\infty}$ is an increasing sequence.
Define:

```{math}
:enumerator: 66
\begin{gathered}\begin{aligned}
\MPCmin^{-1} \colon = &\lim_{n \rightarrow \infty} \MPC_{T-n}^{-1}
\end{aligned}\end{gathered}
```

as the limiting (inverse) marginal MPC.
If [return impatience](#RPFacDefn)(Assumption [L.3](#ass-RIC)) does *not* hold, then $\lim\limits_{n \rightarrow \infty} \MPCmin_{T-n}^{-1} = \infty$
and so the limiting MPC is $\MPCmin = 0$.
Otherwise if [return impatience](#RPFacDefn) (Assumption [L.3](#ass-RIC)) holds, then $\MPCmin > 0$.

*Part (2.): Maximal MPCs*
The Euler Equation [(5)](#eq-scaledeuler) can be rewritten as:

```{math}
:label: eq-eFuncEulerMPCmax
:enumerator: 67
\begin{gathered}\begin{aligned}
\eFunc_{t}{(\mNrm_{t})}^{-\CRRA}  & = \DiscFac \Rfree \Ex_{t}\left[{\left(\eFunc_{t+1}({\mNrm}_{t+1})\left(\frac{\overbrace{\Rfree \aFunc_{t}(\mNrm)+{\PermGroFacRnd}_{t+1}{\tranShkAll}_{t+1}}^{={\mNrm}_{t+1} \PermGroFacRnd_{t+1}}}{\mNrm_{t}}\right)\right)}^{-\CRRA }\right]
\\  & = \phantom{ + }\pNotZero \DiscFac \Rfree \mNrm_{t}^{\CRRA} \Ex_{t}\left[ {\left(\eFunc_{t+1}({\mNrm}_{t+1} ) {\mNrm}_{t+1} \PermGroFacRnd_{t+1}\right)}^{-\CRRA} \big\vert ~ \tranShkAll_{t+1}>0 \right]
\\ & \qquad  + \pZero  \DiscFac \Rfree^{1-\CRRA} \Ex_{t}\left[{\left(\eFunc_{t+1}(\RNrmByGRnd_{t+1}\aFunc_{t}(\mNrm))\frac{\mNrm_t-\cFunc_{t}(\mNrm)}{\mNrm_{t}}\right)}^{-\CRRA} \big\vert~ \tranShkAll_{t+1} = 0 \right]
\end{aligned}\end{gathered}
```

Now consider the first conditional expectation in the second line of Equation  [(67)](#eq-eFuncEulerMPCmax).
Recall that if $\tranShkAll_{t+1}>0$, then $\tranShkAll_{t+1} = \tranShkEmp_{t+1}/\pNotZero$ by Assumption [I.1](#ass-shocks).
Since $\mNrm_{t+1}\geq\underline{\tranShkEmp}/\pNotZero$ on this event and $\eFunc_{t+1}(\mNrm)\mNrm=\cFunc_{t+1}(\mNrm)$ is increasing,
$\Ex_{t}[{(\eFunc_{t+1}({\mNrm_{t+1}} ){\mNrm_{t+1}} \PermGroFacRnd_{t+1})}^{-\CRRA}~|~\tranShkAll_{t+1}>0]$
is contained in the bounded interval
$[0, {(\eFunc_{t+1}(\underline{\tranShkEmp}/\pNotZero) \PermGroFac\underline{\permShk} \underline{\tranShkEmp}/\pNotZero)}^{-\CRRA}]$.
As such, the first term after the second equality above converges to zero as
$\mNrm_{t}^{\CRRA}$ converges to zero.

Turning to the second term after the second equality above, the factor ${(1-\eFunc_{t}(\mNrm_{t}))}^{-\CRRA}$ is not random and comes out of the expectation, and the remaining integrand $\eFunc_{t+1}(\RNrmByGRnd_{t+1}\aFunc_{t}(\mNrm_{t}))^{-\CRRA}$ lies in $[1,\MPCmin_{t+1}^{-\CRRA}]$.
As $\mNrm_{t} \rightarrow 0$, $\aFunc_{t}(\mNrm_{t})\rightarrow 0$, so by the Dominated Convergence Theorem this expectation converges to $\MPCmax _{t+1}^{-\CRRA}$.
The left-hand side converges to $\MPCmax_{t}^{-\CRRA}<\infty$ (as $\MPCmax_{t}\geq\eFunc_{t}(1)>0$) and the first term vanishes, so ${(1-\eFunc_{t}(\mNrm_{t}))}^{-\CRRA}$ has a finite limit; hence $\MPCmax_{t}<1$, and the second term’s expectation converges to $\MPCmax _{t+1}^{-\CRRA }{(1-\MPCmax _{t})}^{-\CRRA }$.

Equating the limits on the LHS and RHS of Equation [(67)](#eq-eFuncEulerMPCmax), we have $\MPCmax_{t}^{-\CRRA }=\DiscFac \pZero\Rfree^{1-\CRRA }\MPCmax_{t+1}^{-\CRRA }{(1-\MPCmax _{t})}^{-\CRRA }$.
Exponentiating by $\CRRA$ on both sides, we can conclude:

```{math}
:label: eq-mpcmaxiter
:enumerator: 68
\begin{gathered}\begin{aligned}
\MPCmax_{t} & = \pZero^{-1/\CRRA} {(\DiscFac
\Rfree)}^{-1/\CRRA}\Rfree(1-\MPCmax _{t})\MPCmax _{t+1}
\end{aligned}\end{gathered}
```

and,

```{math}
:label: eq-MPSminDef
:enumerator: 69
\underbrace{\pZero^{1/\CRRA}\overbrace{{\Rfree}^{-1}{(\DiscFac
\Rfree)}^{1/\CRRA}}^{\RPFac}}_{\equiv \MPSmin} \MPCmax_{t}  = (1-\MPCmax _{t})\MPCmax _{t+1}
```

The equation above yields a recursive formula for the maximal marginal propensity to consume after some algebra:

```{math}
:label: eq-MPCmaxInvApndxIter
:enumerator: 70
\begin{gathered}\begin{aligned}
{(\MPSmin \MPCmax_{t})}^{-1}  & = {(1-\MPCmax_{t})}^{-1}\MPCmax_{t+1}^{-1}
\\ \Rightarrow \MPCmax_{t}^{-1}(1-\MPCmax_{t})  & = \MPSmin \MPCmax_{t+1}^{-1}
\\ \Rightarrow  \MPCmax_{t}^{-1}  & = 1+\MPSmin \MPCmax_{t+1}^{-1}
\end{aligned}\end{gathered}
```

As noted in the main text, we need [weak return impatience](#ass-WRIC) (Assumption [L.4](#ass-WRIC)) for the limit of this sequence to be positive:

```{math}
:label: eq-WRICapndx
:enumerator: 71
\begin{gathered}\begin{aligned}
0 \leq & ~\pZero^{1/\CRRA} \RPFac < 1 ,
\end{aligned}\end{gathered}
```

Since $\MPCmax_{T}=1$, iterating [(70)](#eq-MPCmaxInvApndxIter) backward to
infinity, we obtain:

```{math}
:label: eq-MPCmaxDef
:enumerator: 72
\begin{gathered}\begin{aligned}
\lim_{n\rightarrow\infty}\MPCmax_{T-n}
& = \MPCmax \equiv 1-\pZero^{1/\CRRA}\RPFac
\end{aligned}\end{gathered}
```
:::

(sec-Tcontractionmapping)=
## Existence of Limiting Solutions

We state Boyd’s contraction mapping Theorem (Boyd,1990) for completeness.

:::{prf:theorem} Boyd’s Contraction Mapping
:label: thm-Boyd
:enumerator: 5

Let $\mathbb{B}:\mathcal{C}_{\boundFunc }\left( S,Y\right) \rightarrow \mathcal{C}_{\boundFunc }\left(S,Y\right)$ with $S\subset \Reals$ and $Y$ a closed subset of $\Reals$ (so that $\mathcal{C}_{\boundFunc }\left(S,Y\right)$ is complete under $\Vert\cdot\Vert_{\boundFunc}$).

If,

1. the operator $\mathbb{B}$ is non-decreasing, i.e. $\xFunc \leq \yFunc \Rightarrow\mathbb{B}{\xFunc } \leq \mathbb{B}{\yFunc}$,

2. we have $\mathbb{B}\mathbf{0}\in ~ \mathcal{C}_{\boundFunc }\left(S,Y\right)$, where $\mathbf{0}$ is the null vector,

3. there exists $\alpha$ with $0 < \alpha < 1$ such that for all $\xFunc\in\mathcal{C}_{\boundFunc }\left(S,Y\right)$ and all $\lambda$ with $\lambda > 0$, we have:

   ```{math}
   :enumerated: false
   \mathbb{B}({\xFunc } +\lambda\boundFunc ) \leq \mathbb{B}{\xFunc } +\lambda\alpha \boundFunc,
   ```

then $\mathbb{B}$ defines a contraction with a unique fixed point.
:::

:::{admonition} Claim 4
:label: claim-MPCMAXKleq1
:class: claim

If [weak return impatience](#ass-WRIC) (Assumption [L.4](#ass-WRIC)) holds, then there exists $k$ such that for all $0\leq\MPCmaxInf\leq \MPCmax_{T-k}$, we have:

```{math}
:label: eq-MPCMAXKleq1
:enumerator: 73
\pZero \DiscFac {(\Rfree (1-\MPCmaxInf))}^{1-\CRRA}   < 1
```
:::

:::{prf:proof}

By straightforward algebra and Equation [(24)](#eq-MPCmaxDefn) from the main text, we have:

```{math}
:enumerated: false
\begin{gathered}\begin{aligned}
\pZero \DiscFac {(\Rfree (1-\MPCmax))}^{1-\CRRA}  & = \pZero\DiscFac\Rfree^{1-\CRRA}{\left(\pZero^{1/\CRRA}\frac{{(\Rfree\DiscFac)}^{1/\CRRA}}{\Rfree}\right)}^{1-\CRRA} \\
& = \pZero^{1/\CRRA}\frac{{(\Rfree\DiscFac)}^{1/\CRRA}}{\Rfree} <1 ,
\end{aligned}\end{gathered}
```

where the inequality holds by [weak return impatience](#ass-WRIC) (Assumption [L.4](#ass-WRIC)).
Finally, the expression $\MPCmaxInf\mapsto \pZero \DiscFac {(\Rfree (1-\MPCmaxInf))}^{1-\CRRA}$ is continuous and increasing in $\MPCmaxInf$, and we have $1>\MPCmax>0$ and $\MPCmax_{T-n} \rightarrow \MPCmax$ as $n\rightarrow\infty$.
As such, there exists $k$ such that $\pZero \DiscFac {(\Rfree (1-\MPCmax_{T-k}))}^{1-\CRRA}<1$ and Equation [(73)](#eq-MPCMAXKleq1) holds for all $\MPCmaxInf\leq \MPCmax_{T-k}$.
:::

:::{prf:remark}
:label: rem-shnkrdef
:enumerator: 5

By the [finite value of autarky](#ass-FVAC) (Assumption [L.1](#ass-FVAC)) and for $k$ large enough, we can

```{math}
:label: eq-shnkrdef
:enumerator: 74
\text{fix any } \Shrinker \in \left(\max\{\pZero \DiscFac {(\Rfree (1-\MPCmax_{T-k}))}^{1-\CRRA},\ \beta\Ex\PermGroFacRnd^{1-\CRRA}\},\ 1\right),
```

a non-empty interval because $\pZero \DiscFac {(\Rfree (1-\MPCmax_{T-k}))}^{1-\CRRA}<1$ (by [weak return impatience](#ass-WRIC) via Claim [4](#claim-MPCMAXKleq1)) and $\beta\Ex\PermGroFacRnd^{1-\CRRA}<1$ (by [finite value of autarky](#ass-FVAC), Assumption [L.1](#ass-FVAC)).
Since $\Shrinker>\beta\Ex\PermGroFacRnd^{1-\CRRA}$ strictly, this implies

```{math}
:label: eq-shrnkrCond
:enumerator: 75
\Shrinker(1- \Shrinker^{-1}\DiscFac \Ex\PermGroFacRnd^{1-\CRRA })>0.
```

We define the constant $\zeta$ as follows:

```{math}
:label: eq-Mbarddef
:enumerator: 76
\zeta = \frac{\DiscFac \Ex \PermGroFacRnd^{1-\CRRA }\pNotZero^{\CRRA}\underline{\tranShkEmp}^{1-\CRRA}}{\Shrinker(1- \Shrinker^{-1}\DiscFac \Ex \PermGroFacRnd^{1-\CRRA })},
```

and the bounding function, $\boundFunc$, as follows $\boundFunc(x) = \zeta + x^{1-\CRRA}$.
:::

:::{admonition} Claim 5
:label: clm-hiraguchi_cont
:class: claim

If $0<\MPCminInf\leq\MPCmaxInf<1$ and $\xFunc\in \mathcal{C}_{\boundFunc }\left(\Reals_{++},\Reals\right)$, then $\TMap^{\MPCminInf, \MPCmaxInf}{\mathfrak{\xFunc}}\in \mathcal{C}_{\boundFunc }\left(\Reals_{++}, \Reals\right)$.
:::

:::{prf:proof}

By definition, we have

```{math}
:enumerator: 77
\begin{gathered}\begin{aligned}
\TMap^{\MPCminInf, \MPCmaxInf}{\mathfrak{\xFunc}}(\mNrm_{t}) & = \underset{\cNrm_{t} \in
[\MPCminInf \mNrm_{t}, \MPCmaxInf \mNrm_{t}]
}\max \left\{
\uFunc(c_{t})+\DiscFac \Ex\left[ {\PermGroFacRnd}^{1-\CRRA }{\mathfrak{\xFunc}}
\left( {\mNrm}_{t+1}\right) \right] \right\}, \qquad \mNrm_{t}\in \Reals_{++}  \end{aligned}\end{gathered}
```

where ${\mNrm}_{t+1} = \RNrmByGRnd\left(\mNrm_{t} - \cNrm_{t}\right) + \tranShkAll$.

First we verify that the mapping $\cNrm_{t}\mapsto \Ex\left[ {\PermGroFacRnd}^{1-\CRRA }{\mathfrak{\xFunc}} \left( {\mNrm}_{t+1}\right) \right]$, which we denote as $\gFunc$, is continuous.
To proceed define the mapping $\qFunc\colon \Reals_{++}\times\Omega\rightarrow \Reals$ by $\cNrm, \omega \mapsto\left[ {\PermGroFacRnd}(\omega)^{1-\CRRA }{\mathfrak{\xFunc}} \left( \RNrmByGRnd(\omega)\left(\mNrm_{t} - \cNrm_{t}\right) + \tranShkAll(\omega)\right) \right]$ and the mapping $\gFunc\colon \Reals_{++}\times[\permShkIndMin,\permShkIndMax]\times [0,\Max{\tranShkEmp}/\pNotZero] \rightarrow \Reals$ by $\cNrm, \permShk,\tranShkAll \mapsto\left[ {\PermGroFacRnd}^{1-\CRRA }{\mathfrak{\xFunc}} \left( \RNrmByGRnd\left(\mNrm_{t} - \cNrm_{t}\right) + \tranShkAll\right) \right]$.
Fix $\cNrm$ and note that for any compact interval $[\bar{\cNrm},\underline{\cNrm}]$ such that $\cNrm\in [\bar{\cNrm},\underline{\cNrm}]\subset \Reals_{++}$, $\cNrm\in \Reals_{++}$, $\gFunc(\cNrm,\bullet,\bullet)$ is continuous on $[\bar{\cNrm},\underline{\cNrm}]\times[\permShkIndMin,\permShkIndMax]\times [0,\Max{\tranShkEmp}/\pNotZero]$.
Thus, $\gFunc$ is bounded above and below by $\bar{\Xi}$ and $\underline{\Xi}$ for any $\cNrm\in [\bar{\cNrm},\underline{\cNrm}]$ (where $\bar{\Xi}$ and $\underline{\Xi}$ do not depend on $\cNrm$).
To show continuity of $\Ex \qFunc(\cNrm,\bullet)$ for any $\cNrm \in \Reals_{++}$, note there exists $[\bar{\cNrm},\underline{\cNrm}]$ such that $\cNrm\in [\bar{\cNrm},\underline{\cNrm}]\subset \Reals_{++}$.
Thus consider $\{\cNrm^{i}\}_{i}$, let $\cNrm^{i}\rightarrow \cNrm$ and we can assume $\cNrm^{i}\in [\bar{\cNrm},\underline{\cNrm}]$ for all $i$.
Since for each $i$, $\qFunc(\cNrm^{i},\omega)$ is bounded above and below by $\bar{\Xi}$ and $\underline{\Xi}$, by the Dominated Convergence Theorem, we must have $\lim\limits_{i\rightarrow \infty}\Ex \qFunc(\cNrm_{i},\bullet) = \Ex \qFunc(\cNrm,\bullet)$.

The same argument, applied to sequences $(\mNrm^{i},\cNrm^{i})\rightarrow(\mNrm,\cNrm)$ with $\cNrm^{i}\leq\MPCmaxInf\mNrm^{i}$ (so that $\mNrm^{i}-\cNrm^{i}\geq(1-\MPCmaxInf)\mNrm^{i}$ stays in a compact subset of $\Reals_{++}$), shows that the maximand is jointly continuous in $(\mNrm,\cNrm)$.
Next, by Berge’s Maximum Theorem (Theorem 17.31 in {cite:t}`Aliprantis2005`), since the feasibilty correspondence $\mNrm_{t}\mapsto [\MPCminInf \mNrm_{t}, \MPCmaxInf \mNrm_{t}]$ is continuous (its endpoints are continuous in $\mNrm_{t}$) and compact valued, $\TMap^{\MPCminInf, \MPCmaxInf}{\mathfrak{\xFunc}}$ must be continuous.

Finally, to show that $\Vert \TMap^{\MPCminInf, \MPCmaxInf}{\mathfrak{\xFunc}}\Vert_{\boundFunc}<\infty$.
We have:

```{math}
:enumerator: 78
\begin{gathered}\begin{aligned}
\Vert \TMap^{\MPCminInf, \MPCmaxInf}{\mathfrak{\xFunc}}\Vert_{\boundFunc} & = \sup_{\mNrm} \left\{\frac{\left| \uFunc(\cFunc(\mNrm)) + \DiscFac \Ex\left[ {\PermGroFacRnd}^{1-\CRRA }{\mathfrak{\xFunc}} \left( {\mNrm^{\nxt}}\right) \right] \right|}{\zeta + \mNrm^{1-\CRRA}}\right\} \\
& \leq \sup_{\mNrm} \left\{\frac{\left|\uFunc(\MPCminInf\mNrm)\right|}{\zeta + \mNrm^{1-\CRRA}}\right\} + \sup_{\mNrm} \left\{\frac{\DiscFac \Ex\left[ {\PermGroFacRnd}^{1-\CRRA }{\vert \mathfrak{\xFunc}} \left( {\mNrm^{\nxt}}\right)\vert  \right]}{\zeta + \mNrm^{1-\CRRA}}\right\}\\
& <\infty,
\end{aligned}\end{gathered}
```

where ${\mNrm}^{\nxt} = \RNrmByGRnd\left(\mNrm - \cNrm\right) + \tranShkAll$ and the final inequality follows from the triangle inequality and the fact that $\xFunc$ is $\boundFunc$-bounded: $\vert\xFunc\vert\leq\Vert\xFunc\Vert_{\boundFunc}\boundFunc$, and the bound on the numerator of [(82)](#eq-KeyCondition) in the proof of Theorem [1](#thm-cmap), which uses only $\cNrm\leq\MPCmaxInf\mNrm$, gives

```{math}
:enumerated: false
\DiscFac\Ex\left[\PermGroFacRnd^{1-\CRRA}\boundFunc(\mNrm^{\nxt})\right]\leq\DiscFac\Ex\PermGroFacRnd^{1-\CRRA}\left(\zeta+\pNotZero^{\CRRA}\underline{\tranShkEmp}^{1-\CRRA}\right)+\pZero\DiscFac{(\Rfree(1-\MPCmaxInf))}^{1-\CRRA}\mNrm^{1-\CRRA},
```

a bounded multiple of $\boundFunc(\mNrm)$ because $\MPCmaxInf<1$.
:::

:::{prf:proof} **Proof of Theorem [1](#thm-cmap)**

Fix $k$ such that Equation [(73)](#eq-MPCMAXKleq1) holds; then $k\geq 1$, since [(73)](#eq-MPCMAXKleq1) fails at $\MPCmaxInf=1=\MPCmax_{T}$, so $\MPCmax_{T-k}<1$ by the proof of Lemma [1](#lemm-MPC) and Claim [5](#clm-hiraguchi_cont) applies to every band with $\MPCmaxInf\leq\MPCmax_{T-k}$.
By Claim [5](#clm-hiraguchi_cont), $\TMap^{\MPCminInf, \MPCmaxInf}$ maps from $\mathcal{C}_{\boundFunc}(\Reals_{++},\Reals)$ to $\mathcal{C}_{\boundFunc}(\Reals_{++},\Reals)$.
We now verify conditions (1)-(3) of Boyd’s Theorem ([5](#thm-Boyd)).

*Condition (1).* By definition of $\TMap^{\MPCminInf, \MPCmaxInf}$, we have:

```{math}
:label: eq-condition1
:enumerator: 79
\begin{gathered}\begin{aligned}
\TMap^{\MPCminInf, \MPCmaxInf}{\mathfrak{\xFunc}}(\mNrm_{t}) & = \underset{\cNrm_{t} \in
[\MPCminInf \mNrm_{t}, \MPCmaxInf \mNrm_{t}]
}\max \left\{
\uFunc(c_{t})+\DiscFac \Ex\left[ {\PermGroFacRnd}^{1-\CRRA }{\mathfrak{\xFunc}}
\left( {\mNrm}_{t+1}\right) \right] \right\},
\end{aligned}\end{gathered}
```

where ${\mNrm}_{t+1} = \RNrmByGRnd\left(\mNrm_{t} - \cNrm_{t}\right) + \tranShkAll$.
As such, ${\mathfrak{\xFunc}} \leq {\mathfrak{\yFunc}}$ implies $\TMap^{\MPCminInf, \MPCmaxInf}{\mathfrak{\xFunc}}(\mNrm_{t}) \leq \TMap^{\MPCminInf, \MPCmaxInf}{\mathfrak{\yFunc}} (\mNrm_{t})$ by inspection.

*Condition (2.)* Condition (2.) requires that $\TMap^{\MPCminInf, \MPCmaxInf}\mathbf{0}\in \mathcal{C}_{\boundFunc}\left(\mathscr{A},\mathscr{B}\right)$.
By definition,

```{math}
:enumerated: false
\TMap^{\MPCminInf, \MPCmaxInf} \mathbf{0}(\mNrm_{t}) = \max_{\cNrm_{t} \in
[\MPCminInf \mNrm_{t}, \MPCmaxInf \mNrm_{t}]
}\left\{ \left( \frac{\cNrm_{t}^{1-\CRRA }}{1-\CRRA }\right) +\DiscFac 0\right\}
```

the solution to which implies
$\TMap^{\MPCminInf, \MPCmaxInf} \mathbf{0}(\mNrm_{t}) = \uFunc(\MPCmaxInf \mNrm_{t})$.
Thus, Condition (2)
will hold if ${(\MPCmaxInf \mNrm_{t})}^{1-\CRRA}$ is $\boundFunc$-bounded, which it is if we use the
bounding function

```{math}
:enumerator: 80
\boundFunc(x) = \zeta + x^{1-\CRRA},
```

defined in Remark [5](#rem-shnkrdef).

*Condition (3).* Finally, we turn to condition (3), which requires us to show $\TMap^{\MPCminInf, \MPCmaxInf}({\zFunc} +\lambda\boundFunc )(\mNrm_{t}) \leq\TMap^{\MPCminInf, \MPCmaxInf}{\zFunc}(\mNrm_{t}) +\lambda \Shrinker \boundFunc(\mNrm_{t})$ for $0<\Shrinker<1$ and $\lambda>0$.

To proceed, define
$\breve{\cFunc}$ as the consumption
function[^note-that-the]
associated with $\TMap^{\MPCminInf, \MPCmaxInf}{\zFunc}$ and $\hat{\cFunc}$ as the consumption function associated with $\TMap^{\MPCminInf, \MPCmaxInf}({\zFunc+\lambda \boundFunc})$; using this notation, Condition (3.) can be rewritten as:

```{math}
:enumerated: false
\begin{aligned}
\uFunc(\hat{\cFunc})+\DiscFac \Ex {\PermGroFacRnd}^{1-\CRRA }(\zFunc+\lambda \boundFunc)\circ \hat{\mFunc}^{\nxt}  & \leq  \uFunc(\breve{\cFunc})+\DiscFac\Ex {\PermGroFacRnd}^{1-\CRRA }\zFunc\circ\breve{\mFunc}^{\nxt}  + \lambda \Shrinker \boundFunc,
\end{aligned}
```

where $\breve{\mFunc}^{\nxt}(\mNrm) = \RNrmByGRnd(\mNrm - \breve{\cFunc}(\mNrm)) +\tranShkAll$ and $\hat{\mFunc}^{\nxt}(m) = \RNrmByGRnd(m - \hat{\cFunc}(m))+\tranShkAll$.
If we now force the consumer facing $\zFunc$ as the next period value function to consume the amount optimal for the consumer facing $\zFunc+\lambda \boundFunc$, the value for the $\zFunc$ consumer must be weakly lower.
That is,

```{math}
:enumerated: false
\begin{aligned}
\uFunc(\hat{\cFunc})+\DiscFac \Ex{\PermGroFacRnd}^{1-\CRRA } \zFunc \circ \hat{\mFunc}^{\nxt}  & \leq \uFunc(\breve{\cFunc})+\DiscFac \Ex {\PermGroFacRnd}^{1-\CRRA }\zFunc\circ\breve{\mFunc}^{\nxt}.
\end{aligned}
```

Thus, condition (3.) will certainly hold under the stronger condition

```{math}
:label: eq-reqCondWeak
:enumerator: 81
\begin{gathered}\begin{aligned}
\uFunc\circ \hat{\cFunc} +\DiscFac \Ex\PermGroFacRnd^{1-\CRRA } (\zFunc+\lambda \boundFunc) \circ \hat{\mFunc}^{\nxt}  & \leq  \uFunc\circ \hat{\cFunc} + \DiscFac \Ex\PermGroFacRnd^{1-\CRRA } \zFunc\circ\hat{\mFunc}^{\nxt}  + \lambda \Shrinker \boundFunc
\\ \Leftrightarrow \DiscFac\Ex\PermGroFacRnd^{1-\CRRA }(\zFunc +\lambda \boundFunc) \circ\hat{\mFunc}^{\nxt}  & \leq  \DiscFac \Ex\PermGroFacRnd^{1-\CRRA }\zFunc\circ \hat{\mFunc}^{\nxt}  + \lambda \Shrinker \boundFunc
\\ \Leftrightarrow  \DiscFac\lambda \Ex\PermGroFacRnd^{1-\CRRA }\boundFunc\circ\hat{\mFunc^{\nxt}}  & \leq  \lambda \Shrinker \boundFunc
\\ \Leftrightarrow  \DiscFac \Ex\PermGroFacRnd^{1-\CRRA }\boundFunc \circ \hat{\mFunc}^{\nxt}  & \leq  \Shrinker \boundFunc
\end{aligned}\end{gathered}
```

To show [(81)](#eq-reqCondWeak) holds, recall by Claim [4](#claim-MPCMAXKleq1) that $\pZero \DiscFac {(\Rfree (1-\MPCmax_{T-k}))}^{1-\CRRA} < 1$ for $k$ large enough.
As such, define $\Shrinker$ by Equation [(74)](#eq-shnkrdef) and note that $\pZero \DiscFac {(\Rfree (1-\MPCmax_{T-k}))}^{1-\CRRA} < \alpha < 1$ and $\alpha> \beta\Ex\PermGroFacRnd^{1-\CRRA}$.
Letting $\hat{\aNrm} = \mNrm - \hat{\cFunc}(\mNrm)$, Equation [(81)](#eq-reqCondWeak) will be satisfied if:

```{math}
:enumerated: false
\begin{aligned}
\DiscFac \Ex [{\PermGroFacRnd^{1-\CRRA }}{(\hat{\aNrm}\RNrmByGRnd+\tranShkAll)}^{1-\CRRA}]-\Shrinker\mNrm^{1-\CRRA}  & < \alpha\zeta(1-\alpha^{-1}\DiscFac\Ex {\PermGroFacRnd^{1-\CRRA }}),
\end{aligned}
```

which, by imposing [finite value of autarky](#ass-FVAC) (Assumption [L.1](#ass-FVAC)) and Equation [(75)](#eq-shrnkrCond) can be rewritten as:

```{math}
:label: eq-KeyCondition
:enumerator: 82
\begin{gathered}\begin{aligned}
\zeta >\frac{\DiscFac \Ex\left[\PermGroFacRnd^{1-\CRRA}{(\hat{\aNrm}\RNrmByGRnd +\tranShkAll)}^{1-\CRRA}\right]- \Shrinker\mNrm^{1-\CRRA}}{\Shrinker(1-\alpha^{-1}\DiscFac\Ex {\PermGroFacRnd^{1-\CRRA }})}= \colon\bar{\bar{M}} .
\end{aligned}\end{gathered}
```

Thus, the proof reduces to showing Equation [(82)](#eq-KeyCondition) holds.
To proceed, consider that the numerator of [(82)](#eq-KeyCondition) is bounded above as follows:

```{math}
:enumerator: 83
\begin{aligned}
\DiscFac \Ex\left[\PermGroFacRnd^{1-\CRRA}{(\hat{\aNrm}\RNrmByGRnd +\tranShkAll)}^{1-\CRRA}\right]- \Shrinker\mNrm^{1-\CRRA} &= \pNotZero\DiscFac\Ex\left[\PermGroFacRnd^{1-\CRRA }{(\hat{\aNrm}\RNrmByGRnd+\tranShkEmp/\pNotZero)}^{1-\CRRA}\right] \\
&\quad +\pZero\DiscFac\Ex\left[\PermGroFacRnd^{1-\CRRA }{(\hat{\aNrm}\RNrmByGRnd)}^{1-\CRRA}\right]-\Shrinker\mNrm^{1-\CRRA} \\
&\leq \pNotZero\DiscFac\Ex\left[\PermGroFacRnd^{1-\CRRA }{((1-\MPCmaxInf)\mNrm\RNrmByGRnd+\tranShkEmp/\pNotZero)}^{1-\CRRA}\right] \\
&\quad +\pZero\DiscFac\Rfree^{1-\CRRA}{((1-\MPCmaxInf)\mNrm)}^{1-\CRRA}- \Shrinker\mNrm^{1-\CRRA} \\
&= \pNotZero\DiscFac\Ex\left[\PermGroFacRnd^{1-\CRRA }{((1-\MPCmaxInf)\mNrm\RNrmByGRnd+\tranShkEmp/\pNotZero)}^{1-\CRRA}\right] \\
&\quad +\mNrm^{1-\CRRA}\left(\underbrace{\pZero \DiscFac {(\Rfree (1-\MPCmaxInf))}^{1-\CRRA}}_{<\Shrinker ~\text{by \text{(74)}}}-\Shrinker \right) \\
&< \pNotZero\DiscFac\Ex\left[\PermGroFacRnd^{1-\CRRA }{(\underline{\tranShkEmp}/\pNotZero)}^{1-\CRRA}\right] \\ & =\DiscFac\Ex \PermGroFacRnd^{1-\CRRA }\pNotZero^{\CRRA}\underline{\tranShkEmp}^{1-\CRRA} .
\end{aligned}
```

Using Claim [4](#claim-MPCMAXKleq1), we have that $\pZero \DiscFac {(\Rfree (1-\MPCmaxInf))}^{1-\CRRA}\leq\pZero \DiscFac {(\Rfree (1-\MPCmax_{T-k}))}^{1-\CRRA}< \Shrinker$ since $\MPCmaxInf\leq\MPCmax_{T-k}$ and $\Shrinker$ is chosen by Equation [(74)](#eq-shnkrdef).
We can thus conclude that equation [(82)](#eq-KeyCondition) will hold since we have

```{math}
:enumerator: 84
\begin{gathered}\begin{aligned}
\zeta \geq \frac{\DiscFac \Ex \PermGroFacRnd^{1-\CRRA }\pNotZero^{\CRRA}\underline{\tranShkEmp}^{1-\CRRA}}{\Shrinker(1- \Shrinker^{-1}\DiscFac \Ex \PermGroFacRnd^{1-\CRRA })}> \bar{\bar{M}}.
\end{aligned}\end{gathered}
```

The proof that $\TMap^{\MPCminInf, \MPCmaxInf}$ defines a contraction mapping under the
conditions [(L.4)](#ass-WRIC) and [(L.1)](#ass-FVAC) is
now complete.
:::

:::{prf:proof} **Proof of Theorem [2](#thm-convgtobellman) (continued)**

*Proof of part (ii).*
We next establish the point-wise convergence of consumption the functions $\left\{ \cFunc_{t_{n}}\right\}_{n=0}^{\infty}$ along a sub-sequence.
Fix any $\mNrm\in S$.
For $n\geq 1$, $\vFunc_{t_{n}+1}<0$ (Claim [3](#prop-vfc3)) gives $\uFunc(\cFunc_{t_{n}}(\mNrm))>\vFunc_{t_{n}}(\mNrm)$, and $\vFunc_{t_{n}}(\mNrm)$ converges to the finite $\vFunc(\mNrm)$ by part (i), so $\underline{\cNrm}(\mNrm)\colon=\inf_{n\geq 1}\cFunc_{t_{n}}(\mNrm)>0$.
For $n>k$ also $\cFunc_{t_{n}}(\mNrm)\leq\MPCmax_{t_{n}}\mNrm\leq\MPCmax_{T-k}\mNrm$ (Equation [(22)](#eq-cBounds) and Lemma [1](#lemm-MPC)), with $\MPCmax_{T-k}<1$ (proof of Theorem [1](#thm-cmap)), so these terms lie in the compact interval $K(\mNrm)\colon=[\underline{\cNrm}(\mNrm),\MPCmax_{T-k}\mNrm]\subset(0,\mNrm)$.
Hence there is a convergent subsequence $\{\cFunc_{t_{n(i)}}(\mNrm)\}_{i=0}^{\infty}$ of $\left\{ \cFunc_{t_{n}}(\mNrm) \right\}_{n=0}^{\infty}$, and its limit lies in $K(\mNrm)$.
Let the function $\cFunc$ denote the mapping from $\mNrm$ to the limit of $\{\cFunc_{t_{n(i)}}(\mNrm)\}_{i=0}^{\infty}$.
Since $\cFunc_{t_{n(i)}}(\mNrm)$ solves the time $t_{n(i)}$ finite horizon problem, we have:

```{math}
:enumerator: 85
\begin{aligned}
\uFunc(\cFunc_{t_{n(i)}}(\mNrm)) + & \DiscFac \Ex \left[ {\PermGroFacRnd}^{1 - \CRRA} \vFunc_{t_{n(i)}+1}(\mNrm_{t_{n(i)}+1}) \right] \\
& \geq \uFunc(\cNrm) + \DiscFac \Ex \left[ {\PermGroFacRnd}^{1 - \CRRA} \vFunc_{t_{n(i)}+1}(\hat{\mNrm}^{\nxt}) \right],
\end{aligned}
```

for any $\cNrm \in (0, \mNrm)$, where $\mNrm_{t_{n(i)}+1} = \RNrmByGRnd(\mNrm - \cFunc_{t_{n(i)}}(\mNrm)) + \tranShkAll_{t_{n(i)}+1}$ and $\hat{\mNrm}^{\nxt} = \RNrmByGRnd(\mNrm - \cNrm) + \tranShkAll_{t_{n(i)}+1}$.
Allowing $n(i)$ to tend to infinity, the left-hand side converges to:

```{math}
:enumerator: 86
\uFunc(\cFunc(m)) + \DiscFac \Ex \left[ {\PermGroFacRnd}^{1 - \CRRA} \vFunc(\mNrm^{\nxt}) \right],
```

where $\mNrm^{\nxt} = \RNrmByGRnd(\mNrm - \cFunc(\mNrm)) + \tranShkAll$.
Moreover, the right-hand side converges to:

```{math}
:enumerator: 87
\uFunc(\cNrm) + \DiscFac \Ex \left[ {\PermGroFacRnd}^{1 - \CRRA} \vFunc(\hat{\mNrm}^{\nxt}) \right].
```

Hence, as $n(i)$ tends to infinity, the following inequality is implied:

```{math}
:enumerator: 88
\uFunc(\cFunc(\mNrm)) + \DiscFac \Ex \left[ {\PermGroFacRnd}^{1 - \CRRA} \vFunc(\mNrm^{\nxt}) \right] \geq \uFunc(\cNrm) + \DiscFac \Ex \left[ {\PermGroFacRnd}^{1 - \CRRA} \vFunc(\hat{\mNrm}^{\nxt}) \right].
```

Since the $\cNrm$ above was arbitrary, we have:

```{math}
:label: eq-statCbellman
:enumerator: 89
\cFunc(\mNrm) \in \underset{\cNrm \in (0, \mNrm)}{\arg \max} \left\{ \uFunc(\cNrm) + \DiscFac \Ex \left[ {\PermGroFacRnd}^{1 - \CRRA} \vFunc(\hat{\mNrm}^{\nxt}) \right] \right\}.
```

Next, since $\cFunc_{t_{n(i)}}\rightarrow \cFunc$ pointwise, and $\vFunc_{t_{n(i)}}\rightarrow \vFunc$ pointwise, we have:

```{math}
:label: eq-convgcvftni
:enumerator: 90
\vFunc(\mNrm) = \lim_{i\rightarrow \infty}\left[\uFunc(\cFunc_{t_{n(i)}}(\mNrm)) + \DiscFac\Ex\PermGroFacRnd^{1 - \CRRA}\vFunc_{t_{n(i)}+1}(\mNrm_{t_{n(i)}+1})\right] = \uFunc(\cFunc(\mNrm)) + \DiscFac\Ex\PermGroFacRnd^{1 - \CRRA}\vFunc(\mNrm^{\nxt}).
```

where $\mNrm_{t_{n(i)}+1} = \RNrmByGRnd(\mNrm - \cFunc_{t_{n(i)}}(\mNrm)) + \tranShkAll_{t_{n(i)}+1}$ and $\mNrm^{\nxt} = \RNrmByGRnd(\mNrm - \cFunc(\mNrm)) + \tranShkAll$.
The first equality stems form the fact that $\vFunc_{t_{n}}\rightarrow \vFunc$ pointwise, and because pointwise convergence implies pointwise convergence along a sub-sequence.
To see why $\lim \limits_{i\rightarrow \infty} \uFunc(\cFunc_{t_{n(i)}}(\mNrm)) = \uFunc(\cFunc(\mNrm))$, note the continuity of $\uFunc$ and the convergence of $\cFunc_{t_{n(i)}}$ to $\cFunc$ point-wise.
Turning to the second equality, to see why $\lim\limits_{i\rightarrow \infty}\Ex\PermGroFacRnd^{1 - \CRRA}\vFunc_{t_{n(i)}+1}(\mNrm_{t_{n(i)}+1}) = \Ex\PermGroFacRnd^{1 - \CRRA}\vFunc(\mNrm^{\nxt})$, note that $\vFunc_{t_{n(i)}+1}$ converges in the $\boundFunc$-norm, hence converges uniformly over compact sets in $\mathbb{R}_{++}$ (Fact [1](#fact-normimpliescompact), Appendix [](#sec-realanalysis)).
Thus, by Fact [2](#fact-compactnt) in Appendix [](#sec-realanalysis), $\vFunc_{t_{n(i)}+1}(\mNrm_{t_{n(i)}+1})$ converges almost surely.
Applying Dominated Convergence Theorem gives us $\lim\limits_{i\rightarrow \infty}\Ex\PermGroFacRnd^{1 - \CRRA}\vFunc_{t_{n(i)}+1}(\mNrm_{t_{n(i)}+1}) = \Ex\PermGroFacRnd^{1 - \CRRA}\vFunc(\mNrm^{\nxt})$.
Since the maximization in [(89)](#eq-statCbellman) runs over all of $(0,\mNrm)$, Equation [(90)](#eq-convgcvftni) gives $\TMap\vFunc(\mNrm)=\vFunc(\mNrm)$.

This completes the proof of part (ii) of the Theorem.

*Proof of part (iii).* The limits at Equation [(90)](#eq-convgcvftni) immediately imply:

```{math}
:enumerator: 91
\vFunc(\mNrm) = \lim_{n\rightarrow \infty}\left[\uFunc(\cFunc_{t_{n}}(\mNrm)) + \DiscFac\Ex\PermGroFacRnd^{1 - \CRRA}\vFunc_{t_{n}+1}(\mNrm_{t_{n}+1})\right] = \uFunc(\cFunc(\mNrm)) + \DiscFac\Ex\PermGroFacRnd^{1 - \CRRA}\vFunc(\mNrm^{\nxt}),
```

since a real valued sequence can have at most one limit.

Finally, apply Proposition [9](#fact-xnconvgf) from Appendix [](#sec-realanalysis) on $K(\mNrm)$ to

```{math}
:enumerated: false
\fFunc^{n}(\cNrm)\colon=\uFunc(\cNrm)+\DiscFac\Ex[\PermGroFacRnd^{1-\CRRA}\vFunc_{t_{n}+1}(\RNrmByGRnd(\mNrm-\cNrm)+\tranShkAll)]
```

and to $\fFunc$, defined in the same way with $\vFunc$ in place of $\vFunc_{t_{n}+1}$; both are continuous (proof of Claim [5](#clm-hiraguchi_cont)).
For $n>k$, $\cFunc_{t_{n}}(\mNrm)\in K(\mNrm)$ maximizes $\fFunc^{n}$ over $(0,\mNrm)\supset K(\mNrm)$.
Since $\vert\vFunc_{t_{n}+1}-\vFunc\vert\leq\Vert\vFunc_{t_{n}+1}-\vFunc\Vert_{\boundFunc}\boundFunc$ and $\mNrm-\cNrm\geq(1-\MPCmax_{T-k})\mNrm$ on $K(\mNrm)$,

```{math}
:enumerated: false
\sup_{\cNrm\in K(\mNrm)}\vert\fFunc^{n}(\cNrm)-\fFunc(\cNrm)\vert\leq\DiscFac\Vert\vFunc_{t_{n}+1}-\vFunc\Vert_{\boundFunc}\left(\zeta\Ex\PermGroFacRnd^{1-\CRRA}+{(\Rfree(1-\MPCmax_{T-k})\mNrm)}^{1-\CRRA}\right)\rightarrow 0
```

by part (i), so $\fFunc^{n}\rightarrow\fFunc$ uniformly on $K(\mNrm)$.
As the point-wise limit of the concave $\vFunc_{t_{n}}$ (Claim [3](#prop-vfc3)), $\vFunc$ is concave, so $\fFunc$ is strictly concave because $\uFunc$ is.
By [(89)](#eq-statCbellman), $\cFunc(\mNrm)\in K(\mNrm)$ maximizes $\fFunc$ over $(0,\mNrm)\supset K(\mNrm)$, so it is the unique maximizer of $\fFunc$ on $K(\mNrm)$.
Proposition [9](#fact-xnconvgf) then gives $\cFunc_{t_{n}}(\mNrm)\rightarrow \cFunc(\mNrm)$, thus establishing that $\cFunc_{t_{n}}$ converges point-wise to $\cFunc$; as a point-wise limit of continuous functions, $\cFunc$ is measurable.
Since $\cFunc(\mNrm)\geq\underline{\cNrm}(\mNrm)>0$ for any $\mNrm>0$, $\vFunc$ and $\cFunc$ are a non-degenerate limiting solution.
:::

(subsec-Properties)=
## Properties of the Converged Consumption Function

Let $\cFunc$ be the limiting non-degenerate consumption function.

:::{admonition} Claim 6
:label: eq-EuelrStatC
:class: claim

If [weak return impatience](#ass-WRIC) (Assumption [L.4](#ass-WRIC)) and [finite value of autarky](#ass-FVAC) (Assumption [L.1](#ass-FVAC)) hold, then $\cFunc$ satisfies $\cFunc(\mNrm)^{-\CRRA} = \Rfree \DiscFac \Ex_{t}[ \Rnd{\PermGroFac}_{t+1}^{-\CRRA} \cFunc(\mNrm^{\nxt})^{-\CRRA}]$, where ${\mNrm}^{\nxt} = \RNrmByGRnd(\mNrm -\cFunc(\mNrm)) +\tranShkAll$.
:::

:::{prf:proof}

By Theorem [2](#thm-convgtobellman), $\cFunc_{T-n}$ converges point-wise to $\cFunc$ as $n\rightarrow \infty$.
Since $\cFunc_{T-n}$ is the optimal consumption function for time $T-n$, $\cFunc_{T-n}(\mNrm)^{-\CRRA} = \Rfree \DiscFac \Ex_{t}[ \Rnd{\PermGroFac}_{t+1}^{-\CRRA} \cFunc_{T-n+1}(\mNrm_{t+1})^{-\CRRA}]$, where ${\mNrm}_{t+1} = \RNrmByGRnd(\mNrm -\cFunc_{T-n}(\mNrm)) +\tranShkAll$.
Fixing $\mNrm>0$, $\RNrmByGRnd(\mNrm -\cFunc_{T-n}(\mNrm)) +\tranShkAll$ converges almost surely to $\RNrmByGRnd(\mNrm -\cFunc(\mNrm)) +\tranShkAll$.
Since each $\cFunc_{T-n}$ is concave with marginal propensity to consume no greater than $\MPCmax_{T-n}\leq 1$, the family is uniformly Lipschitz, so $\cFunc_{T-n+1}\rightarrow \cFunc$ uniformly on compact subsets of $\Reals_{++}$ (Theorem 10.8 in {cite:t}`Rockafellar1972`); combined with the almost-sure convergence of $\mNrm_{t+1}$ this gives almost-sure convergence of the integrand.
For $n>k$, $\cFunc_{T-n}(\mNrm)\leq\MPCmax_{T-k}\mNrm$ gives $\mNrm_{t+1}\geq x_{0}\colon=\Rfree(1-\MPCmax_{T-k})\mNrm/(\PermGroFac\permShkIndMax)>0$, so, $\cFunc_{T-n+1}$ being increasing, $\cFunc_{T-n+1}(\mNrm_{t+1})\geq\cFunc_{T-n+1}(x_{0})\rightarrow\cFunc(x_{0})>0$; with $\PermGroFacRnd\geq\PermGroFac\permShkIndMin$, the integrand is bounded by a constant for all large $n$.
Making use of the Dominated Convergence Theorem, $\Rfree \DiscFac \Ex_{t}[ \Rnd{\PermGroFac}_{t+1}^{-\CRRA} \cFunc_{T-n+1}(\mNrm_{t+1})^{-\CRRA}]$ converges to $\Rfree \DiscFac \Ex_{t}[ \Rnd{\PermGroFac}_{t+1}^{-\CRRA} \cFunc(\mNrm^{\nxt})^{-\CRRA}]$.
Since $\cFunc_{T-n}(\mNrm)^{-\CRRA}$ converges to $\cFunc(\mNrm)^{-\CRRA}$ and $\mNrm\in \Reals_{++}$, the result follows.
:::

:::{prf:proof} **Proof of Lemma [2](#lemma-MPCBoundsConvg)**

First, we verify $\cFunc$ is concave.
Since [weak return impatience](#ass-WRIC) (Assumption [L.4](#ass-WRIC)) and [finite value of autarky](#ass-FVAC) (Assumption [L.1](#ass-FVAC)) hold, by Theorem [2](#thm-convgtobellman), $\cFunc_{T-n}\rightarrow \cFunc$ point-wise on $\Reals_{++}$ as $n\rightarrow \infty$.
Moreover, since $\Reals_{++}$ is open, we can apply Theorem 10.8 by {cite:t}`Rockafellar1972`, which confirms that $\cFunc$ is concave on $\Reals_{++}$.

Next, note that $\cFunc(\mNrm)>0$ on $\Reals_{++}$ (recall Remark [4](#remark-cStatStrctPos)).
Thus, we must have that $\frac{\cFunc(\mNrm)}{\mNrm}$ is non-increasing (Claim [8](#claim-rationondec) in Appendix [](#sec-realanalysis), applied to $-\cFunc$, which is convex and negative) and since $\cFunc(\mNrm)$ is feasible (Equation [89](#eq-statCbellman)), $0 \leq \frac{\cFunc(\mNrm)}{\mNrm}\leq 1$.
Because $\frac{\cFunc(\mNrm)}{\mNrm}$ is non-increasing and bounded above and below on $\Reals_{++}$, we can define $\MPCmaxmax\colon = \lim\limits_{\mNrm\downarrow 0}\frac{\cFunc(\mNrm)}{\mNrm}$ and $\MPCminmin \colon= \lim\limits_{\mNrm\rightarrow \infty}\frac{\cFunc(\mNrm)}{\mNrm}$ where $0 \leq \MPCminmin \leq \MPCmaxmax\leq 1$.

We first show $\MPCminmin = \MPCmin$ and then show $\MPCmaxmax = \MPCmax$.
Since $\cFunc$ satisfies the Euler equation by Claim [6](#eq-EuelrStatC), we have

```{math}
:label: eq-eFuncEulerStat
:enumerator: 92
\begin{gathered}\begin{aligned}
\eFunc{(\mNrm)}^{-\CRRA}  & = \DiscFac \Rfree \Ex_{t}{\left(\eFunc({\mNrm}^{\nxt})\left(\frac{\overbrace{\Rfree \aFunc(\mNrm)+{\PermGroFacRnd}{\tranShkAll}}^{={\mNrm}^{\nxt} \PermGroFacRnd}}{\mNrm}\right)\right)}^{-\CRRA }
\end{aligned}\end{gathered}
```

where ${\mNrm}^{\nxt} = \RNrmByGRnd(\mNrm -\cFunc(\mNrm)) +\tranShkAll$.
The minimal MPCs are obtained by letting $\mNrm \rightarrow \infty$.
Note that $\lim\limits_{\mNrm\rightarrow \infty} \mNrm^{\nxt} = \infty$ almost surely and thus $\lim\limits_{\mNrm\rightarrow \infty}\eFunc({\mNrm}^{\nxt}) = \MPCminmin$ almost surely.
Turning to the second term inside the marginal utility on the RHS, we can write

```{math}
:enumerator: 93
\begin{gathered}\begin{aligned}
\lim_{\mNrm\rightarrow \infty}\frac{\Rfree \aFunc(\mNrm)+{\PermGroFacRnd}{\tranShkAll}}{\mNrm} &  = \lim_{\mNrm \rightarrow \infty}\frac{\Rfree \aFunc(\mNrm)}{\mNrm} + \lim_{\mNrm\rightarrow \infty}\frac{{\PermGroFacRnd}{\tranShkAll}}{\mNrm} \\
& = \Rfree (1- \MPCminmin) + 0,
\end{aligned}\end{gathered}
```

since ${\PermGroFacRnd}{\tranShkAll}$ is bounded.
Thus, as $\mNrm$ tends to $\infty$, we have

```{math}
:enumerator: 94
\begin{gathered}\begin{aligned} \lim\limits_{\mNrm\rightarrow \infty}\eFunc{(\mNrm)}^{-\CRRA}  & =  \MPCminmin^{-\CRRA} = \beta\Rfree\MPCminmin^{-\CRRA}\Rfree^{-\CRRA} (1- \MPCminmin) ^{-\CRRA}.
\end{aligned}\end{gathered}
```

Re-arranging the terms above: whenever $\MPCminmin>0$ (which makes $\MPCminmin^{-\CRRA}$ finite and, with $\eFunc\geq\MPCminmin$ and $\eFunc(\mNrm)\leq\eFunc(1)\leq\MPCmax<1$ for $\mNrm\geq 1$ (Remark [4](#remark-cStatStrctPos)), supplies the dominating constant for the limit above, as in the proof of Lemma [1](#lemm-MPC)), $\MPCminmin^{-\CRRA}$ may be divided out, giving $\MPCminmin =1- \APFac/\Rfree$. If [return impatience](#RPFacDefn) (Assumption [L.3](#ass-RIC)) holds, $\MPCminmin\geq\MPCmin>0$ (Remark [4](#remark-cStatStrctPos)), so $\MPCminmin=1-\APFac/\Rfree$; if it fails, $\MPCminmin>0$ would give $\MPCminmin=1-\APFac/\Rfree\leq 0$, a contradiction, so $\MPCminmin=0$. In either case $\MPCminmin=\max\{0,1-\APFac/\Rfree\}=\MPCmin$ as required.
Finally, we follow the steps before Equation [(68)](#eq-mpcmaxiter), with $\cFunc$ in place of $\cFunc_{t}$ and $\cFunc_{t+1}$, and $\MPCmaxmax = \lim\limits_{\mNrm\downarrow 0}\frac{\cFunc(\mNrm)}{\mNrm}$ in place of $\MPCmax_{t}$ and $\MPCmax_{t+1}$.
One step needs a different bound.
There, the integrand of the zero-income term lies in $[1,\MPCmin_{t+1}^{-\CRRA}]$; here the corresponding bound would be $\MPCmin^{-\CRRA}$, which is infinite when [return impatience](#RPFacDefn) fails, since then $\MPCmin=0$.
Instead, fix $\mNrm_{1}>0$.
Because $\eFunc$ is non-increasing, $\aFunc$ is non-decreasing (the chord of the concave $\cFunc$ from $\mNrm$ to $\mNrm_{1}$ has slope at most $\cFunc(\mNrm)/\mNrm\leq 1$) and $\RNrmByGRnd\leq\Rfree/(\PermGroFac\permShkIndMin)$, for $\mNrm\leq\mNrm_{1}$ the integrand $\eFunc(\RNrmByGRnd\aFunc(\mNrm))^{-\CRRA}$ lies in $[1,\eFunc(\Rfree\aFunc(\mNrm_{1})/(\PermGroFac\permShkIndMin))^{-\CRRA}]$, a bounded interval because $\cFunc>0$ on $\Reals_{++}$.
This bound holds whether or not return impatience does, and with it the Dominated Convergence Theorem applies as before.
We can conclude $\MPCmaxmax = \pZero^{-1/\CRRA} {(\DiscFac \Rfree)}^{-1/\CRRA}\Rfree(1-\MPCmaxmax)\MPCmaxmax$.
Whence $\MPCmaxmax = 1- \pZero^{1/\CRRA}\APFac/\Rfree = \MPCmax$.
:::

(sec-LiqConstrAsLimit)=
## The Liquidity Constrained Solution as a Limit

Formally, suppose we change the description of the problem by making
the following two assumptions:

```{math}
:label: eq-liqconstr
:enumerated: false
\begin{aligned}
\pZero   & = 0
\\  c_{t} & \leq  \mNrm_{t} ,
\end{aligned}
```

and we designate the solution to this consumer’s problem $\cnstr{\cFunc}_{t}(\mNrm)$.
We will henceforth refer to this as the problem of the ‘restrained’ consumer (and, to avoid a common confusion, we will refer to the consumer as ‘constrained’ only in circumstances when the constraint is actually binding).

Redesignate the consumption function that emerges from our original problem for a given fixed $\pZero$ as $\cFunc_{t}(\mNrm;\pZero)$ where we separate the arguments by a semicolon to distinguish between $\mNrm$, which is a state variable, and $\pZero$, which is not.
The proposition we wish to demonstrate is

```{math}
:label: eq-RestrEqUnrestr
:enumerator: 95
\begin{gathered}\begin{aligned}
\lim_{\pZero \downarrow 0} \cFunc_{t}(\mNrm;\pZero)  & = \cnstr{\cFunc}_{t}(\mNrm).
\end{aligned}\end{gathered}
```

We will first examine the problem in period $T-1$, then argue that the desired result propagates to earlier periods.
For simplicity, suppose that the interest, growth, and time-preference factors are $\DiscFac = \Rfree = \PermGroFac = 1$, and there are no permanent shocks, $\permShk=1$; the results below are easily generalized to the full-fledged version of the problem.

The solution to the restrained consumer’s optimization problem can be obtained as follows.
Assuming that the consumer’s behavior in period $T$ is given by $\cFunc_{T}(\mNrm)$ (in practice, this will be $\cFunc_{T}(\mNrm)=m$), consider the unrestrained optimization problem

```{math}
:label: eq-vUnconstr
:enumerator: 96
\begin{gathered}\begin{aligned}
\cnstr{\aFunc}^{*}_{T-1}(\mNrm)  & = \underset{\aNrm}{\arg \max} \left\{\uFunc(\mNrm-\aNrm) +  \int_{\underline{\tranShkEmp}}^{\bar{\tranShkEmp}} \vFunc_{T}(a+\tranShkEmp) d\CDF_{\tranShkEmp} \right\}.
\end{aligned}\end{gathered}
```

As usual, the envelope theorem tells us that $\vFunc_{T}^{\prime}(\mNrm)=\uP(\cFunc_{T}(\mNrm))$ so the expected marginal value of ending period $T-1$ with assets $\aNrm$ can be defined as

```{math}
:enumerated: false
\begin{gathered}\begin{aligned}
\cnstr{\mathfrak{v}}_{T-1}^{\prime}(a)  & \equiv  \int_{\underline{\tranShkEmp}}^{\bar{\tranShkEmp}} \uP(\cFunc_{T}(a+\tranShkEmp)) d\CDF_{\tranShkEmp},
\end{aligned}\end{gathered}
```

and the solution to [(96)](#eq-vUnconstr) will satisfy

```{math}
:label: eq-uPConstr
:enumerator: 97
\begin{gathered}\begin{aligned}
\uP(\mNrm-\aNrm)  & =  \cnstr{\mathfrak{v}}_{T-1}^{\prime}(a) .
\end{aligned}\end{gathered}
```

$\cnstr{\aFunc}_{T-1}^{*}(\mNrm)$ therefore answers the question “With what level of assets would the restrained consumer like to end period $T-1$ if the constraint $c_{T-1} \leq \mNrm_{T-1}$ did not exist?” (Note that the restrained consumer’s income process remains different from the process for the unrestrained consumer so long as $\pZero>0$.)
The restrained consumer’s actual asset position will be

```{math}
:enumerated: false
\begin{gathered}\begin{aligned}
\cnstr{\aFunc}_{T-1}(\mNrm)  & = \max[0,\cnstr{\aFunc}^{*}_{T-1}(\mNrm)],
\end{aligned}\end{gathered}
```

reflecting the inability of the restrained consumer to spend more than current resources, and note (as pointed out by {cite:t}`deatonLiqConstr`) that

```{math}
:enumerated: false
\begin{gathered}\begin{aligned}
\mNrm^{1}_{\#}  & = {\left( \cnstr{\mathfrak{v}}_{T-1}^{\prime}(0)\right)}^{-1/\CRRA}
\end{aligned}\end{gathered}
```

is the cusp value of $\mNrm$ at which the constraint makes the
transition between binding and non-binding in period $T-1$.

Analogously to [(97)](#eq-uPConstr), defining

```{math}
:label: eq-vFrakPrime
:enumerator: 98
\begin{gathered}\begin{aligned}
\mathfrak{v}_{T-1}^{\prime}(a;\pZero)  & \equiv  \left[\pZero \aNrm^{-\CRRA}+\pNotZero\int_{\underline{\tranShkEmp}}^{\bar{\tranShkEmp}} {\left(\cFunc_{T}(a+\tranShkEmp/\pNotZero)\right)}^{-\CRRA} d\CDF_{\tranShkEmp}\right],
\end{aligned}\end{gathered}
```

the Euler equation for the original consumer’s problem implies

```{math}
:label: eq-uPUnconstr
:enumerator: 99
\begin{gathered}\begin{aligned}
{(\mNrm-\aNrm)}^{-\CRRA}  & = \mathfrak{v}_{T-1}^{\prime}(a;\pZero)
\end{aligned}\end{gathered}
```

with solution $\aFunc_{T-1}^{*}(\mNrm;\pZero)$.
Now note that for any fixed $\aNrm>0$, $\lim_{\pZero \downarrow 0} \mathfrak{v}_{T-1}^{\prime}(a;\pZero) = \cnstr{\mathfrak{v}}_{T-1}^{\prime}(a)$.
Since the LHS of [(97)](#eq-uPConstr) and [(99)](#eq-uPUnconstr) are identical, this means that $\lim_{\pZero \downarrow 0} \aFunc_{T-1}^{*}(\mNrm;\pZero) = \cnstr{\aFunc}_{T-1}^{*}(\mNrm)$.
That is, for any fixed value of $\mNrm > \mNrm^{1}_{\#}$ such that the consumer subject to the restraint would voluntarily choose to end the period with positive assets, the level of end-of-period assets for the unrestrained consumer approaches the level for the restrained consumer as $\pZero \downarrow 0$.
With the same $\aNrm$ and the same $\mNrm$, the consumers must have the same $c$, so the consumption functions are identical in the limit.

Now consider values $\mNrm\leq \mNrm^{1}_{\#}$ for which the restrained consumer is constrained.
It is obvious that the baseline consumer will never choose $\aNrm \leq 0$ because the first term in [(98)](#eq-vFrakPrime) is $\lim_{\aNrm \downarrow 0} \pZero \aNrm^{-\CRRA} = \infty$, while $\lim_{\aNrm \downarrow 0} {(\mNrm-\aNrm)}^{-\CRRA}$ is finite (the marginal value of end-of-period assets approaches infinity as assets approach zero, but the marginal utility of consumption has a finite limit for $\mNrm>0$).
The subtler question is whether it is possible to rule out strictly positive $\aNrm$ for the unrestrained consumer.

The answer is yes.
Suppose, for some $\mNrm < \mNrm^{1}_{\#}$, that the unrestrained consumer is considering ending the period with any positive amount of assets $\aNrm=\delta > 0$.
For any such $\delta$ we have that $\lim_{\pZero \downarrow 0} \mathfrak{v}_{T-1}^{\prime}(a;\pZero)=\cnstr{\mathfrak{v}}_{T-1}^{\prime}(a)$.
But by assumption we are considering a set of circumstances in which $\cnstr{\aFunc}_{T-1}^{*}(\mNrm) < 0$, and we showed earlier that $\lim_{\pZero \downarrow 0} \aFunc_{T-1}^{*}(\mNrm;\pZero) = \cnstr{\aFunc}_{T-1}^{*}(\mNrm)$.
So, having assumed $\aNrm = \delta > 0$, we have proven that the consumer would optimally choose $\aNrm < 0$, which is a contradiction.
A similar argument holds for $\mNrm = \mNrm^{1}_{\#}$.

These arguments demonstrate that for any $\mNrm>0$, $\lim_{\pZero \downarrow 0} \cFunc_{T-1}(\mNrm;\pZero) = \cnstr{\cFunc}_{T-1}(\mNrm)$ which is the period $T-1$ version of [(95)](#eq-RestrEqUnrestr).
But given equality of the period $T-1$ consumption functions, backwards recursion of the same arguments demonstrates that the limiting consumption functions in previous periods are also identical to the constrained function.

Note finally that another intuitive confirmation of the equivalence between the two problems is that our formula [(72)](#eq-MPCmaxDef) for the maximal marginal propensity to consume satisfies

```{math}
:enumerated: false
\begin{aligned}
\lim_{\pZero \downarrow 0} \MPCmax  & = 1,
\end{aligned}
```

which makes sense because the marginal propensity to consume for a constrained restrained consumer is 1 by our definitions of ‘constrained’ and ‘restrained.’

(sec-ApndxMTargetIsStable)=
# Appendix for ‘Individual Buffer Stock Stability’

(subsec-AppxCgrowthFac)=
## Asymptotic Consumption Growth Factors

:::{prf:proposition}
:label: prop-convgGrowth
:enumerator: 4

Suppose the non-degenerate converged consumption function $\cFunc$ exists (Theorem [2](#thm-convgtobellman)). Then $\lim\limits_{\mNrm_{t} \rightarrow 0} \Ex_{t}[\cLvl_{t+1}/\cLvl_{t}] = \infty$, and, if in addition [return impatience](#RPFacDefn) (Assumption [L.3](#ass-RIC)) holds, $\lim\limits_{\mNrm_{t} \rightarrow \infty} \Ex_{t}[\cLvl_{t+1}/\cLvl_{t}] = {\APFac}$.
:::

:::{prf:proof} **Proof for Proposition [4](#prop-convgGrowth)**

For consumption growth, as $\mNrm \rightarrow 0$ we have:

```{math}
:label: eq-consGrowth
:enumerator: 100
\begin{gathered}\begin{aligned}
\lim_{\mNrm_{t} \rightarrow 0} \Ex_{t}\left[\left(\frac{\cFunc({\mNrm}_{t+1})}{\cFunc(\mNrm_t)}\right){\PermGroFacRnd}_{t+1}\right]
& \geq \lim_{\mNrm_{t} \rightarrow 0} \Ex_{t}\left[\left(\frac{\cFunc(\RNrmByGRnd_{t+1}\aFunc(\mNrm_{t})+{\tranShkAll}_{t+1})}{\MPCmax \mNrm_{t}}\right){\PermGroFacRnd}_{t+1}\right]  \\
& = \pZero \lim_{\mNrm_{t} \rightarrow 0} \Ex_{t}\left[\left(\frac{\cFunc(\RNrmByGRnd_{t+1}\aFunc(\mNrm_{t}))}{\MPCmax \mNrm_{t}}\right){\PermGroFacRnd}_{t+1}\right] \\
& ~~~~~~ + \pNotZero \lim_{\mNrm_{t} \rightarrow 0}  \Ex_{t}\left[\left(\frac{\cFunc(\RNrmByGRnd_{t+1}\aFunc(\mNrm_{t})+
\tranShkEmp_{t+1}/\pNotZero)}{\MPCmax \mNrm_{t}}\right){\PermGroFacRnd}_{t+1}\right]  \\
& \geq \pNotZero \lim_{\mNrm_{t} \rightarrow 0} \Ex_{t}\left[\left(\frac{\cFunc(
\Min{\tranShkEmp}/\pNotZero)}{\MPCmax \mNrm_{t}}\right){\PermGroFacRnd}_{t+1}\right] \\
& = \infty
\end{aligned}\end{gathered}
```

where the first line uses $\cFunc(\mNrm_{t})\leq\MPCmax\mNrm_{t}$ (Lemma [2](#lemma-MPCBoundsConvg)); the second-to-last line drops the zero-income term, which is non-negative, and uses that $\cFunc$ is non-decreasing (as the limit of the increasing $\cFunc_{T-n}$) and that next period’s resources are at least $\Min{\tranShkEmp}/\pNotZero$ when income is not zero; and the last line follows because $\cFunc(\Min{\tranShkEmp}/\pNotZero)>0$ (Remark [4](#remark-cStatStrctPos)), with $\Min{\tranShkEmp}>0$ the minimum possible realization of $\tranShkEmp_{t+1}$, while $\MPCmax\mNrm_{t}\rightarrow0$.

Next we establish the limit of the expected consumption growth factor as $\mNrm_{t} \rightarrow \infty$:

```{math}
:enumerated: false
\begin{aligned}
\lim_{\mNrm_{t} \rightarrow \infty} \Ex_{t}[
\cLvl_{t+1}/\cLvl_{t}]  & = \lim_{\mNrm_{t} \rightarrow \infty} \Ex_{t}[
{\PermGroFacRnd}_{t+1} {\cNrm}_{t+1}/c_{t}].
\end{aligned}
```

By Lemma [2](#lemma-MPCBoundsConvg), $\cFunc(\mNrm)/\mNrm$ is non-increasing, falling from $\MPCmax$ as $\mNrm\downarrow 0$ to $\MPCmin$ as $\mNrm\rightarrow\infty$, so $\MPCmin\mNrm\leq\cFunc(\mNrm)\leq\MPCmax\mNrm$; under [return impatience](#RPFacDefn), $\MPCmin>0$.
Write the integrand as

```{math}
:label: eq-xttoinfty
:enumerated: false
\PermGroFacRnd_{t+1}\frac{\cFunc(\mNrm_{t+1})}{\cFunc(\mNrm_{t})} = \frac{\cFunc(\mNrm_{t+1})}{\mNrm_{t+1}}\,\frac{\mNrm_{t}}{\cFunc(\mNrm_{t})}\,\frac{\PermGroFacRnd_{t+1}\mNrm_{t+1}}{\mNrm_{t}}.
```

(xtp1toinfty)=
As $\mNrm_{t}\rightarrow\infty$, the first two factors converge to $\MPCmin$ and $1/\MPCmin$ for every realization of the shocks, because $\mNrm_{t+1}\geq\RNrmByGRnd_{t+1}\aFunc(\mNrm_{t})\rightarrow\infty$.
(This replaces the perfect foresight bound $\bar{\cFunc}$, which does not exist when [finite human wealth](#eq-FHWC2) fails; the proposition assumes only return impatience.)
For the third factor (for convenience defining $\aFunc(\mNrm_{t})=\mNrm_{t}-\usual{\cFunc}(\mNrm_{t})$),

```{math}
:label: eq-xtp1toinfty
:enumerator: 101
\begin{gathered}\begin{aligned}
\lim_{\mNrm_{t} \rightarrow \infty} \PermGroFacRnd_{t+1} \mNrm_{t+1}/\mNrm_t  & = \lim_{\mNrm_{t} \rightarrow \infty}
\left(\frac{\Rfree \aFunc(\mNrm_t)+{\PermGroFacRnd}_{t+1}\tranShkAll_{t+1}}{\mNrm_t}\right)
\\  & = {(\Rfree \DiscFac)}^{1/\CRRA} = \APFac
\end{aligned}\end{gathered}
```

because $\lim\limits_{\mNrm_{t}\rightarrow \infty} \aFunc^{\prime}(\mNrm)=\RPFac$[^note-3] and $\PermGroFacRnd_{t+1}\tranShkAll_{t+1}/\mNrm_{t} \leq (\PermGroFac \bar{\permShk} \bar{\tranShkEmp}/\pNotZero )/\mNrm_{t}$ which goes to zero as $\mNrm_{t}$ goes to infinity.
So the integrand converges to $\APFac$ for every realization of the shocks.
For $\mNrm_{t}\geq 1$ it is at most $(\MPCmax/\MPCmin)(\Rfree+\PermGroFac \bar{\permShk} \bar{\tranShkEmp}/\pNotZero)$, a constant, because $\aFunc(\mNrm_{t})\leq\mNrm_{t}$.
By the Dominated Convergence Theorem,

```{math}
:enumerated: false
\lim_{\mNrm_{t} \rightarrow \infty} \Ex_{t}[\cLvl_{t+1}/\cLvl_{t}] = {\APFac},
```

so as cash goes to infinity, consumption growth approaches its value $\APFac$ in the perfect foresight model.
:::

This appendix proves Theorems [3](#thm-target)-[4](#thm-MSSBalExists) and:

:::{prf:lemma}
:label: lemma-orderingPartOne
:enumerator: 4

If $\BalGroFac{\mNrm}$ and $\TargetNrm{\mNrm}$ both exist, then $\BalGroFac{\mNrm} \leq \TargetNrm{\mNrm}$.
:::

:::{prf:proof}

Define $\Phi_{R}(\mNrm)=R\,\aFunc(\mNrm)+1-\mNrm$ with $\aFunc(\mNrm)=\mNrm-\cFunc(\mNrm)$, so Equations [(34)](#eq-balgrostable) and [(33)](#eq-mTargImplicit) read $\Phi_{\RNrmByG}(\BalGroFac{\mNrm})=0$ and $\Phi_{\bar{\RNrmByGRnd}}(\TargetNrm{\mNrm})=0$, where $\bar{\RNrmByGRnd}=\RNrmByG\,\Ex_{t}[\permShk^{-1}]\geq\RNrmByG$ by Jensen ($\Ex_{t}[\permShk]=1$).
Since $\pZero>0$ and $\MPCmax<1$ imply $\aFunc(\mNrm)\geq 0$ for all $\mNrm>0$, $\Phi_{\bar{\RNrmByGRnd}}(\BalGroFac{\mNrm})-\Phi_{\RNrmByG}(\BalGroFac{\mNrm})=(\bar{\RNrmByGRnd}-\RNrmByG)\,\aFunc(\BalGroFac{\mNrm})\geq 0$, so $\Phi_{\bar{\RNrmByGRnd}}(\BalGroFac{\mNrm})\geq 0$.
As $\Phi_{\bar{\RNrmByGRnd}}$ is strictly decreasing with unique root $\TargetNrm{\mNrm}$ (proof of Theorem [3](#thm-target)), this forces $\BalGroFac{\mNrm}\leq\TargetNrm{\mNrm}$.
:::

## Existence of Buffer Stock Target

(subsubsec-AppxIndividTarget)=
### Existence of Individual Buffer Stock Target

:::{prf:proof} **Proof of Theorem [3](#thm-target)**

First, observe that $\Ex_{t}[{\mNrm}_{t+1}/\mNrm_t] = \frac{\Ex_{t}\left((\mNrm_t - \cFunc(\mNrm_t)) \RNrmByGRnd_{t+1} + \tranShkAll_{t+1}\right)}{\mNrm_t}$.
Note that $\cFunc$ is continuous since $\cFunc$ is concave on $\Reals_{++}$ by Lemma [2](#lemma-MPCBoundsConvg).
Thus for any convergent sequence $\left\{\mNrm_t^{j}\right\}_{j=0}^{\infty}$, with $\mNrm_t^{j}\in \Reals_{++}$, $(\mNrm_t^{j} - \cFunc(\mNrm_t^{j})) \RNrmByGRnd_{t+1} + \tranShkAll_{t+1}$ will be bounded above and below.
It follows that, using the Dominated Convergence Theorem, $\Ex_{t}[{\mNrm}_{t+1}/\mNrm_t]$ will be continuous in $\mNrm_t$.

The remainder of the proof proceeds as follows.
To establish Equation [(31)](#eq-mTarget), we will show (i) that there exists a point $\breve{\mNrm}_{t}$ where $\Ex_t [\breve{\mNrm}_{t+1}^{\star}/\breve{\mNrm}_{t}^{\star}] < 1$ and (ii) a point $\grave{\mNrm}$ where $\Ex_t [\grave{\mNrm}_{t+1}/\grave{\mNrm}_{t}] > 1$.
By continuity of $\Ex[{\mNrm}_{t+1}/\mNrm_t]$ in $\mNrm_t$ and the Intermediate Value Theorem, there will exist $\mTrgNrm$ such that $\Ex_t [{\mTrgNrm}_{t+1}/\hat{\mNrm}_{t}] = 1$.
In turn, to establish that $\mTrgNrm$ is a point of stability, Equation [(32)](#eq-stability), we will show that (iii) $\Ex_t [{\mNrm}_{t+1}]-\mNrm_{t}$ is decreasing.

*Part (i).
Existence of $\breve{\mNrm}_{t}$ where $\Ex_t [\breve{\mNrm}_{t+1}/\breve{\mNrm}_t] < 1$.*

To proceed, first suppose [return impatience](#RPFacDefn) holds and take the steps analogous to those leading to Equation [(101)](#eq-xtp1toinfty) in the proof of proof for Proposition [4](#prop-convgGrowth), but dropping the $\PermGroFac_{t+1}$ from the RHS:

```{math}
:label: eq-emgro
:enumerator: 102
\begin{gathered}\begin{aligned}
\lim_{\mNrm_{t} \rightarrow \infty} \Ex_{t}[{\mNrm}_{t+1}/\mNrm_{t}]  & =
\lim_{\mNrm_{t} \rightarrow \infty}
\Ex_{t}\left[\frac{\RNrmByGRnd_{t+1}(\mNrm_{t}-\cFunc(\mNrm_{t}))+{\tranShkAll}_{t+1}}{\mNrm_{t}}\right]
\\  & = \Ex_{t}[(\Rfree/{\PermGroFacRnd}_{t+1})\RPFac]
\\  & = \Ex_{t}[{\APFac}/{\PermGroFacRnd}_{t+1}]
\\  & < 1,
\end{aligned}\end{gathered}
```

where the inequality follows from [strong growth impatience](#GICMod).
By continuity of $\Ex_{t}[{\mNrm}_{t+1}/\mNrm_t]$ in $\mNrm_t$, there exists $\breve{\mNrm}_{t}$ large enough such that $\Ex_t [\breve{\mNrm}_{t+1}/\breve{\mNrm}_t] < 1$.

Next, suppose [return impatience](#RPFacDefn) fails.
The fact that $\lim\limits_{\mNrm_{t} \rightarrow \infty} \frac{\cFunc(\mNrm_{t})}{\mNrm_{t}} = 0$ (Lemma [2](#lemma-MPCBoundsConvg)) means the limit of the RHS of [(102)](#eq-emgro) as $\mNrm_{t} \rightarrow \infty$ is $\bar{\RNrmByGRnd}=\Ex_{t}[\RNrmByGRnd_{t+1}]$.
Equations [(105)](#eq-GICStrRICfailst1)-[(106)](#eq-GICStrRICfailst2) below show that when [strong growth impatience](#GICMod) holds and [return impatience](#RPFacDefn) fails $\bar{\RNrmByGRnd} < 1$.

Thus, we have $\lim\limits_{\mNrm \rightarrow \infty} \Ex[\mNrm_{t+1}/\mNrm_{t}] < 1$ whether the [return impatience](#RPFacDefn) holds or fails.

*Part (ii).
Existence of $\grave{\mNrm}_{t}$ > 1 where $\Ex_t [\grave{\mNrm}_{t+1}/\grave{\mNrm}_t] > 1$.*

Analogous to Equation [(100)](#eq-consGrowth), the ratio of $\Ex_{t}[\mNrm_{t+1}]$ to $\mNrm_{t}$ is unbounded above as $\mNrm_{t} \rightarrow 0$ because $\lim\limits_{\mNrm_{t}\rightarrow 0} \Ex[\mNrm_{t+1}] > 0$.
Thus, if $\Ex_t [{\mNrm}_{t+1}/\mNrm_t]$ is continuous in $\mNrm_t$, and takes on values above and below one at $\grave{\mNrm}_{t}$ and $\breve{\mNrm}_{t}$, by the Intermediate Value Theorem, there must be at least one point at which it is equal to one.

*Part (iii).
$\Ex_t [{\mNrm}_{t+1}] -\mNrm_t$ is strictly decreasing.*

Finally to show $\Ex_t [{\mNrm}_{t+1}] -\mNrm_t$ is strictly decreasing $\mNrm_t$, define $\difFunc(\mNrm_t) \colon = \Ex_t[\mNrm_{t+1}] - \mNrm_t$ and note that:

```{math}
:label: eq-difNrmioEquiv
:enumerated: false
\begin{gathered}\begin{aligned}
\difFunc(\mNrm_t) < 0 &\leftrightarrow \Ex_t[{\mNrm}_{t+1}/\mNrm_t] < 1
\\
\difFunc(\mNrm_t) = 0 &\leftrightarrow \Ex_t[{\mNrm}_{t+1}/\mNrm_t] = 1\\
\difFunc(\mNrm_t) > 0 &\leftrightarrow \Ex_t[{\mNrm}_{t+1}/\mNrm_t] >
1,,
\end{aligned}\end{gathered}
```

so that $\difFunc(\mTrgNrm)=0$.
Our goal is to prove that $\difFunc(\bullet)$ is strictly decreasing on $(0,\infty)$.
Let $\Delta_{\epsilon}$ be the finite forward difference for spacing $\epsilon>0$.
Fixing $\epsilon>0$, we will have:

```{math}
:label: eq-finiteDiff2
:enumerator: 103
\begin{gathered}\begin{aligned}
\Delta_{\epsilon}\difFunc(\mNrm_{t}) & 			= \Ex_{t}\left[\Delta_{\epsilon} \left( {\RNrmByGRnd}(\mNrm_{t}-\cFunc(\mNrm_{t}))+{\tranShkAll}_{t+1} - {\mNrm}_t\right) \right] \\
& =  \bar{\RNrmByGRnd}\left( \epsilon-
\Delta_{\epsilon}\cFunc({\mNrm}_t)\right) - \epsilon = \epsilon\left( \bar{\RNrmByGRnd}\left[1-
\frac{\Delta_{\epsilon}\cFunc({\mNrm}_t)}{\epsilon}\right]- 1\right).
\end{aligned}\end{gathered}
```

Notice that $\frac{\Delta_{\epsilon}\cFunc({\mNrm}_t)}{\epsilon} \leq \frac{\cFunc(\mNrm_{t})}{\mNrm_{t}}<1$ since $\frac{\cFunc(\mNrm_{t})}{\mNrm_{t}}$ is non-increasing in $\mNrm_{t}$ by Claim [8](#claim-rationondec) in Appendix [](#sec-realanalysis), applied to $-\cFunc$.
Consider the case when [return impatience](#RPFacDefn) holds.
Equation [(20)](#eq-MPCminDef) and Lemma [2](#lemma-MPCBoundsConvg) indicate $0 < \MPCmin \leq \frac{\cFunc(\mNrm_{t})}{\mNrm_{t}} < 1$.
Because $\cFunc$ is concave (Lemma [2](#lemma-MPCBoundsConvg)), its chord slopes are non-increasing: for every $x>\mNrm_{t}+\epsilon$, $\frac{\Delta_{\epsilon}\cFunc(\mNrm_{t})}{\epsilon}\geq\frac{\cFunc(x)-\cFunc(\mNrm_{t})}{x-\mNrm_{t}}$. As $x\rightarrow\infty$ the right side tends to $\lim\limits_{x\rightarrow\infty}\cFunc(x)/x=\MPCmin$, so $\frac{\Delta_{\epsilon}\cFunc(\mNrm_{t})}{\epsilon}\geq\MPCmin$.
It follows that:

```{math}
:enumerated: false
\begin{aligned}
\bar{\RNrmByGRnd}\left[1-\frac{\Delta_{\epsilon}\cFunc({\mNrm}_t)}{\epsilon}\right]- 1 & \leq  \bar{\RNrmByGRnd}(1-\underbrace{(1-\RPFac)}_{\MPCmin}) - 1  \\
& = \bar{\RNrmByGRnd}\RPFac - 1 \\
& = \Ex_{t}\left[\frac{\Rfree}{\PermGroFac \permShk_{t+1}}\frac{\APFac}{\Rfree}\right] - 1 \\
& = \underbrace{\Ex_{t}\left[\frac{\APFac}{\PermGroFac \permShk_{t+1}}\right]}_{= \GPFacMod} - 1
\end{aligned}
```

which is negative because the [strong growth impatience](#GICMod) says $\GPFacMod < 1$.
Conversely, when [return impatience](#RPFacDefn) fails, note that $\cFunc$ is non-decreasing, so $\Delta_{\epsilon}\cFunc(\mNrm_{t})/\epsilon\geq0$.
This means $\Delta_{\epsilon}\difFunc(\mNrm_{t})$ from [(103)](#eq-finiteDiff2) is guaranteed to be negative if:

```{math}
:label: eq-RbarBelowOne
:enumerator: 104
\begin{gathered}\begin{aligned}
\bar{\RNrmByGRnd} = \Ex_{t}\left[\frac{\Rfree}{\PermGroFac \permShk_{t+1}}\right] & < 1  .
\end{aligned}\end{gathered}
```

But the combination of the [strong growth impatience](#GICMod) holding and the [return impatience](#RPFacDefn) failing can be written:

```{math}
:label: eq-GICStrRICfailst1
:enumerator: 105
\begin{gathered}\begin{aligned}
\overbrace{\Ex_{t}\left[\frac{\APFac}{\PermGroFac \permShk_{t+1}}\right]}^{\GPFacMod} & < 1 < \overbrace{\frac{\APFac}{\Rfree}}^{{\RPFac}},
\end{aligned}\end{gathered}
```

and multiplying all three elements by $\Rfree/\APFac$ gives:

```{math}
:label: eq-GICStrRICfailst2
:enumerator: 106
\begin{gathered}\begin{aligned}
\Ex_{t}\left[\frac{\Rfree}{\PermGroFac \permShk_{t+1}}\right] & < \Rfree/\APFac < 1,
\end{aligned}\end{gathered}
```

which satisfies our requirement in [(104)](#eq-RbarBelowOne), thus completing the proof.
:::

(subsubsec-AppxPseudoSS)=
### Existence of Pseudo-Steady-State

:::{prf:proof} **Proof of Theorem [4](#thm-MSSBalExists)**

Since by assumption $0 < \Min{\permShk} \leq \permShk_{t+1} \leq \bar{\permShk} < \infty$, our proof in [](#subsubsec-AppxIndividTarget) that demonstrated existence and continuity of $\Ex[\mNrm_{t+1}/\mNrm_{t}]$ implies existence and continuity of $\Ex[\permShk_{t+1}\mNrm_{t+1}/\mNrm_{t}]$.

*Part (i).
Existence of a stable point*

Since by assumption $0 < \Min{\permShk} \leq \permShk_{t+1} \leq \bar{\permShk} < \infty$, our proof in Subsection [](#subsubsec-AppxIndividTarget) that the ratio of $\Ex[\mNrm_{t+1}]$ to $\mNrm_{t}$ is unbounded as $\mNrm_{t} \rightarrow 0$ implies that the ratio $\Ex[\permShk_{t+1}\mNrm_{t+1}]$ to $\mNrm_{t}$ is unbounded as $\mNrm_{t} \rightarrow 0$.
The limit of the expected ratio as $\mNrm_{t}\rightarrow \infty$ is found as follows:

```{math}
:label: eq-emgro2
:enumerated: false
\begin{gathered}\begin{aligned}
\lim_{\mNrm_{t} \rightarrow \infty} \Ex_{t}[\permShk_{t+1}\mNrm_{t+1}/\mNrm_{t}]  & =
\lim_{\mNrm_{t} \rightarrow \infty}
\Ex_{t}\left[\frac{\PermGroFacRnd_{t+1}\left((\Rfree/\PermGroFacRnd_{t+1})\aFunc(\mNrm_{t})+{\tranShkAll}_{t+1}\right)/\PermGroFac}{\mNrm_{t}}\right]
\\   & =   \lim_{\mNrm_{t} \rightarrow \infty} \Ex_{t}\left[
\frac{(\Rfree/\PermGroFac)\aFunc(\mNrm_{t})+\permShk_{t+1}{\tranShkAll}_{t+1}}{\mNrm_{t}}
\right]
\\   & =   \lim_{\mNrm_{t} \rightarrow \infty} \left[
\frac{(\Rfree/\PermGroFac)\aFunc(\mNrm_{t})+1}{\mNrm_{t}}
\right]
\\  & = (\Rfree/\PermGroFac)\min\{1,\RPFac\}
\\  & \leq \GPFacRaw
\\  & < 1,
\end{aligned}\end{gathered}
```

where the fourth line holds because $\aFunc(\mNrm_{t})/\mNrm_{t}\rightarrow1-\MPCmin=\min\{1,\RPFac\}$ (Lemma [2](#lemma-MPCBoundsConvg)).
The limit equals $\GPFacRaw$ when [return impatience](#RPFacDefn) holds, and is at most $\GPFacRaw$ when it fails (then $\Rfree\leq\APFac$); the last line is [growth impatience](#GICRaw).

To conclude Part (i) of the proof, the Intermediate Value Theorem says that if $\Ex[\permShk_{t+1}\mNrm_{t+1}/\mNrm_t]$ is continuous, and takes on values above and below 1, there must be at least one point at which it is equal to one.

*Part (ii).
$\Ex_{t}[\permShk_{t+1}\mNrm_{t+1}] -\mNrm_t$ is monotonically decreasing.*

Define $\difFunc(\mNrm_t) \colon = \Ex_t[\permShk_{t+1}\mNrm_{t+1}] - \mNrm_t$ and note that:

```{math}
:label: eq-difLvlEquiv
:enumerated: false
\begin{gathered}\begin{aligned}
\difFunc(\mNrm_t) < 0 &\leftrightarrow \Ex_t[\permShk_{t+1}\mNrm_{t+1}/\mNrm_{t}] < 1
\\
\difFunc(\mNrm_t) = 0 &\leftrightarrow \Ex_t[\permShk_{t+1}\mNrm_{t+1}/\mNrm_{t}] = 1\\
\difFunc(\mNrm_t) > 0 &\leftrightarrow \Ex_t[\permShk_{t+1}\mNrm_{t+1}/\mNrm_{t}] >
1,
\end{aligned}\end{gathered}
```

so that $\difFunc(\mBalLvl)=0$.
Our goal is to prove that $\difFunc(\bullet)$ is strictly
decreasing on $(0,\infty)$.
Letting $\Delta_{\epsilon}$ be the forward difference operator, we have:

```{math}
:label: eq-finiteDiff
:enumerator: 107
\begin{gathered}\begin{aligned}
\Delta_{\epsilon}\difFunc(\mNrm_{t}) & 			= \Ex\left[
\Delta_{\epsilon} \left(
\frac{\Rfree}{\PermGroFac}(\mNrm_{t}-\cFunc(\mNrm_{t}))+{\permShk}_{t+1}{\tranShkAll}_{t+1} - {\mNrm}_t\right) \right] \\
& = \frac{\Rfree}{\PermGroFac}\left( \epsilon-
\Delta_{\epsilon}\cFunc({\mNrm}_t)\right) - \epsilon = \epsilon\left(  \frac{\Rfree}{\PermGroFac}\left[1-
\frac{\Delta_{\epsilon}\cFunc({\mNrm}_t)}{\epsilon}\right]- 1\right).
\end{aligned}\end{gathered}
```

for any given $\epsilon>0$.
Notice that $\frac{\Delta_{\epsilon}\cFunc({\mNrm}_t)}{\epsilon} \leq \frac{\cFunc(\mNrm_{t})}{\mNrm_{t}}<1$ since $\frac{\cFunc(\mNrm_{t})}{\mNrm_{t}}$ is non-increasing in $\mNrm_{t}$ by Claim [8](#claim-rationondec) in Appendix [](#sec-realanalysis), applied to $-\cFunc$.
Now, we show that $\difFunc(\mNrm)$ is decreasing when [return impatience](#RPFacDefn) holds and when [return impatience](#RPFacDefn) fails.
When [return impatience](#RPFacDefn) holds, Equation [(20)](#eq-MPCminDef) and Lemma [2](#lemma-MPCBoundsConvg) indicate that $\MPCmin >0$ and $0 < \MPCmin \leq \frac{\cFunc(\mNrm_{t})}{\mNrm_{t}} < 1$.
Since $\cFunc$ is concave (Lemma [2](#lemma-MPCBoundsConvg)), $\frac{\Delta_{\epsilon}\cFunc(\mNrm_{t})}{\epsilon}\geq\frac{\cFunc(x)-\cFunc(\mNrm_{t})}{x-\mNrm_{t}}$ for every $x>\mNrm_{t}+\epsilon$, and the right side tends to $\lim\limits_{x\rightarrow\infty}\cFunc(x)/x=\MPCmin$ as $x\rightarrow\infty$; so $\frac{\Delta_{\epsilon}\cFunc(\mNrm_{t})}{\epsilon}\geq\MPCmin$.
It follows that:

```{math}
:enumerated: false
\begin{aligned}
\frac{\Rfree}{\PermGroFac}\left[1-\frac{\Delta_{\epsilon}\cFunc({\mNrm}_t)}{\epsilon}\right] - 1 & \leq   \frac{\Rfree}{\PermGroFac}(1-\underbrace{(1-\RPFac)}_{\MPCmin}) - 1  \\
& = (\Rfree/\PermGroFac)\RPFac - 1,
\end{aligned}
```

which is negative because [growth impatience](#GICRaw) says $\GPFacRaw < 1$.
Conversely, when [return impatience](#RPFacDefn) fails, note that $\cFunc$ is non-decreasing, so $\Delta_{\epsilon}\cFunc(\mNrm_{t})/\epsilon\geq0$.
In turn, this means $\Delta_{\epsilon}\difFunc(\mNrm_{t})$ from [(107)](#eq-finiteDiff) is guaranteed to be negative if:

```{math}
:label: eq-FHWCFailsTargetStable
:enumerator: 108
\begin{gathered}\begin{aligned}
(\Rfree/\PermGroFac) & < 1  .
\end{aligned}\end{gathered}
```

But we showed in Section [](#sec-discussConvergence), Equation [(53)](#eq-RICimplies), that the only circumstances under which the problem has a non-degenerate solution while [return impatience](#RPFacDefn) fails were ones where the [finite limiting human wealth](#eq-FHWC2) also fails.
Thus, $(\Rfree/\PermGroFac) < 1$.
Finally, since $\mLvl_{t+1}=\mNrm_{t+1}\permLvl_{t}\PermGroFac\permShk_{t+1}$ and $\mLvl_{t}=\mNrm_{t}\permLvl_{t}$,

```{math}
:enumerated: false
\Ex_{t}[\mLvl_{t+1}]/\mLvl_{t} = \PermGroFac\,\Ex_{t}[\permShk_{t+1}\mNrm_{t+1}/\mNrm_{t}].
```

Combined with strict monotonicity of $\difFunc$ and $\difFunc(\mBalLvl)=0$, $\mNrm_t\lessgtr\mBalLvl$ gives $\Ex_{t}[\permShk_{t+1}\mNrm_{t+1}/\mNrm_{t}]\gtrless1$, hence [(36)](#eq-stabilityStE).
This completes the proof.
:::

(ApndxBalancedGrowthcNrmAndCov)=
# Appendix for ‘Aggregate Invariant Relationships’

(sec-AppxHarmImpGIC)=
## Growth Impatience Implies Harmenberg Impatience

We show here that [growth impatience](#GICRaw) implies the condition imposed by {cite:t}`harmenbergInvariant` to guarantee
the existence of a permanent income weighted distribution of normalized market resources.
Letting $f$ denote the density of the permanent income shock $\permShk$, the impatience condition imposed by {cite:t}`harmenbergInvariant` is

```{math}
:label: eq-HarmImp
:enumerator: 109
\log \left( \APFac \right) < \int \log(\PermGroFac\permShk) \permShk f(\permShk)\,d\permShk .
```

:::{admonition} Claim 7
:label: claim-gicimpliesharmimp
:class: claim

If [growth impatience](#GICRaw) holds, then [(109)](#eq-HarmImp) holds.
:::

:::{prf:proof}

Since $\permShk\mapsto \log(\PermGroFac\permShk) \permShk$ is convex, Jensen’s inequality implies

```{math}
:label: eq-Jensen
:enumerator: 110
\int \log(\PermGroFac\permShk) \permShk f(\permShk)\,d\permShk \geq \log(\PermGroFac\mathbb{E}\permShk) \mathbb{E}\permShk = \log(\PermGroFac)
```

Since [growth impatience](#GICRaw) implies $\PermGroFac > \APFac$ and $\log$ is strictly monotone increasing, the result follows.
:::

:::{prf:remark}
:enumerator: 6

[Growth impatience](#GICRaw) is not a sharp threshold for [(109)](#eq-HarmImp): subtracting $\log\PermGroFac = \log(\PermGroFac\,\Ex[\permShk])$ and using $\Ex[\permShk]=1$, [(109)](#eq-HarmImp) is equivalent to

```{math}
:enumerated: false
\log \GPFacRaw < \Ex[\permShk\log\permShk] = D_{\mathrm{KL}}(\permShk f \,\Vert\, f) \geq 0 ,
```

the Kullback–Leibler divergence between the permanent-income-weighted density $\permShk f$ and $f$. Since this divergence is nonnegative (strictly positive whenever $\permShk$ is nondegenerate), [growth impatience](#GICRaw) ($\log\GPFacRaw<0$) is sufficient but stronger than necessary; permanent-income risk relaxes the requirement.
:::

(sec-ApndxBalancedGrowthcNrmAndCov)=
## Apparent Balanced Growth in $\avg{\cNrm}$ and $\cov(\cNrm,\permLvl)$

Section [](#subsec-Covariances) demonstrates some propositions under the assumption that, when an economy satisfies the [GIC](#GICRaw), there will be constant growth factors $\GroFac_{\avg{\cNrm}}$ and $\GroFac_{\cov}$ respectively for $\avg{\cNrm}$ (the average value of the consumption ratio) and $\cov(\cNrm,\permLvl)$. In the case of a Szeidl-invariant economy, the main text shows that these are $\GroFac_{\avg{\cNrm}}=1$ and $\GroFac_{\cov}=\PermGroFac$. If the economy is Harmenberg- but not Szeidl-invariant, no proof is offered that these growth factors will be constant.

## $\log \cNrm$ and $\log \cov(\cNrm,\permLvl)$ Grow Linearly

Figures [9](#fig-logcNrm) and [10](#fig-logcov) plot the results of simulations of an economy that satisfies Harmenberg- but not Szeidl-invariance with a population of 4 million agents over the last 1000 periods (of a 2000 period simulation).[^for-an-exposition] The first figure shows that $\log \avg{\cNrm}$ increases apparently linearly. The second figure shows that $\log (-\cov(\cNrm,\permLvl))$ also increases apparently linearly. (These results are produced by the notebook [`ApndxBalancedGrowthcNrmAndCov.ipynb`](https://github.com/econ-ark/BufferStockTheory/blob/master/Code/Python/ApndxBalancedGrowthcNrmAndCov.ipynb)).

```{figure} Figures/logcNrm.svg
:label: fig-logcNrm
:enumerator: 9
:width: 90%

Appendix: $\log ~\mathfrak{c}$ Appears to Grow Linearly
```

```{figure} Figures/logcov.svg
:label: fig-logcov
:enumerator: 10
:width: 90%

Appendix: $\log ~(-\cov(\cNrm,\permLvl))$ Appears to Grow Linearly
```

(see [(2)](#eq-DBCparts))

(sec-ApndxLiqConstr)=
# Appendix for ‘Consumer Patience and Limiting Consumption’

In this appendix, we use the following acronyms to refer to the consumer patience conditions identified in Section [](#subsec-GICTheorySetup) using the acronyms from Table [3](#table-Comparison).

(uInvEuPermShkDefn)=
We briefly interpret [FVAC](#ass-FVAC) before turning to how all the conditions relate under uncertainty. Analogously to [(111)](#eq-ValuePFAnalyticalAutarky), the value for a consumer who spent exactly their permanent income every period would reflect the product of the expectation of the (independent) future shocks to permanent income:

```{math}
:enumerated: false
\begin{aligned}
& = \uFunc(\permLvl_{t})\left(\frac{1-{(\DiscFac \PermGroFac^{1-\CRRA}\Ex[\permShk^{1-\CRRA}])}^{T-t+1}}{1-\DiscFac \PermGroFac^{1-\CRRA} \Ex[\permShk^{1-\CRRA}]}\right),
\end{aligned}
```

The function $\vFuncLvl_{t}$ will be finite as $T$ approaches $\infty$ if the [FVAC](#ass-FVAC) holds.
In the case without uncertainty, Because $\uFunc(xy) = x^{1-\CRRA}\uFunc(y)$, the value the consumer would achieve is:

```{math}
:label: eq-ValuePFAnalyticalAutarky
:enumerator: 111
\begin{gathered}\begin{aligned}
\vFuncLvl_{t}^{\text{autarky}}  & = \uFunc(\permLvl_{t})+\DiscFac \uFunc(\permLvl_{t}\PermGroFac)+\DiscFac^{2} \uFunc(\permLvl_{t} \PermGroFac^{2})+\ldots
\\  & = \uFunc(\permLvl_{t})\left(\frac{1-{(\DiscFac \PermGroFac^{1-\CRRA})}^{T-t+1}}{1-\DiscFac \PermGroFac^{1-\CRRA}}\right)
\end{aligned}\end{gathered}
```

which (for $\PermGroFac>0$) asymptotes to a finite number as $n$, with $n=T-t$, approaches $+\infty$.

(subsec-ApndxUCPF)=
## Perfect Foresight Unconstrained Solution

The first result relates to the perfect foresight case without liquidity constraints.

:::{prf:proof} **Proof of Proposition [1](#prop-pfUCFHWC)**

Consider a sequence of consumption $\{\cLvl_{s}\}_{s=t}^{T}$ and a sequence of income $\{\permLvl_{s}\}_{s=t}^{T}$ and let $\mathrm{PDV}_{t}^{T}(\cLvl)$ and $\mathrm{PDV}_{t}^{T}(\permLvl)$ denote the present discounted value of the consumption sequence and permanent income sequence respectively.
The dynamic budget constraint, strictly positive marginal utility, and the can’t-die-in-debt condition, Equation [(1)](#eq-NoDebtAtDeath), imply an exactly-holding intertemporal budget constraint (IBC):

```{math}
:label: eq-IBCFinite
:enumerator: 112
\begin{gathered}\begin{aligned}
\mathrm{PDV}_{t}^{T}(\cLvl)  & = \overbrace{\mLvl_{t}-\permLvl_{t}}^{\bLvl_{t}}+\overbrace{\mathrm{PDV}_{t}^{T}(\permLvl)}^{\hLvl_{t}},
\end{aligned}\end{gathered}
```

(PFRNrmByGRndDefn)=
where $\bLvl$ is beginning-of-period ‘market’ balances; with $\RNrmByG \colon = \Rfree/\PermGroFac$ ‘human wealth’ can be written as:

```{math}
:label: eq-HDefAppx
:enumerated: false
\begin{gathered}\begin{aligned}
\hLvl_{t}  & = \permLvl_{t}+\RNrmByG^{-1} \permLvl_{t} + \RNrmByG^{-2} \permLvl_{t} + \cdots + \RNrmByG^{t-T} \permLvl_{t}
\\  & = \underbrace{\left(\frac{1-\RNrmByG^{-(T-t+1)}}{1-\RNrmByG^{-1}}\right)}_{\equiv \hNrm_{t}}\permLvl_{t} .
\end{aligned}\end{gathered}
```

Let $\hNrm$ denote the limiting value of normalized human wealth as the planning horizon recedes, we have $\hNrm \colon = \lim\limits_{n \rightarrow \infty} \hNrm_{T-n}$.

Next, since consumption is growing by $\APFac$ but discounted by $\Rfree$:

```{math}
:enumerated: false
\begin{aligned}
\mathrm{PDV}_{t}^{T}(\cLvl)  & = \left(\frac{1-\RPFac^{T-t+1}}{1-\RPFac}\right)\cLvl_{t}
\end{aligned}
```

from which the IBC [(112)](#eq-IBCFinite) implies

```{math}
:label: eq-WDef
:enumerator: 113
\begin{gathered}\begin{aligned}
\cLvl_{t}  & = \overbrace{\left(\frac{1-\RPFac}{1-\RPFac^{T-t+1}}\right)}^{\equiv \MPCmin_{t}}
(\bLvl_{t}+\hLvl_{t})
\end{aligned}\end{gathered}
```

defining a normalized finite-horizon perfect foresight consumption function:

```{math}
:enumerated: false
\begin{aligned}
\bar{\cFunc}_{T-n}(\mNrm_{T-n})  & = (\overbrace{\mNrm_{T-n}-1}^{
\equiv\bNrm_{T-n}}+\hNrm_{T-n})\MPCmin_{T-n}
\end{aligned}
```

where $\MPCmin_{t}$ is the marginal propensity to consume (MPC).
(The overbar signifies that $\bar{\cFunc}$ will be an upper bound as we modify the problem to incorporate constraints and uncertainty; analogously, $\MPCmin$ is the MPC’s lower bound).

The horizon-exponentiated term in the denominator of [(113)](#eq-WDef) is why, for $\underline{\MPC}$ to be strictly positive as $n$ goes to infinity, we must impose the [RIC](#RPFacDefn).
The [RIC](#RPFacDefn) thus implies that the consumer cannot be so pathologically patient as to wish, in the limit as the horizon approaches infinity, to spend nothing today out of an increase in current wealth (the [RIC](#RPFacDefn) rules out the degenerate limiting solution $\bar{\cFunc}(\mNrm)=0$).

(PF-Unconstrained-Solution)=
Given that the [RIC](#RPFacDefn) holds, and (as before) defining limiting objects by the absence of a time subscript, the limiting upper bound consumption function will be

```{math}
:label: eq-cFuncPFUncAppx
:enumerator: 114
\begin{gathered}\begin{aligned}
\bar{\cFunc}(\mNrm)  & = (\mNrm+\hNrm-1)\MPCmin,
\end{aligned}\end{gathered}
```

and so in order to rule out the degenerate limiting solution $\bar{\cFunc}(\mNrm) = \infty$ we need $\hNrm$ to be finite; that is, we must impose the Finite Human Wealth Condition ([FHWC](#eq-FHWC2)), Assumption [(I.3)](#ass-FHWC).

It remains to treat the case in which both conditions fail. If $\RPFac\geq1$ and $\RNrmByG^{-1}\geq1$, then $\MPCmin_{T-n}\to0$ while $\hNrm_{T-n}\to\infty$, and $\cFunc_{T-n}(\mNrm)=\MPCmin_{T-n}(\mNrm-1+\hNrm_{T-n})$ either fails to converge in $\Reals_{++}$ or (on the locus $\APFac=\PermGroFac$, where $\MPCmin_{T-n}\hNrm_{T-n}\equiv1$) limits to the constant $\bar{\cFunc}\equiv1$; in the latter case $\vFunc_{T-n}(\mNrm)=\uFunc(\cFunc_{T-n}(\mNrm))/\MPCmin_{T-n}\to-\infty$ since $\uFunc<0$ and $\MPCmin_{T-n}^{-1}=\sum_{k=0}^{n}\RPFac^{k}\to\infty$. Either way [non-degeneracy](#def-nondegeneracy) fails. Conversely, under [RIC](#RPFacDefn) and [FHWC](#eq-FHWC2) the value clause holds: $\vFunc_{T-n}(\mNrm)\to\uFunc(\bar{\cFunc}(\mNrm))/(1-\RPFac)\in\Reals$.
:::

## Perfect Foresight Liquidity Constrained Solutions

Under perfect foresight in the presence of a liquidity constraint requiring $\bNrm \geq 0$, this appendix taxonomizes the varieties of the limiting consumption function $\cnstr{\cFunc}(\mNrm)$ that arise under various parametric conditions.

```{table} Appendix: Perfect Foresight Liquidity Constrained Taxonomy
:label: table-LiqConstrScenarios
:enumerator: 5

| For constrained $\cnstr{c}$ and unconstrained $\bar{\cFunc}$ consumption functions |  |  |  |  |
|---|---|---|---|---|
| Main Condition |  |  |  |  |
| Subcondition | Math |  |  | Outcome, Comments or Results |
| $\cncl{\GICRaw}$ | $\phantom{\APFac/\Rfree}$ | $\phantom{~<~}1 {~<~}$ | ${\APFac/\PermGroFac}$ | Constraint never binds for $\mNrm \geq 1$ |
| and [RIC](#RPFacDefn) | ${\APFac/\Rfree}$ | ${~<~}1\phantom{~<~}$ | $\phantom{\APFac/\PermGroFac}$ | [FHWC](#eq-FHWC2) holds ($\Rfree > \PermGroFac$); |
|  |  |  | $\phantom{\APFac/\PermGroFac}$ | $\cnstr{\cFunc}(\mNrm) = \bar{\cFunc}(\mNrm)$ for $\mNrm \geq 1$ |
| and $\cncl{\RIC}$ | $\phantom{\APFac/\Rfree}$ | $\phantom{~<~}1 {~<~}$ | ${\APFac/\Rfree}$ | $\cnstr{\cFunc}(\mNrm)$ is degenerate: $\cnstr{\cFunc}(\mNrm)=0$ |
| [GIC](#GICRaw) | ${\APFac/\PermGroFac}$ | ${~<~}1\phantom{~<~}$ | $\phantom{\APFac/\Rfree}$ | Constraint binds in finite time $\forall~\mNrm$ |
| and [RIC](#RPFacDefn) | ${\APFac/\Rfree}$ | ${~<~}1\phantom{~<~}$ | $\phantom{\APFac/\PermGroFac}$ | [FHWC](#eq-FHWC2) may or may not hold |
|  |  |  |  | $\lim_{m \uparrow \infty}\bar{\cFunc}(\mNrm) - \cnstr{\cFunc}(\mNrm) = 0$ |
|  |  |  |  | $\lim_{m \uparrow \infty}\cnstr{\MPCFunc}(\mNrm) = \MPCmin$ |
| and $\cncl{\RIC}$ |  | $\phantom{~<~}1 ~<~$ | $\APFac/\Rfree$ | $\cncl{\FHWC}$ |
|  |  |  |  | $\lim_{\mNrm \uparrow \infty} \cnstr{\MPCFunc}(\mNrm) = 0$ |
```

Conditions are applied from left to right; for example, the second row indicates conclusions in the case where $\cncl{\GICRaw}$ and [RIC](#RPFacDefn) both hold, while the third row indicates that when the [GIC](#GICRaw) and the [RIC](#RPFacDefn) both fail, the consumption function is degenerate; the next row indicates that whenever the [GIC](#GICRaw) holds, the constraint will bind in finite time.

Results are summarized in table [5](#table-LiqConstrScenarios).

### If GIC Fails

A consumer is ‘growth patient’ if the perfect foresight growth
impatience condition fails ($\cncl{\GICRaw}$, $1 < \APFac/\PermGroFac$).
Under
$\cncl{\GICRaw}$ the constraint does not bind at the lowest feasible value of $\mNrm_{t}=1$ because
$1 < {(\Rfree\DiscFacRaw)}^{1/\CRRA}/\PermGroFac$ implies that spending
everything today (setting $\cNrm_{t}=\mNrm_{t}=1$) produces lower
marginal utility than is obtainable by reallocating a marginal unit of
resources to the next period at return $\Rfree$:[^the-point-at]

```{math}
:label: eq-EulerGICRawFailsEnd
:enumerator: 115
\begin{gathered}\begin{aligned}
1  & < {(\Rfree \DiscFacRaw)}^{1/\CRRA}\PermGroFac^{-1}
\\ 1  & < \Rfree \DiscFacRaw \PermGroFac^{-\CRRA}
\\  \uFunc^{\prime}(1)  & < \Rfree \DiscFacRaw \uFunc^{\prime}(\PermGroFac)   .
\end{aligned}\end{gathered}
```

Similar logic shows that under these circumstances the constraint will never bind at $\mNrm=1$ for a constrained consumer with a finite horizon of $n$ periods, so for $\mNrm \geq 1$ such a consumer’s consumption function will be the same as for the unconstrained case examined in the main text.

(cnclGICRawcnclRICFHWC)=
*[RIC](#RPFacDefn) fails, [FHWC](#eq-FHWC2) holds.* If the [RIC](#RPFacDefn) fails ($1 < \RPFac$) while the finite human wealth condition
holds, the limiting value of this consumption function as $n \rightarrow \infty$ is the degenerate function

```{math}
:enumerator: 116
\begin{gathered}\begin{aligned}
\cnstr{\cFunc}_{T-n}(\mNrm)  & = 0 (\bNrm_{t}+\hNrm).
\end{aligned}\end{gathered}
```

(that is, consumption is zero for any level of human or nonhuman wealth).

(cnclGICRawcnclRICcnclFHWC)=
*[RIC](#RPFacDefn) fails, [FHWC](#eq-FHWC2) fails*.
$\cncl{\FHWC}$ implies that human wealth limits to $\hNrm = \infty$, but the MPC falls faster than human wealth grows ($\APFac>\PermGroFac$, so the return patience factor exceeds $\PermGroFac/\Rfree$), and the consumption function limits to
$\cnstr{\cFunc}_{T-n}(\mNrm) = 0$.[^the-knife-edge]

Thus, the requirement that the consumption function be nondegenerate
implies that for a consumer satisfying $\cncl{\GICRaw}$ we must impose
the [RIC](#RPFacDefn) (and the [FHWC](#eq-FHWC2) can be shown to be a consequence of $\cncl{\GICRaw}$ and [RIC](#RPFacDefn)).
In
this case, the consumer’s optimal behavior is easy to describe.
We
can calculate the point at which the unconstrained consumer would
choose $\cNrm = \mNrm$ from Equation [(19)](#eq-cFuncPFUnc):

```{math}
:enumerator: 117
\begin{gathered}\begin{aligned}
\mNrm_{\#}  & = (\mNrm_{\#}-1+\hNrm)\MPCmin
\\ \mNrm_{\#}(1-\MPCmin)  & = (\hNrm - 1)\MPCmin
\\ \mNrm_{\#}  & = (\hNrm - 1)\left(\frac{\MPCmin}{1-\MPCmin}\right)
\end{aligned}\end{gathered}
```

which (under these assumptions) satisfies $0 < \mNrm_{\#} < 1$.[^note-that-is]
For
$\mNrm < \mNrm_{\#}$ the unconstrained consumer would choose to
consume more than $\mNrm$; for such $\mNrm$, the constrained consumer
is obliged to choose $\cnstr{\cFunc}(\mNrm) = \mNrm$.[^as-an-illustration]
For
any $\mNrm > \mNrm_{\#}$ the constraint will never bind and the
consumer will choose to spend the same amount as the unconstrained
consumer, $\bar{\cFunc}(\mNrm)$.

({cite:t}`StachurskiToda2019JET` obtain a similar lower bound on consumption and use it to study the tail behavior of the wealth distribution.)

### If GIC Holds

Imposition of the [GIC](#GICRaw) reverses the inequality in [(115)](#eq-EulerGICRawFailsEnd), and thus reverses the conclusion: A consumer who starts with $\mNrm_{t}=1$ will desire to consume more than 1.
Such a consumer will be constrained, not only in period $t$, but perpetually thereafter.

Now define $\bNrm_{\#}^{n}$ as the $\bNrm_{t}$ such that an unconstrained consumer holding $\bNrm_{t}=\bNrm_{\#}^{n}$ would behave so as to arrive in period $t+n$ with $\bNrm_{t+n}=0$ (with $\bNrm_{\#}^{0}$ trivially equal to 0); for example, a consumer with $\bNrm_{t-1}=\bNrm_{\#}^{1}$ was on the ‘cusp’ of being constrained in period $t-1$: Had $b_{t-1}$ been infinitesimally smaller, the constraint would have been binding (because the consumer would have desired, but been unable, to enter period $t$ with negative, not zero, $b$).
Given
the [GIC](#GICRaw), the constraint certainly binds in period $t$ (and thereafter) with resources of $\mNrm_{t}=\mNrm_{\#}^{0}=1+\bNrm_{\#}^{0}=1$: The consumer cannot spend more (because constrained), and will not choose to spend less (because impatient), than $c_{t}=\cNrm_{\#}^{0}=1$.

We can construct the entire ‘prehistory’ of this consumer leading up to $t$ as follows.
Maintaining the assumption that the constraint has never bound in the past,
$\cNrm$ must have been growing according to $\GPFacRaw$, so consumption $n$ periods in the past must have been

```{math}
:label: eq-cPreHist
:enumerator: 118
\begin{gathered}\begin{aligned}
\cNrm_{\#}^{n}  & = \GPFacRaw^{-n} \cNrm_{t} = \GPFacRaw^{-n}.
\end{aligned}\end{gathered}
```

The PDV of consumption from $t-n$ until $t$ can thus be computed as

```{math}
:label: PDVc
:enumerator: 119
\begin{gathered}\begin{aligned}
\mathbb{C}_{t-n}^{t}  & = \cNrm_{t-n}(1+\APFac/\Rfree+ \cdots + {(\APFac/\Rfree)}^{n})
\\  & = \cNrm_{\#}^{n}(1+\RPFac+ \cdots + \RPFac^{n})
\\  & = \GPFacRaw^{-n}\left(\frac{1-\RPFac^{n+1}}{1-\RPFac}\right)
\\  & = \left(\frac{\GPFacRaw^{-n}-\RPFac}{1-\RPFac}\right)
\end{aligned}\end{gathered}
```

and note that the consumer’s human wealth between $t-n$ and $t$ (the relevant
time horizon, because from $t$ onward the consumer will be constrained
and unable to access post-$t$ income) is

```{math}
:enumerator: 120
\begin{gathered}\begin{aligned}
\hNrm_{\#}^{n}  & = 1+ \cdots +\RNrmByG^{-n}
\end{aligned}\end{gathered}
```

while the intertemporal budget constraint says

```{math}
:enumerated: false
\begin{aligned}
\mathbb{C}_{t-n}^{t}  & = \bNrm_{\#}^{n}+\hNrm_{\#}^{n}
\end{aligned}
```

from which we can solve for the $\bNrm_{\#}^{n}$ such that
the consumer with $\bNrm_{t-n} = \bNrm_{\#}^{n}$ would
unconstrainedly plan (in period $t-n$) to arrive in period $t$ with
$\bNrm_{t}=0$:

```{math}
:label: eq-bPound
:enumerator: 121
\begin{gathered}\begin{aligned}
\bNrm_{\#}^{n} & =  \mathbb{C}_{t-n}^{t} - \overbrace{\left(\frac{1-\RNrmByG^{-(n+1)}}{1-\RNrmByG^{-1}}\right)}^{\hNrm_{\#}^{n}} .
\end{aligned}\end{gathered}
```

Defining $\mNrm_{\#}^{n}=\bNrm_{\#}^{n}+1$, consider the function
$\cnstr{\cFunc}(\mNrm)$ defined by linearly connecting the points
$\{\mNrm_{\#}^{n},\cNrm_{\#}^{n}\}$ for integer values of $n \geq 0$
(and setting $\cnstr{\cFunc}(\mNrm)=\mNrm$ for $\mNrm<1$).
This
function will return, for any value of $\mNrm$, the optimal value of
$\cNrm$ for a liquidity constrained consumer with an infinite horizon.
The function is piecewise linear with ‘kink points’ where the slope
discretely changes; for infinitesimal $\epsilon$ the MPC of a
consumer with assets $\mNrm=\mNrm_{\#}^{n}-\epsilon$ is discretely
higher than for a consumer with assets $\mNrm=\mNrm_{\#}^{n}+\epsilon$
because the latter consumer will spread a marginal dollar over more
periods before exhausting it.

In order for a unique consumption function to be defined by this sequence [(121)](#eq-bPound) for the entire domain of positive real values of $b$, we need $\bNrm_{\#}^{n}$ to become arbitrarily large with $n$.
That is, we need

```{math}
:label: eq-bToInfty
:enumerator: 122
\begin{gathered}\begin{aligned}
\lim_{n \rightarrow \infty} \bNrm_{\#}^{n} = \infty.
\end{aligned}\end{gathered}
```

#### If FHWC Holds

The [FHWC](#eq-FHWC2) requires $\RNrmByG^{-1} < 1$, in which case the second term in [(121)](#eq-bPound) limits to a constant as $n \rightarrow \infty$, and [(122)](#eq-bToInfty) reduces to a requirement that

```{math}
:enumerated: false
\begin{aligned}
\lim_{n \rightarrow \infty} \left(\frac{\GPFacRaw^{-n}-{(\RPFac/\GPFacRaw)}^{n}\RPFac}{1-\RPFac}\right)  & = \infty
\\  \lim_{n \rightarrow \infty} \left(\frac{\GPFacRaw^{-n}-\RNrmByG^{-n}\RPFac}{1-\RPFac}\right)  & = \infty
\\  \lim_{n \rightarrow \infty} \left(\frac{\GPFacRaw^{-n}}{1-\RPFac}\right)  & = \infty.
\end{aligned}
```

Given the [GIC](#GICRaw) $\GPFacRaw^{-1}>1$, this will hold iff the [RIC](#RPFacDefn) holds, $\RPFac < 1$.
But given that the [FHWC](#eq-FHWC2) $\Rfree > \PermGroFac$ holds, the [GIC](#GICRaw) is stronger (harder to satisfy) than the [RIC](#RPFacDefn); thus, the [FHWC](#eq-FHWC2) and the [GIC](#GICRaw) together imply the [RIC](#RPFacDefn), and so a well-defined solution exists.
Furthermore, in the limit as $n$ approaches infinity, the difference between the limiting constrained consumption function and the unconstrained consumption function becomes vanishingly small, because the date at which the constraint binds becomes arbitrarily distant, so the effect of that constraint on current behavior shrinks to nothing.
That is,

```{math}
:enumerator: 123
\begin{gathered}\begin{aligned}
\lim_{m \rightarrow \infty}\cnstr{\cFunc}(m) - \bar{\cFunc}(m) = 0.
\end{aligned}\end{gathered}
```

#### If FHWC Fails

If the [FHWC](#eq-FHWC2) fails, matters are a bit more complex.

Given failure of [FHWC](#eq-FHWC2), [(122)](#eq-bToInfty) requires

```{math}
:label: eq-FHWCfails
:enumerator: 124
\begin{gathered}\begin{aligned}
\lim_{n \rightarrow \infty} \left(\frac{\RNrmByG^{-n}\RPFac-\GPFacRaw^{-n}}{\RPFac-1}\right) + \left(\frac{1-\RNrmByG^{-(n+1)}}{\RNrmByG^{-1}-1}\right)  & = \infty
\\   \lim_{n \rightarrow \infty} \left(\frac{\RPFac}{\RPFac-1}-\frac{\RNrmByG^{-1}}{\RNrmByG^{-1}-1}\right)\RNrmByG^{-n}-\left(\frac{\GPFacRaw^{-n}}{\RPFac-1}\right)  & = \infty
\end{aligned}\end{gathered}
```

(PFGICHoldsFHWCFailsRICFailsDiscuss)=
**If [RIC](#RPFacDefn) Holds**.
When the [RIC](#RPFacDefn) holds, rearranging [(124)](#eq-FHWCfails) gives

```{math}
:enumerated: false
\begin{aligned}
\lim_{n \rightarrow \infty} \left(\frac{\GPFacRaw^{-n}}{1-\RPFac}\right)-\RNrmByG^{-n}\left(\frac{\RPFac}{1-\RPFac}+\frac{\RNrmByG^{-1}}{\RNrmByG^{-1}-1}\right)  & = \infty
\end{aligned}
```

and for this to be true we need

```{math}
:enumerated: false
\begin{aligned}
\GPFacRaw^{-1}  & > \RNrmByG^{-1}
\\ \PermGroFac/\APFac  & > \PermGroFac/\Rfree
\\ 1  & > \APFac/\Rfree
\end{aligned}
```

which is merely the [RIC](#RPFacDefn) again.
So the problem has a solution if the [RIC](#RPFacDefn) holds.
Indeed,
we can even calculate the limiting MPC from

```{math}
:label: eq-MPCConstrLim
:enumerator: 125
\begin{gathered}\begin{aligned}
\lim_{n \rightarrow \infty} \MPC^{n}_{\#}  & = \lim_{n \rightarrow \infty} \left(\frac{\cNrm_{\#}^{n}}{\bNrm_{\#}^{n}}\right)
\end{aligned}\end{gathered}
```

which with a bit of algebra[^calculate-the-limit] can be shown to asymptote to the MPC in the perfect foresight model:[^for-an-example]

```{math}
:enumerator: 127
\begin{gathered}\begin{aligned}
\lim_{m \rightarrow \infty} \cnstr{\pmb{\MPC}}(\mNrm)  & = 1-\RPFac.
\end{aligned}\end{gathered}
```

**If [RIC](#RPFacDefn) Fails**.
Consider now the $\cncl{\RIC}$ case, $\RPFac > 1$.
(At the boundary $\RPFac=1$ the geometric sum in [(119)](#PDVc) equals $n+1$, so [(119)](#PDVc) becomes $\GPFacRaw^{-n}(n+1)$; growth impatience then gives $\PermGroFac>\APFac=\Rfree$, so $\bNrm_{\#}^{n}$ grows like $n(\PermGroFac/\Rfree)^{n}$, [(122)](#eq-bToInfty) still holds, and the consumption function is non-degenerate, as in the case $\RPFac>1$.)
We can rearrange [(124)](#eq-FHWCfails) as

```{math}
:enumerator: 128
\begin{aligned}
\lim_{n \rightarrow \infty} \left(\frac{\RPFac(\RNrmByG^{-1}-1)}{(\RNrmByG^{-1}-1)(\RPFac-1)}-\frac{\RNrmByG^{-1}(\RPFac-1)}{(\RNrmByG^{-1}-1)(\RPFac-1)}\right)\RNrmByG^{-n}-\left(\frac{\GPFacRaw^{-n}}{\RPFac-1}\right)  & = \infty.
\end{aligned}
```

which makes clear that with $\cncl{\FHWC} \Rightarrow \RNrmByG^{-1} > 1$ and $\cncl{\RIC} \Rightarrow \RPFac > 1$ the numerators and denominators of both terms multiplying $\RNrmByG^{-n}$ can be seen transparently to be positive.
So, the terms multiplying
$\RNrmByG^{-n}$ in [(124)](#eq-FHWCfails) will be positive if

```{math}
:enumerated: false
\begin{aligned}
\RPFac \RNrmByG^{-1} - \RPFac  &>  \RNrmByG^{-1}\RPFac-\RNrmByG^{-1}
\\ \RNrmByG^{-1}  &>  \RPFac
\\ \PermGroFac  &>  \APFac
\end{aligned}
```

which is merely the [GIC](#GICRaw) which we are maintaining.
So the first term’s limit is $+\infty$.
The
combined limit will be $+\infty$ if the term involving $\RNrmByG^{-n}$
goes to $+\infty$ faster than the term involving $-\GPFacRaw^{-n}$ goes to
$-\infty$; that is, if

```{math}
:enumerated: false
\begin{aligned}
\RNrmByG^{-1}  &>  \GPFacRaw^{-1}
\\ \PermGroFac/\Rfree  &>  \PermGroFac/\APFac
\\ \APFac/\Rfree  &>  1
\end{aligned}
```

which merely confirms the starting assumption that the [RIC](#RPFacDefn) fails.

What is happening here is that the $\cNrm_{\#}^{n}$ term is increasing backward in time at rate dominated in the limit by $\PermGroFac/\APFac$ while the $\bNrm_{\#}$ term is increasing at a rate dominated by $\PermGroFac/\Rfree$ term and

```{math}
:enumerator: 129
\begin{aligned}
\PermGroFac/\Rfree &>  \PermGroFac/\APFac
\end{aligned}
```

because $\cncl{\RIC} \Rightarrow \APFac > \Rfree$.

Consequently, while $\lim_{n \rightarrow \infty} \bNrm_{\#}^{n} = \infty$, the limit of the *ratio* $\cNrm_{\#}^{n}/\bNrm_{\#}^{n}$ in [(125)](#eq-MPCConstrLim) is zero.
Thus, surprisingly, the problem has a well defined solution with
infinite human wealth if the [RIC](#RPFacDefn) fails.
It remains true that $\cncl{\RIC}$
implies a limiting MPC of zero,

```{math}
:enumerator: 130
\begin{gathered}\begin{aligned}
\lim_{\mNrm \rightarrow \infty} \cnstr{\pmb{\MPC}}(\mNrm)   & = 0,
\end{aligned}\end{gathered}
```

but that limit is approached gradually, starting from a positive value, and consequently the consumption function is *not* the degenerate $\cnstr{\cFunc}(\mNrm)=0$.
Its value is finite only if the [PFFVAC](#PFFVAC) holds ($\DiscFacRaw\PermGroFac^{1-\CRRA}<1$), because the consumer ends up consuming permanent income forever; when the [RIC](#RPFacDefn) fails, that is a stronger requirement than the [GIC](#GICRaw) (Proposition [2](#prop-PFCExist)).
(Figure [11](#fig-PFGICHoldsFHWCFailsRICFails) presents an example for $\CRRA=2$, $\Rfree=0.98$, $\DiscFacRaw = 0.985$, $\PermGroFac = 0.99$; note that the horizontal axis is bank balances $\bNrm = \mNrm-1$; the part of the consumption function below the depicted points is uninteresting — $\cNrm = \mNrm$ — so not worth plotting; in this example $\DiscFacRaw\PermGroFac^{1-\CRRA}=0.985/0.99<1$, so its value is finite as well).

```{figure} Figures/PFGICRawHoldsFHWCFailsRICFails.svg
:label: fig-PFGICHoldsFHWCFailsRICFails
:enumerator: 11
:width: 100%

Appendix: Nondegenerate $\cFunc$ Function with $\cncl{\text{FHWC}}$ and $\cncl{\text{RIC}}$
```

We can summarize as follows.
Given that the [GIC](#GICRaw) holds, the interesting question is whether the [FHWC](#eq-FHWC2) holds.
If so, the RIC automatically holds, and the solution limits into the solution to the unconstrained problem as $\mNrm \rightarrow \infty$.
But even if the [FHWC](#eq-FHWC2) fails, the problem has a well-defined and nondegenerate solution, whether or not the [RIC](#RPFacDefn) holds.

Although these results were derived for the perfect foresight case, we know from work elsewhere in this paper and in other places that the perfect foresight case is an upper bound for the case with uncertainty.
If the upper bound of the MPC in the perfect foresight case is zero, it is not possible for the upper bound in the model with uncertainty to be greater than zero, because for any $\kappa > 0$ the level of consumption in the model with uncertainty would eventually exceed the level of consumption in the absence of uncertainty.

{cite:t}`maTodaRich` characterize the limits of the MPC in a more general framework that allows for capital and labor income risks in a Markovian setting with liquidity constraints, and find that in that much more general framework the limiting MPC is also zero.

(sec-ApndxPositiveMinimumIncome)=
# Positive Minimum Income

Section [](#subsec-Setup) assumes that income is zero in the zero-income event, and remarks that a positive minimum (unemployment insurance, say) could be handled by capitalizing the present discounted value of minimum income into market resources.
This appendix carries out that capitalization.
Its conclusions are:

1. The consumer can borrow, up to a natural borrowing limit equal to the present value of minimum income along the path on which every permanent shock takes its lowest value (‘minimum human wealth,’ $\hNrmPes$).
   That limit is finite only if $\PermGroFac\permShkIndMin<\Rfree$, a requirement the model with zero minimum income does not need (Lemma [5](#lemma-NaturalBorrowingLimit)).

2. Without permanent shocks, measuring resources from the natural borrowing limit turns the problem into an instance of the problem in the text.
   With permanent shocks it does not: the transformed income depends on the permanent shock and on the horizon, and it is zero only when the unemployment event and the lowest permanent shock occur together (Lemma [6](#lemma-ExcessResources)).

3. The results of Section [](#subsec-limSolExists) nevertheless hold, with market resources measured from the natural borrowing limit and with the probability $\pZero$ of the zero-income event replaced by the probability $\pWorst$ of that joint event: the limiting MPCs (Lemma [7](#lemma-MPCPositiveMinimum)), the contraction (Theorem [6](#thm-cmapPositiveMinimum)), and the existence of a non-degenerate limiting solution (Theorem [7](#thm-existencePositiveMinimum)).

4. The target and the pseudo-target exist and are unique under the same growth impatience conditions as in the text (Theorems [8](#thm-targetPositiveMinimum) and [9](#thm-pseudoTargetPositiveMinimum)), but the consumer may be a borrower at both, either may be negative, and their order reverses exactly when the consumer is a borrower there (Lemma [9](#lemma-orderingPositiveMinimum)).

5. {cite:t}`szeidlInvariant`’s theorem on invariant distributions assumes that the consumer cannot borrow and that the shocks are independent, so it does not cover this case as stated.
   His general theorem for increasing Markov processes does, and delivers the same conclusions under the same conditions (Proposition [6](#prop-invariantPositiveMinimum)).

6. If income measured from the borrowing limit is positive with probability one, so that a consumer who ends the period at the limit is sure to be above it in the next, because the permanent shock has no mass at its lowest value, because there is no unemployment event and borrowing is limited to less than the natural limit, or because the constraint $\cNrm_{t}\leq\mNrm_{t}$ is kept in every period, then the maximal MPC is one and the borrowing limit may be reached; a limiting solution nevertheless exists under finite value of autarky and finite minimum human wealth alone, and the targets and aggregate results hold as before (Section [](#subsec-PositiveMinimumNoWorstEvent)).

7. As the probability of the unemployment event goes to zero, the solution converges, at every horizon and in the limit, to that of a consumer who faces no such event but may not borrow more than minimum human wealth (Theorem [11](#thm-LiqConstrLimitPositiveMinimum)). With a zero minimum income this proves the claim of Section [](#subsubsec-deatonIsLimit), which Appendix [](#sec-LiqConstrAsLimit) argues for the next-to-last period.

8. If minimum human wealth is not finite, no non-degenerate limiting solution exists under finite value of autarky (Proposition [8](#prop-InfiniteMinHumanWealth)).

(subsec-PositiveMinimumSetup)=
## The Income Process and the Consumer’s Problem

:::{prf:assumption} Friedman-Muth Income Process with a Positive Minimum
:label: ass-shocksPositiveMinimum
:enumerator: I.4

For each $t$:

1. The permanent shock, $\permShk_{t}$, satisfies $\Ex[\permShk_{t}]=1$ and $\permShk_{t}\in[\permShkIndMin,\permShkIndMax]$ with $0<\permShkIndMin\leq 1\leq\permShkIndMax<\infty$.
   It takes its lowest value with positive probability, $\pZeroPerm\colon=\mathbb{P}(\permShk_{t}=\permShkIndMin)>0$, and, if $\pZeroPerm<1$, its other values are no smaller than some $\permShkNextMin>\permShkIndMin$.

2. The transitory shock, $\tranShkAll_{t}$, satisfies

   ```{math}
   :label: eq-TranShkDefPositiveMinimum
   :enumerator: 131
   \tranShkAll_{t}=
   \begin{cases}
   \IncUnemp & \text{with probability $\pZero>0$} \\
   \tranShkEmp_{t}(1-\pZero\IncUnemp)/\pNotZero & \text{with probability $\pNotZero$},
   \end{cases}
   ```

   for $\tranShkEmp_{t}$ as in Assumption [I.1](#ass-shocks) and an income while unemployed $\IncUnemp$ with

   ```{math}
   :label: eq-MinIncomeBelowEmployed
   :enumerator: 132
   0\leq\IncUnemp<\IncEmpMin\colon=\tranShkEmpMin(1-\pZero\IncUnemp)/\pNotZero .
   ```

3. The sequence $\{\permShk_{t},\tranShkAll_{t}\}$ is iid, and $\permShk_{t}$ and $\tranShkAll_{t}$ are independent of each other.
:::

The factor $(1-\pZero\IncUnemp)/\pNotZero$ keeps $\Ex[\tranShkAll_{t}]=1$.
A permanent shock built in the same way satisfies the first part of the assumption: if $\permShk_{t}=\permShkIndMin$ with probability $\pZeroPerm\in(0,1)$ and otherwise $\permShk_{t}$ is a draw from a mean-one law on $[\permShkIndMin,\permShkIndMax]$ multiplied by $(1-\pZeroPerm\permShkIndMin)/(1-\pZeroPerm)$, then $\Ex[\permShk_{t}]=1$, the point mass sits at the infimum of that law whatever discrete approximation is used for the rest of it, and the other values are no smaller than $\permShkNextMin=\permShkIndMin(1-\pZeroPerm\permShkIndMin)/(1-\pZeroPerm)>\permShkIndMin$.
Condition [(132)](#eq-MinIncomeBelowEmployed), which is equivalent to $\IncUnemp<\tranShkEmpMin/(1-\pZero(1-\tranShkEmpMin))$, says that income in the ‘unemployment event’ $\{\tranShkAll_{t}=\IncUnemp\}$ is below every income the consumer can receive outside it.
With $\IncUnemp=0$ the assumption is Assumption [I.1](#ass-shocks) together with a requirement on $\permShk$ that nothing below uses in that case.
We call $\{\permShk_{t}=\permShkIndMin,\ \tranShkAll_{t}=\IncUnemp\}$ the ‘worst event,’ and write its probability as

```{math}
:label: eq-pWorst
:enumerator: 133
\pWorst\colon=
\begin{cases}
\pZero\,\pZeroPerm & \text{if $\IncUnemp>0$} \\
\pZero & \text{if $\IncUnemp=0$,}
\end{cases}
```

because when $\IncUnemp=0$ income $\permLvl_{t}\tranShkAll_{t}$ is zero in the unemployment event whatever the permanent shock is.

The consumer’s problem is [($\mathscr{P}_{L}$)](#eq-levelRecProblem) with one change: the constraint $\cLvl_{t}\leq\mLvl_{t}$ is imposed only in the terminal period (Equation [(1)](#eq-NoDebtAtDeath)).
Before $T$ the consumer may borrow, but a plan is feasible only if consumption is strictly positive in every period and the terminal constraint is met with probability one.
In normalized form,

```{math}
:label: eq-veqnPositiveMinimum
:enumerator: 134
\vFunc_{t}(\mNrm_{t})=\sup_{\cNrm_{t}>0}~\uFunc(\cNrm_{t})+\DiscFac\Ex_{t}[\PermGroFacRnd_{t+1}^{1-\CRRA}\vFunc_{t+1}(\mNrm_{t+1})],\qquad \mNrm_{t+1}=(\mNrm_{t}-\cNrm_{t})\RNrmByGRnd_{t+1}+\tranShkAll_{t+1},
```

where $\vFunc_{T}(\mNrm)=\uFunc(\mNrm)$ for $\mNrm>0$ and each $\vFunc_{t}$ is $-\infty$ wherever no feasible plan exists.
With $\IncUnemp=0$ this is Problem [($\mathscr{P}_{N}$)](#eq-veqnNrmRecBellman), in which the constraint $\cNrm_{t}<\mNrm_{t}$ never binds.
With $\IncUnemp>0$, keeping $\cNrm_{t}\leq\mNrm_{t}$ in every period would instead be an artificial liquidity constraint that binds; Section [](#subsec-PositiveMinimumLiqConstr) takes that up.

(subsec-MinimumHumanWealth)=
## Minimum Human Wealth and the Natural Borrowing Limit

Define ‘minimum human wealth’ recursively by $\hNrmPes_{T}=0$ and

```{math}
:label: eq-hNrmMinRecursion
:enumerator: 135
\hNrmPes_{t}=\left(\frac{\PermGroFac\permShkIndMin}{\Rfree}\right)\left(\IncUnemp+\hNrmPes_{t+1}\right),
\qquad\text{so that}\qquad
\hNrmPes_{T-n}=\IncUnemp\sum_{j=1}^{n}\left(\frac{\PermGroFac\permShkIndMin}{\Rfree}\right)^{j}.
```

In levels, $\permLvl_{t}\hNrmPes_{t}$ is the present discounted value of the minimum income $\IncUnemp\permLvl_{t+j}$ in the remaining periods, along the path on which every future permanent shock takes its lowest value.
It is what a lender who must be repaid with certainty will lend.
Unlike $\hNrm_{t}$ in Equation [(15)](#eq-HDef), it excludes current income, which is already part of $\mNrm_{t}$.

:::{prf:lemma} Natural Borrowing Limit
:label: lemma-NaturalBorrowingLimit
:enumerator: 5

Under Assumption [I.4](#ass-shocksPositiveMinimum), a feasible plan exists from $\mNrm_{t}$ if and only if $\mNrm_{t}>-\hNrmPes_{t}$, and the feasible choices at $t<T$ are those with

```{math}
:label: eq-NaturalBorrowingLimit
:enumerator: 136
\aNrm_{t}>-\hNrmPes_{t},\qquad\text{that is,}\qquad 0<\cNrm_{t}<\mNrm_{t}+\hNrmPes_{t}.
```
:::

:::{prf:proof}

If $\IncUnemp=0$ then $\hNrmPes_{t}=0$ and the claim is the natural borrowing constraint of the text, $\aNrm_{t}>0$; so let $\IncUnemp>0$.
At $T$ a feasible plan exists if and only if $\mNrm_{T}>0=-\hNrmPes_{T}$.
Suppose the claim holds at $t+1$.
A choice $\aNrm_{t}$ is feasible if and only if $\aNrm_{t}\RNrmByG/\permShk_{t+1}+\tranShkAll_{t+1}>-\hNrmPes_{t+1}$ with probability one.
For $\aNrm_{t}\geq 0$ this always holds, because $\tranShkAll_{t+1}\geq\IncUnemp>0\geq-\hNrmPes_{t+1}$.
For $\aNrm_{t}<0$ the left-hand side is lowest in the worst event, which has positive probability, so the requirement is $\aNrm_{t}\RNrmByG/\permShkIndMin+\IncUnemp>-\hNrmPes_{t+1}$, which is $\aNrm_{t}>-(\IncUnemp+\hNrmPes_{t+1})\permShkIndMin/\RNrmByG=-\hNrmPes_{t}$.
Since $\cNrm_{t}>0$ requires $\aNrm_{t}<\mNrm_{t}$, a feasible choice exists if and only if $\mNrm_{t}>-\hNrmPes_{t}$.
:::

As the horizon recedes, minimum human wealth has a finite limit if and only if either $\IncUnemp=0$ or

```{math}
:label: eq-FiniteMinHumanWealth
:enumerator: 137
\PermGroFac\permShkIndMin<\Rfree, \qquad\text{in which case}\qquad \hNrmPes\colon=\lim_{n\rightarrow\infty}\hNrmPes_{T-n}=\frac{\IncUnemp\,\PermGroFac\permShkIndMin}{\Rfree-\PermGroFac\permShkIndMin}.
```

[Finite human wealth](#eq-FHWC2) (Assumption [I.3](#ass-FHWC)) implies [(137)](#eq-FiniteMinHumanWealth), because $\permShkIndMin\leq 1$.
But the results of Section [](#subsec-limSolExists) do not require finite human wealth, and when $\PermGroFac\geq\Rfree$ Condition [(137)](#eq-FiniteMinHumanWealth) is a restriction on the lowest permanent shock.
From here on we maintain that minimum human wealth is finite (that is, $\IncUnemp=0$ or $\PermGroFac\permShkIndMin<\Rfree$), and it is this that we mean by Condition [(137)](#eq-FiniteMinHumanWealth); Section [](#subsec-PositiveMinimumFailures) says what happens without it.
In the notation of the text, the lowest market resources from which positive consumption is feasible are $\mNrmMin_{t}=-\hNrmPes_{t}$, with limit $\mNrmMin=-\hNrmPes$; with $\IncUnemp=0$ this is the $\mNrmMin=0$ of the text.

(subsec-ExcessResources)=
## Resources Measured from the Natural Borrowing Limit

Write $\mNrmEx_{t}=\mNrm_{t}-\mNrmMin_{t}$ for ‘excess’ market resources, those above the natural borrowing limit, and mark with the same two dots any other variable or function measured from that limit:

```{math}
:label: eq-nblDefs
:enumerator: 138
\nbl{\mNrm}_{t}\colon=\mNrm_{t}+\hNrmPes_{t},\qquad
\nbl{\aNrm}_{t}\colon=\aNrm_{t}+\hNrmPes_{t},\qquad
\nbl{\vFunc}_{t}(\nbl{\mNrm})\colon=\vFunc_{t}(\nbl{\mNrm}-\hNrmPes_{t}),\qquad
\nbl{\cFunc}_{t}(\nbl{\mNrm})\colon=\cFunc_{t}(\nbl{\mNrm}-\hNrmPes_{t}),
```

and define

```{math}
:label: eq-tranShkNbl
:enumerator: 139
\tranShkNbl_{t+1}\colon=\left(\tranShkAll_{t+1}-\IncUnemp\right)+\left(\IncUnemp+\hNrmPes_{t+1}\right)\left(1-\frac{\permShkIndMin}{\permShk_{t+1}}\right).
```

:::{prf:lemma} The Problem in Excess Resources
:label: lemma-ExcessResources
:enumerator: 6

Under Assumption [I.4](#ass-shocksPositiveMinimum), for $t<T$ and $\nbl{\mNrm}_{t}>0$,

```{math}
:label: eq-veqnNbl
:enumerator: 140
\begin{aligned}
\nbl{\vFunc}_{t}(\nbl{\mNrm}_{t}) & =\max_{0<\cNrm_{t}<\nbl{\mNrm}_{t}}~\uFunc(\cNrm_{t})+\DiscFac\Ex_{t}[\PermGroFacRnd_{t+1}^{1-\CRRA}\nbl{\vFunc}_{t+1}(\nbl{\mNrm}_{t+1})] \\
\nbl{\aNrm}_{t} & =\nbl{\mNrm}_{t}-\cNrm_{t} \\
\nbl{\mNrm}_{t+1} & =\nbl{\aNrm}_{t}\RNrmByGRnd_{t+1}+\tranShkNbl_{t+1},
\end{aligned}
```

with $\nbl{\vFunc}_{T}=\uFunc$.
The transformed income $\tranShkNbl_{t+1}$ has these properties:

(a) $\tranShkNbl_{t+1}\geq 0$, with equality exactly in the worst event, whose probability is $\pWorst>0$.

(b) There is $\tranShkNblMin>0$, the same for every $t$, such that $\tranShkNbl_{t+1}\geq\tranShkNblMin$ outside the worst event.

(c) $\tranShkNbl_{t+1}\leq\Max{\tranShkAll}-\IncUnemp+(\IncUnemp+\hNrmPes_{t+1})(1-\permShkIndMin/\permShkIndMax)<\infty$, where $\Max{\tranShkAll}\colon=\Max{\tranShkEmp}(1-\pZero\IncUnemp)/\pNotZero$; if [(137)](#eq-FiniteMinHumanWealth) holds, the bound $\tranShkNblMax\colon=\Max{\tranShkAll}-\IncUnemp+(\IncUnemp+\hNrmPes)(1-\permShkIndMin/\permShkIndMax)$ serves for every $t$.

(d) If [(137)](#eq-FiniteMinHumanWealth) holds, then, shock by shock, $\tranShkNbl_{T-n+1}$ is nondecreasing in $n$ and converges to $\tranShkNbl\colon=(\tranShkAll-\IncUnemp)+(\IncUnemp+\hNrmPes)(1-\permShkIndMin/\permShk)$, with
$0\leq\tranShkNbl-\tranShkNbl_{T-n+1}\leq\hNrmPes-\hNrmPes_{T-n+1}=\hNrmPes\,(\PermGroFac\permShkIndMin/\Rfree)^{n-1}$.

(e) $\Ex[\tranShkNbl_{t+1}]=1-\IncUnemp+(\IncUnemp+\hNrmPes_{t+1})(1-\permShkIndMin\Ex[\permShk^{-1}])$, and $\tranShkNbl_{t+1}$ is independent of $\permShk_{t+1}$ only if $\IncUnemp=0$ or there are no permanent shocks.
:::

:::{prf:proof}

By [(135)](#eq-hNrmMinRecursion), $\hNrmPes_{t}\RNrmByG/\permShk_{t+1}=(\IncUnemp+\hNrmPes_{t+1})\permShkIndMin/\permShk_{t+1}$, so

```{math}
:enumerated: false
\nbl{\mNrm}_{t+1}=(\nbl{\aNrm}_{t}-\hNrmPes_{t})\RNrmByG/\permShk_{t+1}+\tranShkAll_{t+1}+\hNrmPes_{t+1}
=\nbl{\aNrm}_{t}\RNrmByGRnd_{t+1}+\tranShkNbl_{t+1}.
```

By Lemma [5](#lemma-NaturalBorrowingLimit) the feasible choices are $0<\cNrm_{t}<\nbl{\mNrm}_{t}$, which gives [(140)](#eq-veqnNbl); that the supremum is attained follows as in Lemma [3](#lemm-consC2).
Both terms of [(139)](#eq-tranShkNbl) are non-negative.
If $\IncUnemp>0$ both are zero only in the worst event.
Outside it either $\tranShkAll_{t+1}\geq\IncEmpMin$, or $\tranShkAll_{t+1}=\IncUnemp$ and $\permShk_{t+1}\geq\permShkNextMin$, so (a) and (b) hold with $\tranShkNblMin=\min\{\IncEmpMin-\IncUnemp,\ \IncUnemp(1-\permShkIndMin/\permShkNextMin)\}$ (and with $\tranShkNblMin=\IncEmpMin-\IncUnemp$ if there are no permanent shocks).
If $\IncUnemp=0$ then $\hNrmPes_{t+1}=0$ and $\tranShkNbl_{t+1}=\tranShkAll_{t+1}$, so (a) and (b) hold with $\tranShkNblMin=\IncEmpMin$.
Parts (c)–(e) are immediate from [(139)](#eq-tranShkNbl), [(135)](#eq-hNrmMinRecursion) and $\Ex[\tranShkAll]=1$.
:::

:::{prf:remark} Transforming the model back
:label: remark-TransformingBack
:enumerator: 7

If there are no permanent shocks ($\permShk\equiv 1$), then $\tranShkNbl_{t+1}=\tranShkAll_{t+1}-\IncUnemp$ in every period: an iid income that is zero with probability $\pZero$ and has mean $1-\IncUnemp$.
Dividing $\nbl{\mNrm}$, $\nbl{\aNrm}$ and $\cNrm$ by $1-\IncUnemp$ (which multiplies value by a constant) then makes [(140)](#eq-veqnNbl) exactly Problem [($\mathscr{P}_{N}$)](#eq-veqnNrmRecBellman), with $\tranShkEmp$ replaced by the mean-one variable $(\tranShkEmp(1-\pZero\IncUnemp)-\IncUnemp\pNotZero)/(1-\IncUnemp)$, whose lowest value is positive by [(132)](#eq-MinIncomeBelowEmployed).
In that case every result in the text applies as it stands to the problem in excess resources.
In the original variables $\cFunc_{t}(\mNrm)$ is $(1-\IncUnemp)$ times the text’s consumption function evaluated at $(\mNrm+\hNrmPes_{t})/(1-\IncUnemp)$, so a limiting solution also requires $\hNrmPes_{t}$ to converge, which without permanent shocks means $\PermGroFac<\Rfree$.
With permanent shocks, [(140)](#eq-veqnNbl) is not an instance of Problem [($\mathscr{P}_{N}$)](#eq-veqnNrmRecBellman): by parts (a), (d) and (e), the transformed income depends on the permanent shock and on the horizon, its mean need not be one, and it is zero with probability $\pWorst$, not $\pZero$.
What the proofs in the text use, however, is only that income is non-negative and bounded, is zero with positive probability, and is otherwise bounded away from zero.
Parts (a)–(c) restore that, and part (d) controls the dependence on the horizon.
:::

(subsec-PositiveMinimumMPC)=
## Limiting MPCs

:::{prf:proposition}
:label: prop-cfuncpropPositiveMinimum
:enumerator: 5

Under Assumption [I.4](#ass-shocksPositiveMinimum), for each $t<T$ the function $\nbl{\cFunc}_{t}$ is twice continuously differentiable, strictly increasing and strictly concave on $\Reals_{++}$, with $0<\nbl{\cFunc}_{t}(\nbl{\mNrm})<\nbl{\mNrm}$; and $\nbl{\vFunc}_{t}$ is strictly negative, strictly increasing, strictly concave and $\mathbf{C}^{3}$, with $\lim_{\nbl{\mNrm}\rightarrow 0}\nbl{\vFunc}_{t}(\nbl{\mNrm})=-\infty$.
:::

:::{prf:proof}

The proofs of Lemma [3](#lemm-consC2) and Claim [3](#prop-vfc3) apply to [(140)](#eq-veqnNbl) word for word: they use of income only that it is bounded and that it is zero with positive probability (Lemma [6](#lemma-ExcessResources)(a)), which is what makes the end-of-period value function tend to $-\infty$ as $\nbl{\aNrm}\rightarrow 0$.
Concavity of $\cFunc_{t}$ is a property of the problem in the original variables, where the shocks are independent as in the text, and it is not affected by a shift of the argument; it follows as in the proof of Proposition [3](#prop-cfuncprop).
:::

Because $\nbl{\cFunc}_{t}$ is concave with $\lim_{\nbl{\mNrm}\rightarrow 0}\nbl{\cFunc}_{t}(\nbl{\mNrm})=0$, the ratio $\nbl{\eFunc}_{t}(\nbl{\mNrm})\colon=\nbl{\cFunc}_{t}(\nbl{\mNrm})/\nbl{\mNrm}$ is non-increasing, so the limits

```{math}
:enumerated: false
\MPCmin_{t}\colon=\lim_{\nbl{\mNrm}\rightarrow\infty}\nbl{\eFunc}_{t}(\nbl{\mNrm}),\qquad \MPCmax_{t}\colon=\lim_{\nbl{\mNrm}\rightarrow 0}\nbl{\eFunc}_{t}(\nbl{\mNrm})
```

exist and are the limits of the MPC as $\mNrm\rightarrow\infty$ and as $\mNrm\rightarrow-\hNrmPes_{t}$.
In this appendix $\MPCmin_{t}$, $\MPCmax_{t}$, $\MPCmin$ and $\MPCmax$ denote these objects; with $\IncUnemp=0$ they are the ones in the text.
The condition that takes the place of [weak return impatience](#ass-WRIC) (Assumption [L.4](#ass-WRIC)) is the same inequality with the probability of the worst event:

```{math}
:label: eq-WRICWorst
:enumerator: 141
\pWorst^{1/\CRRA}\RPFac<1 .
```

Because $\pWorst\leq\pZero$, weak return impatience implies [(141)](#eq-WRICWorst), and the two coincide when $\IncUnemp=0$.

:::{prf:remark}
:label: remark-WRICWorstImplied
:enumerator: 8

If $\IncUnemp>0$, [finite value of autarky](#ass-FVAC) and [(137)](#eq-FiniteMinHumanWealth) imply [(141)](#eq-WRICWorst).
Indeed $\PermGroFac<\Rfree/\permShkIndMin$ and $1-\CRRA<0$ give

```{math}
:enumerated: false
1>\DiscFac\PermGroFac^{1-\CRRA}\Ex[\permShk^{1-\CRRA}]>\DiscFac\Rfree^{1-\CRRA}\Ex[(\permShk/\permShkIndMin)^{1-\CRRA}]=\RPFac^{\CRRA}\Ex[(\permShk/\permShkIndMin)^{1-\CRRA}]\geq\RPFac^{\CRRA}\pZeroPerm\geq\RPFac^{\CRRA}\pWorst .
```

So when income while unemployed is positive, the hypotheses of Theorem [7](#thm-existencePositiveMinimum) below come down to finite value of autarky and finite minimum human wealth.
:::

:::{prf:lemma} Limiting MPCs
:label: lemma-MPCPositiveMinimum
:enumerator: 7

Under Assumption [I.4](#ass-shocksPositiveMinimum), $\MPCmin_{T}=\MPCmax_{T}=1$ and for each $n\geq 1$:

```{math}
:label: eq-MPCInvPositiveMinimum
:enumerator: 142
\MPCmin_{T-n}^{-1}=1+\RPFac\,\MPCmin_{T-n+1}^{-1},\qquad
\MPCmax_{T-n}^{-1}=1+\pWorst^{1/\CRRA}\RPFac\,\MPCmax_{T-n+1}^{-1},
```

and

```{math}
:label: eq-cBoundsPositiveMinimum
:enumerator: 143
\MPCmin_{t}\,(\mNrm+\hNrmPes_{t})\leq\cFunc_{t}(\mNrm)\leq\MPCmax_{t}\,(\mNrm+\hNrmPes_{t}),\qquad \mNrm>-\hNrmPes_{t}.
```

If [(141)](#eq-WRICWorst) holds, then $\lim_{n\rightarrow\infty}\MPCmax_{T-n}=\MPCmax\colon=1-\pWorst^{1/\CRRA}\RPFac>0$.
If [return impatience](#RPFacDefn) (Assumption [L.3](#ass-RIC)) holds, then $\lim_{n\rightarrow\infty}\MPCmin_{T-n}=\MPCmin\colon=1-\RPFac>0$; otherwise the limit is $\MPCmin\colon=0$.
:::

:::{prf:proof}

For $\IncUnemp=0$ this is Lemma [1](#lemm-MPC); let $\IncUnemp>0$.
Problem [(140)](#eq-veqnNbl) has the first order condition $\nbl{\cFunc}_{t}(\nbl{\mNrm}_{t})^{-\CRRA}=\Rfree\DiscFac\Ex_{t}[\PermGroFacRnd_{t+1}^{-\CRRA}\nbl{\cFunc}_{t+1}(\nbl{\mNrm}_{t+1})^{-\CRRA}]$, the counterpart of [(5)](#eq-scaledeuler).
*Minimal MPCs.*
The argument of Part (1.) of the proof of Lemma [1](#lemm-MPC) applies unchanged, because it uses of income only that $\PermGroFacRnd_{t+1}\tranShkNbl_{t+1}$ is bounded (Lemma [6](#lemma-ExcessResources)(c)).

*Maximal MPCs.*
Write $\nbl{\aFunc}_{t}(\nbl{\mNrm})=\nbl{\mNrm}-\nbl{\cFunc}_{t}(\nbl{\mNrm})$.
In the worst event $\PermGroFacRnd_{t+1}=\PermGroFac\permShkIndMin$ and $\nbl{\mNrm}_{t+1}=\nbl{\aFunc}_{t}(\nbl{\mNrm}_{t})\Rfree/(\PermGroFac\permShkIndMin)$, so $\PermGroFacRnd_{t+1}\nbl{\cFunc}_{t+1}(\nbl{\mNrm}_{t+1})=\Rfree\,\nbl{\aFunc}_{t}(\nbl{\mNrm}_{t})\,\nbl{\eFunc}_{t+1}(\nbl{\mNrm}_{t+1})$.
Multiplying the first order condition by $\nbl{\mNrm}_{t}^{\CRRA}$ and separating the worst event from its complement $\mathcal{W}^{c}$,

```{math}
:label: eq-eFuncEulerPositiveMinimum
:enumerator: 144
\begin{aligned}
\nbl{\eFunc}_{t}(\nbl{\mNrm}_{t})^{-\CRRA}
& =\DiscFac\Rfree\,\nbl{\mNrm}_{t}^{\CRRA}\,\Ex_{t}\left[\left(\PermGroFacRnd_{t+1}\nbl{\cFunc}_{t+1}(\nbl{\mNrm}_{t+1})\right)^{-\CRRA}\mathbf{1}_{\mathcal{W}^{c}}\right] \\
& \qquad +\pWorst\DiscFac\Rfree^{1-\CRRA}\left(\nbl{\eFunc}_{t+1}\!\left(\frac{\nbl{\aFunc}_{t}(\nbl{\mNrm}_{t})\RNrmByG}{\permShkIndMin}\right)\left(1-\nbl{\eFunc}_{t}(\nbl{\mNrm}_{t})\right)\right)^{-\CRRA}.
\end{aligned}
```

On $\mathcal{W}^{c}$, $\nbl{\mNrm}_{t+1}\geq\tranShkNblMin$ (Lemma [6](#lemma-ExcessResources)(b)) and $\nbl{\cFunc}_{t+1}$ is increasing, so the expectation in the first term is at most $(\PermGroFac\permShkIndMin\,\nbl{\cFunc}_{t+1}(\tranShkNblMin))^{-\CRRA}<\infty$, and the first term vanishes as $\nbl{\mNrm}_{t}\rightarrow 0$.
As $\nbl{\mNrm}_{t}\rightarrow 0$, $\nbl{\aFunc}_{t}(\nbl{\mNrm}_{t})\rightarrow 0$, so $\nbl{\eFunc}_{t+1}(\nbl{\aFunc}_{t}(\nbl{\mNrm}_{t})\RNrmByG/\permShkIndMin)\rightarrow\MPCmax_{t+1}\in(0,1]$.
The left-hand side converges to $\MPCmax_{t}^{-\CRRA}$, which is finite because $\MPCmax_{t}\geq\nbl{\eFunc}_{t}(1)>0$.
Hence $(1-\nbl{\eFunc}_{t}(\nbl{\mNrm}_{t}))^{-\CRRA}$ has a finite limit, so $\MPCmax_{t}<1$ and
$\MPCmax_{t}^{-\CRRA}=\pWorst\DiscFac\Rfree^{1-\CRRA}\MPCmax_{t+1}^{-\CRRA}(1-\MPCmax_{t})^{-\CRRA}$.
Raising both sides to the power $-1/\CRRA$ gives $\pWorst^{1/\CRRA}\RPFac\,\MPCmax_{t}=(1-\MPCmax_{t})\MPCmax_{t+1}$, which rearranges to the second recursion in [(142)](#eq-MPCInvPositiveMinimum).
The bounds [(143)](#eq-cBoundsPositiveMinimum) hold because $\nbl{\eFunc}_{t}$ is non-increasing, and the limits follow from the recursions as in Lemma [1](#lemm-MPC).
:::

The economics is that of the text, with one change.
Near the natural borrowing limit, what restrains consumption is the fear of the event in which next period’s resources fall to the limit itself; with a positive minimum income and permanent shocks, that requires the unemployment event *and* the lowest permanent shock, because with any higher permanent shock the debt is smaller relative to the income against which it was secured.
So the maximal MPC is governed by $\pWorst=\pZero\pZeroPerm$, not by $\pZero$: it is higher than in the text, and [(141)](#eq-WRICWorst) is weaker than weak return impatience.
The dependence on $\IncUnemp$ is discontinuous at zero: for every $\IncUnemp>0$, however small, the MPC at the limit is $1-(\pZero\pZeroPerm)^{1/\CRRA}\RPFac$, while for $\IncUnemp=0$ it is $1-\pZero^{1/\CRRA}\RPFac$.

(subsec-PositiveMinimumExistence)=
## Existence of a Limiting Solution

Throughout this section let Assumption [I.4](#ass-shocksPositiveMinimum), [(137)](#eq-FiniteMinHumanWealth), [(141)](#eq-WRICWorst) and [finite value of autarky](#ass-FVAC) (Assumption [L.1](#ass-FVAC)) hold.
By the argument of Claim [4](#claim-MPCMAXKleq1) with $\pWorst$ in place of $\pZero$, there is $k\geq 1$ such that $\pWorst\DiscFac(\Rfree(1-\MPCmax_{T-k}))^{1-\CRRA}<1$.
Fix such a $k$, fix

```{math}
:label: eq-shnkrdefPositiveMinimum
:enumerator: 145
\Shrinker\in\left(\max\left\{\pWorst\DiscFac(\Rfree(1-\MPCmax_{T-k}))^{1-\CRRA},\ \DiscFac\Ex\PermGroFacRnd^{1-\CRRA}\right\},\ 1\right),
```

and let the bounding function be

```{math}
:label: eq-boundFuncPositiveMinimum
:enumerator: 146
\boundFunc(x)=\zetaNbl+x^{1-\CRRA},\qquad
\zetaNbl\colon=\frac{\DiscFac\Ex\PermGroFacRnd^{1-\CRRA}\,\tranShkNblMin^{1-\CRRA}}{\Shrinker-\DiscFac\Ex\PermGroFacRnd^{1-\CRRA}}.
```

For $t<T$ and $0<\MPCminInf\leq\MPCmaxInf<1$ define, for $\fFunc\in\mathcal{C}_{\boundFunc}(\Reals_{++},\Reals)$,

```{math}
:label: eq-TMapNbl
:enumerator: 147
\TMapNbl_{t}^{\MPCminInf,\MPCmaxInf}\fFunc(\nbl{\mNrm})=\max_{\cNrm\in[\MPCminInf\nbl{\mNrm},\MPCmaxInf\nbl{\mNrm}]}\left\{\uFunc(\cNrm)+\DiscFac\Ex\left[\PermGroFacRnd^{1-\CRRA}\fFunc\left(\RNrmByGRnd(\nbl{\mNrm}-\cNrm)+\tranShkNbl_{t+1}\right)\right]\right\},
```

and let $\TMapNbl$ be the stationary operator in which $\tranShkNbl$ of Lemma [6](#lemma-ExcessResources)(d) replaces $\tranShkNbl_{t+1}$ and the maximum is over $\cNrm\in(0,\nbl{\mNrm})$.
By Lemma [7](#lemma-MPCPositiveMinimum), $\nbl{\vFunc}_{t}=\TMapNbl_{t}^{\MPCmin_{t},\MPCmax_{t}}\nbl{\vFunc}_{t+1}$ for $t<T$.

:::{prf:theorem} Contraction Mapping Under Consumption Bounds
:label: thm-cmapPositiveMinimum
:enumerator: 6

For every $t<T$ and every $[\MPCminInf,\MPCmaxInf]$ with $\MPCmax_{T-k}\geq\MPCmaxInf\geq\MPCminInf>0$, the operator $\TMapNbl_{t}^{\MPCminInf,\MPCmaxInf}$ maps $\mathcal{C}_{\boundFunc}(\Reals_{++},\Reals)$ into itself and is a contraction with modulus $\Shrinker$.
The modulus and the bounding function do not depend on $t$.
:::

:::{prf:proof}

Let $\nbl{\aNrm}\geq(1-\MPCmaxInf)\nbl{\mNrm}$ and $\nbl{\mNrm}^{\nxt}=\nbl{\aNrm}\RNrmByGRnd+\tranShkNbl_{t+1}$.
In the worst event $\PermGroFacRnd^{1-\CRRA}(\nbl{\mNrm}^{\nxt})^{1-\CRRA}=(\Rfree\nbl{\aNrm})^{1-\CRRA}\leq(\Rfree(1-\MPCmaxInf)\nbl{\mNrm})^{1-\CRRA}$; outside it $(\nbl{\mNrm}^{\nxt})^{1-\CRRA}\leq\tranShkNblMin^{1-\CRRA}$ by Lemma [6](#lemma-ExcessResources)(b).
Therefore

```{math}
:label: eq-boundFuncKey
:enumerator: 148
\begin{aligned}
\DiscFac\Ex\left[\PermGroFacRnd^{1-\CRRA}\boundFunc(\nbl{\mNrm}^{\nxt})\right]
& \leq\DiscFac\Ex\PermGroFacRnd^{1-\CRRA}\left(\zetaNbl+\tranShkNblMin^{1-\CRRA}\right)+\pWorst\DiscFac(\Rfree(1-\MPCmaxInf))^{1-\CRRA}\nbl{\mNrm}^{1-\CRRA} \\
& \leq\Shrinker\zetaNbl+\Shrinker\nbl{\mNrm}^{1-\CRRA}=\Shrinker\boundFunc(\nbl{\mNrm}),
\end{aligned}
```

where the second inequality uses the definition of $\zetaNbl$ and $\pWorst\DiscFac(\Rfree(1-\MPCmaxInf))^{1-\CRRA}\leq\pWorst\DiscFac(\Rfree(1-\MPCmax_{T-k}))^{1-\CRRA}<\Shrinker$.
Inequality [(148)](#eq-boundFuncKey) is Equation [(81)](#eq-reqCondWeak); apart from it, the proofs of Claim [5](#clm-hiraguchi_cont) and Theorem [1](#thm-cmap) use of the income process only that income is non-negative and bounded (Lemma [6](#lemma-ExcessResources)(a),(c)).
With it, those proofs apply without further change: the operator is monotone, maps the zero function to $\uFunc(\MPCmaxInf\,\cdot)\in\mathcal{C}_{\boundFunc}$, satisfies Condition (3) of Theorem [5](#thm-Boyd) with $\Shrinker$, and (by Berge’s theorem, the band being compact-valued and $\nbl{\aNrm}$ being bounded away from zero on it) maps continuous $\boundFunc$-bounded functions to continuous $\boundFunc$-bounded functions.
:::

:::{prf:theorem} Existence of a Non-degenerate Solution
:label: thm-existencePositiveMinimum
:enumerator: 7

Let Assumption [I.4](#ass-shocksPositiveMinimum), [(137)](#eq-FiniteMinHumanWealth), [(141)](#eq-WRICWorst) and [finite value of autarky](#ass-FVAC) (Assumption [L.1](#ass-FVAC)) hold.
Then:

(i) The sequence $\{\nbl{\vFunc}_{T-n}\}_{n=0}^{\infty}$ converges in the $\boundFunc$-norm to some $\nbl{\vFunc}\in\mathcal{C}_{\boundFunc}(\Reals_{++},\Reals)$.

(ii) $\nbl{\vFunc}$ is a fixed point of the stationary operator, $\TMapNbl\nbl{\vFunc}=\nbl{\vFunc}$, and for each $\nbl{\mNrm}>0$ the maximum is attained at a unique $\nbl{\cFunc}(\nbl{\mNrm})\in(0,\nbl{\mNrm})$.

(iii) $\{\nbl{\cFunc}_{T-n}\}_{n=0}^{\infty}$ converges point-wise to $\nbl{\cFunc}$.

(iv) In the original variables: for every $\mNrm>-\hNrmPes$,
$\lim_{n\rightarrow\infty}\vFunc_{T-n}(\mNrm)=\vFunc(\mNrm)\colon=\nbl{\vFunc}(\mNrm+\hNrmPes)$ and $\lim_{n\rightarrow\infty}\cFunc_{T-n}(\mNrm)=\cFunc(\mNrm)\colon=\nbl{\cFunc}(\mNrm+\hNrmPes)>0$.

That is, the problem has a non-degenerate limiting solution on $(-\hNrmPes,\infty)$.
:::

The proof follows that of Theorem [2](#thm-convgtobellman), with one new element.
Because minimum human wealth grows with the horizon, successive value functions are generated by different operators, $\nbl{\vFunc}_{T-n}=\TMapNbl_{T-n}^{\MPCmin_{T-n},\MPCmax_{T-n}}\nbl{\vFunc}_{T-n+1}$, so the sequence is not the orbit of a single contraction.
The operators differ only through $\tranShkNbl_{T-n+1}$, which converges geometrically (Lemma [6](#lemma-ExcessResources)(d)) and differs across horizons only where next period’s resources are bounded away from zero; the proof shows that this perturbation is summable.

:::{prf:proof}

Write $t_{n}\colon=T-n$, and recall that $\MPCmax_{T-k}<1$ because $k\geq 1$.

*Step 1. A bound on value and on consumption that is uniform in the horizon.*
Let $\wFunc_{0}=\uFunc$ and, for $n\geq 1$, let $\wFunc_{n}(\nbl{\mNrm})\colon=\uFunc(\MPCmax_{T-k}\nbl{\mNrm})+\DiscFac\Ex[\PermGroFacRnd^{1-\CRRA}\wFunc_{n-1}((1-\MPCmax_{T-k})\nbl{\mNrm}\RNrmByGRnd+\tranShkNbl_{t_{n}+1})]$ be the value of consuming the fraction $\MPCmax_{T-k}$ of excess resources in every period before the last.
That policy is feasible, so by induction $0>\nbl{\vFunc}_{t_{n}}\geq\wFunc_{n}$.
By [(148)](#eq-boundFuncKey), $\Vert\wFunc_{n}\Vert_{\boundFunc}\leq\MPCmax_{T-k}^{1-\CRRA}/(\CRRA-1)+\Shrinker\Vert\wFunc_{n-1}\Vert_{\boundFunc}$, and $\Vert\wFunc_{0}\Vert_{\boundFunc}\leq 1/(\CRRA-1)$, so for every $n$

```{math}
:label: eq-valueBoundUniform
:enumerator: 149
\vert\nbl{\vFunc}_{t_{n}}(\nbl{\mNrm})\vert\leq B\,\boundFunc(\nbl{\mNrm}),\qquad B\colon=\frac{\MPCmax_{T-k}^{1-\CRRA}}{(\CRRA-1)(1-\Shrinker)}.
```

(The constant $B$ exceeds $1/(\CRRA-1)$ because $\MPCmax_{T-k}<1$.)
In particular $\nbl{\vFunc}_{t_{n}}\in\mathcal{C}_{\boundFunc}(\Reals_{++},\Reals)$.
For $n\geq 1$ continuation value is negative, so $\uFunc(\nbl{\cFunc}_{t_{n}}(\nbl{\mNrm}))>\nbl{\vFunc}_{t_{n}}(\nbl{\mNrm})\geq-B\boundFunc(\nbl{\mNrm})$, which rearranges to

```{math}
:label: eq-cLowerUniform
:enumerator: 150
\nbl{\cFunc}_{t_{n}}(\nbl{\mNrm})\geq\underline{\cFunc}(\nbl{\mNrm})\colon=\MPCmax_{T-k}\left(\frac{1-\Shrinker}{\boundFunc(\nbl{\mNrm})}\right)^{1/(\CRRA-1)}>0\qquad\text{for all $n\geq 0$.}
```

(For $n=0$, where $\nbl{\cFunc}_{T}(\nbl{\mNrm})=\nbl{\mNrm}$, the bound holds because $\boundFunc(\nbl{\mNrm})\geq\nbl{\mNrm}^{1-\CRRA}$.)
The function $\underline{\cFunc}$ is increasing.
By the envelope condition $\nbl{\vFunc}_{t_{n}}^{\prime}=\uFunc^{\prime}(\nbl{\cFunc}_{t_{n}})$, so each $\nbl{\vFunc}_{t_{n}}$ is Lipschitz on $[\tranShkNblMin,\infty)$ with the same constant $D\colon=\underline{\cFunc}(\tranShkNblMin)^{-\CRRA}$.

*Step 2. The value functions are a Cauchy sequence.*
Let $n\geq k+2$ and abbreviate $\TMapNbl_{t}^{n}\colon=\TMapNbl_{t}^{\MPCmin_{t_{n}},\MPCmax_{t_{n-1}}}$.
As in the proof of Theorem [2](#thm-convgtobellman), because the MPC bounds are non-increasing in $n$, $\nbl{\vFunc}_{t_{n}}=\TMapNbl_{t_{n}}^{n}\nbl{\vFunc}_{t_{n-1}}$ and $\nbl{\vFunc}_{t_{n-1}}=\TMapNbl_{t_{n-1}}^{n}\nbl{\vFunc}_{t_{n-2}}$.
By Theorem [6](#thm-cmapPositiveMinimum),

```{math}
:label: eq-CauchyPerturbed
:enumerator: 151
\Vert\nbl{\vFunc}_{t_{n}}-\nbl{\vFunc}_{t_{n-1}}\Vert_{\boundFunc}
\leq\Shrinker\Vert\nbl{\vFunc}_{t_{n-1}}-\nbl{\vFunc}_{t_{n-2}}\Vert_{\boundFunc}
+\Vert\TMapNbl_{t_{n}}^{n}\nbl{\vFunc}_{t_{n-2}}-\TMapNbl_{t_{n-1}}^{n}\nbl{\vFunc}_{t_{n-2}}\Vert_{\boundFunc}.
```

The two operators in the last term maximize, over the same band, objectives that differ only in the argument of $\nbl{\vFunc}_{t_{n-2}}$: $\nbl{\aNrm}\RNrmByGRnd+\tranShkNbl_{t_{n}+1}$ in one and $\nbl{\aNrm}\RNrmByGRnd+\tranShkNbl_{t_{n-1}+1}$ in the other.
In the worst event both arguments equal $\nbl{\aNrm}\RNrmByGRnd$.
Outside it both are at least $\tranShkNblMin$ and they differ by at most $\hNrmPes(\PermGroFac\permShkIndMin/\Rfree)^{n-2}$ (Lemma [6](#lemma-ExcessResources)(b),(d)).
By Step 1 the objectives therefore differ by at most $\DiscFac\Ex\PermGroFacRnd^{1-\CRRA}D\,\hNrmPes(\PermGroFac\permShkIndMin/\Rfree)^{n-2}$, and so do their maxima.
Since $\boundFunc\geq\zetaNbl$, the last term of [(151)](#eq-CauchyPerturbed) is at most $C(\PermGroFac\permShkIndMin/\Rfree)^{n-2}$ with $C\colon=\DiscFac\Ex\PermGroFacRnd^{1-\CRRA}D\,\hNrmPes/\zetaNbl$.
With $d_{n}\colon=\Vert\nbl{\vFunc}_{t_{n}}-\nbl{\vFunc}_{t_{n-1}}\Vert_{\boundFunc}$ this reads $d_{n}\leq\Shrinker d_{n-1}+C(\PermGroFac\permShkIndMin/\Rfree)^{n-2}$, and since $\Shrinker<1$ and $\PermGroFac\permShkIndMin/\Rfree<1$, $\sum_{n}d_{n}<\infty$.
So $\{\nbl{\vFunc}_{t_{n}}\}$ is a Cauchy sequence in the complete space $\mathcal{C}_{\boundFunc}(\Reals_{++},\Reals)$ and converges in the $\boundFunc$-norm to some $\nbl{\vFunc}$ in that space, which is (i).
As a limit of concave functions that are Lipschitz with constant $D$ on $[\tranShkNblMin,\infty)$, $\nbl{\vFunc}$ is concave and Lipschitz with constant $D$ there.

*Step 3. The limit solves the stationary problem, and the consumption functions converge.*
Fix $\nbl{\mNrm}>0$.
For $n>k$, by [(150)](#eq-cLowerUniform) and Lemma [7](#lemma-MPCPositiveMinimum), $\nbl{\cFunc}_{t_{n}}(\nbl{\mNrm})$ lies in the compact interval $K(\nbl{\mNrm})\colon=[\underline{\cFunc}(\nbl{\mNrm}),\MPCmax_{T-k}\nbl{\mNrm}]\subset(0,\nbl{\mNrm})$.
For $\cNrm\in(0,\nbl{\mNrm})$ let

```{math}
:enumerated: false
\begin{aligned}
\fFunc^{n}(\cNrm) & \colon=\uFunc(\cNrm)+\DiscFac\Ex[\PermGroFacRnd^{1-\CRRA}\nbl{\vFunc}_{t_{n}+1}(\RNrmByGRnd(\nbl{\mNrm}-\cNrm)+\tranShkNbl_{t_{n}+1})], \\
\fFunc(\cNrm) & \colon=\uFunc(\cNrm)+\DiscFac\Ex[\PermGroFacRnd^{1-\CRRA}\nbl{\vFunc}(\RNrmByGRnd(\nbl{\mNrm}-\cNrm)+\tranShkNbl)].
\end{aligned}
```

Then, using $\vert\nbl{\vFunc}_{t_{n}+1}-\nbl{\vFunc}\vert\leq\Vert\nbl{\vFunc}_{t_{n}+1}-\nbl{\vFunc}\Vert_{\boundFunc}\boundFunc$, the bound $\Ex[\PermGroFacRnd^{1-\CRRA}\boundFunc(\RNrmByGRnd\nbl{\aNrm}+\tranShkNbl_{t_{n}+1})]\leq\zetaNbl\Ex\PermGroFacRnd^{1-\CRRA}+(\Rfree\nbl{\aNrm})^{1-\CRRA}$, and the Lipschitz property of $\nbl{\vFunc}$ as in Step 2,

```{math}
:enumerated: false
\begin{aligned}
\vert\fFunc^{n}(\cNrm)-\fFunc(\cNrm)\vert & \leq\DiscFac\Vert\nbl{\vFunc}_{t_{n}+1}-\nbl{\vFunc}\Vert_{\boundFunc}\left(\zetaNbl\Ex\PermGroFacRnd^{1-\CRRA}+(\Rfree(\nbl{\mNrm}-\cNrm))^{1-\CRRA}\right) \\
& \qquad +\DiscFac\Ex\PermGroFacRnd^{1-\CRRA}D\,\hNrmPes\left(\frac{\PermGroFac\permShkIndMin}{\Rfree}\right)^{n-1},
\end{aligned}
```

which tends to zero uniformly on compact subsets of $(0,\nbl{\mNrm})$.
The function $\fFunc$ is continuous and, because $\nbl{\vFunc}$ is concave and $\uFunc$ strictly concave, strictly concave.
Let $\cNrm^{\ast}\in K(\nbl{\mNrm})$ be the limit of a convergent subsequence of $\nbl{\cFunc}_{t_{n}}(\nbl{\mNrm})$.
Since $\nbl{\cFunc}_{t_{n}}(\nbl{\mNrm})$ maximizes $\fFunc^{n}$ over $(0,\nbl{\mNrm})$, passing to the limit along the subsequence gives $\fFunc(\cNrm^{\ast})\geq\fFunc(\cNrm)$ for every $\cNrm\in(0,\nbl{\mNrm})$.
By strict concavity the maximizer is unique; call it $\nbl{\cFunc}(\nbl{\mNrm})$.
Every convergent subsequence has this limit, so $\nbl{\cFunc}_{t_{n}}(\nbl{\mNrm})\rightarrow\nbl{\cFunc}(\nbl{\mNrm})$, which is (iii), and $\nbl{\cFunc}(\nbl{\mNrm})\geq\underline{\cFunc}(\nbl{\mNrm})>0$.
Finally $\nbl{\vFunc}(\nbl{\mNrm})=\lim_{n}\nbl{\vFunc}_{t_{n}}(\nbl{\mNrm})=\lim_{n}\fFunc^{n}(\nbl{\cFunc}_{t_{n}}(\nbl{\mNrm}))=\fFunc(\nbl{\cFunc}(\nbl{\mNrm}))=\max_{\cNrm\in(0,\nbl{\mNrm})}\fFunc(\cNrm)=\TMapNbl\nbl{\vFunc}(\nbl{\mNrm})$, which is (ii).

*Step 4. The original variables.*
Fix $\mNrm>-\hNrmPes$.
For $n$ large, $\mNrm>-\hNrmPes_{t_{n}}$, and $\vFunc_{t_{n}}(\mNrm)=\nbl{\vFunc}_{t_{n}}(\mNrm+\hNrmPes_{t_{n}})$ with $\mNrm+\hNrmPes_{t_{n}}\rightarrow\mNrm+\hNrmPes>0$.
Convergence in the $\boundFunc$-norm implies uniform convergence on compact subsets of $\Reals_{++}$, and $\nbl{\vFunc}$ is continuous, so $\vFunc_{t_{n}}(\mNrm)\rightarrow\nbl{\vFunc}(\mNrm+\hNrmPes)$.
The functions $\nbl{\cFunc}_{t_{n}}$ are concave and converge point-wise on $\Reals_{++}$, hence uniformly on compact subsets (Theorem 10.8 in {cite:t}`Rockafellar1972`), so likewise $\cFunc_{t_{n}}(\mNrm)\rightarrow\nbl{\cFunc}(\mNrm+\hNrmPes)$.
:::

:::{prf:lemma} The Limiting Consumption Function
:label: lemma-MPCBoundsConvgPositiveMinimum
:enumerator: 8

Under the hypotheses of Theorem [7](#thm-existencePositiveMinimum), the limiting consumption function $\cFunc$ is non-decreasing (strictly increasing under return impatience) and concave on $(-\hNrmPes,\infty)$, satisfies the Euler equation $\cFunc(\mNrm)^{-\CRRA}=\Rfree\DiscFac\Ex[\PermGroFacRnd^{-\CRRA}\cFunc(\mNrm^{\nxt})^{-\CRRA}]$ with $\mNrm^{\nxt}=\RNrmByGRnd(\mNrm-\cFunc(\mNrm))+\tranShkAll$, and

```{math}
:label: eq-cBoundsLimitPositiveMinimum
:enumerator: 152
\lim_{\mNrm\rightarrow-\hNrmPes}\frac{\cFunc(\mNrm)}{\mNrm+\hNrmPes}=\MPCmax,\qquad
\lim_{\mNrm\rightarrow\infty}\frac{\cFunc(\mNrm)}{\mNrm}=\MPCmin,\qquad
\MPCmin\,(\mNrm+\hNrmPes)\leq\cFunc(\mNrm)\leq\MPCmax\,(\mNrm+\hNrmPes).
```

Its slope is nowhere below $\MPCmin$ or above $\MPCmax$.
:::

:::{prf:proof}

Concavity and monotonicity pass to the point-wise limit, and the inequalities in [(152)](#eq-cBoundsLimitPositiveMinimum) are the limits of [(143)](#eq-cBoundsPositiveMinimum).
The Euler equation follows as in Claim [6](#eq-EuelrStatC): the first order conditions of the finite-horizon problems converge term by term, the integrand being dominated because, for $n>k$, next period’s excess resources are at least $\tranShkNblMin$ outside the worst event and at least $(1-\MPCmax_{T-k})\nbl{\mNrm}\RNrmByG/\permShkIndMin$ in it, and consumption there is at least $\underline{\cFunc}$ of [(150)](#eq-cLowerUniform).
The two limits then follow from the Euler equation by the arguments of the proof of Lemma [2](#lemma-MPCBoundsConvg), with the decomposition [(144)](#eq-eFuncEulerPositiveMinimum) in place of [(67)](#eq-eFuncEulerMPCmax).
A concave function whose ratio to $\mNrm+\hNrmPes$ tends to $\MPCmax$ at the lower end and whose ratio to $\mNrm$ tends to $\MPCmin$ at the upper end has all its slopes in $[\MPCmin,\MPCmax]$.
:::

Two further bounds from the text carry over.
First, when [finite human wealth](#eq-FHWC2) and [return impatience](#RPFacDefn) hold, the perfect foresight solution remains an upper bound, $\cFunc(\mNrm)\leq(\mNrm-1+\hNrm)\MPCmin$.
The proof is by induction on the horizon: replace next period’s consumption function in the Euler equation by the (linear) perfect foresight rule and apply Jensen’s inequality, which needs only $\Ex[\permShk]=\Ex[\permShk\tranShkAll]=1$ and that the perfect foresight rule be positive wherever next period’s resources can fall; it is, because minimum human wealth is no greater than $\hNrm-1$.
Together with [(152)](#eq-cBoundsLimitPositiveMinimum), consumption lies between the perfect foresight consumption of a consumer who counts only minimum human wealth and that of one who counts all of human wealth.
Second, as income risk vanishes ($\IncUnemp\rightarrow 1$, $\permShkIndMin\rightarrow 1$), $\hNrmPes\rightarrow(\PermGroFac/\Rfree)/(1-\PermGroFac/\Rfree)=\hNrm-1$: the two bounds coincide, at the perfect foresight solution without a liquidity constraint.

(subsec-PositiveMinimumTargets)=
## Target and Pseudo-Target

Because $\mNrm$ can now be zero or negative, the definitions of Section [](#subsec-onetarget) are stated as differences, not ratios.
Let $\bar{\RNrmByGRnd}=\RNrmByG\Ex[\permShk^{-1}]$ as in [(33)](#eq-mTargImplicit), and for $\mNrm>-\hNrmPes$ let

```{math}
:label: eq-difFuncsPositiveMinimum
:enumerator: 153
\Ex_{t}[\mNrm_{t+1}]-\mNrm_{t}=\bar{\RNrmByGRnd}\,\aFunc(\mNrm_{t})+1-\mNrm_{t},\qquad
\Ex_{t}[\permShk_{t+1}\mNrm_{t+1}]-\mNrm_{t}=\RNrmByG\,\aFunc(\mNrm_{t})+1-\mNrm_{t},
```

where $\aFunc(\mNrm)=\mNrm-\cFunc(\mNrm)$.
(The second expression has the sign of $\Ex_{t}[\mLvl_{t+1}]-\PermGroFac\mLvl_{t}$.)

:::{prf:theorem} Buffer Stock Target
:label: thm-targetPositiveMinimum
:enumerator: 8

If the hypotheses of Theorem [7](#thm-existencePositiveMinimum) and [strong growth impatience](#GICMod) (Assumption [S.2](#ass-GICMod)) hold, there is a unique $\mTrgNrm\in(-\hNrmPes,\infty)$ such that $\Ex_{t}[\mNrm_{t+1}]=\mNrm_{t}$ if $\mNrm_{t}=\mTrgNrm$; moreover $\Ex_{t}[\mNrm_{t+1}]>\mNrm_{t}$ for $\mNrm_{t}\in(-\hNrmPes,\mTrgNrm)$ and $\Ex_{t}[\mNrm_{t+1}]<\mNrm_{t}$ for $\mNrm_{t}>\mTrgNrm$.
:::

:::{prf:theorem} Pseudo-Target
:label: thm-pseudoTargetPositiveMinimum
:enumerator: 9

If the hypotheses of Theorem [7](#thm-existencePositiveMinimum) and [growth impatience](#GICRaw) (Assumption [S.1](#ass-GICRaw)) hold, there is a unique $\mBalLvl\in(-\hNrmPes,\infty)$ such that $\Ex_{t}[\permShk_{t+1}\mNrm_{t+1}]=\mNrm_{t}$ if $\mNrm_{t}=\mBalLvl$; moreover $\Ex_{t}[\mLvl_{t+1}]>\PermGroFac\mLvl_{t}$ for $\mNrm_{t}\in(-\hNrmPes,\mBalLvl)$ and $\Ex_{t}[\mLvl_{t+1}]<\PermGroFac\mLvl_{t}$ for $\mNrm_{t}>\mBalLvl$.
:::

:::{prf:proof} Proof of Theorems [8](#thm-targetPositiveMinimum) and [9](#thm-pseudoTargetPositiveMinimum)

Both expressions in [(153)](#eq-difFuncsPositiveMinimum) are continuous in $\mNrm_{t}$.
*They are strictly decreasing.*
This is Part (iii) of the proof of Theorem [3](#thm-target) and Part (ii) of the proof of Theorem [4](#thm-MSSBalExists), which use only that $\cFunc$ is increasing and concave with slope at least $\MPCmin$ (Lemma [8](#lemma-MPCBoundsConvgPositiveMinimum)): for $\epsilon>0$ the forward difference of the first expression is at most $\epsilon(\bar{\RNrmByGRnd}(1-\MPCmin)-1)$, which is $\epsilon(\GPFacMod-1)<0$ when return impatience holds and $\epsilon(\bar{\RNrmByGRnd}-1)<0$ when it fails (Equations [(105)](#eq-GICStrRICfailst1)–[(106)](#eq-GICStrRICfailst2)); the same holds for the second expression with $\RNrmByG$ in place of $\bar{\RNrmByGRnd}$ and $\GPFacRaw$ in place of $\GPFacMod$.
*They are negative for large $\mNrm_{t}$,* by the same bounds.
*They are positive near the natural borrowing limit.*
In excess resources the first expression is $\Ex_{t}[\nbl{\mNrm}_{t+1}]-\nbl{\mNrm}_{t}=\bar{\RNrmByGRnd}\,\nbl{\aNrm}_{t}-\nbl{\mNrm}_{t}+\Ex[\tranShkNbl]$ and the second is $\RNrmByG\,\nbl{\aNrm}_{t}-\nbl{\mNrm}_{t}+\Ex[\permShk\tranShkNbl]$.
As $\mNrm_{t}\rightarrow-\hNrmPes$, $\nbl{\mNrm}_{t}\rightarrow 0$ and $\nbl{\aNrm}_{t}\rightarrow 0$, so they tend to $\Ex[\tranShkNbl]>0$ and $\Ex[\permShk\tranShkNbl]>0$ (Lemma [6](#lemma-ExcessResources)(a)).
The Intermediate Value Theorem gives a root of each, and strict monotonicity gives uniqueness and the signs on either side.
:::

In the text the consumer never ends a period with negative assets, so both targets exceed one (the mean of income) and the pseudo-target is the smaller.
Here neither need be true.

:::{prf:lemma} Borrowing at the Targets, and Their Order
:label: lemma-orderingPositiveMinimum
:enumerator: 9

Suppose the hypotheses of Theorem [8](#thm-targetPositiveMinimum) hold and $\permShk$ is not degenerate.
Then the following have the same sign (positive, zero, or negative):

```{math}
:enumerated: false
1-\cFunc(1),\qquad \mBalLvl-1,\qquad \mTrgNrm-1,\qquad \aFunc(\mBalLvl),\qquad \aFunc(\mTrgNrm),\qquad \mTrgNrm-\mBalLvl .
```
:::

:::{prf:proof}

Let $\Phi_{\RNrmByG}(\mNrm)=\RNrmByG\,\aFunc(\mNrm)+1-\mNrm$ and $\Phi_{\bar{\RNrmByGRnd}}(\mNrm)=\bar{\RNrmByGRnd}\,\aFunc(\mNrm)+1-\mNrm$, strictly decreasing with roots $\mBalLvl$ and $\mTrgNrm$.
Since $\Phi_{\RNrmByG}(1)=\RNrmByG(1-\cFunc(1))$, the root $\mBalLvl$ is above, at, or below one according to the sign of $1-\cFunc(1)$; likewise for $\mTrgNrm$.
At the roots, $\RNrmByG\,\aFunc(\mBalLvl)=\mBalLvl-1$ and $\bar{\RNrmByGRnd}\,\aFunc(\mTrgNrm)=\mTrgNrm-1$.
Finally $\Phi_{\bar{\RNrmByGRnd}}(\mBalLvl)=(\bar{\RNrmByGRnd}-\RNrmByG)\,\aFunc(\mBalLvl)$ with $\bar{\RNrmByGRnd}>\RNrmByG$ by Jensen’s inequality, so $\mTrgNrm$ is above, at, or below $\mBalLvl$ according to the sign of $\aFunc(\mBalLvl)$.
:::

So the question is whether a consumer who has no assets and receives mean income saves ($\cFunc(1)<1$) or borrows.
With $\IncUnemp=0$ such a consumer always saves, which gives Lemma [4](#lemma-orderingPartOne).
With $\IncUnemp>0$ an impatient consumer may borrow against minimum human wealth; the ‘buffer stock’ is then negative net worth, $\aFunc(\mTrgNrm)<0$, held at a positive distance $\aFunc(\mTrgNrm)+\hNrmPes$ from the borrowing limit, and the target lies *below* the pseudo-target.
If minimum human wealth is large enough the target $\mTrgNrm$ is itself negative (Table [6](#table-PositiveMinimumExample)).

Proposition [4](#prop-convgGrowth) also carries over, with the lower limit taken at the borrowing limit: $\lim_{\mNrm_{t}\rightarrow-\hNrmPes}\Ex_{t}[\cLvl_{t+1}/\cLvl_{t}]=\infty$, because $\cFunc(\mNrm_{t})\rightarrow 0$ while next period’s consumption is at least $\nbl{\cFunc}(\tranShkNblMin)>0$ outside the worst event; and under return impatience $\lim_{\mNrm_{t}\rightarrow\infty}\Ex_{t}[\cLvl_{t+1}/\cLvl_{t}]=\APFac$, by the proof in the text.

(subsec-PositiveMinimumAggregate)=
## Invariant Distributions and Aggregate Balanced Growth

The aggregate results of the text rest on {cite:t}`szeidlInvariant` and, through it, {cite:t}`harmenbergInvariant`.
Szeidl’s theorem for the buffer-stock model (his Proposition 3) assumes that the consumer cannot borrow and that the permanent and transitory shocks are independent; it covers a zero minimum income because non-negative saving then arises of itself.
With a positive minimum income and no artificial constraint, the consumer borrows; and in excess resources, where end-of-period assets are again non-negative, income $\tranShkNbl$ is no longer independent of the permanent shock (Lemma [6](#lemma-ExcessResources)(e)).
So neither result applies as stated.
Szeidl’s general result does: an increasing Markov process that is Feller, weakly mixing, and uniformly asymptotically tight has a unique invariant distribution, to which it converges from any initial distribution (his Theorem 1).
We verify its hypotheses for the process of excess resources under the limiting consumption rule,

```{math}
:label: eq-mNblProcess
:enumerator: 154
\nbl{\mNrm}_{t+1}=\nbl{\aFunc}(\nbl{\mNrm}_{t})\RNrmByG/\permShk_{t+1}+\tranShkNbl_{t+1},\qquad \nbl{\aFunc}(\nbl{\mNrm})\colon=\nbl{\mNrm}-\nbl{\cFunc}(\nbl{\mNrm}),\quad\nbl{\aFunc}(0)\colon=0,
```

on the state space $[0,\infty)$.

For the permanent-income-weighted distribution, let $\Harm{\mu}_{t}(A)\colon=\Ex[\permLvl_{t}\mathbf{1}\{\nbl{\mNrm}_{t}\in A\}]/\Ex[\permLvl_{t}]$ be the share of aggregate permanent income held by consumers with $\nbl{\mNrm}_{t}\in A$.
Because the shocks of period $t+1$ are independent of $(\permLvl_{t},\nbl{\mNrm}_{t})$ and $\Ex[\permShk]=1$,

```{math}
:label: eq-HarmTransition
:enumerator: 155
\Harm{\mu}_{t+1}(A)=\frac{\Ex[\permLvl_{t}\,\permShk_{t+1}\mathbf{1}\{\nbl{\mNrm}_{t+1}\in A\}]}{\Ex[\permLvl_{t}]}=\int\Harm{\mu}_{t}(d\nbl{\mNrm})\,\Ex\left[\permShk\,\mathbf{1}\{\nbl{\aFunc}(\nbl{\mNrm})\RNrmByG/\permShk+\tranShkNbl\in A\}\right].
```

That is, $\Harm{\mu}_{t}$ evolves as the distribution of the process [(154)](#eq-mNblProcess) does when the shocks are drawn from the ‘permanent-income-neutral’ measure $\Harm{\mathbb{P}}$ with $d\Harm{\mathbb{P}}=\permShk\,d\mathbb{P}$.
This is the content of {cite:t}`harmenbergInvariant`’s Theorem 1, obtained here directly; it does not require $\tranShkNbl$ to be independent of $\permShk$.

:::{prf:proposition} Invariant Distributions
:label: prop-invariantPositiveMinimum
:enumerator: 6

Let the hypotheses of Theorem [7](#thm-existencePositiveMinimum) and [return impatience](#RPFacDefn) (Assumption [L.3](#ass-RIC)) hold.

(i) If $\log\GPFacRaw<\Ex[\log\permShk]$ (Equation [(38)](#eq-GICSdl)), then $\mNrm_{t}$ has a unique invariant distribution, and its distribution converges to it from any initial distribution.

(ii) If $\log\GPFacRaw<\Ex[\permShk\log\permShk]$, the same is true of the permanent-income-weighted distribution $\Harm{\mu}_{t}$.

(iii) If [growth impatience](#GICRaw) holds ($\GPFacRaw<1$, which implies the condition in (ii)), the invariant permanent-income-weighted distribution has a finite mean, and in a population whose permanent-income-weighted distribution is the invariant one, aggregate consumption, market resources and assets are each a constant multiple of aggregate permanent income; in particular aggregate consumption grows by the factor $\PermGroFac$.
:::

:::{prf:proof}

*Increasing and Feller.*
$\nbl{\aFunc}$ is continuous and strictly increasing (the slopes of the concave function $\nbl{\cFunc}$ are at most $\MPCmax<1$), so next period’s state is a continuous increasing function of this period’s for every realization of the shocks.

*Uniformly asymptotically tight.*
By [(152)](#eq-cBoundsLimitPositiveMinimum), $\nbl{\aFunc}(\nbl{\mNrm})\leq(1-\MPCmin)\nbl{\mNrm}=\RPFac\nbl{\mNrm}$, so $\nbl{\mNrm}_{t+1}\leq \Lambda_{t+1}\nbl{\mNrm}_{t}+\tranShkNblMax$ with $\Lambda_{t+1}\colon=\GPFacRaw/\permShk_{t+1}$.
Iterating from $\nbl{\mNrm}_{0}=x$, $\nbl{\mNrm}_{n}\leq \Lambda_{n}\cdots \Lambda_{1}x+\tranShkNblMax\sum_{j=1}^{n}\Lambda_{n}\cdots \Lambda_{j+1}$, and the right-hand side has the same distribution as $\Lambda_{1}\cdots \Lambda_{n}x+\tranShkNblMax\sum_{j=1}^{n}\Lambda_{1}\cdots \Lambda_{j-1}$.
Under the condition in (i), $\Ex[\log\Lambda]<0$, so by the strong law of large numbers $(\Lambda_{1}\cdots \Lambda_{j})^{1/j}\rightarrow\exp(\Ex[\log\Lambda])<1$ almost surely; hence $\Lambda_{1}\cdots \Lambda_{n}x\rightarrow 0$ and $S\colon=\tranShkNblMax\sum_{j=1}^{\infty}\Lambda_{1}\cdots \Lambda_{j-1}<\infty$ almost surely.
Given $\varepsilon>0$ choose $b$ with $\mathbb{P}(S>b/2)<\varepsilon/2$; then $\limsup_{n}\mathbb{P}(\nbl{\mNrm}_{n}>b\mid\nbl{\mNrm}_{0}=x)\leq\varepsilon/2$ for every $x$, which is uniform asymptotic tightness with the compact set $[0,b]$.

*Weakly mixing.*
The condition in (i) implies $\GPFacRaw<\permShkIndMax$.
For $\permShk^{\ast}\in(\GPFacRaw,\permShkIndMax]$, which we will choose close to $\permShkIndMax$, let $J=[\permShk^{\ast},\permShkIndMax]$; $\mathbb{P}(\permShk\in J)>0$, taking $\permShkIndMax$ (without loss of generality) to be the largest point of the support of $\permShk$.
On the event $\{\permShk_{t+1}\in J,\ \tranShkAll_{t+1}=\IncUnemp\}$,
$\nbl{\mNrm}_{t+1}\leq g_{L}(\nbl{\mNrm}_{t})\colon=\nbl{\aFunc}(\nbl{\mNrm}_{t})\RNrmByG/\permShk^{\ast}+(\IncUnemp+\hNrmPes)(1-\permShkIndMin/\permShkIndMax)$,
and on $\{\permShk_{t+1}\in J,\ \tranShkAll_{t+1}\geq\IncEmpMin\}$,
$\nbl{\mNrm}_{t+1}\geq g_{H}(\nbl{\mNrm}_{t})\colon=\nbl{\aFunc}(\nbl{\mNrm}_{t})\RNrmByG/\permShkIndMax+(\IncEmpMin-\IncUnemp)+(\IncUnemp+\hNrmPes)(1-\permShkIndMin/\permShk^{\ast})$.
Both events have positive probability.
Both maps are continuous and non-decreasing with slope at most $\GPFacRaw/\permShk^{\ast}<1$, so each has a unique fixed point, $x_{L}$ and $x_{H}$, to which its iterates converge from any starting point.
Now $g_{H}(x)-g_{L}(x)=(\IncEmpMin-\IncUnemp)-(\nbl{\aFunc}(x)\RNrmByG+(\IncUnemp+\hNrmPes)\permShkIndMin)(1/\permShk^{\ast}-1/\permShkIndMax)$, and $x_{L}=g_{L}(x_{L})\leq(\GPFacRaw/\permShk^{\ast})x_{L}+\IncUnemp+\hNrmPes$ stays bounded as $\permShk^{\ast}\rightarrow\permShkIndMax$, so for $\permShk^{\ast}$ close enough to $\permShkIndMax$, $g_{H}(x_{L})>g_{L}(x_{L})=x_{L}$ and therefore $x_{H}>x_{L}$.
Pick $\bar{x}\in(x_{L},x_{H})$.
From any $x$, if the first event occurs $r$ times in a row then $\nbl{\mNrm}_{r}\leq g_{L}^{r}(x)<\bar{x}$ for $r$ large, and if the second occurs $r$ times in a row then $\nbl{\mNrm}_{r}\geq g_{H}^{r}(x)\geq g_{H}^{r}(0)>\bar{x}$ for $r$ large.
Each has positive probability, which is weak mixing.

Szeidl’s Theorem 1 now gives (i) for $\nbl{\mNrm}_{t}$, hence for $\mNrm_{t}=\nbl{\mNrm}_{t}-\hNrmPes$.
(The invariant distribution puts no mass on $\nbl{\mNrm}=0$: that point can be reached only from itself, and then only in the worst event, so its mass $\pi_{0}$ satisfies $\pi_{0}=\pWorst\pi_{0}$.)
For (ii), by [(155)](#eq-HarmTransition) it suffices to repeat the argument under $\Harm{\mathbb{P}}$.
The process is still increasing and Feller; the events used for mixing still have positive probability, because $\Harm{\mathbb{P}}$ and $\mathbb{P}$ have the same null sets; and tightness needs $\Harm{\Ex}[\log\Lambda]=\log\GPFacRaw-\Ex[\permShk\log\permShk]<0$.
For (iii), $\Ex[\permShk\log\permShk]\geq 0$ by Jensen’s inequality, so growth impatience implies the condition in (ii).
Under $\Harm{\mathbb{P}}$, $\Harm{\Ex}[\Lambda]=\Ex[\permShk\,\GPFacRaw/\permShk]=\GPFacRaw<1$, so $\Harm{\Ex}[\nbl{\mNrm}_{n}]\leq\GPFacRaw^{n}x+\tranShkNblMax/(1-\GPFacRaw)$, and the mean of the weak limit is at most $\tranShkNblMax/(1-\GPFacRaw)$.
With $\Harm{\mu}$ the invariant distribution, aggregate consumption is $\Ex[\permLvl_{t}\nbl{\cFunc}(\nbl{\mNrm}_{t})]=\Ex[\permLvl_{t}]\int\nbl{\cFunc}\,d\Harm{\mu}$, where $0<\int\nbl{\cFunc}\,d\Harm{\mu}\leq\MPCmax\int\nbl{\mNrm}\,d\Harm{\mu}<\infty$, and $\Ex[\permLvl_{t+1}]=\PermGroFac\Ex[\permLvl_{t}]$; market resources and assets are treated in the same way.
:::

Given these invariant distributions, the remaining statements of Section [](#subsec-cGroEqPermGroFacQ) and Section [](#subsec-Covariances) follow by the arguments given there, which use invariance, the independence of $\permShk$ and $\tranShkAll$ in the original variables (which is what makes aggregate noncapital income grow by $\PermGroFac$), and the finiteness of the cross-sectional means of $\vert\log\cNrm\vert$ and, for the covariances, of $\cNrm$.
The arguments for those means given in the footnotes there apply here to excess resources, with $\tranShkNbl$ in place of $\tranShkAll$ and $\nbl{\cFunc}(\nbl{\mNrm})\leq\MPCmax\nbl{\mNrm}$; the lower tail is simpler, because in the worst event $\permShk=\permShkIndMin$, so each step of a run of worst events multiplies excess resources by at least $(1-\MPCmax)\Rfree/(\PermGroFac\permShkIndMin)$.
One qualification concerns aggregate market resources and aggregate assets: each is a constant multiple of aggregate permanent income, but with borrowing the constant can be negative (or zero), so it is the level, not a growth factor, that should be compared across dates.

(subsec-PositiveMinimumNoWorstEvent)=
## When the Borrowing Limit Can Be Reached

Everything above relies on transformed income $\tranShkNbl_{t+1}$ being zero with positive probability, in the worst event: that is what keeps the consumer away from the borrowing limit and the maximal MPC below one.
In three problems $\tranShkNbl_{t+1}$ is positive with probability one:

(item-NoPointMass)=
(a) *No point mass.* Assumption [I.4](#ass-shocksPositiveMinimum) holds with $\IncUnemp>0$, except that $\permShkIndMin$ is the lowest point of the support of $\permShk$ and $\mathbb{P}(\permShk_{t}=\permShkIndMin)=0$.

(item-Restrained)=
(b) *The restrained consumer.* There is no unemployment event ($\tranShkAll_{t}=\tranShkEmp_{t}$), the permanent shock is as in [(a)](#item-NoPointMass) or as in Assumption [I.4](#ass-shocksPositiveMinimum), and the consumer may not borrow more than the minimum human wealth that some $\IncUnemp\in[0,\tranShkEmpMin)$ would support: $\aNrm_{t}\geq-\hNrmPes_{t}$, with $\hNrmPes_{t}$ from [(135)](#eq-hNrmMinRecursion).
With $\IncUnemp=0$ this is the restrained consumer of Section [](#subsubsec-deatonIsLimit).

(item-Artificial)=
(c) *No borrowing.* Assumption [I.4](#ass-shocksPositiveMinimum) holds with $\IncUnemp>0$, and the constraint $\cNrm_{t}\leq\mNrm_{t}$ of Problem [($\mathscr{P}_{L}$)](#eq-levelRecProblem) is kept in every period.

In [(a)](#item-NoPointMass) the limit $\aNrm_{t}=-\hNrmPes_{t}$ may itself be chosen: it leaves next period’s resources above the next limit by $\tranShkNbl_{t+1}$, which is positive with probability one, while any lower $\aNrm_{t}$ leaves them below it with positive probability (in the unemployment event with $\permShk_{t+1}$ close enough to $\permShkIndMin$).
So in all three problems, with resources measured from the limit ($\nbl{\mNrm}_{t}=\mNrm_{t}+\hNrmPes_{t}$, where in [(c)](#item-Artificial) we set $\hNrmPes_{t}\equiv 0$), the consumer solves

```{math}
:label: eq-veqnNoWorst
:enumerator: 156
\nbl{\vFunc}_{t}(\nbl{\mNrm}_{t})=\max_{0<\cNrm_{t}\leq\nbl{\mNrm}_{t}}~\uFunc(\cNrm_{t})+\DiscFac\Ex_{t}\left[\PermGroFacRnd_{t+1}^{1-\CRRA}\nbl{\vFunc}_{t+1}\left((\nbl{\mNrm}_{t}-\cNrm_{t})\RNrmByGRnd_{t+1}+\tranShkNbl_{t+1}\right)\right],\qquad \nbl{\vFunc}_{T}=\uFunc,
```

where $\tranShkNbl_{t+1}$ is given by [(139)](#eq-tranShkNbl) in [(a)](#item-NoPointMass), by [(139)](#eq-tranShkNbl) with $\tranShkEmp_{t+1}$ in place of $\tranShkAll_{t+1}$ in [(b)](#item-Restrained), and is $\tranShkAll_{t+1}$ itself in [(c)](#item-Artificial).
In each, income $\tranShkNbl_{t+1}$ is positive with probability one and bounded, by $\bar{y}\colon=\Max{\tranShkAll}+\hNrmPes$ when minimum human wealth is finite (with $\Max{\tranShkEmp}$ in place of $\Max{\tranShkAll}$ in [(b)](#item-Restrained), and $\hNrmPes=0$ in [(c)](#item-Artificial)); in [(a)](#item-NoPointMass) and [(b)](#item-Restrained) (with $\tranShkEmp$ in place of $\tranShkAll$ in the latter) it has property (d) of Lemma [6](#lemma-ExcessResources), and in [(c)](#item-Artificial) it does not depend on the horizon.
In [(b)](#item-Restrained) and [(c)](#item-Artificial) it is bounded away from zero (by $\tranShkEmpMin-\IncUnemp$ and by $\IncUnemp$); in [(a)](#item-NoPointMass) it is not, because it is $(\IncUnemp+\hNrmPes_{t+1})(1-\permShkIndMin/\permShk_{t+1})$ in the unemployment event.
Problem [(156)](#eq-veqnNoWorst) also makes sense when $\tranShkNbl_{t+1}\geq 0$ is zero with positive probability, if we set $\nbl{\vFunc}_{t+1}(0)=-\infty$: then the choice $\cNrm_{t}=\nbl{\mNrm}_{t}$ is never made, and [(156)](#eq-veqnNoWorst) is Problem [(140)](#eq-veqnNbl).
The next two lemmas are stated in that generality.

:::{prf:lemma} The Finite-Horizon Solution
:label: lemma-NoWorstFinite
:enumerator: 10

In Problem [(156)](#eq-veqnNoWorst), let $\PermGroFacRnd_{t+1}$ be bounded and bounded away from zero, let $\tranShkNbl_{t+1}\geq 0$ be bounded, and let $t<T$.

(i) The maximum is attained at a unique $\nbl{\cFunc}_{t}(\nbl{\mNrm})$; $\nbl{\cFunc}_{t}$ is continuous and strictly increasing and $\nbl{\aFunc}_{t}(\nbl{\mNrm})\colon=\nbl{\mNrm}-\nbl{\cFunc}_{t}(\nbl{\mNrm})$ is non-decreasing, so both have slopes between zero and one; $\nbl{\vFunc}_{t}$ is strictly increasing, strictly concave and differentiable, with $\nbl{\vFunc}_{t}^{\prime}=\uFunc^{\prime}(\nbl{\cFunc}_{t})$.

(ii) $\nbl{\cFunc}_{t}(\nbl{\mNrm})^{-\CRRA}\geq\Rfree\DiscFac\Ex_{t}[\PermGroFacRnd_{t+1}^{-\CRRA}\nbl{\cFunc}_{t+1}(\nbl{\mNrm}_{t+1})^{-\CRRA}]$, with equality if $\nbl{\cFunc}_{t}(\nbl{\mNrm})<\nbl{\mNrm}$.

(iii) $\MPCmin_{t}\nbl{\mNrm}\leq\nbl{\cFunc}_{t}(\nbl{\mNrm})$, with $\MPCmin_{t}$ from [(142)](#eq-MPCInvPositiveMinimum).

(iv) If $\tranShkNbl_{t+1}>0$ with probability one, then $\lim_{\nbl{\mNrm}\downarrow 0}\nbl{\cFunc}_{t}(\nbl{\mNrm})/\nbl{\mNrm}=1$, and $\nbl{\cFunc}_{t}(\nbl{\mNrm})=\nbl{\mNrm}$ exactly when $\nbl{\mNrm}\leq\nbl{\mNrm}_{\#,t}\colon=\left(\Rfree\DiscFac\Ex_{t}[\PermGroFacRnd_{t+1}^{-\CRRA}\nbl{\cFunc}_{t+1}(\tranShkNbl_{t+1})^{-\CRRA}]\right)^{-1/\CRRA}$.
This is positive if and only if $\Ex[\tranShkNbl_{t+1}^{-\CRRA}]<\infty$: always in [(b)](#item-Restrained) and [(c)](#item-Artificial), and in [(a)](#item-NoPointMass) if and only if $\Ex[(\permShk-\permShkIndMin)^{-\CRRA}]<\infty$.
:::

:::{prf:proof}

By backward induction; suppose $\nbl{\vFunc}_{t+1}$ is strictly increasing, strictly concave and differentiable with $\nbl{\vFunc}_{t+1}^{\prime}=\uFunc^{\prime}(\nbl{\cFunc}_{t+1})$ and $\nbl{\cFunc}_{t+1}(\nbl{\mNrm})\geq\MPCmin_{t+1}\nbl{\mNrm}$ (true at $T$, with $\MPCmin_{T}=1$).
Let $\mathfrak{v}_{t}(\nbl{\aNrm})\colon=\DiscFac\Ex_{t}[\PermGroFacRnd_{t+1}^{1-\CRRA}\nbl{\vFunc}_{t+1}(\nbl{\aNrm}\RNrmByGRnd_{t+1}+\tranShkNbl_{t+1})]$.
For $\nbl{\aNrm}>0$ next period’s resources are at least $\nbl{\aNrm}\Rfree/(\PermGroFac\permShkIndMax)$, so $\mathfrak{v}_{t}$ is finite, strictly increasing and strictly concave there, and differentiable with $\mathfrak{v}_{t}^{\prime}(\nbl{\aNrm})=\Rfree\DiscFac\Ex_{t}[\PermGroFacRnd_{t+1}^{-\CRRA}\nbl{\cFunc}_{t+1}(\nbl{\mNrm}_{t+1})^{-\CRRA}]$ by dominated convergence; $\mathfrak{v}_{t}(0)$ and $\mathfrak{v}_{t}^{\prime}(0+)$ are monotone limits, possibly $-\infty$ and $+\infty$.
The objective $\uFunc(\cNrm)+\mathfrak{v}_{t}(\nbl{\mNrm}-\cNrm)$ is strictly concave in $\cNrm$, tends to $-\infty$ as $\cNrm\downarrow 0$, and is upper semicontinuous at $\cNrm=\nbl{\mNrm}$, so it has a unique maximizer, which equals $\nbl{\mNrm}$ if and only if $\uFunc^{\prime}(\nbl{\mNrm})\geq\mathfrak{v}_{t}^{\prime}(0+)$; this gives (ii).
It is jointly concave in $(\nbl{\mNrm},\cNrm)$ on a convex set, so $\nbl{\vFunc}_{t}$ is strictly concave, and it is differentiable with $\nbl{\vFunc}_{t}^{\prime}=\uFunc^{\prime}(\nbl{\cFunc}_{t})$ because it lies above the differentiable function $\uFunc(\nbl{\cFunc}_{t}(\nbl{\mNrm})+y-\nbl{\mNrm})+\mathfrak{v}_{t}(\nbl{\aFunc}_{t}(\nbl{\mNrm}))$ of $y$ and touches it at $y=\nbl{\mNrm}$, while a concave function with a differentiable minorant that touches it at a point is differentiable there.
Monotonicity of $\nbl{\cFunc}_{t}$ and $\nbl{\aFunc}_{t}$ follows from (ii), because $\uFunc^{\prime}$ and $\mathfrak{v}_{t}^{\prime}$ are strictly decreasing; this is (i).
For (iii): if $\nbl{\cFunc}_{t}(\nbl{\mNrm})<\nbl{\mNrm}$, then by (ii) and $\nbl{\cFunc}_{t+1}(\nbl{\mNrm}_{t+1})\geq\MPCmin_{t+1}\nbl{\aNrm}\Rfree/\PermGroFacRnd_{t+1}$, $\nbl{\cFunc}_{t}^{-\CRRA}\leq\Rfree\DiscFac(\MPCmin_{t+1}\Rfree\nbl{\aNrm})^{-\CRRA}$, that is, $\nbl{\cFunc}_{t}\geq\MPCmin_{t+1}(\nbl{\mNrm}-\nbl{\cFunc}_{t})/\RPFac$, which rearranges to $\nbl{\cFunc}_{t}\geq\MPCmin_{t}\nbl{\mNrm}$.
For (iv): suppose $\nbl{\aFunc}_{t}(x_{j})\geq\delta x_{j}$ along a sequence $x_{j}\downarrow 0$ with $\delta>0$.
Multiplying the equality in (ii) by $x_{j}^{\CRRA}$ gives $(\nbl{\cFunc}_{t}(x_{j})/x_{j})^{-\CRRA}=\Rfree\DiscFac\Ex_{t}[\PermGroFacRnd^{-\CRRA}(\nbl{\cFunc}_{t+1}(\nbl{\mNrm}_{t+1})/x_{j})^{-\CRRA}]$.
The left side is at least one.
On the right, $\nbl{\cFunc}_{t+1}(\nbl{\mNrm}_{t+1})/x_{j}\geq\MPCmin_{t+1}(\delta\Rfree/\PermGroFacRnd+\tranShkNbl_{t+1}/x_{j})$, which bounds the integrand and tends to infinity with probability one, so the right side tends to zero: a contradiction.
The characterization of $\nbl{\mNrm}_{\#,t}$ is the condition $\uFunc^{\prime}(\nbl{\mNrm})\geq\mathfrak{v}_{t}^{\prime}(0+)$, with $\mathfrak{v}_{t}^{\prime}(0+)=\Rfree\DiscFac\Ex_{t}[\PermGroFacRnd^{-\CRRA}\nbl{\cFunc}_{t+1}(\tranShkNbl_{t+1})^{-\CRRA}]$ by monotone convergence; it is finite exactly when $\Ex[\tranShkNbl_{t+1}^{-\CRRA}]$ is, because $\MPCmin_{t+1}\tranShkNbl_{t+1}\leq\nbl{\cFunc}_{t+1}(\tranShkNbl_{t+1})\leq\tranShkNbl_{t+1}$.
In [(a)](#item-NoPointMass), $\tranShkNbl_{t+1}$ is bounded away from zero outside the unemployment event and equals $(\IncUnemp+\hNrmPes_{t+1})(\permShk_{t+1}-\permShkIndMin)/\permShk_{t+1}$ in it.
:::

:::{prf:lemma} Continuity in the Income Process
:label: lemma-ContinuityIncome
:enumerator: 11

For $k=1,2,\ldots,\infty$ let $\nbl{\cFunc}_{t}^{k}$ and $\nbl{\vFunc}_{t}^{k}$ solve Problem [(156)](#eq-veqnNoWorst) with the same $\DiscFac$, $\Rfree$, $\CRRA$ and $T$, and with shocks $\PermGroFacRnd_{t+1}^{k}$ and $\tranShkNbl_{t+1}^{k}$ defined on one probability space.
Suppose the $\PermGroFacRnd^{k}$ lie in a common compact subset of $\Reals_{++}$, the $\tranShkNbl^{k}\geq 0$ below a common bound, and $\PermGroFacRnd_{t+1}^{k}\rightarrow\PermGroFacRnd_{t+1}^{\infty}$ and $\tranShkNbl_{t+1}^{k}\rightarrow\tranShkNbl_{t+1}^{\infty}$ with probability one for each $t$.
Then $\nbl{\cFunc}_{t}^{k}(\nbl{\mNrm})\rightarrow\nbl{\cFunc}_{t}^{\infty}(\nbl{\mNrm})$ and $\nbl{\vFunc}_{t}^{k}(\nbl{\mNrm})\rightarrow\nbl{\vFunc}_{t}^{\infty}(\nbl{\mNrm})$ for every $t\leq T$ and $\nbl{\mNrm}>0$.
:::

:::{prf:proof}

By backward induction from $\nbl{\cFunc}_{T}^{k}(\nbl{\mNrm})=\nbl{\mNrm}$.
If $\nbl{\cFunc}_{t+1}^{k}\rightarrow\nbl{\cFunc}_{t+1}^{\infty}$ point-wise, the convergence is uniform on compact subsets of $\Reals_{++}$, because the functions are non-decreasing and the limit is continuous.
For fixed $\nbl{\aNrm}>0$, next period’s resources then converge with probability one and stay in a compact subset of $\Reals_{++}$, and the integrand of $\mathfrak{v}_{t}^{k\prime}(\nbl{\aNrm})$ is at most $\PermGroFacRnd^{-\CRRA}(\MPCmin_{t+1}\nbl{\aNrm}\Rfree/\PermGroFacRnd)^{-\CRRA}$ (Lemma [10](#lemma-NoWorstFinite)(iii)), so $\mathfrak{v}_{t}^{k\prime}(\nbl{\aNrm})\rightarrow\mathfrak{v}_{t}^{\infty\prime}(\nbl{\aNrm})$ by bounded convergence.
End-of-period assets at $\nbl{\mNrm}$ are zero if $\Phi_{k}(0+)\geq 0$ and otherwise the root of $\Phi_{k}(\nbl{\aNrm})\colon=\uFunc^{\prime}(\nbl{\mNrm}-\nbl{\aNrm})-\mathfrak{v}_{t}^{k\prime}(\nbl{\aNrm})$, which is strictly increasing on $(0,\nbl{\mNrm})$; strictly increasing functions that converge point-wise to a continuous strictly increasing limit have roots (or zero) converging to the limit’s, so $\nbl{\cFunc}_{t}^{k}(\nbl{\mNrm})\rightarrow\nbl{\cFunc}_{t}^{\infty}(\nbl{\mNrm})$.
For values: consuming half of resources in every period before $T$ is feasible and yields at least $-K\nbl{\mNrm}^{1-\CRRA}$, with $K$ depending only on $T-t$ and on the bounds on $\PermGroFacRnd$, so $\nbl{\vFunc}_{t}^{k}(\nbl{\mNrm})\rightarrow 0$ as $\nbl{\mNrm}\rightarrow\infty$ and $\nbl{\vFunc}_{t}^{k}(\nbl{\mNrm})=-\int_{\nbl{\mNrm}}^{\infty}\uFunc^{\prime}(\nbl{\cFunc}_{t}^{k}(y))\,dy$; the integrand converges and is at most $(\MPCmin_{t}y)^{-\CRRA}$, which is integrable because $\CRRA>1$.
:::

:::{prf:corollary}
:label: coro-ConcaveNoWorst
:enumerator: 1

In [(a)](#item-NoPointMass), [(b)](#item-Restrained) and [(c)](#item-Artificial), each $\nbl{\cFunc}_{t}$ is concave.
:::

:::{prf:proof}

Each is the limit, in the sense of Lemma [11](#lemma-ContinuityIncome), of problems whose consumption functions are concave by Proposition [5](#prop-cfuncpropPositiveMinimum) or Proposition [3](#prop-cfuncprop), and a point-wise limit of concave functions is concave.
For [(a)](#item-NoPointMass): replace $\permShk$ by $\permShkIndMin$ wherever $\permShk\leq\permShkIndMin+1/k$; after dividing the result by its mean and multiplying $\PermGroFac$ by that mean, the permanent shock satisfies Assumption [I.4](#ass-shocksPositiveMinimum) with the same $\PermGroFac\permShkIndMin$, hence the same $\hNrmPes_{t}$, and $\PermGroFacRnd$ and $\tranShkNbl$ converge with probability one because $\permShk>\permShkIndMin$ with probability one.
For [(b)](#item-Restrained): the problem of this appendix with unemployment probability $1/k$ (the problem of the text if $\IncUnemp=0$), with the same replacement if $\permShk$ has no point mass; the proof of part (i) of Theorem [11](#thm-LiqConstrLimitPositiveMinimum) below, which uses only Lemma [11](#lemma-ContinuityIncome), spells out the convergence.
For [(c)](#item-Artificial): the problem of the text with zero-income probability $1/k$ and with the whole of $\tranShkAll$, which has mean one and a positive lowest value, in the role of $\tranShkEmp$; in that problem the consumer cannot borrow, and its income converges to $\tranShkAll$.
:::

So in all three problems $\nbl{\cFunc}_{t}$ is concave, with slopes between $\MPCmin_{t}$ and one; it equals $\nbl{\mNrm}$ near zero when $\Ex[\tranShkNbl_{t+1}^{-\CRRA}]<\infty$, and otherwise is below it with a slope that tends to one there.
The maximal MPC is one: in the notation of Lemma [7](#lemma-MPCPositiveMinimum), $\MPCmax_{t}=1$ at every horizon before the last, which is the second recursion of [(142)](#eq-MPCInvPositiveMinimum) with $\pWorst$ replaced by $\mathbb{P}(\tranShkNbl_{t+1}=0)=0$.
The minimal MPC is as before, by the argument of Part (1.) of the proof of Lemma [1](#lemm-MPC).
The existence proof above bounds next period’s resources, in the event in which $\tranShkNbl_{t+1}=0$, by means of a maximal MPC below one; that bound is not available here.
The next theorem uses a different bound, and needs neither [(141)](#eq-WRICWorst) nor return impatience.

:::{prf:theorem} Existence When the Borrowing Limit Can Be Reached
:label: thm-existenceNoWorst
:enumerator: 10

In [(a)](#item-NoPointMass), [(b)](#item-Restrained) or [(c)](#item-Artificial), let [finite value of autarky](#ass-FVAC) hold and, in [(a)](#item-NoPointMass) and [(b)](#item-Restrained), let minimum human wealth be finite (Condition [(137)](#eq-FiniteMinHumanWealth)).
Then $\nbl{\vFunc}_{T-n}$ converges in a weighted norm, and $\nbl{\cFunc}_{T-n}$ point-wise, to the value and consumption functions of the stationary problem with income $\tranShkNbl$, and the limits in the original variables exist for every $\mNrm>-\hNrmPes$, as in Theorem [7](#thm-existencePositiveMinimum).
The limiting consumption function is concave and non-decreasing with slopes between $\MPCmin$ and one, satisfies $\nbl{\cFunc}(\nbl{\mNrm})/\nbl{\mNrm}\rightarrow 1$ as $\nbl{\mNrm}\downarrow 0$ and $\nbl{\cFunc}(\nbl{\mNrm})/\nbl{\mNrm}\rightarrow\MPCmin$ as $\nbl{\mNrm}\rightarrow\infty$, and satisfies the Euler equation $\cFunc(\mNrm)^{-\CRRA}=\Rfree\DiscFac\Ex[\PermGroFacRnd^{-\CRRA}\cFunc(\mNrm^{\nxt})^{-\CRRA}]$ wherever $\cFunc(\mNrm)<\mNrm+\hNrmPes$.
:::

:::{prf:proof}

Write $\tranShkNbl^{(n)}$ for the income of the period after $T-n$, so that $\tranShkNbl^{(1)}=\tranShkNbl_{T}$ and $\tranShkNbl^{(n)}\uparrow\tranShkNbl$; in [(c)](#item-Artificial) all of them equal $\tranShkAll$, and below $\PermGroFac\permShkIndMin/\Rfree$ is to be read as zero there and when $\IncUnemp=0$.
The bound $\bar{y}$ on $\tranShkNbl$ is the one defined after [(156)](#eq-veqnNoWorst).
From [(135)](#eq-hNrmMinRecursion), $\IncUnemp+\hNrmPes_{T}=(1-\PermGroFac\permShkIndMin/\Rfree)(\IncUnemp+\hNrmPes)$ and $(\IncUnemp+\hNrmPes_{T-n+1})/(\IncUnemp+\hNrmPes_{T-n+2})\leq 1+(\PermGroFac\permShkIndMin/\Rfree)^{n-1}$, so, since $\tranShkNbl^{(n)}$ is the sum of a term that does not depend on $n$ and one proportional to $\IncUnemp+\hNrmPes_{T-n+1}$,

```{math}
:label: eq-IncomeHorizonBounds
:enumerator: 157
\left(1-\frac{\PermGroFac\permShkIndMin}{\Rfree}\right)\tranShkNbl\leq\tranShkNbl^{(1)}\leq\tranShkNbl^{(n-1)}\leq\tranShkNbl^{(n)}\leq\left(1+\left(\frac{\PermGroFac\permShkIndMin}{\Rfree}\right)^{n-1}\right)\tranShkNbl^{(n-1)},\qquad\tranShkNbl\leq\bar{y}.
```

*Step 1. An upper bound on consumption.*
Let $g(\nbl{\aNrm})\colon=\Ex[(\Rfree\nbl{\aNrm}+\PermGroFacRnd\tranShkNbl)^{-\CRRA}]$ and let $\hat{\cFunc}(\nbl{\mNrm})$ solve $\hat{\cFunc}^{-\CRRA}=\Rfree\DiscFac g(\nbl{\mNrm}-\hat{\cFunc})$, or be $\nbl{\mNrm}$ if $\nbl{\mNrm}^{-\CRRA}\geq\Rfree\DiscFac g(0)$: the consumption function of the next-to-last period for a consumer whose income is the largest one, $\tranShkNbl$.
Write $\hat{\aFunc}(\nbl{\mNrm})\colon=\nbl{\mNrm}-\hat{\cFunc}(\nbl{\mNrm})$, which is non-decreasing.
Since $\nbl{\cFunc}_{t+1}(\nbl{\mNrm}_{t+1})\leq\nbl{\mNrm}_{t+1}$ and $\tranShkNbl_{t+1}\leq\tranShkNbl$, Lemma [10](#lemma-NoWorstFinite)(ii) gives $\nbl{\cFunc}_{t}^{-\CRRA}\geq\Rfree\DiscFac g(\nbl{\mNrm}-\nbl{\cFunc}_{t})$, so $\nbl{\cFunc}_{t}\leq\hat{\cFunc}$ for every $t<T$.
Also $g(\nbl{\aNrm})\leq(\Rfree\nbl{\aNrm})^{-\CRRA}$, which gives $\hat{\cFunc}(\nbl{\mNrm})\geq\nbl{\mNrm}/(1+\RPFac)$, and $g(\hat{\aFunc}(\nbl{\mNrm}))\leq\hat{\cFunc}(\nbl{\mNrm})^{-\CRRA}/(\Rfree\DiscFac)$.

*Step 2. The key inequality.*
Let $\nbl{\aNrm}\geq\hat{\aFunc}(\nbl{\mNrm})$, let $\nbl{\mNrm}^{\nxt}=\nbl{\aNrm}\RNrmByGRnd+\tranShkNbl^{(n)}$ for any $n$, and for $\delta>0$ let $D_{\delta}=\{\tranShkNbl^{(1)}\leq\delta\}$ and $q_{\delta}=\mathbb{P}(D_{\delta})$.
Then $(\PermGroFacRnd\nbl{\mNrm}^{\nxt})^{1-\CRRA}\leq(\Rfree\hat{\aFunc}+\PermGroFacRnd\tranShkNbl^{(1)})^{1-\CRRA}$.
Outside $D_{\delta}$ this is at most $(\PermGroFacRnd\delta)^{1-\CRRA}$.
On $D_{\delta}$, by [(157)](#eq-IncomeHorizonBounds) it is at most $(1-\PermGroFac\permShkIndMin/\Rfree)^{1-\CRRA}(\Rfree\hat{\aFunc}+\PermGroFacRnd\tranShkNbl)^{1-\CRRA}$, and by Hölder’s inequality with exponents $\CRRA/(\CRRA-1)$ and $\CRRA$, $\Ex[(\Rfree\hat{\aFunc}+\PermGroFacRnd\tranShkNbl)^{1-\CRRA}\mathbf{1}_{D_{\delta}}]\leq g(\hat{\aFunc})^{(\CRRA-1)/\CRRA}q_{\delta}^{1/\CRRA}$.
With Step 1 and $\DiscFac(\Rfree\DiscFac)^{-(\CRRA-1)/\CRRA}=\RPFac$,

```{math}
:label: eq-KeyNoWorst
:enumerator: 158
\DiscFac\Ex\left[\PermGroFacRnd^{1-\CRRA}(\nbl{\mNrm}^{\nxt})^{1-\CRRA}\right]\leq\RPFac\left(1-\frac{\PermGroFac\permShkIndMin}{\Rfree}\right)^{1-\CRRA}(1+\RPFac)^{\CRRA-1}q_{\delta}^{1/\CRRA}\,\nbl{\mNrm}^{1-\CRRA}+\DiscFac\Ex[\PermGroFacRnd^{1-\CRRA}]\,\delta^{1-\CRRA}.
```

Because $\tranShkNbl^{(1)}>0$ with probability one, $q_{\delta}\rightarrow 0$ as $\delta\rightarrow 0$.
So we can fix $\Shrinker\in(\DiscFac\Ex[\PermGroFacRnd^{1-\CRRA}],1)$, which finite value of autarky allows, then $\delta>0$ that makes the first coefficient in [(158)](#eq-KeyNoWorst) at most $\Shrinker$, and then $\zeta=\DiscFac\Ex[\PermGroFacRnd^{1-\CRRA}]\delta^{1-\CRRA}/(\Shrinker-\DiscFac\Ex[\PermGroFacRnd^{1-\CRRA}])$.
With $\boundFunc(x)=\zeta+x^{1-\CRRA}$ (a constant $\zeta$ particular to this proof), [(158)](#eq-KeyNoWorst) gives $\DiscFac\Ex[\PermGroFacRnd^{1-\CRRA}\boundFunc(\nbl{\mNrm}^{\nxt})]\leq\Shrinker\boundFunc(\nbl{\mNrm})$ for every $\nbl{\aNrm}\geq\hat{\aFunc}(\nbl{\mNrm})$ and every horizon.

*Step 3. Bounds that do not depend on the horizon.*
Let $B=(1+\RPFac)^{\CRRA-1}/((\CRRA-1)(1-\Shrinker))$.
Then $\vert\nbl{\vFunc}_{t}\vert\leq B\boundFunc$ for every $t$: at $T$ because $B\geq 1/(\CRRA-1)$, and before $T$ by following $\hat{\cFunc}$ for one period and applying Step 2, since $\uFunc(\hat{\cFunc}(\nbl{\mNrm}))\geq-(1+\RPFac)^{\CRRA-1}\nbl{\mNrm}^{1-\CRRA}/(\CRRA-1)$.
Since continuation values are negative, $\uFunc(\nbl{\cFunc}_{t})>\nbl{\vFunc}_{t}\geq-B\boundFunc$, so $\nbl{\cFunc}_{t}\geq\underline{\cFunc}\colon=((\CRRA-1)B\boundFunc)^{-1/(\CRRA-1)}$ and $\nbl{\vFunc}_{t}^{\prime}\leq\underline{\cFunc}^{-\CRRA}$; both bounds hold at $T$ too.
For $n\geq 1$ let $\TMapNbl_{n}$ be the operator that maximizes the objective of [(156)](#eq-veqnNoWorst), with income $\tranShkNbl^{(n)}$, over $\cNrm\in[\underline{\cFunc}(\nbl{\mNrm}),\hat{\cFunc}(\nbl{\mNrm})]$.
Then $\nbl{\vFunc}_{T-n}=\TMapNbl_{n}\nbl{\vFunc}_{T-n+1}$, and by Step 2 and Theorem [5](#thm-Boyd) each $\TMapNbl_{n}$ is a contraction with modulus $\Shrinker$ on the continuous functions in $\mathcal{C}_{\boundFunc}(\Reals_{++},\Reals)$; the objective is jointly continuous in $(\nbl{\mNrm},\cNrm)$ on the band by dominated convergence, because for $\nbl{\mNrm}\geq\nbl{\mNrm}_{0}$ next period’s resources there are at least $\hat{\aFunc}(\nbl{\mNrm}_{0})\RNrmByGRnd+\tranShkNbl^{(1)}$ ($\hat{\aFunc}$ being non-decreasing), whose $\boundFunc$ has finite expectation by Step 2.

*Step 4. The value functions are a Cauchy sequence.*
For $n\geq 2$, as in [(151)](#eq-CauchyPerturbed), $d_{n}\colon=\Vert\nbl{\vFunc}_{T-n}-\nbl{\vFunc}_{T-n+1}\Vert_{\boundFunc}\leq\Shrinker d_{n-1}+\Vert(\TMapNbl_{n}-\TMapNbl_{n-1})\nbl{\vFunc}_{T-n+2}\Vert_{\boundFunc}$.
The two operators have the same band and differ only in the argument of $f\colon=\nbl{\vFunc}_{T-n+2}$: $x_{n}=\nbl{\aNrm}\RNrmByGRnd+\tranShkNbl^{(n)}$ against $x_{n-1}$.
By [(157)](#eq-IncomeHorizonBounds), with $\epsilon_{n}=(\PermGroFac\permShkIndMin/\Rfree)^{n-1}$, $0\leq x_{n}-x_{n-1}\leq\epsilon_{n}\min\{x_{n-1},\bar{y}\}$, so by concavity and Step 3

```{math}
:enumerated: false
0\leq f(x_{n})-f(x_{n-1})\leq\underline{\cFunc}(x_{n-1})^{-\CRRA}\epsilon_{n}\min\{x_{n-1},\bar{y}\}\leq\epsilon_{n}C\boundFunc(x_{n-1}),
```

with $C\colon=((\CRRA-1)B)^{\CRRA/(\CRRA-1)}(1+\zeta)^{1/(\CRRA-1)}\max\{1,\bar{y}\}$, using $\boundFunc(x)\leq(1+\zeta)x^{1-\CRRA}$ for $x\leq 1$ and $\boundFunc(x)\leq 1+\zeta$ for $x\geq 1$.
By Step 2 the objectives, and hence their maxima, differ by at most $\Shrinker C\epsilon_{n}\boundFunc(\nbl{\mNrm})$.
So $d_{n}\leq\Shrinker d_{n-1}+\Shrinker C(\PermGroFac\permShkIndMin/\Rfree)^{n-1}$, and $\sum_{n}d_{n}<\infty$ because $\PermGroFac\permShkIndMin<\Rfree$: the sequence converges in the $\boundFunc$-norm to some $\nbl{\vFunc}$, which is concave and non-decreasing and satisfies $\nbl{\vFunc}(x_{\infty})-\nbl{\vFunc}(x_{n})\leq C\epsilon_{n}^{\prime}\boundFunc(x_{n})$ for its own perturbations, with $\epsilon_{n}^{\prime}\rightarrow 0$.

*Step 5. The limit.*
Step 3 of the proof of Theorem [7](#thm-existencePositiveMinimum) now applies on the band $[\underline{\cFunc}(\nbl{\mNrm}),\hat{\cFunc}(\nbl{\mNrm})]$, which is compact but may contain $\cNrm=\nbl{\mNrm}$: on it the objectives converge uniformly, by Step 2 and the last inequality of Step 4; off it they converge point-wise on $(0,\nbl{\mNrm})$; and at $\cNrm=\nbl{\mNrm}$ the limit objective is the limit of its values as $\cNrm\uparrow\nbl{\mNrm}$, by monotone convergence.
So the consumption functions converge to the unique maximizer of the stationary problem, and $\nbl{\vFunc}$ is its value.
Since $\nbl{\vFunc}$ is a fixed point, the arguments of Lemma [10](#lemma-NoWorstFinite) for (ii), (iv) and differentiability apply to the stationary problem; they need $\nbl{\vFunc}$ to be concave, not strictly concave, and in (iv) the bound $\underline{\cFunc}(y)\geq((\CRRA-1)B(1+\zeta))^{-1/(\CRRA-1)}\min\{y,1\}$ takes the place of $\MPCmin_{t+1}y$.
This gives the shape of $\nbl{\cFunc}$ near zero and the Euler equation.
The limit at infinity follows from the Euler equation as in Lemma [8](#lemma-MPCBoundsConvgPositiveMinimum), except that the integrand is dominated for $\nbl{\mNrm}\geq\nbl{\mNrm}_{0}$, with $\nbl{\mNrm}_{0}$ above the region where the limit binds, by means of $\nbl{\aFunc}(\nbl{\mNrm})\geq(1-\nbl{\cFunc}(\nbl{\mNrm}_{0})/\nbl{\mNrm}_{0})\nbl{\mNrm}$ (the ratio $\nbl{\cFunc}/\nbl{\mNrm}$ being non-increasing) in place of the bound from $\MPCmax<1$.
The original variables follow as in Step 4 of the proof of Theorem [7](#thm-existencePositiveMinimum).
:::

:::{prf:proposition} Targets and Aggregates When the Borrowing Limit Can Be Reached
:label: prop-NoWorstTargets
:enumerator: 7

Under the hypotheses of Theorem [10](#thm-existenceNoWorst), Theorems [8](#thm-targetPositiveMinimum) and [9](#thm-pseudoTargetPositiveMinimum), Lemma [9](#lemma-orderingPositiveMinimum) and Proposition [6](#prop-invariantPositiveMinimum) hold for [(a)](#item-NoPointMass), [(b)](#item-Restrained) and [(c)](#item-Artificial), under the same additional conditions; in [(b)](#item-Restrained) the statements about invariant distributions also require that $\tranShkEmp$ not be degenerate.
In [(c)](#item-Artificial) the consumer never borrows, so both targets are at least one, and both equal one if the constraint binds at $\mNrm=1$.
:::

:::{prf:proof}

The proofs given above use of the consumption function only that it is continuous, concave and non-decreasing with slopes between $\MPCmin$ and one, and of income only that it is bounded with a positive mean; Theorem [10](#thm-existenceNoWorst) supplies the first.
For the invariant distributions, the process [(154)](#eq-mNblProcess) is still increasing (Szeidl’s theorem needs only that next period’s state be non-decreasing in this period’s), its state never reaches zero, and the events used for mixing have positive probability: in [(a)](#item-NoPointMass) and [(c)](#item-Artificial) they are those used in the proof of Proposition [6](#prop-invariantPositiveMinimum), and in [(b)](#item-Restrained) the events $\{\tranShkEmp\leq\tranShkEmpMin+\eta\}$ and $\{\tranShkEmp\geq\Max{\tranShkEmp}-\eta\}$, for small $\eta>0$ and with $\tranShkEmpMin$ and $\Max{\tranShkEmp}$ taken to be the lowest and highest points of the support of $\tranShkEmp$, take the places of the unemployment event and its complement.
In [(c)](#item-Artificial), $\aFunc\geq 0$ gives $\cFunc(1)\leq 1$, so the six quantities of Lemma [9](#lemma-orderingPositiveMinimum) are non-negative.
:::

(subsec-PositiveMinimumLiqConstr)=
## Liquidity Constraints

#### The liquidity constrained solution as a limit.

Section [](#subsubsec-deatonIsLimit) and Appendix [](#sec-LiqConstrAsLimit) argue that, with a zero minimum income, the solution approaches that of a consumer with no zero-income event who cannot borrow ($\aNrm_{t}\geq 0$) as $\pZero\downarrow 0$.
With a positive minimum income the counterpart is the restrained consumer of problem [(b)](#item-Restrained) in Section [](#subsec-PositiveMinimumNoWorstEvent), who faces no unemployment event but may not borrow more than the minimum human wealth that $\IncUnemp$ would have supported.
The next theorem proves the claim at every horizon and in the limit, for a zero or a positive minimum income.

:::{prf:theorem} The Liquidity Constrained Solution as a Limit
:label: thm-LiqConstrLimitPositiveMinimum
:enumerator: 11

Fix $\IncUnemp\in[0,\tranShkEmpMin)$ and every parameter other than $\pZero$.
For $\pZero\in(0,1)$ let $\cFunc_{t}(\bullet;\pZero)$ and $\vFunc_{t}(\bullet;\pZero)$ solve the problem of this appendix (of the text if $\IncUnemp=0$; problem [(a)](#item-NoPointMass) if $\IncUnemp>0$ and $\permShk$ has no point mass at $\permShkIndMin$), and let $\cnstr{\cFunc}_{t}$ and $\cnstr{\vFunc}_{t}$ solve problem [(b)](#item-Restrained) for the same $\IncUnemp$ and the same permanent shock.

(i) For every $t\leq T$ and $\mNrm>-\hNrmPes_{t}$: $\lim_{\pZero\downarrow 0}\cFunc_{t}(\mNrm;\pZero)=\cnstr{\cFunc}_{t}(\mNrm)$ and $\lim_{\pZero\downarrow 0}\vFunc_{t}(\mNrm;\pZero)=\cnstr{\vFunc}_{t}(\mNrm)$.

(ii) If [finite value of autarky](#ass-FVAC) holds and either $\IncUnemp=0$ or $\PermGroFac\permShkIndMin<\Rfree$, then for all small enough $\pZero$ the limiting solutions $\cFunc(\bullet;\pZero)$, $\vFunc(\bullet;\pZero)$ and $\cnstr{\cFunc}$, $\cnstr{\vFunc}$ exist, and for every $\mNrm>-\hNrmPes$, $\lim_{\pZero\downarrow 0}\cFunc(\mNrm;\pZero)=\cnstr{\cFunc}(\mNrm)$ and $\lim_{\pZero\downarrow 0}\vFunc(\mNrm;\pZero)=\cnstr{\vFunc}(\mNrm)$.

With $\IncUnemp=0$, (i) is [(95)](#eq-RestrEqUnrestr) at every horizon and (ii) is its counterpart for the limiting solutions.
:::

:::{prf:proof}

Neither $\hNrmPes_{t}$ nor $\PermGroFacRnd$ depends on $\pZero$.
Put all the problems on one probability space with a uniform random variable $U$, independent of the other shocks, and let the unemployment event be $\{U<\pZero\}$.
Then, in resources measured from the limit, each problem is [(156)](#eq-veqnNoWorst), and as $\pZero\downarrow 0$ its income $\tranShkNbl_{t+1}$ converges with probability one to that of problem [(b)](#item-Restrained), because $(1-\pZero\IncUnemp)/\pNotZero\rightarrow 1$.
Lemma [11](#lemma-ContinuityIncome) gives (i).

For (ii), the proof of Theorem [10](#thm-existenceNoWorst) uses the positivity of income only to choose $\delta$ in Step 2 so that the first coefficient in [(158)](#eq-KeyNoWorst) is at most $\Shrinker$.
Take $\delta=(\tranShkEmpMin-\IncUnemp)/2$.
Outside the unemployment event $\tranShkNbl^{(1)}\geq\tranShkEmpMin-\IncUnemp>\delta$, so $q_{\delta}\leq\pZero$; choose $\pZero_{0}>0$ with $\RPFac(1-\PermGroFac\permShkIndMin/\Rfree)^{1-\CRRA}(1+\RPFac)^{\CRRA-1}\pZero_{0}^{1/\CRRA}\leq\Shrinker$.
Then Steps 1 to 4 of that proof, and the convergence in its Step 5, apply word for word to every problem with $\pZero\leq\pZero_{0}$ and to problem [(b)](#item-Restrained), and $\Shrinker$, $\delta$, $\zeta$, $B$, $\underline{\cFunc}$ and $C$ are the same for all of them, with $\bar{y}=\Max{\tranShkEmp}/(1-\pZero_{0})+\hNrmPes$, which bounds the income of every one of them.
The bound $d_{1}\leq 2B$ and the recursion for $d_{n}$ are then uniform too, so there are $r_{n}\rightarrow 0$ that do not depend on $\pZero$ with $\Vert\nbl{\vFunc}_{T-n}(\bullet;\pZero)-\nbl{\vFunc}(\bullet;\pZero)\Vert_{\boundFunc}\leq r_{n}$, and likewise for problem [(b)](#item-Restrained).
Hence, for every $n$,

```{math}
:enumerated: false
\limsup_{\pZero\downarrow 0}\vert\nbl{\vFunc}(\nbl{\mNrm};\pZero)-\nbl{\cnstr{\vFunc}}(\nbl{\mNrm})\vert\leq 2r_{n}\boundFunc(\nbl{\mNrm})+\lim_{\pZero\downarrow 0}\vert\nbl{\vFunc}_{T-n}(\nbl{\mNrm};\pZero)-\nbl{\cnstr{\vFunc}}_{T-n}(\nbl{\mNrm})\vert=2r_{n}\boundFunc(\nbl{\mNrm})
```

by (i), and the left side is zero.
For consumption: the value functions are concave and differentiable, with derivative $\uFunc^{\prime}$ of consumption, and concave functions that converge point-wise to a differentiable limit have converging derivatives (Theorem 25.7 in {cite:t}`Rockafellar1972`).
:::

The argument is that of Appendix [](#sec-LiqConstrAsLimit), made uniform.
Near the borrowing limit, the consumer with $\pZero>0$ is held back by the small chance of the unemployment event, in which next period’s resources can be at or arbitrarily close to the limit, where marginal utility is infinite or without bound; as $\pZero\downarrow 0$ that motive vanishes for any fixed positive saving, while the motive for saving that remains is the restrained consumer’s.
The uniformity in (ii) is what makes the limits in $\pZero$ and in the horizon interchangeable; it comes from the existence proof of Section [](#subsec-PositiveMinimumNoWorstEvent), whose constants do not depend on $\pZero$ once it is small.
Read in the other direction, the theorem says that a liquidity constraint that allows borrowing up to $\hNrmPes_{t}$ of [(135)](#eq-hNrmMinRecursion), which in the limit can be any fraction of permanent income below $\tranShkEmpMin\PermGroFac\permShkIndMin/(\Rfree-\PermGroFac\permShkIndMin)$, is the limit of natural borrowing constraints generated by an unemployment benefit, as the probability of unemployment goes to zero; the text’s result is the case in which both the benefit and the borrowing limit are zero.
Numerically, at the baseline calibration with $\IncUnemp=0.3$, the largest distance between $\cFunc(\bullet;\pZero)$ and $\cnstr{\cFunc}$ over $\mNrm+\hNrmPes\in[0.001,30]$ falls from $0.12$ at $\pZero=0.05$ to $0.0005$ at $\pZero=5\times 10^{-6}$; with $\IncUnemp=0$, from $0.30$ to $0.011$.
The maximal MPC behaves as it should, $\lim_{\pZero\downarrow 0}\MPCmax=1$.

#### An artificial constraint tighter than the natural one.

If the constraint $\cNrm_{t}\leq\mNrm_{t}$ of Problem [($\mathscr{P}_{L}$)](#eq-levelRecProblem) is kept in every period while $\IncUnemp>0$, it binds for low enough $\mNrm_{t}$, because $-\hNrmPes_{t}<0$, and the MPC of a constrained consumer is one.
This is problem [(c)](#item-Artificial) of Section [](#subsec-PositiveMinimumNoWorstEvent).
By Theorem [10](#thm-existenceNoWorst) it has a limiting solution under finite value of autarky alone (return impatience is not needed, and neither is finite minimum human wealth, since the consumer cannot borrow).
The constraint binds exactly below a level of $\mNrm$ that is positive because income is at least $\IncUnemp$ (Lemma [10](#lemma-NoWorstFinite)(iv), which applies to the limiting solution by Step 5 of the proof of Theorem [10](#thm-existenceNoWorst)).
By Proposition [7](#prop-NoWorstTargets), the target and pseudo-target exist under the same conditions as in the text, both are at least one, and the invariant distributions exist under the conditions of Proposition [6](#prop-invariantPositiveMinimum).
In this problem the consumer cannot borrow and income is independent of the permanent shock, so the two features that kept {cite:t}`szeidlInvariant`’s buffer-stock theorem from applying in Section [](#subsec-PositiveMinimumAggregate) are absent.

#### Perfect foresight.

Appendix [](#sec-ApndxLiqConstr) concerns the perfect foresight model, which has no unemployment event, so nothing in it depends on the income received in that event.

(subsec-PositiveMinimumFailures)=
## When the Hypotheses Fail

#### Weak return impatience fails at the probability of the worst event.

If $\pWorst^{1/\CRRA}\RPFac\geq 1$, the second recursion in [(142)](#eq-MPCInvPositiveMinimum) gives $\MPCmax_{T-n}\rightarrow 0$.
When minimum human wealth is finite, the upper bound in [(143)](#eq-cBoundsPositiveMinimum) then gives $\cFunc_{T-n}(\mNrm)\leq\MPCmax_{T-n}(\mNrm+\hNrmPes)\rightarrow 0$ at every $\mNrm$: the limiting solution is degenerate, which is the counterpart of what [weak return impatience](#ass-WRIC) prevents in the text.
By Remark [8](#remark-WRICWorstImplied), with $\IncUnemp>0$ and finite minimum human wealth this can happen only if finite value of autarky fails.
If minimum human wealth is not finite, Proposition [8](#prop-InfiniteMinHumanWealth) below applies.

#### Minimum human wealth is not finite.

If $\IncUnemp>0$ and $\PermGroFac\permShkIndMin\geq\Rfree$, then $\hNrmPes_{T-n}\rightarrow\infty$: the consumer can borrow without limit against an income floor that, even on the worst path, grows at least as fast as the interest rate.
This is the counterpart, for the worst path, of the role [finite human wealth](#eq-FHWC2) plays in the unconstrained perfect foresight model (Proposition [1](#prop-pfUCFHWC)).

:::{prf:proposition} Infinite Minimum Human Wealth
:label: prop-InfiniteMinHumanWealth
:enumerator: 8

Let Assumption [I.4](#ass-shocksPositiveMinimum) hold with $\IncUnemp>0$ and $\PermGroFac\permShkIndMin\geq\Rfree$.
If $\lim_{n\rightarrow\infty}\cFunc_{T-n}(\mNrm)$ exists in $(0,\infty)$ for some $\mNrm$, then it exists, with the same value, for every $\mNrm\in\Reals$, and $\Rfree\DiscFac\Ex[\PermGroFacRnd^{-\CRRA}]=1$, which is incompatible with [finite value of autarky](#ass-FVAC).
By (iii) below, a limit that is zero, or infinite, at one $\mNrm$ is zero, or infinite, at every $\mNrm$.
So under finite value of autarky the problem has no non-degenerate limiting solution.
Moreover, for every $\mNrm$:

(i) if $\APFac<\PermGroFac\permShkIndMin$ (in particular, under [return impatience](#RPFacDefn)), $\cFunc_{T-n}(\mNrm)\rightarrow\infty$;

(ii) if $\pWorst^{1/\CRRA}\APFac>\PermGroFac\permShkIndMin$, or if $\APFac>\PermGroFac$, $\cFunc_{T-n}(\mNrm)\rightarrow 0$;

(iii) for every $\Delta>0$, $\cFunc_{T-n}(\mNrm+\Delta)/\cFunc_{T-n}(\mNrm)\rightarrow 1$.
:::

:::{prf:proof}

Part (iii), proved below without the first statement, gives the first claim: if $\cFunc_{T-n}(\mNrm)\rightarrow\bar{c}$, then $\cFunc_{T-n}(\mNrm^{\prime})\rightarrow\bar{c}$ for every $\mNrm^{\prime}$, because the ratio of the two converges to one; the same argument gives the sentence after the first.
The domains $(-\hNrmPes_{T-n},\infty)$ increase to $\Reals$ and each $\cFunc_{T-n}$ is concave on its domain (Proposition [5](#prop-cfuncpropPositiveMinimum)), and concave functions that converge point-wise on an open interval converge uniformly on its compact subsets (Theorem 10.8 in {cite:t}`Rockafellar1972`).
So in the first order condition $\cFunc_{T-n}(\mNrm)^{-\CRRA}=\Rfree\DiscFac\Ex[\PermGroFacRnd^{-\CRRA}\cFunc_{T-n+1}(\mNrm^{\nxt})^{-\CRRA}]$, in which $\mNrm^{\nxt}=(\mNrm-\cFunc_{T-n}(\mNrm))\RNrmByGRnd+\tranShkAll$ stays in a compact set, the integrand converges to $\PermGroFacRnd^{-\CRRA}\bar{c}^{-\CRRA}$ and is bounded, which gives $\Rfree\DiscFac\Ex[\PermGroFacRnd^{-\CRRA}]=1$.
Then $\DiscFac\Ex[\PermGroFacRnd^{1-\CRRA}]\geq\PermGroFac\permShkIndMin\DiscFac\Ex[\PermGroFacRnd^{-\CRRA}]=\PermGroFac\permShkIndMin/\Rfree\geq 1$, so finite value of autarky fails.

Write $\hNrmPes_{T-n}=\IncUnemp\sum_{j=1}^{n}(\PermGroFac\permShkIndMin/\Rfree)^{j}$, which is at least $\IncUnemp(\PermGroFac\permShkIndMin/\Rfree)^{n}$ and at most $n\IncUnemp(\PermGroFac\permShkIndMin/\Rfree)^{n}$.
(i) By [(143)](#eq-cBoundsPositiveMinimum), $\cFunc_{T-n}(\mNrm)\geq\MPCmin_{T-n}(\mNrm+\hNrmPes_{T-n})$ with $\MPCmin_{T-n}^{-1}=\sum_{i=0}^{n}\RPFac^{i}$.
If $\RPFac<1$, then $\MPCmin_{T-n}\geq 1-\RPFac$ while $\hNrmPes_{T-n}\rightarrow\infty$; if $\RPFac\geq 1$, then $\MPCmin_{T-n}\geq\RPFac^{-n}/(n+1)$, and the bound is $\IncUnemp(\PermGroFac\permShkIndMin/\APFac)^{n}/(n+1)$ plus a term that tends to zero, so it tends to infinity.
(ii) By [(143)](#eq-cBoundsPositiveMinimum), $\cFunc_{T-n}(\mNrm)\leq\MPCmax_{T-n}(\mNrm+\hNrmPes_{T-n})$; if $\pWorst^{1/\CRRA}\APFac>\PermGroFac\permShkIndMin\geq\Rfree$, then $\pWorst^{1/\CRRA}\RPFac>1$ and $\MPCmax_{T-n}\leq(\pWorst^{1/\CRRA}\RPFac)^{-n}$, so the bound is at most $(\pWorst^{1/\CRRA}\RPFac)^{-n}\mNrm+n\IncUnemp(\PermGroFac\permShkIndMin/(\pWorst^{1/\CRRA}\APFac))^{n}\rightarrow 0$.
If $\APFac>\PermGroFac$, use instead the perfect foresight bound $\cFunc_{T-n}(\mNrm)\leq\MPCmin_{T-n}(\mNrm-1+\hNrm_{T-n})$, whose proof by induction (Section [](#subsec-PositiveMinimumExistence)) holds at every horizon without finite human wealth or return impatience; here $\RPFac>\PermGroFac/\Rfree\geq 1$, $\MPCmin_{T-n}\leq\RPFac^{-n}$ and $\hNrm_{T-n}\leq(n+1)(\PermGroFac/\Rfree)^{n}$, so the bound is at most $\RPFac^{-n}\mNrm+(n+1)(\PermGroFac/\APFac)^{n}\rightarrow 0$.
(iii) In excess resources the ratio $\nbl{\cFunc}_{T-n}(\nbl{\mNrm})/\nbl{\mNrm}$ is non-increasing, so $1\leq\cFunc_{T-n}(\mNrm+\Delta)/\cFunc_{T-n}(\mNrm)\leq 1+\Delta/(\mNrm+\hNrmPes_{T-n})\rightarrow 1$.
:::

The first statement and parts (i) and (iii) hold for problem [(a)](#item-NoPointMass) too, with the same proofs (Corollary [1](#coro-ConcaveNoWorst) supplies concavity).
When neither (i) nor (ii) applies ($\PermGroFac\permShkIndMin\leq\APFac\leq\PermGroFac$ and $\pWorst^{1/\CRRA}\APFac\leq\PermGroFac\permShkIndMin$), these bounds do not say whether consumption at a given $\mNrm$ goes to zero, goes to infinity, or fails to converge; by the first statement of the proposition it has no finite positive limit under finite value of autarky, and in the examples we have computed it goes to infinity.
Part (iii) says that, whichever happens, consumption becomes flat in $\mNrm$: with the borrowing limit receding, a given difference in market resources is a vanishing fraction of the resources the consumer can draw on.

#### The permanent shock has no point mass at its lowest value.

This is problem [(a)](#item-NoPointMass) of Section [](#subsec-PositiveMinimumNoWorstEvent).
The natural borrowing limit is the same, but it can be reached; the maximal MPC is one; the consumer chooses the limit itself at low enough resources if $\Ex[(\permShk-\permShkIndMin)^{-\CRRA}]<\infty$, so that the consumption function is linear with slope one there, and otherwise approaches it with a slope that tends to one.
A limiting solution exists under finite value of autarky and finite minimum human wealth (Theorem [10](#thm-existenceNoWorst)), and the targets and the aggregate results hold as before (Proposition [7](#prop-NoWorstTargets)).

(subsec-PositiveMinimumExample)=
## An Example

Table [6](#table-PositiveMinimumExample) reports the solution at the baseline calibration of Table [1](#table-Parameters) for four values of income while unemployed.
The permanent shock is built as described after Assumption [I.4](#ass-shocksPositiveMinimum), around a mean-one lognormal truncated at three standard deviations of its log (whose standard deviation after truncation is $0.1$): with probability $\pZeroPerm=0.00135$, the mass that the truncation removes at the bottom, $\permShk$ equals that law’s infimum, $\permShkIndMin=0.734$.
The employed draw $\tranShkEmp$ has the same truncated law, without a point mass.
(In the first column, where $\IncUnemp=0$, the permanent shock has no point mass either: that column is the model of the text.)
The problem is solved in excess resources, from [(140)](#eq-veqnNbl), with the continuous part of each law replaced by seven equiprobable points.
The lowest permanent shock, the probability of the worst event, minimum human wealth and the maximal MPC do not depend on that number; the targets do, slightly.

With $\IncUnemp=0.05$ the consumer holds a positive buffer, smaller than in the text.
With $\IncUnemp=0.3$ minimum human wealth is about $0.8$ of annual permanent income, the consumer owes about $0.6$ at the target, and the target is below the pseudo-target.
With $\IncUnemp=0.5$ both targets are negative.
Because the worst event is so improbable, the maximal MPC, $1-\pWorst^{1/\CRRA}\RPFac$, is close to one in every column with positive income while unemployed. (The row for $\cFunc(1)$ is consumption with no assets and mean income, the quantity in Lemma [9](#lemma-orderingPositiveMinimum).)

Two variations at $\IncUnemp=0.3$ show the problems of Section [](#subsec-PositiveMinimumNoWorstEvent).
Without the point mass (the truncated lognormal itself), and with 200 equiprobable points for the law in both cases, the target and pseudo-target are $0.393$ and $0.417$, against $0.399$ and $0.424$ with the point mass: removing so improbable an event barely matters.[^without-the-point]
With the constraint $\cNrm_{t}\leq\mNrm_{t}$ kept in every period (and the seven points of the table), it binds below $\mNrm=0.946$, and the target and pseudo-target are $1.100$ and $1.097$, below the $1.392$ and $1.378$ of the text’s model because unemployment is now less costly.

```{table} Positive Minimum Income at the Baseline Calibration
:label: table-PositiveMinimumExample
:enumerator: 6

|  | $\IncUnemp=0$ | $\IncUnemp=0.05$ | $\IncUnemp=0.3$ | $\IncUnemp=0.5$ |
|---|---|---|---|---|
| Worst event’s probability, $\pWorst$ | $0.005$ | $6.7\times 10^{-6}$ | $6.7\times 10^{-6}$ | $6.7\times 10^{-6}$ |
| Minimum human wealth, $\hNrmPes$ | $0$ | $0.133$ | $0.799$ | $1.332$ |
| Maximal MPC, $\MPCmax$ | $0.9321$ | $0.9975$ | $0.9975$ | $0.9975$ |
| Minimal MPC, $\MPCmin$ | $0.039$ | $0.039$ | $0.039$ | $0.039$ |
| Consumption at $\mNrm=1$, $\cFunc(1)$ | $0.853$ | $0.942$ | $1.105$ | $1.152$ |
| Target, $\mTrgNrm$ | $1.392$ | $1.190$ | $0.381$ | $-0.126$ |
| Pseudo-target, $\mBalLvl$ | $1.378$ | $1.183$ | $0.405$ | $-0.080$ |
| Assets at the target, $\aFunc(\mTrgNrm)$ | $0.385$ | $0.186$ | $-0.607$ | $-1.105$ |
```

(sec-ApndxConditionDiagrams)=
# Relational Diagrams for the Inequality Conditions

This appendix explains in detail the paper’s ‘inequalities’ diagrams (Figures [7](#fig-RelatePFGICFHWCRICPFFVAC), [8](#fig-Inequalities)).

```{figure} Figures/InequalityPFGICFHWCRIC.svg
:label: fig-InequalityPFGICFHWCRIC
:enumerator: 12
:width: 100%

Appendix: Inequality Conditions for Perfect Foresight Model
```

## The Unconstrained Perfect Foresight Model

A simple illustration is presented in Figure [12](#fig-InequalityPFGICFHWCRIC), whose three nodes represent values of the absolute patience factor $\APFac$, the permanent-income growth factor $\PermGroFac$, and the riskfree interest factor $\Rfree$.
The arrows represent imposition of the labeled inequality condition (like, the uppermost arrow, pointing from $\APFac$ to $\PermGroFac$, reflects imposition of the [GIC](#GICRaw) condition (clicking [GIC](#GICRaw) should take you to its definition; definitions of other conditions are also linked below)).[^for-convenience-the]
Annotations inside parenthetical expressions containing $\equiv$ are there to make the diagram readable for someone who may not immediately remember terms and definitions from the main text.
(Such a reader might also want to be reminded that $\Rfree, \DiscFac,$ and $\Gamma$ are all in $\Reals_{++}$, and that $\CRRA>1$).

Navigation of the diagram is simple: Start at any node, and deduce a chain of inequalities by following any arrow that exits that node, and any arrows that exit from successive nodes.
Traversal must stop upon arrival at a node with no exiting arrows.
So, for example, we can start at the $\APFac$ node and impose the [GIC](#GICRaw) and then the [FHWC](#eq-FHWC2), and see that imposition of these conditions allows us to conclude that $\APFac < \Rfree$.

One could also impose $\APFac < \Rfree$ directly (without imposing $\GICRaw$ and $\FHWC$) by following the downward-sloping diagonal arrow exiting $\APFac$.
Although alternate routes from one node to another all justify the same core conclusion ($\APFac < \Rfree$, in this case), $\neq$ symbol in the center is meant to convey that these routes are not identical in other respects.
This notational convention is used in [category theory diagrams](https://en.wikipedia.org/wiki/Diagram_(category_theory)),[^for-a-popular] to indicate that the diagram is not [commutative](https://en.wikipedia.org/wiki/Commutative_diagram).[^but-the-rest]

Negation of a condition is indicated by the reversal of the corresponding arrow.
For example, negation of the [RIC](#RPFacDefn), $\cncl{\RIC} \equiv \APFac > \Rfree$, would be represented by moving the arrowhead from the bottom right to the top left of the line segment connecting $\APFac$ and $\Rfree$.

If we were to start at $\Rfree$ and then impose $\cncl{\FHWC}$, that would reverse the arrow connecting $\Rfree$ and $\PermGroFac$, but the $\PermGroFac$ node would then have no exiting arrows so no further deductions could be made.
However, if we *also* reversed $\GICRaw$ (that is, if we imposed $\cncl{\GICRaw}$), that would take us to the $\APFac$ node, and we could deduce $\Rfree > \APFac$.
However, we would have to stop traversing the diagram at this point, because the arrow exiting from the $\APFac$ node points back to our starting point, which (if valid) would lead us to the conclusion that $\Rfree > \Rfree$.
Thus, the reversal of the two earlier conditions (imposition of $\cncl{\FHWC}$ and $\cncl{\GICRaw}$) requires us also to reverse the final condition, giving us $\cncl{\RIC}$.[^the-corresponding-algebra]

Under these conventions, Figure [7](#fig-RelatePFGICFHWCRICPFFVAC) [in the main text](#fig-RelatePFGICFHWCRICPFFVAC) presents a modified version of the diagram extended to incorporate the [PFFVAC](#PFFVAC).

This diagram can be interpreted, for example, as saying that, starting at the $\APFac$ node, it is possible to derive the $\PFFVAC$[^in-the-form] by imposing both the [GIC](#GICRaw) and the [FHWC](#eq-FHWC2); or by imposing [RIC](#RPFacDefn) and $\cncl{\FHWC}$.
Or, starting at the $\PermGroFac$ node, we can follow the imposition of the [FHWC](#eq-FHWC2) (twice — reversing the arrow labeled $\cncl{\FHWC}$) and then $\cncl{\RIC}$ to reach the conclusion that $\APFac < \PermGroFac$.
Algebraically,

```{math}
:label: eq-cnclGICRaw
:enumerator: 159
\begin{gathered}\begin{aligned}
{\FHWC}:~~~ \PermGroFac & < \Rfree
\\ \cncl{\RIC}:~~~ \Rfree & < \APFac
\\ \PermGroFac & < \APFac
\end{aligned}\end{gathered}
```

which leads to the negation of both of the conditions leading into $\APFac$.
$\cncl{\GICRaw}$ is obtained directly as the last line in [(159)](#eq-cnclGICRaw) and $\cncl{\PFFVAC}$ follows if we start by multiplying the Return Patience Factor ([RPF](#RPFacDefn)=$\APFac/\Rfree$) by the [FHWF](#PFRNrmByGRndDefn) (=$\PermGroFac/\Rfree$) raised to the power $1/\CRRA-1$, which is negative since we imposed $\CRRA > 1$.
[FHWC](#eq-FHWC2) implies [FHWF](#PFRNrmByGRndDefn) $< 1$ so when [FHWF](#PFRNrmByGRndDefn) is raised to a negative power the result is greater than one.
Multiplying the [RPF](#RPFacDefn) (which exceeds 1 because $\cncl{\RIC}$) by another number greater than one yields a product that must be greater than one:

```{math}
:label: eq-cnclFHWFacDefnAndcnclRICImplycnclPFFVAC
:enumerated: false
\begin{gathered}\begin{aligned}
1  & < \overbrace{\left(\frac{{(\Rfree \DiscFac)}^{1/\CRRA}}{\Rfree}\right)}^{>1 \text{~from~}\cncl{\RIC}}\overbrace{{\left(\PermGroFac/\Rfree\right)}^{1/\CRRA-1}}^{\phantom{\ldots}>1~\text{~from~} \FHWC}
\\ 1  & < \left(\frac{{(\Rfree \DiscFac)}^{1/\CRRA}}{{(\Rfree/\PermGroFac)}^{1/\CRRA}\Rfree\PermGroFac/\Rfree}\right)
\\ \Rfree^{1/\CRRA}\PermGroFac^{1 - 1/\CRRA} = {(\Rfree/\PermGroFac)}^{1/\CRRA} \PermGroFac  & < \APFac
\end{aligned}\end{gathered}
```

which is one way of writing $\cncl{\PFFVAC}$.

The complexity of this algebraic calculation illustrates the usefulness of the diagram, in which one merely needs to follow arrows to reach the same result.

After the warmup of constructing these conditions for the perfect foresight case, we can represent the relationships between all the conditions in both the perfect foresight case and the case with uncertainty as shown in Figure [8](#fig-Inequalities) in the paper (reproduced here).

```{figure} Figures/Inequalities.svg
:label: fig-InequalitiesApp
:enumerator: 13
:width: 100%

Appendix: Relation of All Inequality Conditions
```

Finally, the next diagram substitutes the values of the various objects in the diagram under the baseline parameter values and verifies that all of the asserted inequality conditions hold true.

```{figure} Figures/Inequalities-numer.svg
:label: fig-InequalitiesAppNumer
:enumerator: 14
:width: 100%

Appendix: Numerical Relation of All Inequality Conditions
```

(sec-realanalysis)=
# Additional Standard Results

:::{prf:proposition}
:label: fact-xnconvgf
:enumerator: 9

Let $K \subset \Reals_{++}$ be compact and let $\fFunc, \fFunc^{n}: K \to \Reals$ be continuous with $\fFunc^{n} \to \fFunc$ uniformly on $K$. Suppose $\fFunc$ is strictly concave on $K$ with unique maximizer $x = \arg\max_{K}\fFunc$, and $x^{n} \in \arg\max_{K}\fFunc^{n}$. Then $x^{n} \to x$ as $n \to \infty$.
:::

:::{prf:proof}

The sequence $\{x^{n}\}\subset K$ is bounded, so every subsequence has a further subsequence $x^{n_{j}}\to \bar{x}\in K$. Uniform convergence gives $\fFunc(\bar{x}) = \lim_{j}\fFunc^{n_{j}}(x^{n_{j}}) = \lim_{j}\max_{K}\fFunc^{n_{j}} = \max_{K}\fFunc = \fFunc(x)$, so by uniqueness of the maximizer $\bar{x}=x$. Every subsequence thus clusters only at $x$, hence $x^{n}\to x$.
:::

:::{admonition} Fact 1
:label: fact-normimpliescompact
:class: fact

Let $\gFunc: X \to \Reals_{++}$ be a continuous function, where $X \subseteq \Reals^{n}$ is an open convex set.
Define the weighted supremum norm $\Vert\cdot \Vert_{\gFunc}$ of a real-valued function $\fFunc: X \to \Reals$ by

```{math}
:enumerator: 160
\Vert \fFunc \Vert_\gFunc := \sup_{x \in X} \frac{\vert \fFunc(x)\vert }{\gFunc(x)}.
```

If $\lim_{n \to \infty} \Vert \fFunc_n - \fFunc^{\star} \Vert_\gFunc = 0$, $\fFunc_n$ converges to $\fFunc^{\star}$ uniformly on compact sets.
:::

:::{prf:proof}

Let $K$ be a compact subset of $X$. Given the continuity of $\gFunc$, there is a positive maximum $M_K$ of $\gFunc$ on $K$. Then

```{math}
:enumerator: 161
\sup_{x \in K} \vert \fFunc_n(x) - \fFunc^{\star}(x)\vert  \leq M_K \sup_{x \in K} \frac{\vert \fFunc_n(x) - \fFunc^{\star}(x)\vert }{\gFunc(x)} \leq M_K \Vert \fFunc_n - \fFunc^{\star} \Vert_\gFunc.
```

Thus $\lim_{n \to \infty} \Vert \fFunc_n - \fFunc^{\star} \Vert_\gFunc = 0$ implies $\fFunc_n\to\fFunc^{\star}$ uniformly on $K$.
:::

:::{admonition} Fact 2
:label: fact-compactnt
:class: fact

Let $\{\fFunc_n\}$ be a sequence of continuous functions defined on a subset of the real line and converging uniformly to a function $\fFunc$ on compact sets.
If $\{x_n\}$ is a convergent sequence of real numbers with limit $x$, then $\fFunc_n(x_n)$ converges to $\fFunc(x)$.
:::

:::{prf:proof}

Let $K=\{x\}\cup\{x_n:n\geq 1\}$; since $x_n\to x$, $K$ is a compact subset of the common domain, and $\fFunc$ is continuous on $K$ as a uniform-on-compacts limit of continuous functions. For every $n$,

```{math}
:enumerated: false
|\fFunc_n(x_n)-\fFunc(x)| \leq \underbrace{|\fFunc_n(x_n)-\fFunc(x_n)|}_{\leq\,\sup_{y\in K}|\fFunc_n(y)-\fFunc(y)|} + |\fFunc(x_n)-\fFunc(x)|.
```

The first term $\to 0$ by uniform convergence on $K$; the second $\to 0$ by continuity of $\fFunc$ at $x$ with $x_n\to x$. Hence $\fFunc_n(x_n)\to\fFunc(x)$.
:::

:::{admonition} Claim 8
:label: claim-rationondec
:class: claim

If $\fFunc$ is convex and $\fFunc < 0$ on $(0, \lambda)$, then $\frac{\fFunc(s)}{s}$ is non-decreasing on $(0, \lambda)$.
:::

:::{prf:proof}

Let $\fFunc$ be convex on $(0, \lambda)$ and $\fFunc < 0$ on $(0, \lambda)$.
Let $x_1$ and $x_2$ be two points in $(0, \lambda)$ with $x_1<x_2$.
Choose $0 < \alpha < x_1$.
Then $x_1$ can be written as $x_1 = t \alpha + (1 - t) x_2$ for some $0 < t < 1$.

Now, define a new function $F$ on $[\alpha, x_2]$ as:

```{math}
:enumerated: false
F(x) = \fFunc(x) - \fFunc(\alpha).
```

Since $\fFunc$ is convex, $F(x)$ is also convex on $[\alpha, x_2]$.
To see this, observe that:

```{math}
:enumerated: false
F(t\alpha + (1-t)x_2) = \fFunc(t\alpha + (1-t)x_2) - \fFunc(\alpha) \leq t \fFunc(\alpha) + (1-t) \fFunc(x_2) - \fFunc(\alpha) = t F(\alpha) + (1-t) F(x_2).
```

Since $F(\alpha) = 0$, the inequality simplifies to $F(x_1) \leq (1-t) F(x_2)$.
Because $x_1-\alpha=(1-t)(x_2-\alpha)$, this gives $\frac{F(x_1)}{x_1-\alpha}\leq\frac{F(x_2)}{x_2-\alpha}$, i.e. the chord slope of the convex $F$ from $\alpha$ is non-decreasing.
The limit $\fFunc(0^{+}):=\lim_{s\downarrow 0}\fFunc(s)$ exists and lies in $(-\infty,0]$: a convex function is monotone near $0$, it is bounded below there by any of its supporting lines, and $\fFunc<0$.
Letting $\alpha\downarrow 0$, the slope $\frac{\fFunc(s)-\fFunc(0^{+})}{s}$ is non-decreasing; since $\fFunc(0^{+})\leq 0$, so is $\frac{\fFunc(0^{+})}{s}$.
Hence $\frac{\fFunc(s)}{s}=\frac{\fFunc(s)-\fFunc(0^{+})}{s}+\frac{\fFunc(0^{+})}{s}$ is non-decreasing on $(0, \lambda)$, as a sum of two non-decreasing functions.
:::

[^in-carroll-brookings]: In {cite:t}`carroll:brookings`.

[^note-2]: {cite:t}`carrollBSLCPIH`, {cite:t}`gpLifeCycle`

[^it-is-our]: It is our view that the principal reason much of the literature has incorporated extremely ‘persistent’ but not completely permanent shocks is that the theoretical foundations for the case with permanent shocks have not previously been available.

[^the-natural-constraint]: The ‘natural’ constraint arises as a consequence of the budget constraint and the CRRA utility function which implies that the utility of consuming zero is negative infinity. Its implications were first explored by {cite:t}`zeldesStochastic` in a life cycle context. {cite:t}`carroll:brookings` analyzed the infinite horizon case, and {cite:t}`aiyagari:ge` coined the term ‘natural borrowing constraint.’

[^fisherinteresttheory-in-ch]: {cite:t}`fisherInterestTheory` in Ch. IV, Section 3 states "I shall treat the two terms (impatience and time preference) as synonymous".

[^the-papers-insights]: The paper’s insights are instantiated in the [Econ-ARK](https://econ-ark.org) toolkit, whose [buffer stock saving module](https://hark.readthedocs.io/en/stable/reference/ConsumptionSaving/ConsIndShockModel.html) flags parametric choices under which a problem is degenerate or under which stable ratios of wealth to income may not exist.

[^deatonliqconstr-also-showed]: {cite:t}`deatonLiqConstr` also showed that impatient consumers facing only permanent shocks would end up remaining on the borrowing constraint forever, an insight that informs the work of {cite:t}`kvwWealthyH2m`.

[^our-crra-utility]: Our CRRA utility function does not satisfy Bewley’s assumption that $\uFunc(0)$ is well-defined, or that $\uP(0)$ is bounded above. Our approach differs from that of Schechtman and Escudero {cite:yearpar}`seIncFluct` because they impose an artificial borrowing constraint and positive minimum income. It differs from Deaton {cite:yearpar}`deatonLiqConstr` because he imposes liquidity constraints; we accommodate separate transitory and permanent shocks; and our transitory shocks occasionally cause income to reach zero. Papers by Scheinkman and Weiss {cite:yearpar}`scheinkman&weiss:borrowing`, Clarida {cite:p}`claridaErgodic`, and others {cite:t}`cwcUnderUncert` all differ from ours for reasons resembling those articulated above. {cite:t}`asHomogeneous` relaxed boundedness of the utility function, but they address only the deterministic case; {cite:t}`mvExistence`’s correction to {cite:t}`rrExistence` only addresses the deterministic case. {cite:t}`mnUnique` assume a framework with compact action sets and real-valued utility which cannot handle relative risk aversion greater than 1. Two approaches do allow relative risk aversion greater than 1: A literature employing time iteration operators defined by Euler equations {cite:p}`deatonLiqConstr,lsIncFluct,mstIncFluct`, and one that employs transformations of the Bellman equation {cite:p}`rinconZapatero2024`, but in all of these cases an artificial borrowing constraint is present (or its moral equivalent, as in Bewley).

[^ashomogeneous-showed-how]: {cite:t}`asHomogeneous` showed how the approach could be used to address the homogeneous case (of which CRRA is an example) in a deterministic framework; later, {cite:t}`duranDiscounting` showed how to extend the {cite:t}`jboydWeighted` approach to the stochastic case. See also the exposition by {cite:t}`stachurski2022`, Ch 12.

[^formally-we-assume]: Formally, we assume $\left\{\permShk_{t},\tranShkAll_{t}\right\}_{t=-\infty}^{T}$ is a sequence of iid random variables defined on a common probability space $(\Omega, \Sigma, \mathbb{P})$. When used without the time subscript, $\permShk$ and $\tranShkAll$ are the canonical random variables with distributions $\mathbb{P}\circ \permShk_{0}^{-1}$ and $\mathbb{P}\circ \tranShkAll_{0}^{-1}$, respectively.

[^for-maximal-clarity]: For maximal clarity, we have separately described every step in the dynamic budget evolution. The steps are broken down also so that the notation of the paper will correspond exactly to the variable names in the [t](https://github.com/econ-ark/HARK)oolkit, because it is required for solving life cycle problems.

[^a-time-varying]: A time-varying $\PermGroFac$ has straightforward consequences for the analysis below; this is an option allowed for in the [HARK](https://econ-ark.org) toolkit.

[^while-much-of]: While much of the literature employs an income process that is persistent but not permanent, evidence of the presence and large size of permanent (or very nearly permanenent) shocks has long been observed in micro data. ({cite:t}`lwComponents`, MaCurdy {cite:yearpar}`macurdyTimeseries`; Abowd and Card {cite:yearpar}`acCovariance`; Carroll and Samwick {cite:yearpar}`csNature`; Jappelli and Pistaferri {cite:year}`jpCins`; et. seq.) {cite:t}`dhmImproving` show that when measurement problems are handled correctly, administrative data yield serial correlation coefficients $0.98-1.00$; and {cite:t}`dmHowMuch` suggests that survey data support the same conclusion. Most recently {cite:t}`crawleyParsimonious` use data from the Norwegian national registry that encompass millions of observations over along time span, and argue that the parsimonious specification with permanent shocks is preferable to one that allows a persistent shock with a serial correlation coefficient very close to 1.

[^rabaultborrowing-and-lsincfluct]: {cite:t}`rabaultBorrowing` and {cite:t}`lsIncFluct` analyze cases where the shock processes have unbounded support.

[^we-specify-zero]: We specify zero as the lowest-possible-income event without loss of generality {cite:p}`aiyagari:ge`.

[^so-long-as]: So long as unemployment benefits are proportional to $\permLvl_{t}$, as in Assumption [I.4](#ass-shocksPositiveMinimum).

[^we-omit-from]: We omit $\kNrm$ from this transition because our assumption that $\kLvl_{t+1}=\aLvl_{t}$ could lead to confusion about whether do denote $\kNrm_{t+1}=\aNrm_{t}$ or $\kNrm_{t+1}=a_{t}/\PermGroFacRnd_{t+1}$.

[^the-challenge-of]: The challenge of continuity and compactness remains unresolved in a general setting {cite:p}`rinconZapatero2024`. Relevant results include {cite:t}`Feinberg2012`, who generalize the requirement of continuity of feasibility correspondences to K-Inf-Compactness of the Bellman operator, yielding a mapping from semi-continuous to semi-continuous functions. {cite:t}`Shanker2017a` introduces a generalization, mild-Sup-compactness, which can be verified in the weak topology generated on the infinite dimensional product space of feasible random variables controlled by the consumers. Our approach, by contrast, has the advantage that it can be used to verify existence using more standard tools.

[^in-light-of]: In light of Remark [2](#remark-stochdiscMST), {cite:t}`mstIncFluct` Assumption 2.1 is a generalization of this discount condition, albeit in a context with artificial liquidity constraints.

[^see-eqref-eq]: See [(14)](#eq-cGroFac) below.

[^ckconcavity-proved-concavity]: {cite:t}`ckConcavity` proved concavity but not continuous differentiability.

[^note-is-positive]: Note $\usual{\cFunc}_{t}^{\prime}$ is positive, bounded above by 1 and decreasing, then apply L’Hôpital’s Rule.

[^benhabibwealth-show-that]: {cite:t}`benhabibWealth` show that the consumption function becomes linear as wealth approaches infinity in a model with capital income risk and liquidity constraints; {cite:t}`maTodaRich` show that these results generalize to the limits derived here if capital income is added to the model.

[^none-of-the]: None of the arguments in either of the two prior sections depended on the assumption that the consumption functions had converged. With more cumbersome notation, each derivation could have been replaced by the corresponding finite-horizon versions. This strongly suggests that it should be possible to extend the circumstances under which the problem can be shown to define a contraction mapping to the union of the parameter values under which {[RIC](#RPFacDefn),[FHWC](#eq-FHWC2)} hold and {[FVAC](#ass-FVAC),[WRIC](#ass-WRIC)} hold. That extension is not necessary for our purposes here, so we leave it for future work.

[^the-figure-is]: The figure is generated using parameters discussed in Section [](#sec-GICdiscussion), Table [2](#table-Calibration).

[^a-third-stable]: A third ‘stable point’ is the $\mNrm$ at which the log of market resources is expected to grow as fast as the log of permanent income, $\Ex_{t}[\log \mLvl_{t+1}]-\log \mLvl_{t} = \Ex_{t}[\log \permLvl_{t+1}]-\log \permLvl_{t}$. Since $\log \mLvl = \lmNrm + \log \permLvl$, where $\lmNrm \equiv \log \mNrm$, this is the target of $\lmNrm$: the $\lmTrgNrm$ at which $\Ex_{t}[\lmNrm_{t+1}] = \lmNrm_{t}$ (in logs, the target and the pseudo-target coincide). It solves $\Ex_{t}\left[\log\left((\mNrm_{t}-\usual{\cFunc}(\mNrm_{t}))\RNrmByGRnd_{t+1}+\tranShkAll_{t+1}\right)\right] = \log \mNrm_{t}$, and it is guaranteed to exist when the [log growth impatience](#GICSdl) condition is satisfied (see below): as $\mNrm_{t} \uparrow \infty$, $\Ex_{t}[\lmNrm_{t+1}]-\lmNrm_{t} \rightarrow \log \GPFacRaw - \Ex[\log \permShk]$. Because the expectation of the log of a stochastic variable is less than the log of the expectation, $\lmTrgNrm < \lnat\mTrgNrm$ when $\mTrgNrm$ exists; whether it lies above or below $\lnat\mBalLvl$ depends on the parameters (under the baseline calibration, below). For our purposes, little would be gained by an analysis of this point parallel to those of the other points of stability.

[^szeidlinvariants-impatience-condition]: {cite:t}`szeidlInvariant`’s impatience condition, discussed below, also tightens as uncertainty increases, but this is also not a consequence of a precaution-induced increase in patience – it represents an increase in the tightness of the requirements of the ‘mixing condition’ used in his proof.

[^still-the-pseudo]: Still, the pseudo-target can be calculated from the policy function without any simulation, and therefore serves as a low-cost starting point for the numerical simulation process; see [Harmenberg-Aggregation](https://econ-ark.org/materials/harmenberg-aggregation?launch) for an example.

[^szeidlinvariants-equation-9]: {cite:t}`szeidlInvariant`’s equation (9), in our notation, is:

    ```{math}
    :enumerator: 37
    \begin{gathered}\begin{aligned}
    \Ex \log \Rfree (1-\MPC) & < \Ex \log \PermGroFac \permShk
    \\  \Ex \log \Rfree \RPFac  &  < \Ex \log \PermGroFac \permShk
    \\ \log \GPFacRaw & < \Ex \log \permShk
    \end{aligned}\end{gathered}
    ```

    which, exponentiated, yields [(38)](#eq-GICSdl).

[^take-the-lognormal]: Take the lognormal law $\log \permShk \sim \mathcal{N}(-\sigma^{2}_{\permShk}/2,\sigma^{2}_{\permShk})$, which our computations discretize (the law itself is outside Assumption [I.1](#ass-shocks), whose shocks are bounded). For it, [strong growth impatience](#GICMod) is $\GPFacRaw < \exp(-\sigma^{2}_{\permShk})$ and Szeidl’s condition is $\GPFacRaw < \exp(-\sigma^{2}_{\permShk}/2)$, so if [strong growth impatience](#GICMod) holds then Szeidl’s condition will hold.

[^in-the-notation]: In the notation in {cite:t}`harmenbergInvariant`, the *permanent-income-weighted* measures are denoted as $\tilde{\psi}^{\mNrm}$.

[^the-harmenberg-method]: The Harmenberg method is implemented in the [Econ-ARK](https://econ-ark.org); see the last part of [`test_Harmenbergs_method.sh`](https://github.com/econ-ark/BufferStockTheory/blob/master/Code/Python/test_Harmenbergs_method.sh). Confirming the computational advantage of Harmenberg’s method, [this notebook](https://econ-ark.org/materials/harmenberg-aggregation) finds that the Harmenberg method reduces the simulation size required for a given degree of accuracy by two orders of magnitude under the baseline parameter values defined above.

[^formally-fix-an]: Formally, fix an individual $i$ and let $\{\tilde{c}^{i}_{t}\}_{t=0}^{\infty}$ and $\{\tilde{m}^{i}_{t}\}_{t=0}^{\infty}$ be a stochastic recursive sequence generated by the converged consumption rule as follows, $\tilde{c}^{i}_{t} = \cFunc(\tilde{\mNrm}^{i}_{t})$ and $\tilde{\mNrm}^{i}_{t+1} = \RNrmByGRnd^{i}_{t+1}(\tilde{\mNrm}^{i}_{t} -\cFunc(\tilde{\mNrm}^{i}_{t})) + \tranShkAll^{i}_{t+1}$, where the sequence of exogenous shocks are each defined on a *theoretical probability space* $(\Omega, \Sigma, \mathbb{P})$. Integration with respect to the measure $\mathbb{P}$ in the expected value operator $\Ex$ will be equivalent to *empirical* integration $\mathbb{M}$ with respect to a suitable measure of agents on a nonatomic agent space. In particular, for all $j$, $\Ex\gFunc(\tilde{\cNrm}_{t}^{j}) = \int \gFunc(\tilde{\cNrm}_{t}^{j})\,d\mathbb{P} = \Mean\gFunc(\tilde{c}_{t})\colon = \int \gFunc(\tilde{\cNrm}_{t}^{i}) \lambda(di)$, where $\lambda$ is the measure of agents, for any measurable function $\gFunc$ for which these integrals exist. For technical steps required to assert this claim, see {cite:t}`Shanker2017a`, which utilizes relatively recent results by {cite:t}`Sun2009` and also the detailed construction by {cite:t}`Cao2020`.

[^this-needs-to]: This needs $\Mean[\vert\log\cNrm\vert]$ to be finite under the invariant distribution, and it is. By concavity, $\cFunc(1)\min\{\mNrm,1\}\leq\cFunc(\mNrm)\leq\MPCmax\mNrm$, so it is enough that $\Mean[\vert\log\mNrm\vert]<\infty$. Upper tail: $\mNrm_{t+1}\leq\Lambda_{t+1}\mNrm_{t}+\tranShkAll_{t+1}$ with $\Lambda_{t+1}\colon=\Rfree(1-\MPCmin)/(\PermGroFac\permShk_{t+1})$, which is bounded above and, under Szeidl’s condition, has $\Ex[\log\Lambda]<0$; so $\Ex[\Lambda^{s}]<1$ for some $s\in(0,1]$, and, because $(x+y)^{s}\leq x^{s}+y^{s}$, the invariant distribution has $\Mean[\mNrm^{s}]\leq\Ex[\tranShkAll^{s}]/(1-\Ex[\Lambda^{s}])$. Lower tail: $\mNrm_{t+1}\geq\RNrmByGRnd_{t+1}(1-\MPCmax)\mNrm_{t}$ always, and $\mNrm_{t+1}\geq\tranShkEmpMin/\pNotZero$ unless income is zero, so $\log(\tranShkEmpMin/\pNotZero)-\log\mNrm_{t}$ is at most the sum of $\log^{+}(\PermGroFacRnd/(\Rfree(1-\MPCmax)))$ over the run of zero-income events that ends at $t$; the run has expected length $\pZero/\pNotZero$, and each term has a finite mean because $\Ex[\log^{+}\permShk]\leq\Ex[\permShk]=1$.

[^is-finite-at]: $\avg{\cNrm}_{t+n}$ is finite at every date if the date-$t$ distribution of $\mNrm$ has a finite mean, because $\cNrm\leq\mNrm$ and $\Mean[\mNrm_{t+1}]\leq\RNrmByG\,\Ex[\permShk^{-1}]\Mean[\mNrm_{t}]+1$.

[^this-needs-to-be]: This needs $\avg{\cNrm}$ to be finite under the invariant distribution. [Strong growth impatience](#GICMod) ensures that: since $\cFunc(\mNrm)\geq\MPCmin\mNrm$, we have $\mNrm_{t+1}\leq\Rfree(1-\MPCmin)\mNrm_{t}/(\PermGroFac\permShk_{t+1})+\tranShkAll_{t+1}$, where $\Ex[\Rfree(1-\MPCmin)/(\PermGroFac\permShk)]\leq\GPFacMod<1$, so the mean of $\mNrm$ stays bounded. Under Szeidl’s condition alone, the invariant distribution of $\mNrm$ can have a Pareto upper tail whose exponent is at most one, and then $\avg{\cNrm}$ is infinite.

[^this-if-is]: This ‘if’ is a conjecture, not something proven by Harmenberg (or anyone else). But see appendix [](#sec-ApndxBalancedGrowthcNrmAndCov) for an example of a Harmenberg-invariant economy in which simulations suggest this proposition holds.

[^parallel-results-to]: Parallel results to those for consumption can be obtained for other measures like market assets.

[^recall-claim-ref]: Recall Claim [1](#claim-noRICGIC) showing that a double-impatience failure implies autarky value is not finite, and the necessity argument after Proposition [2](#prop-PFCExist).

[^this-logic-holds]: This logic holds even if both $\Rfree$ and $\PermGroFac$ are less than one – in this case, because the agent can *borrow* at a negative interest rate and always repay with income that shrinks more slowly than their debt.

[^consult-appendix-ref]: Consult Appendix [](#sec-ApndxConditionDiagrams) for an exposition of diagrams of this type, which are a simple application of Category Theory ({cite:t}`riehl2017category`).

[^somehow-because-could]: “Somehow” because $\mNrm<1$ could only be obtained by entering the period with $\bNrm < 0$ which the constraint forbids.

[^see-chkliqconstr-for]: See {cite:t}`chkLiqConstr` for details.

[^that-is-one]: That is, one obeying $\cFunc(\mNrm) = \lim\limits_{n \rightarrow \infty} \cFunc_{t-n}(\mNrm)$.

[^again-readers-unfamiliar]: Again, readers unfamiliar with such diagrams should see Appendix [](#sec-ApndxConditionDiagrams) for a more detailed exposition.

[^this-algebraically-complicated]: This algebraically complicated conclusion could be easily reached diagrammatically in Figure [8](#fig-Inequalities) by starting at the $\Rfree$ node and imposing the failure of [return impatience](#RPFacDefn), which reverses the [return impatience](#RPFacDefn) arrow and lets us traverse the diagram along any clockwise path to the [perfect foresight finite value of autarky](#PFFVAC) node at which point we realize that we *cannot* impose [finite human wealth](#eq-FHWC2) because that would let us conclude $\Rfree > \Rfree$.

[^matodarich-derive-conditions]: {cite:t}`maTodaRich` derive conditions under which the limiting MPC is zero in an even more general case where there is also capital income risk.

[^note-that-the]: Note that the maximand on the RHS of Equation [(79)](#eq-condition1) is continuous (Claim [5](#clm-hiraguchi_cont)) and the feasible set of consumption choices is compact-valued. As such, a solution to the maximization problem exists for any $\mNrm_{t}$. Thus, letting $\Theta$ be the solution correspondence for the maximization problem, $\Theta(\mNrm_{t})$ will be non-empty and will admit a selector function $\breve{\cFunc}$. See Section 17.11 in {cite:t}`Aliprantis2005`.

[^note-3]: $\displaystyle \lim\limits_{\mNrm_{t}\rightarrow \infty} \aFunc(\mNrm_{t})/\mNrm_{t}=1-\lim_{\mNrm_{t}\rightarrow \infty} \usual{\cFunc}(\mNrm_{t})/\mNrm_{t}=1-\lim_{\mNrm_{t}\rightarrow \infty}\usual{\cFunc}^{\prime}(\mNrm_{t})=\RPFac$.

[^for-an-exposition]: For an exposition of our implementation of Harmenberg’s method, see [this supplemental appendix.](https://github.com/econ-ark/BufferStockTheory/blob/master/Appendices/ApndxHarKmenberg.pdf)

[^the-point-at]: The point at which the constraint would bind (if that point could be attained) is the $\mNrm=\cNrm$ for which $\uFunc^{\prime}(\cNrm_{\#}) = \Rfree \DiscFacRaw \uFunc^{\prime}(\PermGroFac)$ which is $\cNrm_{\#} = \PermGroFac/{(\Rfree \DiscFacRaw)}^{1/\CRRA}$ and the consumption function will be defined by $\cnstr{\cFunc}(\mNrm)=\min[\mNrm,\cNrm_{\#}+(\mNrm-\cNrm_{\#})\MPCmin ]$.

[^the-knife-edge]: The knife-edge case is where $\APFac = \PermGroFac$, in which case the two quantities counterbalance and the limiting function is $\cnstr{\cFunc}(\mNrm)=\min[\mNrm,1]$.

[^note-that-is]: Note that $0 < \mNrm_{\#}$ is implied by [RIC](#RPFacDefn) and $\mNrm_{\#}<1$ is implied by $\cncl{\GICRaw}$.

[^as-an-illustration]: As an illustration, consider a consumer for whom $\APFac = 1$, $\Rfree =1.01$ and $\PermGroFac = 0.99$. This consumer will save the amount necessary to ensure that growth in market wealth exactly offsets the decline in human wealth represented by $\PermGroFac < 1$; total wealth (and therefore total consumption) will remain constant, even as market wealth and human wealth trend in opposite directions.

[^calculate-the-limit]: Calculate the limit of

    ```{math}
    :enumerator: 126
    \begin{gathered}\begin{aligned}
    \left(\frac{\GPFacRaw^{-n}}{\GPFacRaw^{-n}/(1-\RPFac) - (1-\RNrmByG^{-1}\RNrmByG^{-n})/(1-\RNrmByG^{-1})}\right)  & = \left(\frac{1}{1/(1-\RPFac) + \RNrmByG^{-n}\RNrmByG^{-1}/(1-\RNrmByG^{-1})}\right)
    \end{aligned}\end{gathered}
    ```

[^for-an-example]: For an example of this configuration of parameters, see the notebook `doApndxLiqConstr.nb` in the Mathematica software archive.

[^without-the-point]: Without the point mass the borrowing limit is computed from the law’s infimum, which no point of the discretized law reaches, so the discretized problem is strictly one whose limit is tighter than its own natural limit; its solution converges as the number of points grows (with 800 points the target and pseudo-target are $0.3931$ and $0.4179$, against $0.3926$ and $0.4174$ with 200).

[^for-convenience-the]: For convenience, the equivalent ($\equiv$) mathematical statement of each condition is expressed nearby in parentheses.

[^for-a-popular]: For a popular introduction to category theory, see {cite:t}`riehl2017category`.

[^but-the-rest]: But the rest of our notation does not necessarily abide by the other conventions of category theory diagrams.

[^the-corresponding-algebra]: The corresponding algebra is

    ```{math}
    :label: eq-cnclRIC
    :enumerated: false
    \begin{gathered}\begin{aligned}
    \cncl{\FHWC}:~~~~  \Rfree & < \PermGroFac
    \\ \cncl{\GICRaw}:~~~~ \PermGroFac & < \APFac
    \\ \Rightarrow \cncl{\RIC}:~~~~\Rfree & < \APFac ,
    \end{aligned}\end{gathered}
    ```

    .

[^in-the-form]: in the form $\APFac < {(\Rfree/\PermGroFac)}^{1/\CRRA}\PermGroFac$
