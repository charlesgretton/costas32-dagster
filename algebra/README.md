# Lag-moment cuts (Paper 10, "Aggregate relaxations")

- `moment_cuts.py [N] [TRIALS]`: for each lag, the sum of squares of the differences of a Costas permutation
  must lie between the least and greatest values achievable by that many distinct allowed integers with
  the same sum. The script measures how many random (non-Costas) permutations satisfy all of these.
- `moment_cuts_n32.txt`: recorded output at order 32, 20,000 trials, fixed seed: 95.9% pass, as do N32 and
  the Paper 7 witness. The inequalities are too weak to be useful as cuts.

Needs `numpy`.
