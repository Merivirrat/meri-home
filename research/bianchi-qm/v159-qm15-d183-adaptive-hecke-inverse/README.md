# v159 — resolving ambiguous Kummer planes by adaptive Hecke probes, D183 QM15

**Result.** For six rational weight-two Bianchi labels over Q(sqrt(-183)),
the stored Hecke traces initially leave five distinct possible full coarse
mod-3 fields. We enumerate them without guessing the geometry, then
compute two *new actual classical Hecke coefficients* via the independently
identified level-549 newform. Three exact Frobenius evaluations uniquely
determine the field, after which the explicit v157 inverse recovers

    j=9,  (s,y)=(±9, ±12 sqrt(-183)).

The full coarse level field has absolute degree 72 and is the splitting
field of

    X^12+67 X^9−111 X^6+67 X^3+1.

The prior v13 global comparison certified these six QM15 labels geometrically;
this supplies verification of the recovered parameter and not an input to
its search. The exact field extraction uses only automorphic coefficients
and the local division-algebra hypothesis, including the new probes. This
is a second successful odd-prime inverse, distinct from D1767 v158, and
demonstrates how to resolve ambiguity instead of requiring that the
catalogue coefficients alone already determine a unique field.

## 1. Input and scope

K=Q(sqrt(-183)), k=K(zeta_3)=Q(sqrt(-3),sqrt(61)). The six labels
are 2.0.183.1-{9.1-a,9.1-b,16.1-a,16.1-b,16.5-a,16.5-b}.
The original 100 stored Hecke coefficients of each are from pinned
JohnCremona/bianchi-data commit 73d00de01edf963b8ed144f0ac8a9f9460155a96,
file newforms/newforms.183.1-100, Git blob
8dc1233924182a35514c085d99fd8fa619f8307f, rows 7–12.
restore_source.py checks the blob hash and six independent line hashes.
The trace order is norm, then HNF upper-right entry of the prime ideal.
The field at coefficient prime 3 is the division trace algebra for
the QM15 inputs. For a completely unknown new target, that property
must be established independently (v139).

The six labels were globally identified in v13, including the
specific classical partner and exact full Bianchi newspace dimensions
used for their identification. See ../v13/paper.tex, theorem and
label corollary. Those dimensions are published inputs, not a new
independent dimension computation in this note. In particular the
first label is the base change from the unique rational Hecke orbit
of primitive character chi_61 at level549, twisted by the unramified
quartic character theta^{-1}; it has T5²=15, T2²=−1. Quadratic twists
relating the other five labels do not change the coarse level field
modulo the central sign.

## 2. The finite Hecke ambiguity is precisely five planes

Use the mod-3 sign and mod-9 full splitting criteria proved in v157.
The complete S-squareclass group of k, S over 2,3, has dimension 6.
The certified class group is C4 and S-class group is trivial.
All 138 sign rows, using Frobenius powers for primes of higher
residue degree, have rank6, giving the unique nontrivial sign field

    d=−233 y³/240−22 y²/15+97 y/15−1785/16,
    y^4−y^3+16 y²+15 y+225=0,
    M=Q[x]/(x^8+7 x^6+52 x^4−21 x²+9).

The class group of M is C2, certified by bnfcertify; its S-class
group is trivial. The cubic S-unit class space has dimension 10,
and its anti-invariant part (inversion under M/k) has dimension4.
The anti-basis, in order torsion then three ordinary units then
six added S-units, is the four columns

    [1, 2, 0, 2;
     1, 0, 0, 0;
     0, 1, 0, 0;
     0, 0, 0, 0;
     0, 0, 0, 0;
     0, 0, 0, 0;
     0, 0, 2, 0;
     0, 0, 0, 2;
     0, 0, 1, 0;
     0, 0, 0, 1].

All 100 complete-splitting rows evaluate to zero on this entire
four-dimensional space, giving no upper rank constraint! The 76
non-splitting rows, however, exclude zero and all lines. Enumerate
all 40 projective lines in F3^4 by normalizing the first nonzero
coordinate to 1, and every pair of distinct lines. A plane is
uniquely identified by its four projective lines
{a,b,a+b,a−b}, each normalized, so this exactly enumerates all
130 planes. Require that no non-splitting row vanishes identically
on a candidate. Five remain (same list, independently for every
one of the six 100-trace inputs):

    plane 1 [0,0; 0,1; 1,0; 1,0]
    plane 2 [0,1; 0,1; 1,0; 1,2]
    plane 3 [0,1; 1,0; 0,0; 0,0]
    plane 4 [0,1; 1,0; 1,2; 1,0]
    plane 5 [0,1; 1,0; 2,0; 1,0]

The exact exhaustive count of projective lines and planes is
asserted in extract.gp. This is why finite full-splitting rows alone
can be insufficient; using *non*-splitting data reduces a nonlinear
finite Grassmannian of candidate fields dramatically.

## 3. Adaptive additional genuine automorphic probes — exact Hecke-only field

separate.gp initializes the actual primitive-character classical
newspace with PARI mfinit([549,2,61],0) and mfeigenbasis. Its
dimension over the character field is 26 and there is exactly one
eigenorbit with a_5(g)²=15; it also has a_2(g)²=−1. This matches
the **independently established automorphic isolation** of v13
without using a sextic model (classical Hecke oracle for this
control). Absolute coefficients from the classical orbit agree
with all stored unramified good places for the first label.

For split rational p, the Bianchi trace is a_p(g) times a fourth
root of unity: its absolute value is sqrt(|a_p(g)²|). For inert p
the prime ideal (p) is principal, so the unramified twisting
character is trivial and the Bianchi coefficient at norm p² is

    a_(p) = a_p(g)² − 2 chi_61(p) p.

For passing to higher prime residue degrees use the ordinary
degree-two Frobenius trace recurrence. Central sign does not
affect any mod-3 or mod-9 splitting test.

Scan rational primes and their primes of M, evaluating each
candidate's cubic residue row. Only when two or more current
candidates disagree, compute the actual additional classical
Hecke coefficient and update. The entire separation needs just
two rational primes, both inert in K:

    p    classical a_p²    actual rank-two a_(p)    Norm
    37        −60                 14                1369
    151      −135                167               22801

Both have chi_61(p)=−1. At two distinct M-primes above 37,
the rows [0,2,2,0] and [2,0,0,0] must be non-split, respectively
eliminating planes5 and1. At 151 the row [0,0,1,2] must split,
eliminating planes2 and4. Plane3 is the unique survivor. See
separate.log for exact code-produced split bits and update lists;
the coefficients were computed from the classical eigenform,
not inferred from the recovered curve.

Thus the actual cubic Kummer space has basis columns
[2,1;0,1;1,0;0,0;0,0;0,0;0,0;0,0;0,0;0,0].
This is a full global field identification by exhaustive
class-space arithmetic and exact extra automorphic probes, not
a finite Frobenius match of proposed geometry. Quadratic twists
give the same field for all six labels.

## 4. Constructive inversion on the v157 level curve

Use the inverse relation A(t)A(t')=25 with A(t)=(t−1)²/t.
Enumerate representatives of all eight nonzero cubic classes
of each of the five candidate planes (before the extra probes),
with all six torsion values and all exponents in [-B,B] on
the nine fundamental S-unit generators. For each cubic class,
only enumerate exponent values in the corresponding congruence
classes; index exact A(t) values and look up 25/A(t) to avoid a
quadratic pairing loop. Require that the two cubic classes
span the candidate plane. Reconstruct E', E and (s,y), then
test membership in K by exact number-field linear algebra.

At B=1 all five planes have 16 candidates and no pairs.
At B=2 the exact results are:

    plane    units      ordered spanning pairs   j
    1         328                 0              —
    2         448                 0              —
    3          48                 8              9
    4         480                 0              —
    5         648                 0              —

All eight ordered pairs give exactly four distinct signed
marked K-points (±9,±12 sqrt(-183)). exact_inverse.gp independently
reruns the search after the Hecke-only extra probe separation,
using only the uniquely determined plane3. It recovers the same
points and parameter. Neither inverse reads a sextic model or
known geometrical parameter. The bounded shell is not an
unconditional all-rational-points certificate; in particular
failure of the other four shells would not on its own exclude
those four fields, which is why §3 is necessary.

## 5. Closed field equation and geometry verification

Independently, starting from the recovered point s=9, y=12 sqrt(-183),
use the proven v157 full-level projection. Then
x=72 sqrt(61)−486 and

    t+t^(-1)=(9 sqrt(61)−67)/2.

The translate by (82,0) gives
t'+t'^(-1)=(−9 sqrt(61)−67)/2. Hence all four t,t^(-1),t',t'^(-1)
are the roots of the reciprocal quartic

    P(T)=T^4+67T³−111T²+67T+1.

Its two reciprocal-factor discriminants multiply to −6075=−3·45²,
and its Galois group is D4 (exact polgalois). All four roots
belong to the extracted M. Two cubic classes of roots are
independent and span exactly plane3. field_replay.gp checks
this from the actual t and translated t', and field_audit.gp
independently checks all four roots in the exact Hecke M.
Consequently Spl(P(T³))/Q has degree 8·9=72, as claimed.

The prior v13 paper already proved the exact compatible-system
match of these six named labels with the polarized surface
at the full marked point (x0,y0)=(27,36 sqrt(-183)) on the
Guo–Yang X15 model. This is exactly (s,y) above under x0=3s,
y0=3y. The full maximal-order principally polarized moduli
interpretation and chosen parameter j=x0²/81 are as in
Cremona–Dembélé–Pacetti–Schembri–Voight, arXiv:1907.12103v2 §7
and the cited Guo–Yang/Lin–Yang formulas. The marked action
descends by the prior exact invariants and Aut=±1 checks.
Thus the new inverse reconstructs their actual parameter,
not merely an unrelated point with similar small trace data.
These are previously certified targets, not new geometric
realizations or a general occurrence proof.

## 6. Explicit new equation for the previously certified abelian surface

To close the loop from the parameter to an actual genus-two model,
apply the exact Mestre conic/cubic construction to the second
polarized X15 component at the recovered j=9 (the component used
by v13). With a=(1+sqrt(-183))/2 and w=sqrt(-183), the primitive
sextic found in this replay has increasing-degree coefficient pairs

    [(9175437,-870075),(10010466,891810),(-6764229,195075),
     (-28548,-133380),(205875,8955),(-20862,450),(549,-35)].

If these pairs are (A_j,B_j), the reconstructed curve for 9.1-a is

    C: Y²=(29a+77) sum_{j=0}^6 (A_j+B_j w) X^j.

The conic isometry, explicit K-rational conic point, smoothness,
and Mestre substitution are checked exactly in mestre2.gp.
The script twist_match2.gp determines the multiplier from the
stored good traces: the untwisted discriminant has norm
2^208·3^52·61^10, the multiplier norm is 46848=2^8·3·61.
All 96 smooth stored signed traces match after the displayed
twist; 94 nonzero trace equations give full rank5 in the
five-dimensional K(S,2) for S above 2,3,61 (trivial S-class,
certified Cl(K)=C8). All smooth local rank-four Frobenius
polynomials are checked to be squares of the rank-two ones.

The script invariants_check.py independently recomputes the
weighted Igusa invariants of this new sextic directly via
transvectants and discriminant; its normalized vector is exactly

    (1, 1665/179776, 253581/76225024, 3/26764511552),

equal to that of the v13 sextic and the second-component modular
invariants at j=9. The v13 certificate gives geometric
Aut=±1. Hence the newly reconstructed smooth curve and the v13
curve differ by a quadratic twist over K. Since both have good
Jacobian reduction outside S, the twist character is unramified
outside S: on inertia at such a place both Tate representations
are unramified and a nontrivial quadratic twist would multiply
by −1. The full-rank nonzero-trace equations force this twist
character to be trivial. Thus the displayed C is actually
K-isomorphic to the globally certified 9.1-a curve, not merely
a finite-trace candidate. The other five labels are obtained
by the proven v13 multipliers −3, −3(1+a), 1+a, 2−a, and
−3(2−a) in the order listed in §1. This is an alternative
explicit equation for the same six already certified
realizations; it does not add six new Bianchi labels.

## Reproduction / priority

Run replay.sh with the optional path to the pinned raw data
blob. Uses Python3 and PARI/GP 2.17.2 (official modular-form
functions https://pari.math.u-bordeaux.fr/dochtml/ref/Modular_forms.html).
Compact logs reproduce the arithmetic, including the exact
adaptive extra primes. Raw upstream Hecke arrays are only
generated locally, never redistributed. The first bounded
search and field identification were independently audited;
the new classical probe isolation was checked on the exact
modular newspace. Prior work: ../v13, ../v157-qm15-full-level3,
../v158-qm15-d1767-hecke-inverse.
No worldwide priority claim, no proof of universal generalized
Eichler–Shimura, no proof of complete rational-point enumeration.
