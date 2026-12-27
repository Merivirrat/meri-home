# Independent principal-Hecke certificate for four earlier D959 v48 labels

This is a supplemental proof, not new geometric curves: v48 gave
models with exact conductors and stored traces for D959 level16.1 a,c
and level16.5 a,c, but used July 2026 p-adic local-global compatibility
in the global comparison. The present independent rank test removes
that reliance for these four labels. The representative 16.1-a has
full relative homology dimension231. In each of the independent prime
characteristics 1000003 and 1000033, exact outer-space principal
operators reduce its dimension 231→125→2→1 with denominator checks.
The same saturated integral dual-lattice proof as v59 applies.
The two level16.1 labels have identical principal signatures and full
nonzero signed genus span (rank1), and their conjugates at level16.5
are exactly a→a and c→c. The actual curve was already known modular
and exact conductor in v48; this rank comparison proves exact label
identification independently of p-adic LGC. No worldwide priority claim.

Restore the public [v46 census data](../v46-residual-census-48-genuine) using its restore script (`bianchi-census-data.gp`, local only), copy its `bianchi-census-basic.gp` and data next to groupcheck.gp, and run:

    gp -q -f -s 500000000 groupcheck.gp
    gp -q -f -s 500000000 input.gp > rank.in

Compile principal-restricted.cc against public bianchi-progs/eclib
20261210 using the v59 long-scalar documented SCALAR_OPTION=2 build,
with exact INT field and ideal arithmetic. Run from bianchi-progs code
folder `principal-restricted /absolute/rank.in /absolute/prefix`.
Both matrix-only rank certificates replay with verify-restricted.py.
Reduced modular integer bound as in v59; the companion arithmetic check
of the two genus signatures and conjugate prime permutation does not
assume the historical newspace dimension table.

In addition D2488-second-prime.json records the second finished
independent stacked rank for v59's two D2488 level9 labels, rank23/24
at 1000033 with nonzero minor determinant18750. This is a confidence
supplement only; their first-prime certificate was already rigorous.
