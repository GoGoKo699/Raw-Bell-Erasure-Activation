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
