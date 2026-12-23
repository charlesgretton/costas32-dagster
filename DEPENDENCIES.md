# Dependencies

Nothing here is needed to read the results. What you need depends on what you want to rerun.

| to do this | you need |
|---|---|
| `make`, `make selftest`, `make selftest-papers9-10`, `make release-check` | a C++17 compiler (`g++` or `clang++`), a C compiler, GNU make, bash, Python 3.8+ (standard library only) |
| the analysis scripts in `mining/`, `dyadic/`, `learnt/` | the packages in `requirements.txt` (`pip install -r requirements.txt`) |
| `make proceedings` | pdfLaTeX with the usual TeX Live collections, including `cm-super` for Type 1 fonts |
| `make lean` | Lean 4.15.0 (`proofs/lean/lean-toolchain`); no Mathlib |
| `reuse lint` | the REUSE tool (`pip install reuse`) |
| the SAT campaign of Paper 8 (`symmetric/sym32_sat/`) | Kissat; Dagster with its TiniSAT workers and an MPI runtime; optionally CaDiCaL and drat-trim for the certified splits |
| the cluster jobs (`*.pbs`) | a PBS-style scheduler. The scripts carry the placeholders `YOUR_PROJECT`, `YOUR_QUEUE` and `YOUR_STORAGE`, and read `COSTAS_DATA` and `ARCHIVE_DIR`; set them for your site |
| the GPU experiment (`gpu_experiment/`) | the CUDA toolkit (`nvcc`); not run in this project |

## Notes

- The binaries are built with `-march=native`. Node counts, solution counts and hashes do not depend on the
  machine; timings do.
- The mining scripts call two helper binaries, `listall` and `subtree`. `make tools-c` builds them into
  `build/`, where the scripts look by default; `COSTAS_LISTALL` and `COSTAS_SUBTREE` override the paths.
  They are called only through `mining/costas_bins.py`, which refuses an enumeration unless the process
  exits cleanly, its summary line matches the rows read, and the count equals the census where one is
  recorded here: the listing is ground truth, and a truncated one would turn live prefixes into dead ones.
- The toolchain that produced the released manifest is recorded at the top of `MANIFEST.sha256`.
- The original cluster runs used GCC 8.5; the recorded build of each run is in its results directory.
