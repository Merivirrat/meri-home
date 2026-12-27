# Explicit quaternionic realizations of rational Bianchi newforms
Research draft v13, 2026-12-27.

This directory contains the manuscript (PDF and LaTeX), independent
technical-audit report, independent exact arithmetic verification scripts
and their results, and the original self-contained construction and
comparison certificates from stages v06–v11 in `supplement/`.

To reproduce the newly written checks, extract the earlier stage
archives into sibling directories `v06` through `v11` (extract v06 files into its own v06 directory), restore the original public numerical input using `python supplement/fetch_data.py <parent-directory>`, and run the
`audit_*.py` programs in this directory (Python 3, SymPy, NumPy).
The programs use relative paths to these sibling stage directories;
the Hecke replays build the classical modular-symbol quotient and
may take several minutes. Each constituent stage has its own README
and instructions. The Bianchi source data are retrieved from John Cremona's public repository by pinned Git blob SHA rather than republished; third-party code attribution/licensing is preserved in the respective stages.

**Status.** Independent computational and mathematical audit by
the research assistant, not external peer review. Three explicitly
defined twisted-classical-base-change forms and their quadratic twists
are the subject of the global comparison. Four named Bianchi labels
have a specific published rational-list completeness input awaiting
review. Earlier authors explicitly excluded elliptic curves for
these ten labels; no same QM equations found in the priority search,
but no claim of worldwide priority. The general Bianchi
Eichler–Shimura conjecture remains open.
