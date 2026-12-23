# Independent implementation (Paper 10)

Replications and further experiments by a second implementation within the project, written without sharing
code with `../`: its own enumerator, generator and sampler. Each strand has a report and an archive of its
code, logs and results.

| report | archive | subject |
|---|---|---|
| `independent_costas_lp_assessment.md` | `independent_costas_lp_assessment.tar.gz` | first assessment of the pair-marginal relaxation |
| `independent_costas_lp_assessment_v2.md` | `independent_costas_lp_assessment_v2.tar.gz` | the replication of the transition at orders 12-14 (claim P10-3) |
| `independent_costas_triple_assessment.md` | `independent_costas_triple_assessment.tar.gz` | triple consistency (P10-5) |
| `independent_costas_dyadic_labelled.md` | `independent_costas_dyadic_labelled.tar.gz` | dyadic-labelled relaxations |
| `independent_costas_paired_hierarchy.md` | `independent_costas_paired_hierarchy.tar.gz` | paired-column hierarchy; where completion is decided |
| `independent_costas_overlapping_windows.md` | `independent_costas_overlapping_windows.tar.gz` | overlapping-window relaxations |
| — | `midpoint_programme.tar.gz` | chain-filtered Hall analysis, quarter and bridge states, midpoint families, unit-slack splitting (P10-14, P10-16) |
| — | `orders18_20/` | binary consistency and the relaxation at orders 18 and 20 (P10-8) |

Notes on the archives:

- Scripts inside them refer to `/mnt/data/costas_independent/`, the working directory of the environment in
  which this implementation ran. Change that path to rerun them.
- The later archives repeat the files of the earlier ones; each is a snapshot.
- Compiled Python caches were removed and the archives renamed to end in `.tar.gz` in release 2.0; their
  contents are otherwise as produced. `midpoint_programme.tar.gz` unpacks to a directory named `TTTHING`.
- That claim is checkable. `REPACK_PROVENANCE.json` records, for each archive, the name and SHA-256 of the
  original and of the repacked file, the SHA-256 of every member, and the 24 cache files dropped (all under
  `__pycache__/`). `make verify-repack` reads the originals from git history (commit `49058be`), recomputes
  the comparison and requires every retained member to be identical by path and hash, every dropped member
  to be a cache file, and nothing to have been added. It needs a full clone.
