# Related work

## Particle loss with a redesigned source

Scala and Lupo, [*Recovery-Free CHSH Nonlocality with Particle Loss*](https://arxiv.org/abs/2608.26407), treat flagged erasure and unflagged deletion with a logical entangled state encoded before transmission. Their flagged-erasure discussion uses positive quantum capacity to approach the Tsirelson value above one-half survival. Their Dicke and anchored pure-loss constructions identify the inverse-golden-ratio crossover from squared coherence versus complete loss. Appendix S4 makes the finite-copy deficit explicit and separates the threshold from the size of the gap.

Here the source supplies a fixed tensor product of ordinary Bell pairs, one half of each pair enters the link without an encoding, and the output data are the four ordinary CHSH correlators. The all-rank two-copy maximum and the all-copy rank-one converse optimize this source's measurements. The shared asymptotic constant arises from the same competition of survival powers in a different source and measurement model.

## Several degrees of freedom in one carrier

Márton, Bene and Vértesi, [*Bounding the detection efficiency threshold in Bell tests using multiple copies of the maximally entangled two-qubit state carried by a single pair of particles*](https://doi.org/10.1103/PhysRevA.107.022205), use loss of an entire hyperentangled carrier and Bell inequalities with rising setting and outcome counts as the copy number increases. The present two-party experiment uses individual erasure flags and two binary settings at all copy numbers.

## CHSH activation and the one-use boundary

Zhang, Araiza Bravo, Lorenz and Chitambar, [*Channel Activation of CHSH Nonlocality*](https://doi.org/10.1088/1367-2630/ab7bef), study independent channels in unidirectional and bidirectional protocols. Their Table 1 gives examples with paired channels and with erasures in opposite directions. Their Appendix C optimizes the input state of a one-use erasure channel and establishes a one-half CHSH-breaking boundary. A fixed maximally entangled input to one such channel has the higher $`1/\sqrt2`$ threshold. The current comparison keeps the orientation and the input fixed as the number of pairs changes.

## Mathematical and educational tools

The binary CHSH expression and its local bound are from Clauser, Horne, Shimony and Holt, [*Proposed Experiment to Test Local Hidden-Variable Theories*](https://doi.org/10.1103/PhysRevLett.23.880). The two-projector block decomposition is the standard Jordan reduction for two binary projective measurements. Scarani's [*Bell Nonlocality*](https://doi.org/10.1093/oso/9780198788416.001.0001) is the [educational anchor](../learning/ANCHOR.md) for binary behaviors, the local and quantum bounds, and detection postselection. The proofs use the maximally entangled trace identity and the variational characterization of the trace norm to optimize Bob separately for each erasure mask.

