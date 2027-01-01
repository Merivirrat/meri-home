# A genuine Gaussian Bianchi control of the source-field Klein quartic inversion

This extends the signed involution-axis trace construction of
bianchi-mod7-axis-quartic to a genuine rational Bianchi elliptic
system over K=Q(i). The input to the inverse is an **unmarked
degree-eight projective line field**, not the elliptic model,
a full splitting field, or a supplied level pairing. We recover
the degree-42 relative axis field, the two exact semilinear
projectors on its anti-inverse space, and the two primitive
Gaussian Klein quartic equations. An entirely independent direct
CRT calculation of their fifteen coefficients agrees exactly.

The earlier Q note proves the trace-quartic theorem and its
arithmetic identification with the two oriented twists X_r(7).
It also proves finite trace-only projective field enumeration in
principle. This Gaussian control **does not yet implement actual
Hecke-only enumeration of P8**; the degree-eight field is the
given residual source. There is no claim of arbitrary global
rational points on the two quartics or of the full generalized
Eichler--Shimura conjecture.

## 1. Genuine reference control, only to produce the residual field

The offline reference E0 is the preceding genuine Bianchi
control of bianchi-mod25-hecke-Qi:
```
E0: y²=x³+(−2−i)x−1−i, conductor norm 20992.
```
Its mod-5 residual action is full, so its non-CM status and
modularity by Caraiani--Newton Theorem 7.1(1) are proved there.
At the two conjugate primes over 13, the exact traces −2 and 0
have unequal squares, so the form is genuine, even excluding
twisted base change.

For this new mod-7 control, the offline line-field.gp obtains
the degree-eight line polynomial by the exact characteristic
polynomial of 7(x(P)+x(2P)+x(3P)), as in the Q control. It
checks its relative irreducibility. A degree-one place over
29 has nonscalar repeated-eigenvalue residual Frobenius
(discriminant valuation exactly one at 7, hence projective
order seven), whereas a place over 5 has nonsquare
determinant mod7. Thus the transitive projective subgroup
has order divisible by 56. Subgroups of indices three or
six are impossible by the same normal-subgroup/coset argument
as in the Q control, and determinant sign excludes PSL,
so the group is full PGL2(F7).

The resulting unmarked P8 is integral over Z[i], stored in
line-data.gp:
```
x^8+(-4116i-8232)x^6+(-518616i-518616)x^5
+(-18151560i-13613670)x^4+(-457419312i-152473104)x^3
+(-5814213580i-151531912)x²+(-33620319432i+4802902776)x
+(-78447412008i+22880495169).
```
Its sign-field discriminant has exact squareclass -7;
the displayed Gaussian square-root divisor c in line-data.gp
is recovered solely by exact square root of -disc(P8)/7.
The inverse begins with P8 and this arithmetic sign field:
no subsequent calculation uses E0's equation or its torsion
points.

## 2. Independent source-only projective marking

Use the same 28-block PGL2 design and 120 cosets of its stabilizer
in S8 as in the Q control. The true block sum is now a Gaussian
integer b. The elementary root bound is |beta_i|<256, hence
|b|≤28*256^4=120259084288 in either complex embedding.

The split-primes.gp and block-gaussian.py scripts compute split
residues only from P8. For the first two distinct degree-one
prime ideals over p=1000000032137 and 1000000035329, exact
Gaussian ideal CRT and the complex disk bound give 654
possibilities. The third p=1000000077413 leaves one:
```
b = -5445468 - 7260624 i.
```
This is rigorous since the genuine Galois-invariant block sum
must satisfy all these congruences and the exact bound.
All ten sampled fully split prime ideals give unique
marking cosets. The chosen square-root sign is
Vandermonde(beta_i)/c, independently square-checked as -7
at every prime. No Weil-pairing or model input is supplied.

## 3. The actual relative degree-42 field and moments

The source-only-axis.gp constructs the labels
r_u=sum beta_i²(beta_(u(i))−beta_(u^-1(i))) for the 42
oriented cycles, using the v424 exact finite group data.
Its 42-value polynomial is monic, integral over Z[i],
even and exactly irreducible over K. We use the same
signed P,T matrices and anti-inverse trace pairing theorem
as in the Q package. The relative degree is 42 (absolute
degree 84), much smaller than the degree-336 projective or
2016 full linear splitting fields over K; neither splitting
field is constructed.

Here |r_u|≤16*256^3=268435456. Define the denominator-cleared
moments AA,BB as in v424, and the compact cyclic basis
moments as there. They are algebraic integers in K by
arithmetic invariance. The same uniform complex-absolute
bound in both embeddings gives a rigorous integer bound Bd
of 2312 bits for every reconstructed coefficient/moment
(including the field polynomial). At each labeled, fully
split, distinct degree-one prime ideal over a split rational
p ≡1 mod28 we have its actual Gaussian embedding i→r mod p.
The rational primes are taken distinct, choosing at most one
embedding per p. This avoids any dependence of the CRT
moduli.

The Gaussian CRT is implemented by tracking simultaneously
W≡r mod p and each coefficient residue C mod p. With
M the product of the rational primes, the kernel lattice
generated by (M,0),(-W,1) is the ideal of norm M in Z[i].
Require M>100 Bd²; use exact LLL nearest-plane to find
a Gaussian coefficient a+bi satisfying each residue,
and verify a²+b²≤Bd². As two possible coefficients with
this bound would differ by an ideal element of norm
≤4 Bd²<M, uniqueness against the true algebraic integer
is rigorous. Approximate recognition is not used.
There are **117 accepted split prime ideals** in the
actual computation, giving exact P42, AA, BB and all
compact basis moments from P8 alone.

The exact relative trace matrix in the odd-power basis
is then inverted over K. We verify the rank-six
projector, square and commutation relations, trace
self/skew-adjointness, and the two rank-three eigenspaces.
The compact cyclic functions use m=2,3,4 and first
cyclic step (columns [1,4,7]), both independent at the
first accepted prime. Their eigenbasis coordinates are
computed in the actual degree-42 field by exact trace
pairing. All fifteen trace-fourth-power coefficients
are recomputed in that field and equal the separately
reconstructed CRT coefficients. Primitive Gaussian
coefficients are obtained by the actual Euclidean gcd
in Z[i] and checked integral.

## 4. Independent direct CRT cross-check

A separate algorithm, direct-quartics.py, never
constructs the degree-42 field or the trace-moment
matrix. For the same block-labeled roots it projects
the three low-degree cyclic functions directly by
the exact signed matrices, evaluates the fifteen
quartic coefficients, and applies Gaussian ideal CRT.
Its separate, much smaller coefficient bound has
236 bits. Twelve accepted split prime ideals are
enough to reconstruct each raw coefficient, using a
Gaussian modulus of absolute size 240 bits; all
28 additional held-out split prime ideals agree.
Both primitive quartics are stored in compact-data.gp
and direct-compact-data.gp, with the supplied
monomial order.

The independent compare-direct.gp checks **all thirty
raw coefficients agree exactly** in K, as well as
projective equality of both primitive Gaussian models.
After the direct computation also uses Gaussian
Euclidean gcd, both remaining scalar ratios equal
one: the primitive coefficients agree bytewise up to
their polynomial notation. This is a genuine
independent route to the same two source-only arithmetic
Klein quartics, in addition to the full degree-42
field/trace mechanism.

## 5. Scope and replay

The main v424 theorem identifies both resulting Q(i)
curves with the paired modular twists by geometric
equivariance **and arithmetic descent**; neither
construction assumes an actual K-point or an existing
reference curve once P8 is supplied. The occurrence
and rational-point obstruction at level 7 remain open
in general. This control verifies the practical
source-field-to-modular-curve mechanism for a genuine
non-base-change rational Bianchi system.

Run from the common workspace root:
```
bash bianchi-mod7-gaussian/run.sh
```
The v424 group.py/axis-group-data.gp must be present.
The wrapper regenerates the supplied offline P8, the
source-only block marking, degree-42 field and trace
moments, exact compact quartics and independent direct
CRT verification. All GP errors are rejected and PASS
markers are required. The Q source control’s posthoc
reference j-fiber is separately in Q-POSTHOC.md in this release;
no such fiber is necessary for this proof.
