# Rank-one reflections for any number of pairs

Keep the [raw-pair model](model.md) and restrict both of Alice's reflections to a one-dimensional negative eigenspace, up to outcome relabelling. Bob may use any binary measurement on his surviving slots. The exact CHSH optimum in this class is

```math
S_n^{(1)}(\eta)=2+\frac{4}{2^n}
\left(\sqrt{\eta^{2n}+\left[1-(1-\eta)^n\right]^2}-1\right).
```

The restriction is on Alice's projectors. For $`n\ge3`$, higher-rank projectors are allowed in the unrestricted problem.

## Proof and attaining measurements

Write $`D=2^n`$, $`A_0=I-2|u\rangle\langle u|`$ and $`A_1=I-2|v\rangle\langle v|`$. Let $`a=|\langle u|v\rangle|`$ and $`s=\sqrt{1-a^2}`$. With full survival the two trace norms from the branch formula are $`2D-4+4a`$ and $`4s`$. To see this, the eigenvalues of the sum of the two projectors on their span are $`1\pm a`$, and the difference has nonzero eigenvalues $`\pm s`$. The coincident-projector endpoints follow by continuity.

For any mask with at least one erased slot, let $`\ell\ge1`$ count those slots and write $`\rho_u,\rho_v`$ for the corresponding reduced states. The reduced sum is positive:

```math
\mathrm{Tr}_{J^c}(A_0+A_1)=2^{\ell+1}I-2(\rho_u+\rho_v)\succeq0.
```

Its trace norm is therefore its trace, $`2D-4`$. The reduced difference has trace norm at most $`4s`$ by trace-norm contraction under partial trace, and has norm zero when all slots are erased. These bounds give

```math
S(A_0,A_1;\eta)\le
2-\frac{4}{D}
+\frac{4}{D}\left[\eta^n a+\left(1-(1-\eta)^n\right)s\right].
```

One pair of vectors saturates the branch inequalities simultaneously. Set

```math
|u\rangle=\cos\alpha\,|0^n\rangle+\sin\alpha\,|1^n\rangle,\qquad
|v\rangle=\sin\alpha\,|0^n\rangle+\cos\alpha\,|1^n\rangle,
\qquad 0\le\alpha\le\pi/4 .
```

For every proper nonempty subset, tracing out any slot removes coherence between the two strings. The reduced difference is then $`\cos(2\alpha)(|0^{|J|}\rangle\langle0^{|J|}|-|1^{|J|}\rangle\langle1^{|J|}|)`$, with trace norm $`2\cos(2\alpha)`$. Thus every nonempty branch attains the maximum difference norm, and $`a=\sin(2\alpha)`$ and $`s=\cos(2\alpha)`$ cover the unit quarter circle. The optimal choice aligns $`(a,s)`$ with $`(\eta^n,1-(1-\eta)^n)`$. Bob uses the corresponding reduced signs from the [branch formula](model.md#eliminate-bobs-optimization).

## Survival thresholds and violation size

The class violates CHSH exactly if

```math
\left(\frac{\eta^2}{1-\eta}\right)^n>2-(1-\eta)^n
\qquad (0\lt \eta\lt 1).
```

The finite-block threshold is above $`\eta_G=(\sqrt5-1)/2`$ for every $`n`$ and converges to $`\eta_G`$ as $`n`$ increases. Indeed, the left side stays at most one for $`\eta\le\eta_G`$. For any $`\eta>\eta_G`$ it grows exponentially, while the right side stays below two. Each finite threshold is unique because both coordinates of $`(\eta^n,1-(1-\eta)^n)`$ are increasing on the unit interval.

| Number of pairs | Rank-one survival threshold |
| --- | --- |
| 1 | 0.707106781187 |
| 2 | 0.671859751039 |
| 3 | 0.656045768092 |
| 4 | 0.647147242056 |
| 8 | 0.632795893890 |
| 16 | 0.6254260542 |

The threshold is an existence statement. At fixed $`\eta_G\lt \eta\lt 1`$ the violation tends to zero as the block grows. In fact

```math
S_n^{(1)}(\eta)-2\ \sim\ 2\left(\frac{\eta^2}{2}\right)^n.
```

For this asymptotic expression, rationalize the square-root difference and note that $`(1-\eta)^n/\eta^{2n}\to0`$. The restriction to a single rank-one projector per setting limits the fraction of the maximally mixed local state contributing to the violation.

The [trial-cost calculation](statistical-evidence.md) gives the leading exponential cost of detecting a violation near the limiting threshold, even after optimizing the copy number for the CHSH win statistic.

## Unrestricted obstruction at one half

For $`0\le\eta\le1/2`$, the single-pair state has a symmetric extension to two possible Bob systems. With $`\epsilon=|e\rangle\langle e|`$ and $`\Phi=|\Phi^+\rangle\langle\Phi^+|`$, use

```math
\Omega_{AB_0B_1}
=\eta\Phi_{AB_0}\otimes\epsilon_{B_1}
+\eta\Phi_{AB_1}\otimes\epsilon_{B_0}
+(1-2\eta)\frac{I_A}{2}\otimes\epsilon_{B_0}\otimes\epsilon_{B_1}.
```

Both $`AB_j`$ marginals give the same erasure state. The tensor power extends the full $`n`$-pair source, with one complete block for each of Bob's two settings. The two different Bob measurements can be performed jointly on the extended state because their blocks are separate. Their joint outputs are independent of Alice's setting and supply a joint distribution for Bob's two potential answers. Alice's conditional output distribution then gives an ordinary local model for both Bob settings. This proves that the unrestricted value is two for $`\eta\le1/2`$ at every block size, even for collective binary measurements. The unrestricted asymptotic threshold for the fixed raw source lies in $`[1/2,\eta_G]`$.
