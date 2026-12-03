# Project understanding map

The **10 background and preliminary milestones** assemble the Bell experiment from its settings, source and loss record. The **20 narrative and innovation milestones** have room for the mask optimization, three two-pair rank cases and the distinct larger-block arguments. The [Scarani bridge](ANCHOR.md) connects the single educational anchor to the model and gives a worked example.

| Milestones | Understanding gained |
|---|---|
| [M01](#m01-bell-behaviors)–[M06](#m06-the-intact-pair) | Bell behaviors, observables and intact-pair correlations |
| [M07](#m07-a-flagged-erasure)–[M10](#m10-the-fixed-source-question) | The full source, loss and scoring rules |
| [M11](#m11-independent-optimization-for-bob)–[M15](#m15-jordan-blocks-for-two-settings) | Trace-norm reduction, reflections and the benchmark |
| [M16](#m16-the-balanced-two-pair-bound)–[M21](#m21-reading-an-all-trial-example) | Exact two-pair optimization and realizing measurements |
| [M22](#m22-rank-one-geometry-for-many-pairs)–[M26](#m26-the-asymptotic-rank-one-threshold) | The many-pair rank-one construction and converse |
| [M27](#m27-a-universal-floor-from-shareability)–[M30](#m30-the-complete-fixed-source-result) | Universal and rank-dependent bounds, evidence and synthesis |

## Background and preliminaries

### M01 Bell behaviors

**Central question.** Which data are used to evaluate the Bell experiment?

**Understanding target.** Interpret the four distributions $`p(a,b\mid x,y)`$ as one behavior, with a binary local output for each local setting. Compute each correlator by averaging the product of the two outputs.

**Prerequisites.** This milestone starts the route.

**Conceptual connection.** Grouping by settings is part of the Bell statistic. The receiver's loss pattern contributes through the distribution within each group.

**Canonical sources.** [Scarani §§1.2.1 and 2.1](ANCHOR.md#targeted-reading), [experimental model](../science/model.md).

### M02 The local CHSH bound

**Central question.** Why is the local score bounded by two?

**Understanding target.** For deterministic signs, use $`b_0+b_1`$ and $`b_0-b_1`$ to show that exactly one summand in $`a_0(b_0+b_1)+a_1(b_0-b_1)`$ contributes magnitude two. Average over a shared local variable.

**Prerequisites.** [M01](#m01-bell-behaviors).

**Conceptual connection.** The bound applies to the complete all-trial behavior. Constant outputs attain its upper endpoint at any survival probability.

**Canonical sources.** [Scarani §§1.3, 2.3, and 2.5](ANCHOR.md#targeted-reading), [experimental model](../science/model.md).

### M03 Binary quantum observables

**Central question.** How do two measurement effects become one operator?

**Understanding target.** Use $`A=E_+-E_-`$ and $`E_++E_-=I`$ to see why $`A`$ is a Hermitian contraction. Recognize the square-to-identity property when the two effects are projectors.

**Prerequisites.** [M01](#m01-bell-behaviors).

**Conceptual connection.** The sum and difference of Alice's two observables appear in the CHSH operator. A condition on the spectrum will later reduce the optimization to reflections.

**Canonical sources.** [Scarani §3.1](ANCHOR.md#targeted-reading), [model](../science/model.md).

### M04 The maximally entangled trace identity

**Central question.** Why can a Bell-pair correlator be written as a trace on one space?

**Understanding target.** Expand $`|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2`$ in the computational basis and identify where the transpose and the factor of one half arise.

**Prerequisites.** [M03](#m03-binary-quantum-observables).

**Conceptual connection.** The algebra transfers the Alice operator to the matching receiver coordinates, which lets Bob optimize from a local matrix.

**Canonical sources.** [Scarani §§3.1–3.2](ANCHOR.md#targeted-reading), [branch correlation](../science/model.md#eliminate-bobs-optimization).

### M05 Partial trace over a lost partner

**Central question.** What replaces a pair correlation when Bob's half disappears?

**Understanding target.** Use the maximally mixed state on Alice's lost-partner factors to take an ordinary partial trace of her operator. For example, tracing a lost factor removes a traceless Pauli there and doubles an identity there.

**Prerequisites.** [M04](#m04-the-maximally-entangled-trace-identity).

**Conceptual connection.** The trace runs over the missing slots and the normalization keeps track of the original number of pairs. The same local observable has a different reduction on each mask.

**Canonical sources.** [Branch correlation](../science/model.md#eliminate-bobs-optimization), [worked example](ANCHOR.md#worked-example-with-two-pairs).

### M06 The intact pair

**Central question.** How does a Bell pair exceed the local bound with two settings?

**Understanding target.** Use two orthogonal Pauli axes for Alice and their normalized sum and difference for Bob. The Bell-pair trace identity gives $`2\sqrt2`$.

**Prerequisites.** [M02](#m02-the-local-chsh-bound), [M03](#m03-binary-quantum-observables), [M04](#m04-the-maximally-entangled-trace-identity).

**Conceptual connection.** The intact result is the reference value for any branch where no pairs are lost. Its effect on an observed score is multiplied by that branch's probability.

**Canonical sources.** [Scarani §3.2](ANCHOR.md#targeted-reading), [benchmarks](../science/model.md#two-benchmarks).

### M07 A flagged erasure

**Central question.** What does Bob learn when a qubit disappears?

**Understanding target.** Interpret the erasure state as orthogonal to the signal space. Bob can read which slots survived and use that information in a local binary measurement. Alice's retained register has the same size on every trial.

**Prerequisites.** [M03](#m03-binary-quantum-observables), [M05](#m05-partial-trace-over-a-lost-partner).

**Conceptual connection.** This is a local measurement resource. A flag conveys Bob's loss pattern while Alice still receives only her own setting.

**Canonical sources.** [Experimental model](../science/model.md), [anchor bridge](ANCHOR.md#translate-the-bell-experiment).

### M08 Scoring every trial

**Central question.** How is a local loss flag used without changing the population of scored trials?

**Understanding target.** Distinguish choosing a binary measurement within a mask from reporting a statistic conditional on that mask. An empty mask still has a prescribed output for each setting.

**Prerequisites.** [M01](#m01-bell-behaviors), [M02](#m02-the-local-chsh-bound), [M07](#m07-a-flagged-erasure).

**Conceptual connection.** The empty branch may have a different score from a successful transmission. Its probability belongs in the same CHSH average.

**Canonical sources.** [Scarani §1.5.2](ANCHOR.md#targeted-reading), [all-trial convention](../science/model.md).

### M09 Independent copies and masks

**Central question.** How do independent losses weight the possible observations?

**Understanding target.** Start with $`n`$ fixed Bell pairs. A specific surviving set $`J`$ occurs with probability $`\eta^{|J|}(1-\eta)^{n-|J|}`$. For two pairs count two singleton masks, each with the same weight.

**Prerequisites.** [M05](#m05-partial-trace-over-a-lost-partner), [M07](#m07-a-flagged-erasure), [M08](#m08-scoring-every-trial).

**Conceptual connection.** A singleton probability is a weight per mask. Different masks with the same size can have different scores because the two Alice settings need not treat all slots symmetrically.

**Canonical sources.** [Mask formula](../science/model.md#eliminate-bobs-optimization), [two-pair worked example](ANCHOR.md#worked-example-with-two-pairs).

### M10 The fixed-source question

**Central question.** Which resources are held fixed when the CHSH value is optimized?

**Understanding target.** Assemble the input and trial rules: a tensor product of raw pairs, independent one-sided flagged loss, two binary settings per party and one answer per party on every trial. Alice's observable depends only on her setting and Bob's depends on his setting and local mask.

**Prerequisites.** [M02](#m02-the-local-chsh-bound), [M06](#m06-the-intact-pair), [M07](#m07-a-flagged-erasure), [M08](#m08-scoring-every-trial), [M09](#m09-independent-copies-and-masks).

**Conceptual connection.** The allowed change is collective local measurement after distribution. Encoding the transmitted halves before loss changes the supplied states and the problem being solved.

**Canonical sources.** [Experimental model](../science/model.md), [anchor bridge](ANCHOR.md#translate-the-bell-experiment).

## Narrative and innovation

### M11 Independent optimization for Bob

**Central question.** Why may Bob optimize separately on different masks?

**Understanding target.** Read the receiver's flagged space as orthogonal sectors. Each sector has its own binary contraction, and the state is block diagonal across masks. The branch optimum is attained by putting the maximizing contractions in the corresponding blocks.

**Prerequisites.** [M07](#m07-a-flagged-erasure), [M09](#m09-independent-copies-and-masks), [M10](#m10-the-fixed-source-question).

**Conceptual connection.** Mask-by-mask optimization is permitted for Bob. Alice is optimized with one common pair of observables across the full sum.

**Canonical sources.** [Eliminate Bob's optimization](../science/model.md#eliminate-bobs-optimization).

### M12 Trace-norm formula

**Central question.** How is Bob's best choice obtained directly from a reduced Alice matrix?

**Understanding target.** Diagonalize a Hermitian matrix $`H`$ and maximize $`\operatorname{Tr}(HB)`$ over Hermitian contractions. The spectral sign attains $`\|H\|_1`$. Apply the result separately to the reduced $`A_0+A_1`$ and $`A_0-A_1`$.

**Prerequisites.** [M04](#m04-the-maximally-entangled-trace-identity), [M05](#m05-partial-trace-over-a-lost-partner), [M11](#m11-independent-optimization-for-bob).

**Conceptual connection.** The resulting weighted sum is the objective for the converse and an instruction for Bob's measurements in a realizing strategy.

**Canonical sources.** [Mask formula and spectral sign](../science/model.md#eliminate-bobs-optimization).

### M13 Reflection ranks and relabeling

**Central question.** Why do a few discrete ranks organize the continuous optimization?

**Understanding target.** Use convexity in each Alice observable and the extreme points of the contraction interval to choose reflections. Write $`A_x=I-2P_x`$. Flipping that setting's outcome complements the projector rank without changing the optimized value.

**Prerequisites.** [M03](#m03-binary-quantum-observables), [M12](#m12-trace-norm-formula).

**Conceptual connection.** In dimension four the remaining nonconstant pairs have ranks $`(1,1)`$, $`(1,2)`$, or $`(2,2)`$ after relabeling and exchange. Constant settings provide the local benchmark.

**Canonical sources.** [Reflection reduction](../science/model.md#eliminate-bobs-optimization), [two-pair proof](../science/two-copy-optimum.md).

### M14 The one-pair benchmark

**Central question.** Why does one raw Bell pair need survival above $`1/\sqrt2`$?

**Understanding target.** Any nonconstant reflection on a qubit is traceless. This gives a zero score when the receiver's only pair is erased, with $`2\sqrt2`$ available when it survives. Compare the physical average with the constant strategy's score of two.

**Prerequisites.** [M02](#m02-the-local-chsh-bound), [M06](#m06-the-intact-pair), [M08](#m08-scoring-every-trial), [M12](#m12-trace-norm-formula), [M13](#m13-reflection-ranks-and-relabeling).

**Conceptual connection.** This is the fair one-pair baseline for the same fixed source, all-trial statistic and flag model.

**Canonical sources.** [One-pair benchmark](../science/model.md#two-benchmarks), [Scarani §3.2](ANCHOR.md#targeted-reading).

### M15 Jordan blocks for two settings

**Central question.** Why do two projective binary measurements break into small joint blocks?

**Understanding target.** Track how the two projectors generate invariant blocks of dimension at most two. In a nontrivial reflection block the magnitudes $`u,v`$ for their sum and difference satisfy $`u^2+v^2=4`$.

**Prerequisites.** [M13](#m13-reflection-ranks-and-relabeling).

**Conceptual connection.** Jordan blocks relate the full-mask eigenvalues to reflection ranks. The separately reduced matrices are constrained by the original qubit slots, so the converse also needs bounds on their partial traces.

**Canonical sources.** [Two-pair proof](../science/two-copy-optimum.md).

### M16 The balanced two-pair bound

**Central question.** What controls the two singleton reductions of a traceless observable?

**Understanding target.** Use Pauli witnesses for each partial trace. Their sum acts on different sites, with spectrum proportional to $`(2,0,0,-2)`$. Relate its pairing with the original operator to that operator's largest absolute eigenvalue.

**Prerequisites.** [M05](#m05-partial-trace-over-a-lost-partner), [M12](#m12-trace-norm-formula), [M15](#m15-jordan-blocks-for-two-settings).

**Conceptual connection.** Combine this singleton bound with the full-mask Jordan spectra and the physical mask weights. Optimizing the resulting pair of linear functions gives the balanced upper bound.

**Canonical sources.** [Balanced converse](../science/two-copy-optimum.md).

### M17 A measurement that attains the balanced bound

**Central question.** How does one pair of observables adapt the score to both intact and singleton masks?

**Understanding target.** Check that the terms in each chosen two-Pauli observable anticommute. Follow the local Pauli terms through singleton traces and both Pauli terms through the full-mask spectra. Choose the coefficients by maximizing their weighted dot product.

**Prerequisites.** [M05](#m05-partial-trace-over-a-lost-partner), [M12](#m12-trace-norm-formula), [M16](#m16-the-balanced-two-pair-bound).

**Conceptual connection.** The local terms keep a contribution when either slot is missing. The two-qubit terms improve the branch with both slots intact. Bob's spectral-sign rule attains the corresponding branch optima.

**Canonical sources.** [Two-pair construction](../science/two-copy-optimum.md), [worked example](ANCHOR.md#worked-example-with-two-pairs).

### M18 The mixed-rank branch

**Central question.** Can a biased setting and a balanced setting jointly exceed the balanced optimum?

**Understanding target.** Use the mixed ranks to count the nontrivial Jordan blocks and to identify the unavoidable constant part of each rank-one singleton reduction. Track how the two singleton Bloch-vector lengths share a bound across the same balanced observable.

**Prerequisites.** [M13](#m13-reflection-ranks-and-relabeling), [M15](#m15-jordan-blocks-for-two-settings), [M16](#m16-the-balanced-two-pair-bound).

**Conceptual connection.** The mixed-rank upper bound must control the total singleton contribution, then be compared with the full-mask and empty-mask terms after weighting.

**Canonical sources.** [Mixed-rank converse](../science/two-copy-optimum.md).

### M19 Rank one on two pairs

**Central question.** How do two one-dimensional negative eigenspaces change the mask tradeoff?

**Understanding target.** Represent the two rank-one projectors by unit vectors and use their overlap. Include the nonzero trace of each reflection when evaluating the empty-mask branch. Specialize the general rank-one optimum to two pairs.

**Prerequisites.** [M12](#m12-trace-norm-formula), [M13](#m13-reflection-ranks-and-relabeling), [M15](#m15-jordan-blocks-for-two-settings).

**Conceptual connection.** The rank-one branch yields a separate competitor for the all-ranks optimum. Its nonzero empty-mask score comes with a constrained full-mask gain. The rank-one and balanced branches cross the local bound at the same survival probability, with different violation sizes above it.

**Canonical sources.** [Rank-one frontier](../science/rank-one-frontier.md), [comparison of ranks](../science/two-copy-optimum.md).

### M20 The global two-pair envelope

**Central question.** How do the rank comparisons establish a single exact threshold?

**Understanding target.** Compare the constant value $`2`$ with each possible rank class. The balanced class gives the positive branch $`2\eta\sqrt{(2-\eta)^2+\eta^2}`$. Locate its crossing with the local constant value.

**Prerequisites.** [M14](#m14-the-one-pair-benchmark), [M16](#m16-the-balanced-two-pair-bound), [M17](#m17-a-measurement-that-attains-the-balanced-bound), [M18](#m18-the-mixed-rank-branch), [M19](#m19-rank-one-on-two-pairs).

**Conceptual connection.** The score violates CHSH strictly above about $`0.671860`$. This crossing is below the one-pair threshold and uses the same two-setting test.

**Canonical sources.** [Exact two-pair optimum](../science/two-copy-optimum.md).

### M21 Reading an all-trial example

**Central question.** What does a score above two look like at a specific survival probability?

**Understanding target.** At $`\eta=0.69`$, evaluate the balanced coefficients and add the full-mask, two singleton and empty-mask contributions. Compare the resulting $`2.043239\ldots`$ with the one-pair optimum of two.

**Prerequisites.** [M09](#m09-independent-copies-and-masks), [M14](#m14-the-one-pair-benchmark), [M17](#m17-a-measurement-that-attains-the-balanced-bound), [M20](#m20-the-global-two-pair-envelope).

**Conceptual connection.** The example turns the threshold gap into one explicit measurement and counts trials with no surviving receiver qubit.

**Canonical sources.** [Worked example](ANCHOR.md#worked-example-with-two-pairs), [finite verifier](../verification/check_science.py).

### M22 Rank-one geometry for many pairs

**Central question.** What information about Alice's vectors does the rank-one converse need?

**Understanding target.** Describe the observables by unit vectors $`v_0,v_1`$. Use $`|\langle v_0|v_1\rangle|`$ and its complementary square root as two numbers on a unit circle. Distinguish this overlap from the rank-two block parameters.

**Prerequisites.** [M13](#m13-reflection-ranks-and-relabeling), [M19](#m19-rank-one-on-two-pairs).

**Conceptual connection.** Every mask is a reduction of the same two vectors. The allowed pair of geometric parameters therefore constrains the entire weighted score.

**Canonical sources.** [Rank-one frontier](../science/rank-one-frontier.md).

### M23 The full-mask rank-one spectrum

**Central question.** Where does a possible rank-one gain enter the no-loss branch?

**Understanding target.** Diagonalize the sum and difference of the two projectors in their joint span and include the identity action on its orthogonal complement. Identify the dependence on the overlap and its complementary square root.

**Prerequisites.** [M12](#m12-trace-norm-formula), [M22](#m22-rank-one-geometry-for-many-pairs).

**Conceptual connection.** The full mask is the only branch where the two terms both keep their unconstrained joint-vector spectral form.

**Canonical sources.** [Rank-one full-mask analysis](../science/rank-one-frontier.md).

### M24 Proper masks and trace-norm contraction

**Central question.** Which part of the rank-one bound survives a nonempty loss?

**Understanding target.** Trace out at least one qubit factor and use the multiplied identity term to show that the reduced sum is positive. Use trace-norm contraction for the projector difference, and note that its trace vanishes on the empty mask.

**Prerequisites.** [M05](#m05-partial-trace-over-a-lost-partner), [M12](#m12-trace-norm-formula), [M22](#m22-rank-one-geometry-for-many-pairs), [M23](#m23-the-full-mask-rank-one-spectrum).

**Conceptual connection.** Positivity fixes the trace norm of the sum on every proper mask. The difference can still supply a contribution on proper nonempty masks.

**Canonical sources.** [Rank-one proper-mask analysis](../science/rank-one-frontier.md).

### M25 Saturating every mask with one pair of vectors

**Central question.** How can all the branch bounds be attained by a single choice?

**Understanding target.** Use swapped real superpositions of $`|0^n\rangle`$ and $`|1^n\rangle`$. On proper masks the off-diagonal terms vanish and the diagonal parts stay distinguishable whenever at least one slot survives.

**Prerequisites.** [M22](#m22-rank-one-geometry-for-many-pairs), [M23](#m23-the-full-mask-rank-one-spectrum), [M24](#m24-proper-masks-and-trace-norm-contraction).

**Conceptual connection.** The same two vectors give optimal reductions on all contributing masks. Maximizing a two-component dot product then gives the exact rank-one value.

**Canonical sources.** [Rank-one construction](../science/rank-one-frontier.md).

### M26 The asymptotic rank-one threshold

**Central question.** Why does the golden-ratio constant enter the survival condition?

**Understanding target.** Start from the exact finite-block inequality $`\eta^{2n}>2(1-\eta)^n-(1-\eta)^{2n}`$. Trace the competition between the two exponential bases $`\eta^2`$ and $`1-\eta`$.

**Prerequisites.** [M09](#m09-independent-copies-and-masks), [M24](#m24-proper-masks-and-trace-norm-contraction), [M25](#m25-saturating-every-mask-with-one-pair-of-vectors).

**Conceptual connection.** The rank-one infimum is $`(\sqrt5-1)/2`$. A lower threshold in that class can coexist with a small CHSH excess because the score correction carries the normalization $`2^{-n}`$.

**Canonical sources.** [Rank-one survival frontier](../science/rank-one-frontier.md).

### M27 A universal floor from shareability

**Central question.** Why does at most one half survival preclude any two-setting violation?

**Understanding target.** Construct two receiver registers by sending a Bell half to either register with probability $`\eta`$ each, and sending it to neither with the remaining probability. Tensorize this rule and use the two receiver outputs to provide the two possible Bob answers.

**Prerequisites.** [M02](#m02-the-local-chsh-bound), [M07](#m07-a-flagged-erasure), [M09](#m09-independent-copies-and-masks), [M10](#m10-the-fixed-source-question).

**Conceptual connection.** This supplies a local model for the relevant Bell scenario without any assumption on Alice's measurement rank. It gives the unrestricted lower boundary for comparison with the explicit constructions.

**Canonical sources.** [Shareability argument](../science/rank-one-frontier.md), [higher-rank analysis](../science/higher-rank.md).

### M28 Beyond the rank-one class

**Central question.** How can a larger class of measurements share the rank-one threshold and still increase the CHSH score?

**Understanding target.** Pair product-basis strings and give each block one diagonal and one off-diagonal axis for the two CHSH combinations. At Hamming distance $`k`$, relate diagonal information to at least one differing slot surviving and off-diagonal information to all differing slots surviving. Use the convex distance bound to see why a collection of such blocks has the same activation threshold as a single pair of strings at distance $`n`$.

**Prerequisites.** [M20](#m20-the-global-two-pair-envelope), [M24](#m24-proper-masks-and-trace-norm-contraction), [M25](#m25-saturating-every-mask-with-one-pair-of-vectors), [M26](#m26-the-asymptotic-rank-one-threshold), [M27](#m27-a-universal-floor-from-shareability).

**Conceptual connection.** Multiple active blocks can increase the violation above threshold. The distance argument uses product strings and aligned axes, while the shareability floor applies to arbitrary measurements.

**Canonical sources.** [Higher-rank analysis](../science/higher-rank.md), [rank-one frontier](../science/rank-one-frontier.md).

### M29 Proof and numerical evidence

**Central question.** What does the reproducible finite comparison establish?

**Understanding target.** Use the verifier to evaluate spectra and loss masks for the stated constructions and compare sampled competitors with the analytical bounds. Interpret each feasible score from the alternating optimization as a lower bound on the unrestricted optimum.

**Prerequisites.** [M12](#m12-trace-norm-formula), [M18](#m18-the-mixed-rank-branch), [M20](#m20-the-global-two-pair-envelope), [M25](#m25-saturating-every-mask-with-one-pair-of-vectors), [M28](#m28-beyond-the-rank-one-class).

**Conceptual connection.** Worked examples verify observable normalization and branch weights. The analytical converses establish the exact two-pair optimum and the stated larger-block class thresholds. Finite search leaves the unrestricted many-pair threshold open.

**Canonical sources.** [Finite verifier](../verification/check_science.py), [two-pair proof](../science/two-copy-optimum.md), [rank-one proof](../science/rank-one-frontier.md).

### M30 The complete fixed-source result

**Central question.** How do the source restriction, practical witness and converse fit together?

**Understanding target.** Explain the one-pair benchmark, the exact two-pair improvement, the rank-one and paired-block thresholds and the universal shareability floor in one account. State the measurement freedoms and number of raw pairs behind each conclusion.

**Prerequisites.** [M10](#m10-the-fixed-source-question), [M14](#m14-the-one-pair-benchmark), [M20](#m20-the-global-two-pair-envelope), [M21](#m21-reading-an-all-trial-example), [M26](#m26-the-asymptotic-rank-one-threshold), [M27](#m27-a-universal-floor-from-shareability), [M28](#m28-beyond-the-rank-one-class), [M29](#m29-proof-and-numerical-evidence).

**Conceptual connection.** The central operational result is a gain from measuring already distributed pairs collectively, with one output every trial. The rank restrictions and source assumptions determine how far each numerical threshold can be used.

**Canonical sources.** [Model](../science/model.md), [two-pair optimum](../science/two-copy-optimum.md), [rank-one frontier](../science/rank-one-frontier.md), [higher-rank analysis](../science/higher-rank.md).
