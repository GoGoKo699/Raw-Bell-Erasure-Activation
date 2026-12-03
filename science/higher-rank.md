# Higher-rank measurements beyond two pairs

The [two-copy theorem](two-copy-optimum.md) optimizes all Alice measurements. For larger blocks, the [rank-one theorem](rank-one-frontier.md) still gives an exact activation threshold in its class. Higher-rank measurements can increase the violation. An exact threshold result also holds for a larger family that allows arbitrarily many active Jordan blocks.

## Threshold for paired product strings with aligned axes

Work in a fixed tensor-product basis of Alice's $`n`$ qubits. Partition its basis strings into singleton blocks and disjoint pairs. The two Alice reflections are block diagonal in this partition. Each singleton supplies a deterministic response for each setting. On a pair, the restrictions of $`A_0+A_1`$ and $`A_0-A_1`$, in either order, are $`2s Z`$ and $`2c X_\phi`$, where $`Z`$ distinguishes the two basis strings and $`X_\phi`$ is off-diagonal. Each block has its own $`s,c\ge 0`$ with $`s^2+c^2=1`$, its own assignment of the two axes, and arbitrary axis signs and off-diagonal phase. This includes the attaining strategies of the one-, two- and rank-one multicopy results. It also includes any local basis rotation because flagged erasure is covariant under independent unitary rotations of the input qubits.

Let $`q=1-\eta`$, $`D=2^n`$, and let $`k_b`$ be the Hamming distance between the strings of pair $`b`$. The [mask trace-norm formula](model.md#eliminate-bobs-optimization) gives the upper bound

```math
S\le 2+\frac4D\sum_b
\left[\sqrt{\eta^{2k_b}+(1-q^{k_b})^2}-1\right].
```

To prove it, use the trace-norm triangle inequality over the blocks for each mask and each of the two reduced operators. Each singleton can contribute at most $`2/D`$. In a paired block the reduced diagonal difference has trace norm $`4s`$ if at least one differing slot survives, and vanishes otherwise. The reduced off-diagonal operator has trace norm $`4c`$ if every differing slot survives, and vanishes otherwise. Identical slots can be traced out without changing either surviving norm. The pair's weighted contribution is therefore bounded by $`4[s(1-q^{k_b})+c\eta^{k_b}]/D`$. Cauchy–Schwarz maximizes that expression over the block angle. Replacing two singletons by a pair subtracts $`4/D`$ from the deterministic bound, which gives the formula.

For $`0\lt \eta\lt 1`$, the squared factor in a distance-$`k`$ contribution exceeds one exactly when

```math
g(k)>2,\qquad g(t)=(\eta^2/q)^t+q^t.
```

The function $`g`$ is convex and $`g(0)=2`$. If $`g(n)\le 2`$, then $`g(k)\le 2`$ for every $`k\le n`$ and the all-block upper bound is at most two. If $`g(n)>2`$, one GHZ pair of strings at distance $`n`$, with deterministic outputs on the rest, attains a violation. The endpoints $`\eta=0,1`$ follow directly. Thus the threshold throughout this paired family equals the rank-one threshold for every $`n`$, and its large-block limit is $`(\sqrt5-1)/2`$.

The restriction on the block axes matters. A general Jordan pair can have nonzero diagonal components in both axes. A general Jordan basis can also consist of entangled states. The triangle-inequality argument with one diagonal and one off-diagonal axis does not give an unrestricted threshold.

## A necessary amount of measurement rank to beat the limiting threshold

A different bound on Alice reflections allows arbitrary Jordan bases and arbitrary block axes. Relabel the outcomes of each setting to take the smaller negative rank, and interchange settings as needed to write $`A_x=I-2P_x`$ with $`r_0\le r_1\le D/2`$. Suppose $`r_0>0`$, and define

```math
\pi=\Pr\{2^L\lt r_0+r_1\},\qquad L\sim\mathrm{Binomial}(n,q).
```

Then

```math
S(A_0,A_1;\eta)
\le 2+\frac{4r_0}{D}
\left[\sqrt{\pi^2+(1-q^n)^2}-1\right].
```

To see this, decompose the two projector ranges by principal angles. There are $`r_0`$ paired two-dimensional blocks with eigenvalues $`\pm2c_i`$ for $`M_+=A_0+A_1`$ and $`\pm2s_i`$ for $`M_-=A_0-A_1`$, where $`c_i^2+s_i^2=1`$. A common negative eigenvector can be paired with a common positive one, corresponding to $`c_i=1`$. The remaining $`r_1-r_0`$ singletons carry joint signs $`(+,-)`$, and all other singletons carry $`(+,+)`$. Consequently

```math
\|M_+\|_1=\mathrm{Tr}M_++4\sum_i c_i,
\qquad
\|M_-\|_1=2(r_1-r_0)+4\sum_i s_i.
```

For a mask erasing $`L`$ slots, the positive matrix $`\mathrm{Tr}_{J^c}(P_0+P_1)`$ has trace $`r_0+r_1`$. If $`2^L\ge r_0+r_1`$, the reduced $`M_+`$ is positive and its trace norm equals its trace. For smaller erasures trace-norm contraction bounds the excess over the trace by $`4\sum_i c_i`$. The same contraction bounds the reduced $`M_-`$ on every nonempty mask. On the empty mask it is a scalar of magnitude $`2(r_1-r_0)`$. Inserting these bounds in the mask formula leaves the baseline $`2-4r_0/D`$ and a contribution $`4[\pi c_i+(1-q^n)s_i]/D`$ per pair. Cauchy–Schwarz gives the displayed bound. If $`r_0=0`$, a deterministic setting gives $`S\le2`$ directly. For $`r_0=r_1=1`$ the cutoff probability is $`\pi=\eta^n`$, recovering the rank-one upper bound.

In particular, if $`\log_2(r_0+r_1)=o(n)`$ and $`\eta`$ is fixed in $`(0,1)`$, the binomial tail has $`\pi=\eta^{n+o(n)}`$. For any fixed $`\eta\lt (\sqrt5-1)/2`$, the ratio $`\pi^2/q^n`$ then vanishes. Eventually $`\pi^2+(1-q^n)^2\lt 1`$, which precludes violation at these ranks. More quantitatively, if $`r_0+r_1\le2^{\alpha n+o(n)}`$ with $`0\le\alpha\lt q`$, the binomial lower-tail exponent implies no violation at sufficiently large $`n`$ whenever

```math
2 D_{\rm bin}(\alpha\Vert q)>-\log q,
\qquad
D_{\rm bin}(a\Vert q)=a\log(a/q)+(1-a)\log[(1-a)/(1-q)].
```

At fixed survival strictly below the golden-ratio threshold, the inequality holds on a nonzero interval of rank exponents containing $`\alpha=0`$. Beating that threshold at arbitrarily large block sizes therefore needs ranks exponential in $`n`$ after taking the smaller outcome rank for each setting. This is a restriction on the spectra of Alice's binary measurements. Gate counts and the unrestricted survival threshold remain open.

## A balanced full-block example

Write $`F=X^{\otimes n}`$ and let $`Z_j`$ act on slot $`j`$. For any $`n\ge2`$, choose $`s,c\ge0`$ with $`s^2+c^2=1`$ and use

```math
A_0=sZ_1+cF,\qquad A_1=sZ_2-cFZ_1Z_2.
```

Each is a traceless reflection because the displayed terms in each setting are Hermitian involutions that anticommute. In the common pairs $`\{|x\rangle,|\bar x\rangle\}`$, the axes exchange roles depending on the parity of the first two bits. Full survival contributes $`2(s+c)`$. Any strict mask that retains at least one of the first two slots contributes $`2s`$, since the $`F`$ terms vanish and the two reduced diagonal trace norms sum to $`2s`$ after normalization. The remaining masks contribute zero. Optimizing the angle gives

```math
S_\mathrm{balanced}(\eta,n)=2\sqrt{\eta^{2n}+(2\eta-\eta^2)^2}.
```

For example, at $`n=3`$ and $`\eta=0.8`$, this gives $`2.176`$, versus approximately $`2.0582`$ for the three-pair rank-one optimum. Using the two-pair optimizer and ignoring the third slot gives approximately $`2.3076`$ at the same survival probability. The balanced construction demonstrates an improvement over the rank-one restriction while the first-two-slot readout still sets its diagonal survival term.

## Finite search outside the paired family

A seeded alternating trace-sign optimization searched arbitrary complex reflections for $`n=2,3,4`$, with 70 starts per tested survival probability. It alternated between the exact mask-dependent Bob best response and the two exact Alice best responses. At $`\eta=0.617,0.64`$ for all three sizes, and at a point $`0.005`$ below each size's rank-one threshold, no run gave a value above two. At $`n=4,\eta=0.67`$ it recovered the value of the three-pair strategy tensored with the spectator identity, within numerical tolerance. Some above-threshold runs also converged to the local value. The [exploration script](../verification/explore_higher_rank.py) reproduces the search and checks the balanced construction against direct matrix evaluation. This optimization supplies lower bounds and identifies no global optimum for $`n\ge3`$.
