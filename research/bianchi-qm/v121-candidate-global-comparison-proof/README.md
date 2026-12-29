# v121 — Candidate complete characteristic-zero comparison by first-discrepancy induction

30 December 2026. **Proof under independent high-model review;
do not report as settled until that review is complete.**
The preceding independent native GPT-6.2 Astra Ultra derivation
and root arithmetic replay both support every induction step.
The statement concerns the *single known v36 QM6 pair* and the
explicit v112 six-line candidate, not arbitrary Bianchi forms.
It is a comparison of compatible systems, not the first
construction of the known v36 curves.

## 0. Statement and input boundary

Put F0=Q(b), b³+172b−516=0, K=Q(sqrt(−19)), F=KF0,
L=F(z), z⁴−30z²−3=0. Let T be the normalized rank-four
transcendental system of the explicit −43-twisted v112
K3 over F0, and let W be the similarly normalized Asai+
system of the known v36 independent, nonCM QM6 pair.

Claim (subject to the noted independent review):
    T ≅ W over F0, at every prime l (after coefficient extension).
The proof uses the actual rank-two quaternionic spin lifts
R_X over F from v115/v116, the target lift R_A, all with reduced
norm chi_3, strong potential absolute irreducibility and
conjugate pairs. They take values in the ramified quaternion
algebra D=B⊗Q3, maximal order O, radical P, residue F9.
Over F they are unramified outside S={2,3,43} by v117.
The preceding v119 comparison established actual global
projective congruence mod P² of the two half-spin pairs,
up to exchange and fixed conjugations, not only residual
trace equality. We use the exact local factor and trace
tests already archived in v112–v119.

Write the source spin under comparison as R, and choose one
of the two target spins A to make their projective residual
orientation match (exchange allowed). Conjugate the target
or source by a fixed element of D^*, preserving O by
normalization, to obtain projective congruence mod P².
Their actual C8 residues may differ by a scalar sign, e.g.
after exchanging and conjugating by Pi. The ratio of
residue characters is quadratic, since the same
projective residue and determinant modulo3 are fixed;
twist the target by this quadratic character to match.
It is unramified outside S. This normalization is harmless
for squared trace comparisons, and for inert square
traces when signs are normalized by the residue.
We only need potential rank-four equality at the end,
so keeping this intermediate quadratic twist is harmless.

## 1. The seven even-grade discrepancy characters

We record the independent class-field certificate here.
Let B0=K(mu3) and Ftilde=F(mu3). Write tau for the nontrivial
element of Gal(Ftilde/F); complex conjugation is c.
The extension Ftilde/B0 is cyclic of order3, unramified
outside S by the same S3 inertia analysis as v119.
It is totally ramified at the two primes above2 and four
above43 of B0; at3 and infinity it splits.

B0 has integral basis 1,a,u,au,
a=(1+sqrt(−19))/2, u=(1+sqrt(−3))/2, with
a²=a−5, u²=u−1. Its discriminant is57²
(the product of the quadratic discriminants −19,−3,57),
signature(0,2), Minkowski bound <9. Prime ideals of
norm≤8 have underlying primes2,3,7 (5 has residue degree2);
2 and3 are in S. The element of basis coordinates
(−3,−3,−3,3) has norm567=7·3⁴, giving one 7-prime
in Cl_S(B0), and the conjugates give all four split
primes over7. Therefore Cl_S(B0)=0.

Take the S-unit module of Ftilde and its tau-anti
3-primary part. Hilbert90 and unramified-outside-S ideal
descent identify H¹ of the C3 group with the capitulation
kernel of the base S-class group; it is zero.
The Herbrand quotient calculation is the same as in
v119. At2 the two ramified base places form one tau-pair;
at43 the four form two tau-pairs; the split places
provide regular permutation modules, whose quotient
is1. The rational tau-anti Herbrand quotient is thus 3³.
Finite torsion, including mu3, has quotient1 and does
not change this. Therefore the anti S-unit norm
quotient H² has order3³.

As in v119 Cardano gives the cyclic extension by
d=258+(602/9)sqrt57. The exact local symbols at2
and43 of three anti base S-units alpha/tau(alpha)
are recorded by biquad_norm.py/log:
    alpha coordinates     norm     symbol row
    (−5,−3,−2,3)           1548    [0,0,0,1,1]
    (−5,−3, 1,0)           6192    [1,1,1,2,2]
    (−5,−3, 4,3)           6192    [1,0,0,0,0]
Rank3 proves that the local norm obstruction injects
on the anti H² norm quotient, just as in v119.
The ambiguous class sequence and p-group fixed point
argument give
    Cl_S(Ftilde)[3]^{tau=−}=0.
Consequently the S-unramified additive character space
    Hom(G_{F,S},F3)
corresponds, by quadratic restriction and Kummer theory,
to the tau-anti S-unit classes in Ftilde. Split into
the two c eigenspaces (noting the mu3 character twist).
They descend to the degree6 fields J0=F0(sqrt57) and
J1=F0(sqrt(−3)), anti relative to F0. For J0 the ordinary
relative rank is2, plus one relative split at2 and
one at43, hence dimension4. For J1 unit rank difference1,
one relative split at43, and mu3 torsion contributes1,
hence dimension3. At3 the quadratic steps ramify, and
there is no relative split. Total dimension7.

We have exactly seven independent anti Kummer classes
in those two fields. The compact JSON even_relation_tests.json
gives 4+3 classes, using products of alpha/tau(alpha);
the verifier independently checks exact norms of 28
elements and integral membership in the enlarged product
basis at19, proves all outside-S valuations vanish mod3,
and cubic character ranks4 and3. It then evaluates
the seven classes in F_(p²) at split-K degree-one F0
places with p≡2 mod3, using both embeddings of K.
Because the Ftilde/F Frobenius is quadratic at these
places, the cubic symbol is the evaluation on g²;
for an additive char delta(g²)=2 delta(g), and2 is
invertible in F3. Thus ranks on the recorded rows
are exactly the ranks of the Frobenius evaluations
on the full 7-dimensional discrepancy space.

The exact tables cross-link independently to the
previously certified v114 full split factors:
    (E1) p101,137: target two signed traces agree,
         after normalizing each sign to give trace≡1 mod3;
    (E2) p233,251,353: normalized pairs respectively
         (−17,−23),(−11,13),(7,13), whose difference
         has valuation exactly1.
In E1 all 12 recorded equal-trace rows span rank7.
In E2 the valuation-one rows (48 in the full list)
span rank7; the three named primes already suffice.
Our replayer checks the rows and ranks; crosscheck_traces.py
ties the two absolute traces at every row to the actual
full split Euler factor in unique_factors.log.
Thus the two finite sets are exact tests for all such
additive characters. No infinite-dimensional norm computation
or presumed Frobenius covering is used.

## 2. The odd-grade discrepancy space and tested quadratic forms

Use v119, proven with its separate relative class argument
and independent exact arithmetic. The z^- Kummer module
over L is 12-dimensional over F3, six copies of the
standard D8 module. The c-fixed dual V^+ has dimension6;
V^-=F9⊗F3 V^+, the F9 structure given by the order-four
rotation s with s²=-1. The six Kummer classes and their
s-translates encode this dual; note c acts as inversion
on mu3, hence s-translates are the correct test basis
for c-fixed Galois classes. The 34 usable inert-K
degree-one F0 places p≡2 mod3 from v113 give Frob
squares in V^+, exact residue evaluation rows, and the
homogeneous quadratic evaluation matrix rank21/21.
The norm form of the common first radical f:V^+→F9
in the six coordinates has rank2 (explicit matrix
v119). It is onto the anisotropic norm plane F9.
This also applies to the target after orientation
adjustment. Multiplying f by a norm-one scalar or
changing sign convention does not change the rank.

On these inert squares, the actual normalized traces of
the two compared spin representations agree exactly
when signs are chosen to be2 mod3: by v116 they form
conjugate pairs and the Asai trace at an inert place
is ± the trace of the rank-two spin on squared
Frobenius; the exact v113 trace equality, dividing
by norm p and adjusting to trace2 mod3, determines this
sign uniquely. This holds even if the two selected
target/source spins are conjugate choices or differ
by the intermediate quadratic sign twist.
Crosscheck_traces.py verifies all 34 derived values
against the earlier raw exact inert_prime_scan.log.

## 3. Filtration and first discrepancy

Let Pi be a pure quaternion uniformizer with Pi²=3,
and E/Q3 the unramified quadratic inside D, with
Pi a=bar(a) Pi. Let U_n be the image of 1+P^n in
the projective unit group O^*/Z3^*. For n≥1 each
element of U_n has a unique norm-one representative
in 1+P^n: normalize by the unique principal square
root of the reduced norm in 1+3Z3, with residue
sign+1. The norm of a unit in 1+P^n lies in
1+3^ceil(n/2)Z3. Uniqueness is modulo scalar ±1,
and only +1 has residue1.

Suppose source R and target A have been made projectively
congruent modulo P^n, n≥2, by a fixed conjugator already
constructed at lower levels. Their discrepancy
    h(g)=A(g)^(-1)R(g)
projectively is in U_n. Its norm-one representative
has leading coefficient delta_n(g) in
    U_n/U_(n+1).
This is an additive cocycle for the residual projective
C4 action (the right-cocycle convention is immaterial
for restrictions and coboundaries). On G_L the action
is trivial, so it is a homomorphism. In even grade
n=2k the quotient is the trace-zero line in F9 with
trivial C4 action: h=1+3^k B mod P^(2k+1), Tr(B)=0.
In odd grade n=2k+1 it is the F9 additive plane with
the order4 action: h=1+3^k Pi a mod P^(2k+2).
These are the standard graded pieces of the ramified
quaternion norm-one filtration; the norm condition
on the even leading coefficient is tracezero,
whereas the odd leading coefficient is unconstrained.
On odd grades the equivariant restriction of delta to
G_L therefore factors through V^- of §2, and is
F9-linear with the same s-action as the first f.

## 4. Even first discrepancy must vanish

Suppose n=2k with k≥1. The coefficient is an additive
character G_F→F3, since the residual action on its
tracezero line is trivial. It is unramified outside S
both for R and A; therefore it lies in the seven-dimensional
space of §1.

At a split-K p≡2 mod3 test place the projective residue
has order4 because its square is cyclotomic mod3.
Choose the norm-chi representatives of the two spin
traces to have residue trace1 mod3; both source and
target traces are nonzero mod3. Their discrepancy is
represented by the norm-one h∈1+P^(2k) (the residue
sign is now the matching one). At such a place
    tr(R(g))−tr(A(g))
      ≡3^k Tr_F9/F3(r_A B) (mod 3^(k+1)),
where r_A is the chosen residue unit. Terms in
P^(2k+1) have reduced trace divisible by3^(k+1).
The linear form B↦Tr(r_A B) is injective on the
tracezero line: order4 projective residue with norm
−1 has nonzero scalar and tracezero components in
F9, so pairing its tracezero component with the
one-dimensional tracezero norm line is nonzero.

The exact full quartic equality of the two rank-four
systems determines the unordered two squared spin
traces. Choosing signs ≡1 gives their unordered
signed pair uniquely. For k=1 use the E1 set
p101,137 where both signed target traces are equal
exactly, so no label ambiguity remains. For k≥2
use E2: the two target signed traces differ by
valuation1<k, and the projective congruence modulo
P^(2k) yields correctly signed congruence modulo3^k
with each labelled target (the second is the c-conjugate
of the first, so congruence holds for it as well).
The unordered exact equality cannot swap those two
distinct residue classes mod3^k. Thus each oriented
trace is actually equal on the indicated Frobenii.
The injective pairing kills delta on every test in the
appropriate rank7 set, so it is identically zero.
Hence congruence improves to P^(n+1) without a further
conjugator.

## 5. Odd first discrepancy is removable by conjugation

Suppose n=2k+1≥3, k≥1. For h∈G_L, normalize the target
and source units to norm1 and residue1 by the common
cyclotomic norm's principal square root and the residue
sign. Call the normalized target u and the discrepancy
unit h0 (the source is u h0). The trace equality at
the inert squares is established in §2. Write
    u−1 ≡ Pi f mod P²,
    h0−1 ≡ 3^k Pi a mod P^(2k+2)
where a=delta(h) in F9. Since Nrd(h0)=1,
    Tr(h0−1)=−Nrd(h0−1) ∈ 3^(2k+1) Z3.
This is divisible by 3^(k+2), including the boundary
k=1. Multiplication of the two leading odd terms yields
    Tr(u h0)−Tr(u)
      ≡3^(k+1) Tr_F9/F3(bar(f) a) mod 3^(k+2).
All remaining cross terms lie in P^(2k+3), whose
reduced trace is in 3^(k+2). Thus the bilinear norm
pairing B(f(v),delta(v)) vanishes at the exact 34 test
vectors from §2. It is a homogeneous quadratic
function of v∈V^+ because both maps are F3-linear.
Rank21 forces this function to vanish identically.

Since f:V^+→F9 is surjective, polarizing the equality
on v+w with v in ker f gives B(f(w),delta(v))=0
for all w; hence delta(v)=0. Delta therefore equals
D∘f for an F3-linear endomorphism D of F9 satisfying
B(x,Dx)=0 for every x. The skew endomorphisms of this
two-dimensional nondegenerate norm plane are exactly
multiplication by elements C0∈F9 with C0+bar(C0)=0
(a one-dimensional line, checked directly).
Thus delta|V^+=C0 f, and because the two maps are
F9-linear on V^-=F9⊗V^+, this holds on the full V^-,
and hence on all G_L.

Conjugate the source by 1+3^k C with C in the
unramified quadratic order, choosing its residue so
bar(C)−C=−C0 with the sign chosen for our discrepancy
convention. This is always possible on the tracezero
line. It commutes with all Teichmüller representatives
of residue units, hence the commutator with every
unit starts in P^(2k+1); the previous congruence is
not destroyed. For u=1+Pi f modulo P² its commutator
has leading term 3^k Pi(bar(C)−C) f, exactly canceling
the discrepancy on G_L. Thus the remaining cocycle
is zero on G_L and factors through C4 with its
standard F9 module. Since |C4|=4 is prime to3,
H¹(C4,F9)=0. A conjugator in 1+P^n removes the
remaining coboundary. We have achieved congruence
modulo P^(n+1) on all G_F.

## 6. Limit and global comparison

The induction covers all n≥2. The odd conjugators
are in depths n−1 and n, hence their product converges
to an invertible unit in the complete compact
quaternion order. It follows that the source and
one target projective spin are globally isomorphic
on G_F. Their actual normalized rank-two lifts
differ at most by a quadratic scalar, since determinants
agree. Conjugation by c gives the same statement for
the other spin. Thus the normalized rank-four
transcendental representation is potentially isomorphic
to the known normalized Asai system. By strong
potential absolute irreducibility (v116 and v36)
and Schur's lemma plus preservation of the orthogonal
forms, the global difference on G_F0 is a quadratic
character unramified outside the original safe S.
The rank11 F0 S-squareclass test of v115 on 81
nonzero split-K traces forces it to be trivial or
chi_K. At the verified inert p13,b12 prime t=11
the latter would reverse the sign, so it is trivial.
Consequently, if the proof and finite certificates
above pass independent review, the exact T=W
identification over F0 follows. Compatibility then
gives equality of all l-adic Frobenius polynomials,
and actual semisimple representations (semisimplicity
follows for the K3 from algebraic KS, or from its
potential abelian-type comparison).

If the comparison is confirmed, the algebraic Kuga–Satake
correspondences of v116 and the Faltings isogenies of the
potentially identified spin surfaces also yield a nonzero
algebraic correspondence to the known target cross motive;
one can transport the cycle and average over a splitting
field exactly as in v116. The stronger general implication
for a future unknown rational Bianchi form is a *conditional
construction-and-certification algorithm*: find a K3 with
compatible rank-four Asai data, construct its arithmetic
half-spin lifts, and certify the projective representations
by this finite discrepancy method when its residual/class
hypotheses hold. A potential rational rank-two identification
with a Bianchi system over K then descends a QM surface via
the same Weil restriction and rational central projector.
The step of finding an appropriate K3 for every Bianchi
system is not proved here.

This is a finite proof for the specific rank-four system
and explicit algebraic candidate; no search through
all Frobenii, numerical analytic zero test, unknown
global field, or unproven OpenAI mathematical preprint
is used. Its remaining review obligations are the
arithmetic class/valuation certificates, the residual
orientation matching and each induction step. In
particular it does not prove generalized Eichler–Shimura
for arbitrary Bianchi forms or establish worldwide
priority for this method.
