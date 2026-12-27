# Four exact twisted base changes recovered by residual-field descent

## Statement

For K=Q(a), the following curves over Q and twisting elements in
K give exact geometric realizations of the four indicated rational
weight-two Bianchi eigensystems of level (2):

| -disc(K) | a's equation | rational E coefficients [a1,a2,a3,a4,a6] | conductor over Q | twist for 4.1-a | twist for 4.1-b |
|---|---|---|---:|---|---|
| 1803 | a²−a+451=0 | [1,1,1,-313,-3057] | 722402 | −5a−298 | 5a−303 |
| 2019 | a²−a+505=0 | [0,1,0,-151649,-35748065] | 28987456 | 674−2a | 2a+672 |

The coefficients use the usual generalized Weierstrass convention.
The two twisting elements in each row are conjugate. The j-invariants
of the rational curves are respectively −15625/8 and −4826809/4096.

These are **twisted base-change examples, not genuine non-base-change
examples**. The exact identification below is independent of a
rational-form catalogue completeness assumption, recent p-adic-place
local-global compatibility preprints, and any bounded rational-curve
table. We make no claim of worldwide priority. The motivating
upstream status−1 labels are frozen at the source-manifest commit.

## 1. Why the rational base-change metadata was only a clue

In the source bianchi-progs release 20261210, code/newforms.cc
lines 487–775, the functions is_base_change_twist and
base_change_twist_discriminant implement finite trace tests:
at stored split primes they compare traces up to sign; at inert primes
they seek a common squarefree part among 2p±a_P, computing extra Hecke values if needed by the finite test. The resulting code −1
suggests a rational classical origin, but does not prove it. The
rational orbits here therefore require independent comparison.

If a rational elliptic E/Q and quadratic twist of its restriction to K
do realize the target, its projective traces must satisfy
a_p(E)^2=a_P^2 at split good p, and
a_p(E)^2∈{2p+a_P,2p−a_P} at inert good p. This is only a necessary
finite filter. The final proof below supplies the missing global
identification.

Conditional search bound for this branch: if such a rational E exists,
one can choose its rational quadratic twist with good reduction at
every p not dividing |disc(K)|·Norm(level). Indeed away from this
support, K/Q is unramified, and the trivial projective inertia of the
restricted-and-twisted representation implies scalar inertia of E.
For l≠p, the determinant of inertia is 1, so this scalar has order
at most 2. At odd p the unique nontrivial quadratic inertia can be
cancelled by the rational twist p. Twist by the product of the finitely
many such primes. If 2 is also outside the support, the residual
ramified quadratic inertia character at 2 can be cancelled by an
additional twist by one of 1,−1,2,−2: modulo the unramified quadratic
character, these give all local quadratic inertia restrictions at Q2.
These rational twists introduce no other bad odd prime. Néron–Ogg–
Shafarevich then gives the assertion. (For the displayed targets 2 is
already in the support.) This bounds the prime support, not a conductor
search cutoff. The actual successful search below was instead a
bounded projective residual-cubic search.

## 2. Exact residual arithmetic and a rational cubic subfield

Let S be the prime over 2. For the quadratic sign field of a possible
S3 mod-2 image, enumerate K(S,2) using the certified ideal class
group and S-units. The odd Frobenius traces impose zero sign on each
order-3 Frobenius. For both targets, their conjugate has the same
trace parity, and the sign-character kernel has dimension one.

The ray enumeration independently excludes every cyclic cubic
residual image, and gives exactly one S3 extension. The sign
squareclasses and reduced absolute quartic sign polynomials are:

* D1803: 278a+28542; t^4+598t²+91204.
* D2019: −7473a−348967; t^4+335t²+28561.

For the cyclic cubic extension of the sign field the conductor is
trivial in both cases. The ray 3-part has dimension 1 and its
character is the unique nonzero projective row [1]. This conclusion
does not assume elliptic geometry. Indeed the only allowed ramification
is at 2, where cyclic cubic inertia is tame and its conductor
exponent is at most 1. If the sign field is ramified at 2, simultaneous
cubic inertia would imply the full S3 inertia, impossible: its wild
normal 2-subgroup must be trivial and the tame quotient is cyclic.
The program enumerates all permitted ray characters with the
anti-invariance condition under the sign involution, and compares
their Frobenius parity with every available good odd row.

The absolute degree-12 splitting fields L obtained from these
certified rays have cubic subfields over Q. Enumerating the subfields
and reducing the cubic defining polynomials gives one isomorphism
class in each case:
```
D1803: f=x³−x²+8x−28, disc(field)=−4808=−8·601.
D2019: f=x³−2x−20, disc(field)=−2692=−4·673.
```
This is not assumed from the base-change flag. It is an exact
subfield calculation inside L, verified in fields.gp. These cubic
fields have degree coprime to [K:Q], so their composita with K have
degree three over K. Their splitting fields over K must be L:
the cubic fields are non-Galois, their quadratic discriminant field
does not equal K, and the S3 splitting field contained in L therefore
has relative degree six, exhausting L/K.

## 3. Projective Tschirnhaus reconstruction

From a root of a monic cubic x³+c2x²+c1x+c0, replace alpha by
3alpha+c2 to obtain the trace-zero cubic x³+A x+B, with
A=3(3c1−c2²), B=2c2³−9c2c1+27c0. Set

  beta=u alpha+v(alpha²+2A/3).

A direct characteristic-polynomial computation gives

  A'=A u²+3Buv−A²v²/3,
  B'=B u³−2A²u²v/3−ABuv²−(2A³/27+B²)v³.

Scaling (u,v) scales beta, hence corresponds to a quadratic-twist/
coordinate scaling ambiguity for the resulting elliptic curve. It
is enough to enumerate primitive integer direction pairs (u,v), with
v≥0. We used the finite range |u|,v≤500, intersecting modular projective
trace filters. At a good prime, nonsingular reduced candidate cubics
are checked by point counting; singular candidate residue classes
are retained in the initial modular filter, so it does not falsely
eliminate a later nonminimal normalization. Final candidates use
the stronger normalized short-model test at the sieve primes.
This bounded search is **not an exhaustive Shafarevich algorithm**
or an assertion that no other solutions at greater parameter heights
could occur.

The two hits (26,7) and (174,41) give short models respectively
(A',B')=(-405675,-136533978) and (-12283596,-26023488624).
Exact minimal-model conversion, conductor computation, and invariant
verification give the displayed rational curves. Both conductors
exceed 500000, explaining why the earlier bounded table pass had no
matches.

The displayed small twists over K were recovered using the exact
K(S',2) squareclass space for S' containing the primes dividing the
rational curve conductor and target level. At good primes away from
S', the absolute trace test already holds, so each nonzero trace fixes
a linear quadratic-sign constraint. Solve this finite GF(2) system,
test the resulting twists for conductor and all good signed Hecke
traces, and reduce an initial large squareclass representative by
an exact ideal-class principal relation. The final replay uses the
small explicit elements of the opening table; no search range or
table completeness is needed to verify them.

Every twist has conductor precisely (2) and satisfies all 25 stored
good signed traces (each source line has 26 entries, one at the bad
dyadic prime). Their modularity follows unconditionally from classical
rational elliptic modularity, cyclic base change, and quadratic
automorphic twisting.

## 4. Strict comparison, not just finite matching

Use the semisimple 2-adic representation attached to the rational
Bianchi weight-two form (cyclotomic determinant, good Frobenius
traces as in the pinned source), and the known Tate representation
of the candidate elliptic curve. Both are unramified outside S.

First the target has an absolutely irreducible split Q2 model.
If it were semisimple reducible, its character values lie over Q2
in an extension of degree at most two: choose one group element
where the two characters differ, and use the rational trace of its
product with arbitrary group elements to solve the two linear
equations for the character values. If the residue field is F2, all
residual traces are zero, contradicted by the odd rows. If the residue
field is F4, the determinant-one mod-2 semisimplification gives a
cyclic cubic image, already excluded. An absolutely irreducible
representation with rational trace has a central simple trace
algebra of degree two over Q2. If this were division, compact Galois
image lies in the maximal-order unit group, and reduced trace modulo
2 is the trace on its residue field F4. Nonzero odd traces then again
produce a nontrivial cyclic cubic quotient, impossible. Hence the
algebra splits. On a stable lattice the residual image is a subgroup
of GL2(F2)=S3. Odd traces and exclusion of C3 force full S3.

The candidate elliptic representation has the same parity and same
allowed residual ramification. Quadratic twisting does not change
it mod 2. The unique residual ray extension calculated in Section 2
therefore identifies the two residual representations, up to basis.

For completeness, the ordinary S3 discrepancy argument is as follows.
If the traces disagree, choose the first differing 2-adic precision
after conjugating congruent matrix representations, and form the
trace-zero matrix discrepancy in M_2^0(F2). It splits under residual
S3 conjugation as scalars plus the simple two-dimensional submodule
W. Scalar discrepancies are quadratic characters up to an inner
change: the odd-trace Frobenius rows eliminate every quadratic
character except the sign character, and the latter is a coboundary
in M_2(F2). On the nontrivial two-dimensional summand, a discrepancy
trivial on the residual kernel can be removed, since H^1(S3,W)=0
(the normal group C3 has odd order and W^C3=0). Otherwise the
nonzero simple summand gives an S4 discrepancy extension
V4 ⋊ S3 (H^2(S3,W)=0 by the same argument). Over a cubic fixed
field C of the residual S3 extension, the corresponding quadratic
character is represented by a norm-square class in C(S_C,2).
An element whose residual image is a transposition has a degree-two
prime on the cubic field: if the norm-square class is detected at
that prime, its squared Frobenius discrepancy is nonzero. For
U=[[1,1],[0,1]] and D=[[a,b],[c,a]], one has
D+UDU^{-1}=cU and tr(DU)=c. Thus the trace difference on the original
Frobenius would be nonzero, contradicting its exact stored trace
equality. This excludes S4 once these degree-two tests detect all
nontrivial norm-square classes.

Here C is the exact compositum of K with the rational cubic field.
For both fields the 2-S-class calculation gives C(S_C,2) of dimension
six and the norm map to K(S,2) of rank three. The kernel is therefore
three-dimensional. The code computes a certified basis from the
full S-unit group and every even-order generator of the quotient
S-class group; the norm is a resultant, and its class is solved
exactly by Kummer square tests. On the kernel basis obtained by this
replay, the three independent degree-two Frobenius rows are:
```
D1803: (11,HNF0) [0,1,1], (11,HNF10) [1,1,1], (37,HNF5) [1,0,1].
D2019: (3,HNF0) [0,1,0], (5,HNF0) [1,1,0], (7,HNF2) [1,0,1].
```
The rows work for both labels of each field. They use actual stored
automorphic coefficients, not curve-predicted additional traces.
They span the kernel dual, so the discrepancy is impossible.

This proves equality of semisimple 2-adic representations. By
strong multiplicity one and the known modularity of the candidate
twists, it proves the required labelled Bianchi identification.

## Reproduction

Run from the folder with PARI/GP 2.17.2 or compatible:
```
python3 restore-input.py
gp -q -f -s 500000000 rays.gp
gp -q -f -s 500000000 fields.gp
gp -q -f -s 500000000 model-replay.gp
gp -q -f -s 500000000 s3.gp
# optional bounded construction replay
python3 sieve.py 500
```
The authorization to publish upstream bulk data is not assumed: the
source manifest has only exact row indices, hashes/counts and metadata.
The restore script verifies Git blob hashes and trace digests against
the pinned commit. The files private-source.json, models-data.gp,
rays-data.gp and any recursively restored copies are **generated local
inputs, not for publication**. The models.json file contains our
derived explicit equations and twist parameters only.

References:
* John Cremona, Kalani Thalagoda, Dan Yasaki, Bianchi modular forms over
  imaginary quadratic fields with arbitrary class group,
  arXiv:2502.00141v2 (data and computational setup).
* John Cremona, bianchi-progs, release 20261210, code/newforms.cc
  lines 487–775 (finite base-change metadata test).
* L. Dieulefait, L. Guerberoff, A. Pacetti, Proving modularity for a
  given elliptic curve over an imaginary quadratic field,
  Math. Comp. 79 (2010), 1145–1170 (Faltings–Serre comparisons).
* O. Koutsianas, Computing all elliptic curves over a number field with
  prescribed primes of bad reduction, arXiv:1511.05108
  (general effective S-unit construction).
