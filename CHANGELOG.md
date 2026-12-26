# Changelog

## costas32-2.0

The first release organised around the virtual proceedings.

- Proceedings of ten papers (`proceedings/`), superseding the consolidated report as the entry point.
- Paper 8: exhaustive direct search of the order-32 transpose-symmetric case (`symmetric/campaign32/`),
  a second independent determination alongside the SAT campaign; prior publication (1993, 2009) acknowledged.
- Paper 9: validated cost estimate of an unrestricted order-32 search (`estimate/`, `ordering/`).
- Paper 10: obstruction mining, the pair-marginal relaxation, triple consistency, binary arc consistency and
  their controls (`mining/`, `abc/`, `learnt/`, `algebra/`).
- Landscape around the near miss N32 (`discovery/`); 2022-2026 literature integrated (`literature/`).
- Licensing: code under Apache 2.0, text and data under CC BY 4.0; REUSE 3.3 compliant.
- Cluster job scripts carry placeholders in place of site-specific settings.
- README rewritten; manifest generated from the tracked file list.
- The proceedings build runs from any checkout (`make proceedings`, `make proceedings-check`).
- Second self-test covering the tools behind Papers 2, 8, 9 and 10; dependency list.
- Claims registry for Papers 2 and 8-10 (`proofs/PROCEEDINGS_CLAIMS.md`), with known gaps listed.
- Near-miss arrays as verified data; `NEGATIVE_RESULTS.md`; `ASSUMPTIONS.md`.
- A README in every directory; independent archives repacked without compiled caches.
- Continuous integration, `CITATION.cff`, PDF metadata.
- After review: the gates fail closed and are tested by making them fail (`make test-gates`); the mining
  scripts reject an incomplete enumeration; repacked archives are verified member by member.

## Unreleased

- Order 30: the enumeration reported by Qin and Li (December 2026) is cited throughout. The generated
  664-array catalogue is byte-identical to their published list (`tools/check_order30.py`), so Paper 2's
  exclusion extends to every order-30 array if their census is complete. Papers 1, 2, 3, 6, 8, 9, the
  front matter and the conclusions are revised; the next enumeration target is order 31.
- Paper 7 gains a section: the residue hierarchy collapses to its finest level (theorem), a second order-32
  witness satisfies the caps in both orientations, the toroidal count conditions follow from them, the wrap
  bits are identified as the missing information, and admissible windows are tabulated and retired.
- New directory `fractional/`: an exhaustive table, at orders 4 to 10, of prefixes with no integral
  completion whose pair-marginal relaxation is feasible, and the smallest such prefix (order 6) with an
  exact rational certificate and verifier. Work in progress, not yet part of the proceedings.
- `costas_rung` refuses an empty or unparsable catalogue; `rung/wp_p5.cpp` is marked superseded.

## costas32-1.3

Consolidated report (54 pages); M_LL = 0 closed and all seven Z = 1 labels closed in the transpose-symmetric
structural programme.
