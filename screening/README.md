# Coordinate classification

- `costas_algebraic_screen.py`: polynomial screening of arrays in finite-field coordinates.
- `dual_exponential_screen.py`: single- and dual-exponential classification; `classify` reproduces the
  classification of all 712 order-28 arrays with no provenance information.

Both have a `selftest` mode (part of `make selftest`) that must recover degree 1 for the Welch and Golomb
constructions, including GF(2^5).
