# Verification

From the repository root, using Python 3.11 or later:

```sh
python -m pip install -r requirements.txt
python verification/check_science.py
```

The script sums the trace norms over every loss mask in each checked case. It reproduces the attaining rank-one observables through six pairs, verifies the balanced and mixed-rank two-pair constructions, and tests the rank-class bounds on seeded projectors. It also checks the optimized two-pair survival threshold and the value at 69% survival. The analytic arguments in [the two-pair proof](../science/two-copy-optimum.md) and [the rank-one proof](../science/rank-one-frontier.md) establish the global rank-class claims.

Run the separate finite diagnostic with `python verification/explore_higher_rank.py`. It checks the rank-dependent bound and balanced construction on small matrix examples, then prints feasible strategy values from alternating optimization. See [the higher-rank account](../science/higher-rank.md) for the search scope and both analytical converses.

