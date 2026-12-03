# Raw Bell Erasure Activation

**Can two unencoded Bell pairs tolerate more loss than one in the same CHSH test?** Yes. The pairs are independent, Bob learns which of his qubits survived, and both sites return one binary result on every trial.

Write $`\eta`$ for each Bob qubit's survival probability. The exact two-pair optimum is

```math
S_2(\eta)=\max\{2,\;2\eta\sqrt{\eta^2+(2-\eta)^2}\}.
```

| Supplied resource | Optimal CHSH violation requires |
|---|---:|
| One raw Bell pair | $`\eta>1/\sqrt{2}`$ (70.71%) |
| Two raw Bell pairs | $`\eta>0.671859751039\ldots`$ (67.19%) |

The optimum uses two joint binary measurements on Alice's qubits and a measurement at Bob chosen using only his local loss record. At 69% survival it gives $`S_2\simeq2.04324`$. No encoder acts on the transmitted Bell halves.

## Read the science

| Question | Account |
|---|---|
| What can Alice and Bob use in each trial? | [Model and mask formula](science/model.md) |
| Which two-pair measurements attain the optimum, and why can no binary measurement beat them? | [Exact two-pair optimum](science/two-copy-optimum.md) |
| How low does the threshold go with many pairs? | [Rank-one frontier and the universal shareability bound](science/rank-one-frontier.md) |
| What changes when the measurements have higher rank? | [Measurement-rank converse, product-basis pairings and finite search](science/higher-rank.md) |
| How many trials does a small violation cost? | [Statistical evidence near the threshold](science/statistical-evidence.md) |
| Where do the methods and comparisons come from? | [Related work](references/RELATED_WORK.md) |

For arbitrarily many supplied pairs, two rank-one reflections attain the exact optimum within their class. The infimum survival threshold is $`(\sqrt5-1)/2`$ (61.80%). Below that survival probability, any strategy that violates CHSH for arbitrarily large copy numbers needs an exponentially large smaller-outcome eigenspace in at least one of Alice's settings. The universal floor is 50% survival by symmetric extension. The unrestricted threshold for three or more pairs remains open.

## Learn the project

Valerio Scarani's [*Bell Nonlocality* (2019)](https://doi.org/10.1093/oso/9780198788416.001.0001) supplies the common language for CHSH, local models and all-trial scoring. Follow the [source bridge](learning/ANCHOR.md) and the [30 milestones](learning/MILESTONES.md), or use the [file guide](llms.txt) to find a specific proof.

## Reproduce the calculations

```sh
python -m pip install -r requirements.txt
python verification/check_science.py
```

The [verification notes](verification/README.md) describe the dense-matrix checks and their scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

