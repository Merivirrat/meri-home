# Exact genus-seven inverse for the rational-seed control j14=2/5

Let j0=2/5, t0=-4/25. The seed quartic
X⁴+2X³+2X²-4/25 becomes X⁴+10X³+50X²-100 after X→X/5 and multiplication
by 625. Its group is S4; the cubic resolvent is F=Q(z) with

    z³+25z²-225z-15625=0,   d=z/25,

of field discriminant -3956 and squareclass Delta=-989.
We use v151 to reduce all points of the fixed full level-two inverse
over K=Q(sqrt(-989)) to rational inverse points (and rational h=j14).
Unlike D1187, a rank-one Prym gives a complete Chabauty test here.
This is an arithmetic control in the rational-seed family, not a
new Bianchi form realization.

## Exact rank-one bound

For the A Prym over F, scale by the square 25 to set

    q = -989z,
    E:  Y²=x(x²-3q x+4q²),
    E': Y²=x(x-q)(x+7q).

The second model is 2-isogenous to the first. The full 2-descent
of E' verifies rank≤1, as follows. The class number F is 1
(certified by bnfcertify), S consists of all eleven primes above
2,5,7,23,43, the S-class is trivial, and the S-squareclass group
has dimension 13. The complete global basis in the PARI integral
basis is the thirteen columns displayed in rank_independent.gp.
All root differences are supported on S.

The script independently checks the exact fixed affine witnesses
from the general rank scan: at 2 by nfislocalpower, at the odd primes
by valuation parity and the quadratic character of the normalized
residue in the actual residue field. For each local Kummer image
the attained cardinalities are 16 and 8 at the two dyadic places
(local degrees 2 and 1), and 4 at every other place. These are
the exact local sizes because E' has full two-torsion. At the
real place the second Kummer coordinate x-q is positive
(q<0<-7q); this is also true at the exceptional torsion Kummer
values. Gaussian elimination on the global squareclasses gives
23 independent binary constraints among the 26 variables:
Selmer dimension exactly 3, hence rank≤1 without a Sha
assumption.

The known seed s0=(4/5)/(d+1) gives the exact point

    Q=(-4q(1+s0²), 4qW),
    W²=-q(1+s0²)(4s0⁴+11s0²+8).

The script extracts both exact square roots and checks the curve
equation. Its nonzero local logarithm below proves Q nontorsion,
so rank exactly one.

## Complete cubic-field elliptic Chabauty

Take p=479, split in F and hence in K, with z=[130,371,432],
d=[101,34,343], and group counts [456,456,504] in the three
embeddings. The prime is 7 modulo 8, and -7 is nonsquare
modulo 479. For any rational inverse parameter t, nonintegral
t is impossible since the square -(16t²+13t+8)/t² would reduce
to -16. The marked square conditions also exclude t=0 and
the other branch values.

Check every integral t residue and all assignments of the three
distinct roots of Z³+Z²-(4t+1)Z-1 satisfying these conditions.
The roots have to split completely since all three embeddings
of F have residue field Fp. The script additionally checks that
every allowed t has a distinct resolvent, and allows zero square
values in all tests before the final smooth local charts.
For each ordered assignment U=(1-Z)/Z, require the three
square conditions U, d(1+U), -(4U²+11U+8) in each local
embedding (normalization of v146/v151). The square factor 25
does not alter these. There are 43 fully split t residues
and 62 surviving ordered U-triples, hence 496 sign charts of
the A elliptic coordinate x=-4q(1+U); every surviving chart
has finite, nonzero Y.

The exact formal-log method is the same as v149. Divide each
elliptic logarithm by p after multiplying the local point by
the corresponding prime-to-p reduction group order, using the
formal parameter -x/y modulo p². The log vector of Q modulo p
is [252,198,273], so the two annihilating forms reduce to
[198,-252,0] and [273,0,-252]. Write t=t0+pk in each chart.
The relation U(U+2)²+4t(U+1)²=0 has simple modp roots, and
each signed Y lifts uniquely by Hensel. Integral invariant
differentials give analytic logarithms in k whose nonlinear
coefficients vanish modulo p (the integrated coefficient in
degree n≥2 contains p^(n-1)/n). Thus exact evaluations at
k=2,3 determine both affine reductions. A unit slope in either
annihilating linear form gives at most one global zero in
that chart, by subtracting at two hypothetical zeros and
dividing by their difference.

Among all 496 charts only the following two pass:

    t0  U                x               Y                k     slopes
    19  [165,154,80]     [226,226,226]   [139,219,121]    364   [160,414]
    19  [165,154,80]     [226,226,226]   [340,260,358]    364   [319,65]

These are the known Q and -Q charts with t=-4/25, by exact
substitution, reduction and the computed offset k mod 479.
All slopes are nonzero. No Mordell–Weil saturation or finite
Mordell–Weil sieve is necessary in this control. Thus t=-4/25
is globally unique on the full inverse. The compatible
quartic generator at that value is unique by Aut_K(R)=1
(as in v149/v151) and h=±2/5. The special fibers have no
K-points since sqrt(-8), i, sqrt(-7) do not belong to this K.
There are precisely two K-points on the complete inverse.

## Reproduction

Run replay.sh with PARI/GP 2.17.2. Both logs are generated in a
temporary directory and compared byte-for-byte; no upstream
Hecke arrays are required. The v146 full-level construction
and v151 rational-seed descent are the only project prerequisites.
The exact rank scan that discovered the rank-one control is
separate from its deterministic verification here. No assertion
about all rational j, nor about a previously unknown automorphic
realization, follows from this one inverse-point computation.
