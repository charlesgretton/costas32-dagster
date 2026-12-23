# Learnt-clause reuse pilot (Paper 10, "Clause learning, matching and cutting planes")

- `pilot_incremental.py`: does a persistent CDCL solver reuse reasoning across related Costas subproblems?
  Compares a fresh solver per cube with persistent solvers per sibling family and overall. Needs
  `python-sat`.
- `pilot16.txt`: the recorded run, 36 order-16 cubes: persistence saves 8-18% of conflicts.
- `subtree.c`: counts the nodes of the native search below a prefix; a helper for the mining scripts
  (built by `make tools-c`).
