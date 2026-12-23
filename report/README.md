# Consolidated report

`costas32_report.pdf` (54 pages) and its LaTeX source. Papers 1-7 of the proceedings are extracted from this
source **by line range**, so an edit here must preserve the line count or the ranges in
`../proceedings/build.py` and `assemble.py` must be updated; `make proceedings-check` detects a misalignment.

The proceedings (`../proceedings/`) supersede the report as the entry point. The report is still the place
for material outside the ten papers, such as the structural approaches that were tried and refuted.
