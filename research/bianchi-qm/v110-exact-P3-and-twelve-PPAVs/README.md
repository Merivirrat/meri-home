# v110 — Exact P3 torsion over a cyclic octic field and twelve candidate PPAVs

30 December 2026. Root computations and independent GPT-6.2 Astra
Ultra replay. This is the first actual characteristic-zero
P3-torsion calculation for the v36 known QM6 pair in this project.
We also prove uniqueness of the auxiliary polarization, reducing
the preceding graph enumeration to at most twelve polarized
fourfold isomorphism classes. We have not yet constructed their
equations or theta constants, and none is yet certified as the
global six-line target. No priority or general Eichler–Shimura
claim.

## 1. Exact reconstruction of A[P3]

The v36 curve is y²=f(x) with degree-six f and coefficients
2(a+b w), w²=-19, as in v108. Change affine coordinate by
x=1/z and y'=z³ y; let F(z)=z⁶ f(1/z).
For an effective pair D=P+Q-D_infty on this genus-two curve,
if 3D=0, a function y'-h(z) has zeros 3P+3Q and poles at the
infinity-pair divisor. With h cubic and a monic quadratic u
this gives the standard decomposition
    F(z)=h(z)²+c u(z)³.
Conversely an identity of this kind with c nonzero, u distinct
roots coprime to h, and h of degree at most3, proves
the resulting class is nonzero 3-torsion. This uses the
divisor of y'-h; if the leading coefficient were to cancel
the pole at one infinity then c would vanish, excluded.
This classical construction is explained in
[Calegari–Chidambaram–Roberts, Abelian surfaces with fixed
3-torsion](https://www.math.auckland.ac.nz/~sgal018/ANTS/papers/Calegari-Chidambaram-Roberts.pdf).

### Exact reduction and lift

p=73 splits in K with w=28 or45. The sextic is squarefree,
the genus-two counts are 82,84, giving half-traces -4,-5.
At w=28, Frob acts on the maximal O_3 right module by a
quaternion unit with v3(Nrd(Frob-1))=v3(78)=1. Therefore
its fixed subgroup on O_3/3O_3 is exactly the radical
P3/3O_3 of order9. At w=45 twist by nonsquare5:
the new half-trace is 5 and v3(74-5)=1, with the same
geometric prime subgroup. In both reductions exactly
eight nonzero rational 3-torsion points are P3 torsion.

For each monic quadratic u=z²+u1 z+u0 over F73,
take the square root(s) v of F modulo u in the split,
irreducible, or repeated-root quadratic algebra. For
v invertible, lift its square root modulo u² by
    b=((F-v²)/u)*(2v)^-1 mod u;  h=v+u b.
Test whether F-h² is a nonzero scalar times u³.
The transformed coordinate z=1/x yielded exactly
eight solutions in both residue embeddings, four
pairs ±h with distinct u0. (In the original affine
coordinate one reduction had a missing infinity
case, motivating the change.)
All seven-coefficient Jacobians are invertible mod73;
solving the linear system digit-by-digit lifts each
solution to modulus 73^24, including lifting w²=-19.
Twisting the second reduction changes c by factor5
but does not affect u, so divide c by5 before combining.

Form the four elementary symmetric functions of u0,
and interpolate polynomials u1(u0), c(u0) at the
four lifted distinct values. Combine the two split
embeddings to recover each coefficient in Q+Qw;
continued-fraction rational reconstruction gives the
explicit JSON data in p3_reconstructed.json.
This reconstruction is not assumed correct solely
because of its p-adic agreement: the next checks are
exact over the reconstructed number field.

### Characteristic-zero certificates

Let r=u0. The monic quartic over K is
    R(r)=r^4
       +(106133/173244-2547w/28874)r³
       +(295891/3118392-28831w/779598)r²
       +(799753/224524224-536321w/112262112)r
       -347233/8082872064-292523w/1347145344.
The file p3_reconstructed.json supplies explicit U1(r)
and C(r) with u=z²+U1(r) z+r, c=C(r).

verify_p3.py proves R irreducible over K and its
absolute norm polynomial irreducible of degree8.
Put D0=F_6-C. One solves recursively for a monic
cubic G from its three top coefficients:
    G=z³+k2 z²+k1 z+k0,
    k2=(F-C u³)_5/(2 D0),
    k1=((F-C u³)_4/D0-k2²)/2,
    k0=((F-C u³)_3/D0-2k2 k1)/2.
Then an exact reduction modulo (R,w²+19) verifies
    F = C u³+D0 G²,
and C,D0,u-discriminant and resultant Res(u,G) are
all nonzero. Hence h=±sqrt(D0) G gives eight actual
nonzero characteristic-zero 3-torsion points, not
approximate points. At the w28 good prime their four
r values reduce to the four distinct rational values,
with D0 nonzero square in the residue, and the eight
reductions are exactly the eight P3 points already
found. Prime-to-73 torsion specialization is an
isomorphism and respects the full geometric QM
endomorphisms; therefore these eight characteristic-
zero points are **exactly A[P3] minus zero**.
Conjugate w to obtain A^c[P3].

### Exact field and an automorphism of all points

The mod-P3 Galois action commutes with full O over K,
hence takes values in F9^×, cyclic of order8.
Irreducibility of the degree4 Kummer equation R
forces the quotient by ±1 to have image order4,
thus the full image is C8, the residue character is
surjective, and all eight nonzero points are conjugate.
Therefore L3=K(r) is cyclic quartic and
M3=L3(sqrt(D0)) cyclic octic over K (degree16 over Q).
This is also checked directly by p3_field.py:
R splits into four linear factors over L3, an exact
order-four field automorphism sigma(r) is computed,
D0 is nonsquare, and a square root b of sigma(D0)/D0
in L3 has relative norm -1. Thus the lift
    sigma(h3)=b h3, h3=sqrt(D0)
has order8. The exact expressions are supplied in
p3_automorphisms.json in the relative basis
(1,w,r,wr,r²,wr²,r³,wr³). Choose a nonzero divisor P
defined by r,h3. Then P and sigma²P are independent
F3 points (their projective lines differ), providing
explicit generators for the fixed prime-level subgroup.
The order-four action on P3 is the F9 unit i or -i.
Conjugation provides generators on A^c as well.
The P2 generators are the three quadratic-factor
Weierstrass pair classes of v103.

### A much smaller quartic generator

A further independent exact basis change gives
    L3 = K(t),  t^4-30 t²-3=0.
The file p3_small_field.py verifies this polynomial identity
in K[r]/R, and the invertible eight-dimensional rational
basis change; p3_small_field.json expresses r,U1,C directly
in basis (1,w,t,wt,t²,wt²,t³,wt³).
The quartic has a transparent cyclic construction:
with s²=-3, w s=√57, take t²=15+2 w s.
The product of this radicand and its conjugate over K
is -3=s²; hence the generator sigma takes t to s/t
and s to -s, so has order four. In particular the
small field presentation is exact, not a guessed
integer relation. It is useful for concrete torsion
arithmetic and allows avoiding the larger absolute
norm polynomial in r.

## 2. Unique relevant polarization on a QM6 factor

Here work over Qbar, with geometrically simple principal
QM6 surface A, geometric End(A)=O maximal in B=(-1,3),
and no extra endomorphisms. This applies to the v36 pair.
We give the precise pure-quaternion argument.

Use the covariant Betti lattice H_1 with *left* O action;
class number one identifies it as O. Let lambda0 be the
given principal polarization. Its positive Rosati
involution is
    theta(a)=mu^-1 conjugate(a) mu
for pure quaternion mu of positive norm, by Skolem–Noether
and positivity. The standard conjugation alone is not
positive in the indefinite quaternion algebra. Write
the principal alternating form as psi(x,y)=Trd(conjugate(y) F(x)).
The adjunction relation for left multiplication forces
F(a x)=mu a mu^-1 F(x), so F(x)=mu x gamma.
Alternation gives gamma=conjugate(gamma), hence gamma
rational (by cyclicity and nondegeneracy of reduced
trace pairing). Thus psi(x,y)=Trd(conjugate(y) delta x),
delta=gamma mu pure. Unimodularity gives delta O=O^#,
the trace-dual maximal order. At split primes its
codifferent is O; at ramified p=2,3 the trace codifferent
is P_p^-1 (write O_p=O_E⊕O_E Pi for unramified quadratic
E and division uniformizer Pi; the trace pairing is
unimodular on the first summand and p-scaled on the
second). Therefore Nrd(delta)=1/6. Replacing mu by
delta^-1 gives a pure integral quaternion of norm6
with the same Rosati involution (cf. Rotger's classical
QM polarization theory, Voight Quaternion Algebras §43).

Any polarization of degree36 is lambda=lambda0 alpha
with alpha in O, theta-symmetric and positive. Its
degree is Nrd(alpha)^2, hence Nrd(alpha)=6. Thus
alpha lies in the prime ideal at both 2 and3 and is
a unit everywhere else; its kernel equals exactly
A[P2]⊕A[P3]. The type is (1,6) by elementary divisors.
The quaternion
    xi=mu alpha/6
is pure, because theta(alpha)=alpha; it is integral
since mu alpha lies in P_p²=pO_p at both ramified
primes, and has norm1, hence xi²=-1. Conversely
alpha=-mu xi for such integral xi is symmetric
of norm6; one of its two signs is positive, because
a Rosati-symmetric real matrix has real eigenvalues
and positive determinant forces equal signs.

Every embedding xi of i into O is conjugate under
O^× to i or -i. Proof: by Skolem–Noether, write
xi=b i b^-1 with b in B^×. Local double cosets
O_p^× b Q_p(i)^× compatible with integrality are
unique at split primes (rank-one stable local quadratic
lattices are principal, including the split quadratic
case). At p=2 division, Q2(i) ramifies and all
division valuations are achieved by its units/prime
powers, so there is one class. At p=3 division,
Q3(i) is unramified and gives only even norm valuation,
so there are two classes represented by 1 and j;
j i j^-1=-i. Choose sign to make every local class
the trivial one (j is a unit away from3). Then
b=u_p e_p locally for u_p in O_p^× and e_p in Q_p(i)^×.
Since Q(i) has class number1, principalize the finite
idele (e_p) by an e in Q(i)^×; b/e lies in every O_p^×,
hence O^×. This proves the stated conjugacy.

Pullback by u in O^× acts on xi as
    xi -> conjugate(u) xi u = Nrd(u) u^-1 xi u.
Fix the positive sign of alpha=-mu i. For any other
positive xi (conjugate to ±i) the sign after pullback
must be the unique positive one. Thus **there is exactly
one degree-36 polarization class up to Aut(A)**,
with this fixed prime kernel. In this representative
the new Rosati is i^-1 conjugate(a) i.

Its polarized automorphism group consists of u in O^×
satisfying conjugate(u) i u=i. If Nrd(u)=1 this is
the centralizer Q(i), whose integral units are μ4.
If Nrd(u)=-1, u anticommutes with i, so u=j q,
q in Q(i), and Nrd(u)=-3 Norm(q)=-1 is impossible
because 3 is inert and the valuation of Norm(q) is
even. Hence Aut(A,lambda_(1,6)) is exactly μ4.
The same argument applies to A^c.

## 3. At most twelve polarized fourfolds

By v109 the actual reverse degree36 isogeny has graph
kernel between A[P2]⊕A[P3] and the conjugate subgroup.
The pullback principal polarization splits as the pair
of degree36 polarizations just studied, since A,A^c
are not isogenous. After conjugating by their
automorphisms there is only one polarization pair
to consider. Its Gaussian-preserving endomorphism
on either factor must be i or -i by the preceding
automorphism calculation. At 2 the residue i=1,
so all six isomorphisms of the two-dimensional F2
planes preserve the nondegenerate alternating form.
At 3 there are eight F9-linear and eight F9-semilinear
isomorphisms of the F9 lines. The graph must be an
anti-isometry for the two alternating kernel pairings;
this prescribes the determinant over F3. Among either
set of eight maps, exactly four have the prescribed
determinant (norm map F9^×→F3^×). The polarized
automorphism i acts trivially on P2 and freely
transitively by its order-four scalar on each set
of four at P3. Therefore modulo polarized surface
automorphisms there are at most
    6 * 2 = 12
graph quotients with descended principal polarization.
Both relative Gaussian signs are included. No claim
that all twelve are distinct or realize the integral
MT Hermitian lattice. The genuine fourfold is among
them and the period/representation comparison will
test that condition.

This is an actual finite reduction using the explicit
two prime torsion groups, not just a huge Northcott
height bound. The concrete next task is construct the
unique degree36 polarization maps (or compute via
Alpöge–Lawrence Theorem 7.8 and the proved uniqueness),
evaluate the finite kernel pairings, construct the at
most twelve polarized quotients and their theta
nulls, and perform v108's exact quadratic inverse.
Their actual models have not yet been computed.

## Reproduction

Run in this directory:
    python p3_lift.py 24
    python verify_p3.py
    python p3_field.py
    python p3_small_field.py
SymPy and standard Python arithmetic suffice. Rational
reconstruction outputs are validated by exact identities
and independent prime-to-p specialization. No latest
OpenAI preprint is assumed in these proofs; independent
internal audit is not external peer review.
