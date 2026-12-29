# v119 — The relevant anti-invariant cubic Selmer space has exact dimension six

30 December 2026. Independent native GPT-6.2 Astra Ultra derivation,
audited and replayed by root. This exploits v117's smaller bad set
S={2,3,43} for the possible ramification of the half-spin residual
extensions over F. Rather than requiring a large degree-24 class
group, we prove the needed relative S-class 3-torsion vanishes
exactly using a quartic field, explicit tame local symbols and the
Herbrand quotient. Thus the relevant first radical Kummer search
has dimension6 over F3 in a specific degree-12 subfield.
We then exhibit SIX exact independent Kummer classes and use
34 previously exact inert-prime traces to obtain full rank21
on their homogeneous quadratic evaluations. This proves the
global unordered projective mod-P3² (= projective mod3)
agreement of the source and target half-spin pairs over F.
It does not complete their characteristic-zero comparison.

## 1. Fields and relevant representation

Write K=Q(sqrt(−19)), F0=Q(b) with b³+172b−516=0,
F=F0 K (the S3 splitting field), and
    T0=Q(sqrt(57)), T=Q(t), t⁴−30t²−3=0,
    L3=K(t), L=F0 L3, J=F0(t), J0=F0 T0.
Thus L3/Q is D8 (L3 contains sqrt(−3)), Gal(L/F0) is D8,
and J=L^c for the reflection c fixing the real t and b.
Let s generate the C4 over K, and z=s² its central order2
element (z:t→−t). Then J0=J^z. Also Gal(L/L3)=G=C3
from F/K, disjoint cubic and quartic degrees over K.
The action of z commutes with G. Complex conjugation
inverts G, which causes no problem for z-projection.

At 3 the first projective radical quotient of quaternion
unit lifts (unit residue1) is the additive F9, with
C4 action by its order4 projective character conjugation.
The central element z acts as −1 on this quotient.
Thus for the relevant first radical extensions of source and
target, Kummer characters live in the z-anti subspace of
    L(S,3)={a in L^*/L^{*3}: valuations divisible by3
             away from S}.
Since 3 does not divide |D8|, the z-anti isotypic part
contains only copies of the unique irreducible 2D standard
F3 representation. On each copy c-fixed dimension is1,
and its s-translates span the copy. By degree-two norm and
restriction, the c-fixed Kummer classes are J(S,3)^−.
Therefore this smaller space suffices to generate the
entire relevant space upstairs. Caveat on the pairing:
c inverts mu3, so for c-fixed Galois classes one evaluates
the s-translates of c-fixed Kummer classes (c-anti classes),
not those classes themselves.

## 2. Base S-class group and the relative S-unit rank

The quartic T has integral basis (1,u,v,uv),
u=(1+t)/2, v=(t²+3)/4, with
    v²−9v+6=0, u²=u+v−1.
The field discriminant is −9747=−3³·19²
(verified by maximal-order computation; also the quadratic
base Q(sqrt57) is ramified at 3 and19; at3 the second step
is tame ramified by the odd valuation of t², giving exponent3,
and at19 the second step is unramified or split since t²
is a unit in odd characteristic, giving exponent2). Signature (2,1).
Its Minkowski bound is
    (4!/4^4)(4/pi) sqrt(9747) < 12.
At rational primes5,7,11 the quartic polynomial factors
with degrees (4),(2,2),(4), respectively. They give no
prime ideals of norm≤11. All the remaining Minkowski
generators above2 and3 are inverted in S. Hence Cl_S(T)=0
exactly. By norm/restriction for degree2 L3/T (prime to3),
a nonzero z-anti 3-primary class group of L3 would have
a nonzero c-fixed part by the standard D8 representation
decomposition and would descend to T. Therefore
    Cl_S(L3)[3]^− = 0.

For the relative S-units of J/J0, the ordinary unit rank
difference equals3 by signatures J=(2,5), J0=(2,2).
At 2, Q2(sqrt57) splits (57≡1 mod8), and
15±2sqrt57 are one square and one unramified quadratic
squareclass (one ≡1 mod8, one ≡5 mod8). F0 is totally
ramified cubic there, preserving this split pattern.
Thus one J0-prime splits in J. At3 the quartic is totally
ramified (Eisenstein), the quadratic step ramified too;
F0 is unramified of type(1,2), so no relative split.
At43 the four quartic roots ±9,±11 are distinct, F0
totally ramified, and two J0-primes split.
Hence anti relative S-unit rank = 3+1+0+2 = 6.
J has real embeddings, so 3-power roots of unity do not
add torsion. It remains to prove that no anti 3-class
contributes.

## 3. The C3 extension and exact tame local obstruction

L/L3 is Galois C3, unramified away from S:
F0 discriminant −2²1943²; inertia in its tame S3 splitting
field at19 is a transposition, which maps nontrivially to
the quadratic subfield K and hence dies over K. At2 and43
F0 is totally ramified cubic (Eisenstein generators v114),
L3 is unramified, so L/L3 is totally ramified degree3.
At3 F0 has Frobenius transposition, K inert: squaring the
Frobenius gives identity over K, hence L/L3 splits there.
The archimedean places split too because L3 is totally
imaginary.

Cardano gives L=L3(cuberoot(d)),
    d=258+(602/9)sqrt57,
    d*d' = −(172/3)³.
In the basis above, d=−344+(1204/9)v.
At2 the unramified T-branch is v even, and the unique
Hensel lift of v²−9v+6 with v even gives v2(d)=4
(the other branch has valuation2). In L3 at2 the
decomposition is a reflection, hence 4 primes paired
in two pairs by z. At43 L3 completely splits into
8 primes paired in four pairs. At43 the local
valuations of d are 1 or2. These statements are exact
valuation calculations (code below).

The anti S-unit space of T/T0 has dimension4:
ordinary relative rank1 plus the same three split
places at2 and43. Four explicit independent classes are
    a/z(a), a=uv, v+uv, 2u+v, 1−2v−uv.
The four signed norms of a are −72,−432,172,−86.
The script tquartic_norm.py verifies cubic-residue
independence at good degree-one places, hence these
classes span the 4-dimensional anti S-unit space in T.
Compute the tame cubic Hilbert-symbol obstruction to
being a norm from L/L3. At2 on the unramified T-branch,
a/z(a) has valuation0; the symbol is its residue
raised to v2(d)≡1 mod3 in F4^*. At43 for each of the
four T-roots, the unit residues of d and a/z(a) use
Hensel lifts and the tame symbol
    (unit(a/z(a))^v(d) / unit(d)^v(a/z(a)))^((p−1)/3).
The sign −1 is a cube, and inversion conventions do
not affect the kernel. The exact four-by-five matrix
(over F3; columns 2 unramified, then roots 9,11,−11,−9)
is
    [2,2,0,0,1]
    [1,0,2,1,0]
    [1,1,2,1,2]
    [0,1,0,0,2].
It has rank3 and kernel span(0,1,2,1).
The script and exact replay log contain the full computation.

By degree-two descent the c-fixed anti S-units mod cubes
of L3 correspond to these T classes. The local norm
obstruction is D8-equivariant (the inversion of G by
some elements can twist the target action, but z commutes
with G and the z-anti standard irreducible remains the
unique such representation). Therefore rank3 on c-fixed
anti classes forces rank at least6 on the full anti part.

## 4. Vanishing of the relative anti S-class group

Let U=O_{L,S}^* (S denotes all places over the listed set).
Take its Z3-completion and z-anti direct summand U^-;
z has order2, prime to3, so this is exact on the relevant
finite 3-primary cohomology. There is no z-anti 3-power
torsion in units: z fixes mu3, and a 2-element fixing
mu3 fixes all higher 3-power roots of unity.

The S-ideals upstairs fixed by G are exactly extensions
of S-ideals downstairs, because every prime outside S
is unramified. Hilbert 90 applied to
    1 -> U -> L^* -> P_{L,S} -> 1
then identifies H^1(G,U) with the capitulation kernel of
Cl_S(L3)→Cl_S(L). Its anti part vanishes by §2.

We compute the Herbrand quotient of U^- using its
rational G-module. Dirichlet's S-unit representation is
the permutation module on places above S and infinity,
minus the trivial line. The z-anti part removes the
trivial line. A split G-orbit of places contributes a
regular permutation lattice when paired with its
z-conjugate; the Herbrand quotient is1. If z fixes such
an orbit, z acts trivially on it since it commutes with
the transitive C3, so that orbit contributes no anti piece.
Each z-pair of G-fixed places instead contributes one
trivial rank-one lattice whose quotient is3. The only
G-fixed places in this list are the totally ramified
places above2 and43: respectively two and four z-pairs
as established in §3. Consequently
    h_G(U^-)=3^6.
Since H^1(G,U^-) is zero, this means
    |H^2(G,U^-)|=3^6.
Here H² is the anti part of the S-unit norm quotient and
is elementary abelian of dimension6.

The explicit local norm obstruction in §3 already has
rank at least6 on this quotient; global norms are local
norms. Thus H²(G,U^-)→H²(G,L^*)^- is injective.
The long exact sequence of units and principal ideals
and Hilbert90 now gives H¹(G,P_{L,S})^-=0.
In the ideal-class sequence
    1 -> P_{L,S} -> I_{L,S} -> Cl_S(L) -> 1,
the strongly ambiguous classes come from the downstairs
class group (outside S all primes unramified), whose
anti 3-part is zero. Since the quotient of ambiguous
by strongly ambiguous injects into H¹(G,P_{L,S}), we get
    Cl_S(L)[3]^{G,−}=0.
A nonzero finite 3-primary group with a C3 action has
nonzero C3-fixed points in its 3-torsion, so
    Cl_S(L)[3]^−=0.
Degree-two norm/restriction down to J now proves
    **Cl_S(J)[3]^−=0.**
No large degree-12 or degree-24 class group computation,
assumed GRH bound, or explicit unit norm witness was
needed.

The Kummer exact sequence for S-integers consequently
identifies J(S,3)^− with its dimension-six anti S-unit
quotient. The related L(S,3)^− is dimension12 (six
copies of the standard D8 module).

## 5. Six explicit Kummer classes and a finite quadratic comparison

Literal S-unit searches only recovered the four base T classes.
Instead the factor-base method allows a product of anti elements
alpha/z(alpha) with valuations divisible by3 outside S, not
necessarily valuations zero. The field J has integral sublattice
given by the product basis
    (1,b,d0) tensor (1,u,v,uv), d0=(b²+8b+12)/14,
enlarged by two integral 19-denominator elements. Precisely the
numerators in the product basis are the vector
    a=(33,0,132,0,6,0,24,0,14,0,56,0)
and its product with t. The integer Hermite form of the lattice
spanned by 19 times the product basis and these two vectors
has determinant 19^10. Monic multiplication characteristic
polynomials verify integrality of the two fractional elements.
No assertion that this enlarged order is maximal is needed
for the Kummer products. At each factor-base prime p the
primitive generator x=b+t has separable polynomial reduction
and invertible power basis, so the residue-factor maps are exact.

The search accepted 564 admissible alpha and found 6 products,
with 1,2,3,1,22,19 terms respectively. In relation_units.json
the numerator coordinates are relative to the product basis,
with denominator19. The included independent replay
verify_relation_units.py verifies each of the 26 distinct
numerators by integral lattice membership and exact determinant
of its 12×12 multiplication matrix. It determines every prime
valuation by the norm and residue tests (if only one prime
divides, divide norm exponent by residue degree; otherwise
use only the forced cases when the sum of residue degrees
equals the norm exponent). It then verifies all non-S
valuations of each product are zero mod3. All norms are
supported on the explicitly factored primes (<200) and S,
not on the excluded 7 or19. A cubic residue matrix at 100
good degree-one primes proves independence rank6. By §§2–4
these are a full basis of J(S,3)^−. Discovery code
relation_basis.py takes a larger enumeration file; the compact
witness replay uses only the included JSON and its own setup,
not the discovery enumeration.

For the first radical comparison use V^−, dual to the
z-anti Kummer space over L. It has dimension12 over F3
and dimension6 over F9 under the rotation s of order4
(z=-1 here). Its reflection-fixed subspace V^+ has
dimension6 over F3 with V^− ≅ F9 tensor V^+. The
c-fixed Kummer classes pair with the c-anti Galois space
because c acts by inversion on mu3, so evaluate their
s-translates (c-anti Kummer classes) on V^+.

Each first projective radical character for an oriented
spin factor on G_L is F9-linear, once the C4 residue
orientation is aligned; conjugation exchanges the
orientation. On L, normalize spin lifts to norm1 and
residue1, as in v115. Choose the pure uniformizer Pi with
Pi²=3. For u=1+Pi a+3b modulo higher terms, Nrd(u)=1
implies
    reduced tr(u) ≡ 2+3 N_F9/F3(a) mod9.
This follows expanding the reduced norm in O_E+Pi O_E
mod9. Thus the normalized trace (sign chosen uniquely
to be 2 mod3) determines the first radical norm.

At an inert-K degree-one F0-place with p=2 mod3, choose
a degree-one J-place (a root t of its quartic mod p).
The associated Frobenius in Gal(L/F0) is the reflection c
for that chosen embedding (it fixes t, is nontrivial on K).
Its square has image in V^+, and the corresponding
Kummer coordinates are computed by the cubic residue
symbols in Fp² of the six s-translated classes:
    s(t)=sqrt(−3)/t.
The replay implements precisely this substitution
and the power (p²−1)/3. All 34 usable prior exact
inert-prime trace matches (10 excluded because a
chosen representative reduces to zero) give the same
radical norm for source and target. Indeed, since R2≅R1^c
and the cross representation is strongly irreducible,
the normalized source over F0 is an Asai extension of R1
up to the two signs of the quadratic character (v116).
At an inert place its weight-two first trace is therefore
±tr(R1(g²)); divide by p and choose the sign ensuring
the normalized trace is 2 mod3. This is the same procedure
for the target and does not require knowing the extension
sign. Every such first trace used here is an exact v113
comparison, not an approximate point count.

The 34 vectors have F3-linear rank6, and their quadratic
evaluation vectors (x_i*x_j for i≤j) have **rank21/21**.
The compact proof data are norm_test_rows.json and
verify_relation_units.log, with the 21 pivots reaching
full rank at p=743. Thus the norm quadratic forms of
source and target agree IDENTICALLY on V^+, not just
at the sampled places. norm_matrix.py independently
recovers the symmetric matrix
    [[2,1,2,0,0,0],
     [1,1,1,1,0,0],
     [2,1,2,0,0,0],
     [0,1,0,2,0,0],
     [0,0,0,0,0,0],
     [0,0,0,0,0,0]]
of rank2; its kernel is given by
    x1+x3+2x4=0, x2+2x4=0.
In particular both maps V^+→F9 are surjective, because
the norm on F9 is anisotropic.

## 6. Exact global first radical conclusion

Over F3, anisotropy and equality of the norm forms show
the same kernel for the two maps on V^+. The induced
map on their F9 images is an isometry of the norm
(Witt extension, or direct calculation in this
two-dimensional anisotropic quadratic space). Such an
isometry is multiplication by a norm-one element, or
that followed by field conjugation. Extend F9-linearly
to V^−. In the conjugate case the extension is
v -> a * conjugate(f_target(c v)), since c is
semilinear with respect to s. Accordingly the source
first radical map agrees, up to a norm-one multiplier
and possibly global exchange of the two labelled
factors, with the target first radical map. Their
unordered first radical kernels over L are equal.

This also gives projective residual congruence over F.
The group O^*/(Z3^*(1+P²)) is F9⋊C4, the radical being
additive and the splitting given by Teichmüller units.
A norm-one multiplier of F9 is realized by unit
conjugacy; when needed conjugation by Pi implements
residue conjugation. Align the target label and
orientation. Two homomorphisms with equal C4 quotient
and equal restriction to its kernel L differ by a
1-cocycle of C4 in F9. Its H¹ is zero (4 prime to3),
so conjugacy by a radical element removes the discrepancy.
Hence **the unordered two projective mod-P² (=mod3)
half-spin representations agree globally on G_F.**
This does not assert an integral linear congruence
with every normalization or basis fixed; the assertion
is projective and up to exchange, as specified.

The next step is higher congruences or explicit abelian
isogenies/equations. First-mismatch methods with the
F9-valued radical cocycles and the now-surjective norm
form may constrain them, but the equality of the
full characteristic-zero compatible systems is still
unproved. Nothing here establishes arbitrary Bianchi
geometric occurrence or a priority claim.
