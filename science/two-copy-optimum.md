# Exact CHSH optimum with two raw Bell pairs

For two pairs in the [flagged erasure model](model.md), the maximum over all binary local measurements is

```math
\boxed{
S_2(\eta)=\max\left\{2,\ 2\eta\sqrt{(2-\eta)^2+\eta^2}\right\}.
}
```

The survival threshold is the unique root of $`\eta\sqrt{(2-\eta)^2+\eta^2}=1`$ in $`[0,1]`$, approximately **0.671859751039**. The interval from this threshold to $`1/\sqrt2`$ gives a CHSH violation with a collective measurement on two raw pairs even though a single raw pair cannot violate CHSH under the same loss.

## Measurements that attain the optimum

Write $`f=\eta\sqrt{(2-\eta)^2+\eta^2}`$ and choose $`(a,s)=(\eta,2-\eta)/\sqrt{(2-\eta)^2+\eta^2}`$. Alice uses two-qubit observables

```math
A_0=s\,Z\otimes I+a\,X\otimes X,\qquad
A_1=s\,I\otimes Z+a\,Y\otimes Y.
```

The two Pauli operators in each setting anticommute, so both observables are traceless reflections. They can be measured by a local two-qubit Pauli rotation followed by a single-qubit $`Z`$ measurement. In particular, for the anticommuting pair $`P,Q`$ in a setting, the unitary $`U=\exp(\theta QP/2)`$, with $`\cos\theta=s`$ and $`\sin\theta=a`$, gives $`UPU^\dagger=sP+aQ`$.

When both slots survive, let $`\Pi_\mathrm{e},\Pi_\mathrm{o}`$ project onto even and odd computational-basis parity. Bob's two optimal signs are

```math
B_0=\Pi_\mathrm{e}(Z\otimes I)+\Pi_\mathrm{o}(X\otimes X),
\qquad
B_1=\Pi_\mathrm{e}(X\otimes X)+\Pi_\mathrm{o}(Z\otimes I).
```

Both $`M_+=A_0+A_1`$ and $`M_-=A_0-A_1`$ have eigenvalues $`\pm2s,\pm2a`$. The branch gives $`2(a+s)`$. If just slot 1 survives, Bob uses $`B_0=B_1=Z`$. For slot 2 he uses $`B_0=Z`$ and $`B_1=-Z`$. Each gives a branch value of $`2s`$. If neither survives, Bob outputs a fixed sign and this branch contributes zero. Weighting all four patterns gives $`2[\eta^2 a+(2\eta-\eta^2)s]=2f`$. Deterministic outputs in every pattern achieve the other branch of the optimum, $`2`$.

## Upper bound over all Alice measurement ranks

By the [reflection reduction](model.md#eliminate-bobs-optimization), each Alice projector can be taken to have rank 0, 1 or 2. If one rank is zero, the observables commute. They can be measured jointly to give a classical pair of potential Alice outcomes, which yields a local model for the two-setting correlations. It remains to consider the three pairs of nonzero ranks.

### Two rank-one projectors

The [rank-one theorem](rank-one-frontier.md) with $`n=2`$ gives $`1+f`$.

### Two rank-two projectors

Apply Jordan's lemma to the two reflections. On a two-dimensional joint block, $`M_+`$ has eigenvalues $`\pm u_i`$ and $`M_-`$ has eigenvalues $`\pm v_i`$, with $`u_i,v_i\ge0`$ and $`u_i^2+v_i^2=4`$. The same description covers any commuting one-dimensional blocks by pairing them. Since both reflections have trace zero, the residual joint signs $`(+,+)`$ and $`(-,-)`$ have equal multiplicities, as do $`(+,-)`$ and $`(-,+)`$. Pairing yields two blocks in total.

For either traceless operator $`M=M_\pm`$, both reduced two-by-two matrices are traceless. Their Hermitian signs can be chosen as Pauli axes $`P,Q`$. In the following variational identity the maximum runs over such axes:

```math
\left\|\operatorname{Tr}_2M\right\|_1+
\left\|\operatorname{Tr}_1M\right\|_1
=\max_{P,Q}\operatorname{Tr}\bigl[M(P\otimes I+I\otimes Q)\bigr]
\le 4\|M\|_\infty .
```

The inequality follows from the eigenvalues $`2,0,0,-2`$ of the sum and trace-norm duality. The full-survival contribution is $`(u_1+u_2+v_1+v_2)/2`$ before weighting, and the empty pattern gives zero. The two singleton masks have equal weight, so

```math
S\le \frac{\eta^2}{2}(u_1+u_2+v_1+v_2)
+\eta(1-\eta)\bigl(\max_i u_i+\max_i v_i\bigr).
```

Order the blocks by $`u_1\ge u_2`$, which gives $`v_1\le v_2`$. Each circle $`u_i^2+v_i^2=4`$ has one coefficient $`\eta^2/2+\eta(1-\eta)`$ and one coefficient $`\eta^2/2`$. Cauchy–Schwarz gives $`S\le 2f`$, attained by the observables above.

### One rank-one and one rank-two projector

Take $`A_0`$ to have a rank-one negative eigenspace and $`A_1`$ to be traceless. There can be at most one noncommuting Jordan block, since each such block contains a negative eigenvector of $`A_0`$. The full-survival CHSH value is at most $`1+\sqrt2`$ because two commuting one-dimensional blocks contribute at most one in total, and the two-dimensional block contributes at most $`\sqrt2`$ after division by dimension. If all blocks commute, the full-survival value is at most two. The empty branch gives one, from the traces $`\operatorname{Tr} A_0=2`$ and $`\operatorname{Tr}A_1=0`$.

For a singleton mask retaining slot $`j`$, write the normalized partial traces as $`I/2+x_j\cdot\sigma`$ for $`A_0`$ and $`y_j\cdot\sigma`$ for $`A_1`$. The first satisfies $`|x_j|\le1/2`$ by the Bloch bound on the reduced pure-state projector. For the second, the local trace-norm inequality above applied to $`M=A_1`$ gives $`|y_1|+|y_2|\le1`$.

The singleton value is

```math
g(x,y)=\max\{1/2,|x+y|\}+\max\{1/2,|x-y|\}.
```

Along a unit direction $`\hat y`$, $`g(x,t\hat y)`$ is convex in $`t\in[0,1]`$. At zero it is one. At one both vector norms are at least $`1/2`$, and their sum is at most $`2\sqrt{1+|x|^2}\le\sqrt5`$. It follows that the singleton values sum to at most $`1+\sqrt5`$. All these bounds are simultaneously attained by $`A_1=Z\otimes I`$ and the rank-one projector of $`A_0`$ onto $`|+\rangle\otimes|0\rangle`$.

The exact mixed-rank value is consequently

```math
1+\sqrt2\,\eta^2+(\sqrt5-1)\eta(1-\eta)\le 1+f.
```

For the last inequality, put $`x=\eta^2`$ and $`y=\eta(1-\eta)`$. The square of $`f=\sqrt{x^2+(x+2y)^2}`$ has the same $`x^2`$ coefficient as the square of $`\sqrt2\,x+(\sqrt5-1)y`$, and larger $`xy`$ and $`y^2`$ coefficients. Finally $`1+f\le\max\{2,2f\}`$, which closes the upper bound.
