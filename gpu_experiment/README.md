# GPU calibration experiment (not run)

A calibration and validation experiment for the transpose-symmetric search on a GPU, prepared and validated
on CPU and **never run on GPU hardware**. `RUNBOOK.md` gives the two questions it would answer and the run
order.

- `src/costas_gpu_phase4.cu`: the CUDA source (needs `nvcc`).
- `scripts/00_...` to `06_...`: environment capture, build, CPU verification, correctness gate, the 6-cell
  matrix, profiling and block-size sweep.
- `catalogues/`: prefix lists at orders 16 and 20; `oracles/`: the CPU results they must reproduce.
- `motivation_gpu_experiment.tex`: the reasoning behind the design.
- `MANIFEST.sha256`: this bundle's own manifest (verified inside the bundle, not by the top-level one).

No result in the proceedings depends on this directory.
