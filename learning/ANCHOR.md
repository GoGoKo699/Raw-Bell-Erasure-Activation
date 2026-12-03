# From Scarani's CHSH test to lost raw Bell pairs

The educational anchor is **Valerio Scarani, *Bell Nonlocality*, Oxford University Press, 2019**, print ISBN 9780198788416. The [publisher's open-access edition](https://doi.org/10.1093/oso/9780198788416.001.0001) and the [OAPEN full-text copy](https://library.oapen.org/handle/20.500.12657/59110) have the section numbering used here. The sections below build the CHSH test and explain the detection loophole. The [project proofs](../science/model.md) supply the loss-channel constraints and the collective-measurement optimization.

## Targeted reading

| Sections in the 2019 edition | What they supply | Where to use them |
|---|---|---|
| [§§1.2.1, 1.3, and 1.5.2](https://doi.org/10.1093/oso/9780198788416.003.0001) | Inputs and outputs in a Bell experiment, the CHSH game, and how discarding trials can introduce a detection loophole. | [M01](MILESTONES.md#m01-bell-behaviors)–[M02](MILESTONES.md#m02-the-local-chsh-bound), [M07](MILESTONES.md#m07-a-flagged-erasure), and [M08](MILESTONES.md#m08-scoring-every-trial). |
| [§§2.1, 2.3, and 2.5](https://doi.org/10.1093/oso/9780198788416.003.0002) | The conditional probability table, deterministic local responses, and the CHSH correlator. | [M01](MILESTONES.md#m01-bell-behaviors), [M02](MILESTONES.md#m02-the-local-chsh-bound), and [M10](MILESTONES.md#m10-the-fixed-source-question). |
| [§§3.1–3.3](https://doi.org/10.1093/oso/9780198788416.003.0003) | Quantum realization of a Bell behavior, optimization of CHSH for a two-qubit state, and the role of the state family in a nonlocality question. | [M03](MILESTONES.md#m03-binary-quantum-observables)–[M06](MILESTONES.md#m06-the-intact-pair), [M14](MILESTONES.md#m14-the-one-pair-benchmark), and [M29](MILESTONES.md#m29-proof-and-numerical-evidence). |

## Translate the Bell experiment

| Textbook object | Raw-pair experiment |
|---|---|
| Settings $`x,y\in\{0,1\}`$ and binary outputs $`a,b\in\{-1,1\}`$ | Each setting pair produces exactly one outcome pair, including an empty receiver mask. |
| Behavior $`p(a,b\mid x,y)`$ | The unconditional behavior is the probability-weighted sum of the behaviors for the possible receiver masks $`J`$. |
| Local quantum observables $`A_x,B_y`$ | Alice implements $`A_x`$ on all her halves. Bob can choose $`B_{y,J}`$ because his local erasure flags identify the surviving slots. |
| Correlator $`E_{xy}=\mathbb E[ab\mid x,y]`$ | The same unconditional correlator is scored, using $`S=E_{00}+E_{01}+E_{10}-E_{11}`$. |

A binary quantum measurement gives an observable $`A=E_+-E_-`$ with $`-I\le A\le I`$. Projective binary measurements have $`A^2=I`$. For a whole Bell pair, Alice's and Bob's matrices are linked by $`\langle\Phi^+|M\otimes B|\Phi^+\rangle=\operatorname{Tr}(M^{\mathsf T}B)/2`$. If Bob loses a half, Alice's corresponding state is maximally mixed. For many pairs, averaging over those halves produces an ordinary partial trace, with normalization by $`2^n`$ from the original pairs. The [model](../science/model.md#eliminate-bobs-optimization) uses this identity to choose Bob's optimal observable for each setting and mask.

Scarani's detection-loophole discussion explains why the scored behavior must include every trial. A receiver flag changes which local measurement Bob can implement. Once he returns a binary output on that branch, its correlators stay in the full Bell score with their physical probability. An empty mask allows setting-dependent constants. Which values those constants produce follows from Alice's marginal, and depends on the particular measurement strategy.

## Worked example with two pairs

Choose survival probability $`\eta=0.69`$. Let $`X,Y,Z`$ be the Pauli matrices and use the balanced observables

```math
A_0=sZ\otimes I+aX\otimes X,
\qquad A_1=sI\otimes Z+aY\otimes Y,
\qquad (s,a)=\frac{(2-\eta,\eta)}{\sqrt{(2-\eta)^2+\eta^2}}.
```

In each observable the two Pauli products anticommute. Since $`s^2+a^2=1`$, these are binary reflections. Bob uses the signs of the transposed reductions of $`A_0+A_1`$ and $`A_0-A_1`$ for his two settings. A lost factor removes any traceless Pauli term acting on that factor. Thus each singleton mask retains only one local $`Z`$ term in each reduced matrix. Both original settings are traceless, so the empty branch has score zero. When both links survive, both coefficients contribute to the trace norms.

| Bob's mask | Probability per mask | CHSH value conditional on the mask |
|---|---|---|
| Both pairs survive | $`\eta^2`$ | $`2(s+a)`$ |
| Exactly the first or exactly the second survives | $`\eta(1-\eta)`$ | $`2s`$ for each mask |
| Neither survives | $`(1-\eta)^2`$ | $`0`$ |

The physical weighted score is $`2\eta[(2-\eta)s+\eta a]\approx2.043239`$. One raw pair at the same survival probability has optimum $`2`$. The [two-pair proof](../science/two-copy-optimum.md) establishes optimality by comparing all measurement ranks. The same calculation illustrates why the conditional two-survivor score alone would answer a different statistical question.

## Where the full proofs enter

The textbook's single-state CHSH optimization guides the use of binary observables. The exact two-pair converse additionally has to bound the reductions of the **same** two Alice observables on different masks. For larger blocks the [rank-one frontier](../science/rank-one-frontier.md) couples all masks through two vectors and their overlap. The [higher-rank analysis](../science/higher-rank.md) gives the same activation threshold for collections of product-string pairs with aligned axes, even though the extra blocks can raise the score. The [milestone map](MILESTONES.md) follows each dependency in order.
