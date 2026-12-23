# Catalogues

One array per line, zero-based rows by column. The top-level README's "Catalogues" section gives the status
and provenance of each file; in brief:

| file | contents |
|---|---|
| `cat11.txt`, `cat12.txt`, `cat13.txt` | complete censuses: 4,368 / 7,852 / 12,828 arrays |
| `cat28.txt` | complete census, 712 arrays in 89 classes; generated here, not imported |
| `cat29_census.txt` | complete census, 164 arrays in 23 classes; reconstructed and verified (Paper 4) |
| `cat29_ec_representatives.txt` | the 23 published class representatives with construction labels |
| `cat29_algebraic148.txt` | the 148 arrays that corner surgery reaches |
| `missing_orbit_representative.txt` | the orbit a deletion-only generator misses |
| `near_miss_order32.json` | N32, its order-31 parent C31 and the array as published by Rosić; **not** Costas arrays except C31. Checked by `../tools/verify_near_miss.py` |

Published census data used as inputs remain under their original terms (see `../LICENSING.md`).
