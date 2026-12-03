# The raw-pair Bell test under erasure

A source supplies $`n`$ independent qubit Bell pairs, each prepared as $`|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt 2`$. Alice keeps her halves. Each of Bob's halves passes independently through a flagged erasure channel of survival probability $`\eta`$.

```math
\mathcal E_\eta(\rho)=\eta\rho\oplus(1-\eta)\operatorname{Tr}(\rho)|e\rangle\langle e|.
```

The orthogonal erasure state marks the original slot, so Bob learns the subset $`J`$ of surviving slots. He can choose his measurement as a function of $`J`$ and his setting. Alice gets only her setting and her $`n`$ qubits. The resource is the fixed tensor product of unencoded pairs. Each setting gives one binary outcome on every trial, including trials where Bob receives only erasure symbols. The parties do not communicate or condition the reported statistics on successful measurements or loss patterns.

The figure of merit is the largest CHSH value, with two settings per party and outcomes in $`\{-1,1\}`$. Write $`A_0,A_1`$ for Alice's Hermitian contractions and $`B_{0,J},B_{1,J}`$ for Bob's. The orientation used here has CHSH operator $`(A_0+A_1)\otimes B_{0,J}+(A_0-A_1)\otimes B_{1,J}`$ in each block. Local response strategies attain the bound $`2`$.

## Eliminate Bob's optimization

Let $`D=2^n`$, let $`J^c`$ be the erased slots, and put $`M_\pm=A_0\pm A_1`$. Conditioned on $`J`$, Alice's halves of the erased pairs are maximally mixed and the other links remain Bell pairs. The maximally entangled trace identity gives the branch correlation

```math
\left\langle M\otimes B\right\rangle_J
=\frac{1}{D}\operatorname{Tr}\!\left[
\left(\operatorname{Tr}_{J^c}M\right)^{\mathsf T}B
\right].
```

The transpose uses the computational basis. For each Bob setting the optimal observable is the sign of the corresponding Hermitian reduced matrix, with either output assigned on its kernel. The weighted CHSH optimum at fixed Alice observables is therefore

```math
S(A_0,A_1;\eta)=\sum_{J\subseteq[n]}
\eta^{|J|}(1-\eta)^{n-|J|}
\frac{\left\|\operatorname{Tr}_{J^c}M_+\right\|_1+
\left\|\operatorname{Tr}_{J^c}M_-\right\|_1}{D}.
```

Here $`\|\cdot\|_1`$ is the trace norm. With $`J=\varnothing`$ the reduced matrices are scalars, and Bob's measurement is a fixed output for each setting.

For the unrestricted maximum, it suffices to optimize over reflections $`A_x^2=I`$. The expression above is convex in either $`A_x`$ with the other fixed, and the extreme points of the Hermitian contractions have every eigenvalue in $`\{-1,1\}`$. Each reflection can therefore be written $`A_x=I-2P_x`$ with $`P_x`$ a projector. Flipping Alice's outcome label for either setting leaves the optimized value invariant and replaces that projector's rank $`r`$ by $`D-r`$.

## Two benchmarks

For one pair, a constant Alice observable commutes with the other observable and gives a local distribution. Otherwise both extremal observables are traceless. The erased branch contributes zero, while the surviving branch attains the quantum bound $`2\sqrt2`$. Thus $`S_1(\eta)=\max\{2,2\sqrt2\,\eta\}`$ and one raw pair requires $`\eta>1/\sqrt2`$ to violate CHSH.

The [two-copy theorem](two-copy-optimum.md) gives the full optimum for two pairs and a realizing measurement. The [rank-one theorem](rank-one-frontier.md) gives the exact optimum in a specified class for every block size and an unrestricted lower bound of one half on the required survival probability.
