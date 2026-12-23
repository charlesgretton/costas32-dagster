# Virtual proceedings: Costas Arrays of Order 32

Ten self-contained papers, one per strand of the investigation. `costas32_proceedings.pdf` is the volume;
`costas32_proceedings.tex` is generated and should not be edited by hand (an edit made there is lost at the
next build — change the sources listed below instead).

## Rebuild

From the repository root:

    make proceedings-check   # regenerate into _build/ and compare; never writes to the tracked .tex
    make proceedings         # regenerate the LaTeX and the PDF (needs pdflatex)

The scripts locate their inputs relative to their own directory, so the build runs from any checkout.
Intermediate files go to `proceedings/_build/`, which is not tracked.

## Sources

| papers | source |
|---|---|
| 1-7 | extracted from `../report/costas32_report.tex` |
| 8 | extracted from `../symmetric/costas32_symmetric_report.tex` (revision 16) |
| 9 | `p9body.tex`, `p9eng.tex` |
| 10 | `p10body.tex` |
| front matter, licence, AI usage acknowledgment, preface | `frontmatter.tex`, `preamble.tex`, `shared_notation.tex`, `prelim_short.tex` |
| conclusions | `conclusions.tex` |
| titles, abstracts and per-paper front matter | `front.json` |

## Pipeline

1. `build.py` extracts the shared preliminaries and splits the report into parts.
2. `assemble.py` builds each paper with per-paper label, reference and citation prefixes and its own
   reference list, and applies the anchored inserts of `inserts.py` (literature updates and later results).
   The build stops if an insert's anchor text is missing.
3. `fixrefs.py` rewords references that point outside a paper and applies editorial fixes.
4. `revise.py` applies the review revisions, the projection-blocking documentation (`projblock.py`,
   idempotent), the Paper 7 caps (`p7caps.tex`) and appends the conclusions.

## Fragility to know about

Paper 8 is extracted by section heading, so edits to the symmetric report cannot misalign it. Papers 1-7 are
extracted from `report/costas32_report.tex` **by line range**: an edit to that report must preserve its line
count, or the ranges in `build.py` and `assemble.py` must be updated. `make proceedings-check` catches a
misalignment, because the generated LaTeX then differs from the committed file.
