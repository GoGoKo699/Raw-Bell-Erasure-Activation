# Statistical evidence near the rank-one threshold

The CHSH threshold answers whether a positive violation exists. A finite-data test also depends on the gap above 2. The gap can become exponentially small as the best rank-one protocol approaches its limiting survival threshold.

## Cost in scored trials

Choose the settings independently and uniformly on each trial. The probability that the trial wins the CHSH game is $`p=(S+4)/8`$. A CHSH gap $`\Delta=S-2>0`$ therefore increases the win probability over the local bound by $`\Delta/8`$.

For independent identical trials, a win-count test with fixed false-positive and false-negative targets in $`(0,1/2)`$ needs $`\Theta(\Delta^{-2})`$ trials as $`\Delta\downarrow0`$. Hoeffding's inequality gives sufficiency. For necessity in a test that retains only the wins, compare the Bernoulli alternatives $`3/4+\Delta/8`$ and $`3/4`$. Their one-trial relative entropy is $`\Theta(\Delta^2)`$, and the $`N`$-sample relative entropy is $`N`$ times that value. Data processing through the binary test decision bounds the $`N`$-sample relative entropy away from zero at fixed error targets. This is a statement about the CHSH win statistic. Each trial also consumes the chosen number of raw pairs.

## Best rank-one gap near its infimum

Put $`\tau=(\sqrt5-1)/2`$, $`q=1-\eta`$, and $`r=\eta^2/q`$. Let $`\Delta_*(\eta)`$ be the largest positive gap over rank-one strategies and all integer copy numbers. The [rank-one formula](rank-one-frontier.md) gives the gap at copy number $`n`$ by rationalizing the square root:

```math
\Delta_n(\eta)=
\frac{4\,2^{-n}\left(\eta^{2n}-2q^n+q^{2n}\right)}
     {1+\sqrt{\eta^{2n}+(1-q^n)^2}}.
```

As $`\eta\downarrow\tau`$ from above, the number of copies of any violating strategy diverges. For each fixed $`n`$, at $`\tau`$ the bracket is $`-q^n+q^{2n}\lt 0`$, so bounded copy numbers have a strictly negative gap in a neighborhood. The violation condition forces $`n\log r>\log(2-q^n)`$. In the same limit every violating $`n`$ thus obeys $`n\log r\ge\log 2-o(1)`$, uniformly over the violating copy numbers.

Write $`\beta=2/\tau+1/(1-\tau)`$, so that $`\log r=\beta(\eta-\tau)+O((\eta-\tau)^2)`$. The gap is bounded above by $`4(\eta^2/2)^n`$. For a lower bound, choose any fixed $`\kappa>0`$ and use $`n=\lceil\log(2+\kappa)/\log r\rceil`$. Then $`2q^n\le2\eta^{2n}/(2+\kappa)`$, so the numerator is bounded below by a positive constant depending on $`\kappa`$ times $`(\eta^2/2)^n`$. The denominator is bounded uniformly above. Taking the limit and then letting $`\kappa\downarrow0`$ yields

```math
\lim_{\eta\downarrow\tau}
(\eta-\tau)\log\Delta_*(\eta)
=
-\frac{\log 2}{\beta}\log\left(\frac{2}{\tau^2}\right).
```

All logarithms in this limit are natural. Consequently the number of iid scored trials optimized over copy numbers has twice this positive exponential rate for its logarithm. This is the cost of detecting violation using rank-one measurements and the win statistic. It excludes any claim about the sample efficiency of a different measurement class or a test retaining additional data.

[Scientific account](README.md) · [Related work](../references/RELATED_WORK.md)
