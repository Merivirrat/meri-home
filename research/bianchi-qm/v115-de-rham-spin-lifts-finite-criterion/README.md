# v115 — Global mod-3 semisimplification, honest quaternionic spin lifts, and an orientation-free finite comparison criterion

30 December 2026. Continuing v112–v114. Root calculation and
independent native GPT-6.2 Astra Ultra audit. This records two
genuine global arithmetic advances concerning the explicit K3
candidate and the known v36 QM6 pair. It does not assert that
their characteristic-zero compatible systems are already equal.

Write F0=Q(b), b³+172b−516=0; K=Q(sqrt(−19)), F=F0 K,
L=F(z), z⁴−30 z²−3=0, as in v114. Let T denote the normalized
rank-four transcendental representation of the −43 twist of the
v112 K3, W the normalized target Asai+ over F0. Their determinant
over F0 is chi_K. Over F the rank-four rational quaternion-norm
isometry groups are proper and we use the 3-adic maximal order
O of the ramified quaternion algebra B3, radical P, residue F9.

## 1. The residual discriminator scalar is identical, globally

For T, over F the proper action x -> u x v^(-1) admits unit
representatives, and on the discriminator P^(-1)/O its scalar is
    epsilon_T = r_u³/r_v ∈ {±1},
where r_u,r_v are residues in F9^*. This is chi_(−43) (the
untwisted two conic axes are fixed, and both change sign on
twisting, by v112 and v114). For the target W, use the actual
quaternion units given by the endomorphism-commuting Tate
modules of A,A^c. Their projective C4 residual characters are
inverse, so
    epsilon_W = r0³/r0^c ∈ {±1}.
Both are quadratic G_F characters invariant under c:
swapping r,s with s=epsilon*r³ gives r/s³=epsilon
because r⁹=r in F9. For T the invariance also follows from
the geometric axis twist. Thus the ratio descends to a
quadratic G_F0 character, unramified outside S of v114
(target conductor support and model regularity included).

From v114 the projective C4 fields already agree globally.
The normalized rank-four trace mod3 is
    epsilon*(Tr_F9/F3(r^(-2))+2).
For projective order1,2,4, the three parenthesized values
are respectively 1,0,2 mod3. The order is common; at
each of the 81 split-K degree-one places with nonzero
trace mod3, the exact v112 trace equality therefore gives
epsilon_T=epsilon_W. Independently replay the same S-unit
certificate as v114, now evaluating the ten prior witness
units together with −3 at these 81 places. The exact binary
evaluation matrix has rank11. The class space dimension is
12 and −19 vanishes everywhere, so the full kernel is
precisely span(−19). Consequently
    **epsilon_T=epsilon_W on G_F.**
See discriminator_sign.py, with the 81-place exact witness log.
The projective order and scalar together determine the
semisimplified residual characters of normalized rank-four T
and W; indeed the two residual graded constituents on
O/P and P/P² are multiplication by epsilon*r^(-2) and epsilon.
Conjugate choices of r simply interchange the eigenvalues.
This establishes equality of their mod3 semisimplifications
globally over F, not just at the sample primes.

## 2. Two honest arithmetic spin lifts with specified determinant

Over F, write the two projective factors of T as continuous
homomorphisms to B3^*/Q3^*. Label using v114 so that their C4
residues are those of A and A^c, respectively (a global swap
is allowed). The exact target C8 residues r0,r0^c in F9^*
are available from the v110 P3 torsion calculation.

For each g and either projective factor, choose any unit
representative u. By the cyclotomic spinor norm identity of
v114, its norm has square class [chi_3(g)] in Q3^*. Therefore
there are exactly two representatives with reduced norm
chi_3(g), differing by −1. Their residues have the prescribed
projective class and norm; exactly one has the desired actual
residue r0(g) (or r0^c(g)). Choose that one. Multiplicativity
of projective factor, norm, and residue plus uniqueness proves
that these define continuous homomorphisms
    R1,R2:G_F -> O^*,
    Nrd(R_i)=chi_3, R_i mod P=r0 or r0^c.
For continuity, take local continuous sections of the quotient
by Q3^*, choose the near-identity square root of the norm
ratio locally, then use the locally constant residue sign.
After scalar extension to a splitting field of B3 these
are ordinary rank-two 3-adic representations of determinant
chi_3. They are unramified outside S because all three
defining data (projective action, norm and residual character)
are trivial on such inertia groups.

The proper rank-four action H(x)=R1(g) x R2(g)^(-1) has
the same projective factors as T and differs by a scalar
quadratic character. But its discriminator scalar is
epsilon_W, which equals epsilon_T by §1. The sign −1 acts
nontrivially on P^(-1)/O in characteristic3. Hence that
quadratic discrepancy is identically trivial:
    **T|G_F = Hom_B(R2,R1) as normalized rank-four actions.**
This is an honest global local-at-3 arithmetic spin lift,
not merely a projective lift after unspecified finite
extension. The two lifts are exchanged by c up to isomorphism:
the improper action swaps the projective factors with a fixed
unit-conjugacy, and the determinant and specified residue signs
then identify the lifts by their uniqueness.

**The individual rank-two lifts are de Rham of Hodge–Tate
weights {0,1}.** Indeed T is de Rham of weights {−1,0,0,1}
using the convention giving cyclotomic weight1. After extending
coefficients to split B3, at each labelled local embedding
the two generalized Sen weight pairs each have sum1 from
the determinant. Let their differences be d1,d2. The four
tensor-difference weights are ±(d1+d2)/2 and ±(d1−d2)/2.
Equality with {−1,0,0,1} forces d1,d2∈{1,−1}, hence both
weight pairs are {0,1}. Their distinct Sen weights are
integral. Giovanni Di Matteo,
[On admissible tensor products in p-adic Hodge theory](https://arxiv.org/abs/1103.2231v4),
Lemma 2.3.1, applied to each labelled B_dR realization of
R1 and R2^vee, gives individual de Rham admissibility
from the integral weights and the de Rham tensor product.
No conjectural geometric comparison is used in this argument.

Thus we obtain two conjugate, rank-two, determinant-cyclotomic
arithmetic representations with specified residual C8 and
geometric Hodge type, associated to the explicit surface.
It does not itself provide an abelian variety over F, a full
compatible system of the two spin factors at every prime, or
the desired target identification. The sextic F is the S3
splitting field of the irreducible cubic defining F0 (its
discriminant squareclass is −19), totally imaginary but not
CM (complex conjugation is noncentral). CM-field automorphy
lifting cannot be applied here directly; descent to K is
another real problem.

On L (the common projective residual field), r0,r0^c are signs,
and chi_3 mod3=1. Divide each R_i by its residue sign and the
unique square root sqrt(chi_3) in 1+3Z3. This gives norm-one
lifts with unit residue1. Their reduced traces are ≡2 mod3;
thus unordered squared traces determine their signs uniquely
at each element, but labels are still unordered.

## 3. A controlled pro-3 reduction

On G_L, both T and W, multiplied by the common sign epsilon,
are unipotent mod3 with square-zero shift: for u=1+Pi a,
v=1+Pi b modulo P², their action on O/P² has the filtration
O/P with shift into P/P², given by
    x -> a x − b x³ in F9 (after identifying the shift).
As a,b range in F9 this map is an injective parametrization of
End_F3(F9), dimension4 (if a x=b x³ for every x then a=b=0).
Norm-one imposes no further restriction on this first layer
because a next-layer scalar can correct a principal-unit norm.
The subgroup of such unipotent shifts is elementary abelian,
rank at most4 for each rank-four representation, at most8
for the joint image. A single maximal elementary abelian
3-extension of L unramified outside S thus kills both mod3
actions of the common-sign-twisted representations.
This extension is defined here, not yet explicitly computed.

A useful check on the sign descent and a potential global
comparison: if T and W become isomorphic over some finite
extension of F0, strong potential absolute irreducibility of
the target (known v36 independent pair) and Schur's lemma give
a scalar character on G_F0. More explicitly, restrict to a
normal open subgroup on which the isomorphism holds; all
intertwiners there differ by scalars, and the two orthogonal
forms imply that the scalar character is quadratic.
It is unramified outside S, and exact equality at the 81
nonzero split-place traces forces it to lie in span(−19)
by §1's S-squareclass test. At the good F0-place (p,b)=(13,12),
inert in K, the exact comparison t=11 (v113) eliminates
chi_K. Therefore a potential equality would imply the
**exact global equality over F0**, not only equality up to twist.

## 4. An orientation-free uniform Lie interpolation criterion

Here is a theoretical alternative to needing oriented crystalline
star traces for labeling the two adjoints. It is a finite
comparison criterion, not a completed computation. The group
inputs are Lian Duan, [Faltings–Serre method on three dimensional
selfdual representations](https://arxiv.org/abs/1908.03321v4),
Thm 4.4/Remark 4.1 and Prop 5.3, and standard uniform pro-p
group/Lazard logarithm theory.

General setting: let the joint image of two n-dimensional
l-adic representations over a base K0 lie in 1+l M (l odd,
1+4 M for l=2). Choose an open uniform subgroup V of the
joint image, with logarithm lattice Lambda=log V of rank r.
For each g∈V, equality of the original characteristic polys
is equivalent to equality of those of the two matrix logs:
all eigenvalues are in the convergence disks and log and exp
are inverse there. This only needs the multiset of eigenvalues,
not semisimplicity of an individual Frobenius matrix. The
coefficient differences of the log characteristic polynomials
are polynomial functions on Lambda of total degree ≤n.

Choose a lattice basis Lambda≅Z_l^r. For every nonnegative
integer multi-index alpha with |alpha|≤n, test a point
congruent to alpha modulo l^m Lambda, m>v_l(n!).
Use the polynomial basis ∏ binomial(x_i,k_i) for |k|≤n.
At the exact integer grid, its evaluation matrix is triangular
with diagonal1, using total degree followed by lexicographic
order. The denominators of these binomials have l-valuation
≤v_l(n!), so replacing each grid point by an arbitrary point
congruent to it modulo l^m preserves the matrix mod l.
Consequently the evaluation matrix is invertible over Q_l,
and exact equality at all these points forces every log
coefficient polynomial to vanish throughout Lambda, hence
original characteristic polys to agree throughout V.
By Brauer–Nesbitt this proves potential semisimplified equality.
In the present strongly potentially irreducible target case
it gives an actual isomorphism after a finite extension.

For the joint T,W over the extension K0 in §3 killing mod3,
the Lie dimension is ≤12 (two SO4 Lie algebras).
Duan's rank estimate gives generator rank≤12, and the
powerful-subgroup theorem supplies a chain of at most four
elementary abelian 3 quotients ending in a powerful subgroup;
it is torsion-free, hence uniform. The log of a uniform
subgroup is an additive Z3-lattice, with V/V^9 identified
under log with Lambda/9Lambda at the level of cosets. For
n=4, m=2 suffices (v3(4!)=1), and the grid contains at most
binom(12+4,4)=1820 points. Thus if the actual log-residue
classes can be accessed, at most 1820 well-chosen equality
tests suffice for potential equality, without orientation labels.

For a computable but enormous universal alternative, take
six successive maximal elementary abelian 3 extensions of K0,
unramified outside S: four to descend into a uniform subgroup,
two more to land inside V^9. The groups exist as finite class
field extensions. Each elementary quotient in the subgroup
chain is killed by the corresponding universal extension,
so the final Galois subgroup maps into V^9; normality of V
is not required. Test a Frobenius for each conjugacy class
of the entire finite tower Galois group over K0. For any
desired grid coset in V/V^9 choose a preimage in G_K0.
A Frobenius for its conjugacy class in the finite quotient
can be conjugated to the same quotient element; its image
therefore lies in the desired grid coset. Characteristic
polys are conjugacy invariant. The interpolation theorem now
applies. Combined with the previous layer over L, this gives
a seven-layer elementary-3 sufficient test construction, whose
existence is rigorous. No actual seven-layer class-field list
or Frobenius covering set has been computed.

The logarithmic trick is related to Grenié/Duan's finite
comparison but uses polynomial interpolation rather than
requiring labels of individual rank-three adjoints. No claim
of worldwide novelty is made; it needs further comparison
with the literature. A Wolfram Language check of the degree-12
reflection subfield's class number returned unavailable, so
there is currently no concrete large class-field engine to
complete the universal construction.

## 5. Status

Exact global projective residual field, shared discriminator
scalar, mod3 semisimplification and honest de Rham quaternionic
spin lifts with weights {0,1} are proved. The orientation-free finite criterion is
proved as a reduction. The explicit construction of the
finite covering set, or a different geometric/arithmetic
way to show equality of the characteristic-zero
representations, is still necessary. No new Bianchi form is
claimed realized, and no general Eichler–Shimura theorem
is inferred from the examples.
