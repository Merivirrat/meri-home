# v133 — Explicit arithmetic K3 realization of the known genuine QM6 Bianchi Asai system: final comparison and independent review

30 December 2026. The global comparison proposed in v121 has now
passed a separate adversarial GPT-6.3 Astra Ultra review, including
replay of the exact class-field and finite-field certificates.
The complete review is archived in independent-gpt63-review.md.
We incorporate its two additional lemmas and the stronger v123
even-layer test below.

**Status:** the comparison theorem for this specific previously
certified QM6 system is supported by a complete mathematical
argument and two independent AI-level reviews. This is not an
external human peer review, a new rational Bianchi eigensystem,
a proof of the generalized Eichler–Shimura conjecture, or a claim
of worldwide priority. The geometry, compatible systems and
target modularity use the previously established project inputs;
the independent review did not reprove the entire v36 modularity
certificate from scratch.

## 1. Exact statement and model

Set K=Q(sqrt(−19)), F0=Q(b) with b³+172b−516=0, and F=KF0.
Use the known genuine, non-CM, full-QM6 abelian surface of
[v36](https://github.com/Merivirrat/meri-home/tree/5c36423a8c2ee909525275af9a8556c8de43c021/research/bianchi-qm/v36-genuine-D19-QM6-inverse),
corresponding to the rational weight-two Bianchi form
2.0.19.1-1849.1-a (conjugate 1849.3-a). Write ρ_l for its
rank-two Morita system, in the covariant Tate-module convention.

Let E0=F0(α), α³+α²−14α+8=0. Define
```
σ(α) = 4−3α/2−α²/2,
r = (2α²b²−21α²b+10αb²−57αb−16b²+12b+774)/2150,
γ = −3+4α+α²,
β = (5/4)(1−r)/γ.
X = U+α V+α² W, Y=σ(X), Z=σ²(X).
```
The double-plane equation over F0 is
```
y² = −43 N_{E0/F0}((Y−β Z)²−r β² Z²).
```
The norm sextic and the exact coordinate orientation are those
of [v112](https://github.com/Merivirrat/meri-home/tree/cf1892ba3a3aaed3cbf5dd4543778ab535f4139c/research/bianchi-qm/v112-explicit-global-six-line-model).
Let X0 denote its minimal smooth resolution.

**Theorem.** X0 has geometric Picard number exactly 18. With
the orientation and arithmetic Frobenius conventions of v121,
for every prime l there is an isomorphism of normalized compatible
systems over F0:
```
H²_tr(X0_Qbar,Q_l)(1) ⊗ Qbar_l
   ≅ (Asai^+_{K/Q} ρ_l)|G_F0 ⊗ χ_l^(-1).
```
In particular this is an explicit characteristic-zero projective
equation over the cubic field F0 realizing the specific known
genuine QM6 Asai system, not merely up to a finite extension or
at finitely many local factors.

## 2. Geometric input without circularity

The v112 splitting-field equations construct two splitting conics
on the regular six-line double plane, each anti-invariant axis of
square −6. The independent review checked both conic equations
for the actual normalized chart, their squareclasses in the
exact degree-36 tower, and the opposite relative signs at the
two off-branch intersections. The axes are perpendicular.

The following elementary lemma removes any dependence of their
Galois action on first knowing the full Picard rank. Let M be
the integral orthogonal complement of the sixteen basic divisor
classes (hyperplane and fifteen exceptional curves). If two
algebraic classes E,E' in M have square −6 and the same reduction
modulo 2M, then E'=±E. Otherwise (E±E')/2 are nonzero integral
algebraic classes orthogonal to a positive hyperplane class.
Their negative even squares sum to −6, so one has square −2.
K3 Riemann–Roch gives an effective representative after possibly
changing sign. Orthogonality to the hyperplane class forces its
support into the fifteen exceptional curves contracted by the
degree-two map; orthogonality to those curves contradicts their
negative-definite intersection form.

Hence the two discriminant axes fixed by the star-code classes
in v89 are fixed up to sign even before the Picard upper bound.
The exact square witnesses and the A4 splitting action (with no
quadratic quotient) fix the signs for the untwisted model; twisting
by −43 multiplies both by its quadratic character.

At p=61,b=6, the independently recomputed rank-four remainder
has t²=2025 and e2=6832. Dividing the eigenvalues by 61, the
reciprocal-pair sums satisfy a quadratic with discriminant
4465/61² and trace ±45/61. They are conjugate and their trace
is nonintegral; neither can be an algebraic integer. In particular
no normalized eigenvalue is a root of unity. The eighteen displayed
classes and injective good-reduction specialization therefore give
geometric Picard number 18. This argument only uses the necessary
root-of-unity condition for divisor classes.

The saturated lattice, arithmetic determinant and spinor norm
calculations in v89, v92, v113, v114 and v115 apply. At 3 the
actual scaled transcendental lattice is a maximal quaternion
order O in D=(-1,3)_Q3, with radical P and residue F9; the
discriminant module is P^(-1)/O. Over F the proper action on
the quaternion norm admits unit projective half-spins; their
projective residue is a common cyclic C4 quotient, with kernel
L=F(z), z⁴−30z²−3=0. The exact spinor norm equals [χ3].
The v115 comparison of the discriminator scalar and specified
actual C8 residue characters gives honest continuous R1,R2
in O^× with reduced norms χ3 and normalized tensor action
x ↦ R1(g)x R2(g)^(-1). The v117 local analysis shows that,
over F, these factors and the target factors are unramified
outside primes over 2,3,43. For the final quadratic twist over
F0 retain the larger safe set used in v115, not the smaller set.

## 3. Inert-square trace lemma

One can bypass any need for a prior *geometric* descent of the
two 3-adic spin lifts. Every improper orthogonal action on the
quaternion norm has the form g(x)=u bar(x) v^(-1) with
Nrd(u)=Nrd(v)=m. Then
```
g²(x)=(uv)x(vu)^(-1)
Tr_4(g)=−Trd(uv)/m.
```
For the trace identity conjugate the linear action by left
multiplication by u, obtaining x ↦ bar(x) bar(u) v^(-1).
The trace of x ↦ bar(x)a on the four-dimensional quaternion
space is −Trd(a) (verify on the scalar and three pure basis
vectors); here a=m(vu)^(-1), and Trd(a)=Trd(uv)/m.

Consequently at an inert, degree-one F0 prime of norm p the
two actual spin traces at squared Frobenius are ± the
unnormalized rank-four trace t. Their reduced norm is p².
On G_L, dividing each by p and choosing residue 1 determines
the sign uniquely by the condition trace≡2 mod3.
Thus the v113 exact inert traces and the known target pair
provide precisely the signed norm-one squared-Frobenius traces
needed for v119 and v121. This remains valid under factor
exchange, fixed conjugation and a quadratic sign twist.
No geometric realization of the individual spin factors
is needed to make this computation or finish the comparison.

## 4. Finite certificates and initial congruence

The exact v119 and v121 arithmetic verify the following:

* The relevant odd C4-isotypic elementary abelian quotient V
  has dimension 12 over F3 and reflection-fixed V^+ of
  dimension 6, with V=F9⊗V^+. Its dimension follows from the
  S-class-group anti-vanishing, not just from finding six
  Kummer witnesses. The independent review verified the
  S-class group computations, Herbrand quotient, relative
  norm obstruction, ambiguous class sequence and Kummer
  pairing. The exact 34 inert-square rows span all homogeneous
  quadratics in six variables (rank 21), and the pulled-back
  norm form has rank 2.
* The even discrepancy space H=Hom(G_{F,S},F3) has dimension
  7, verified by the separate τ-anti Kummer class-group
  and S-unit computations. E1 consists of the twelve split
  embeddings at p=101 and137, rank 7 on H. The independent
  reviewer recovered independent rows numbered 0,1,2,3,4,6,7.

At the projective residue kernel, norm-one lifts u of residue
1 have Trd(u)≡2+3 N(f) mod9 when u=1+Π f modP², Π²=3.
The 34 inert-square exact traces and rank21 force equality
of the pullbacks of the anisotropic F9/F3 norm forms of
source and target first radicals. Rank2 gives surjectivity
on V^+. By polarization and anisotropy the first radicals
agree up to a norm-one scalar or conjugation of F9 followed
by such a scalar. On the full V use F9 linearity, with c
acting semilinearly on V, so the latter orientation is
achieved by swapping the target factor and conjugation by Π.
The scalar is achieved by finite-field Hilbert 90. The
remaining cocycle on C4 is a coboundary, since 4 is prime
to3. This yields a global projective congruence modulo P²
on G_F. The residual C8 representatives can be matched by
a quadratic sign twist, which does not affect squared-trace
comparisons.

## 5. All-depth comparison (E1 for every even depth)

Write the normalized relative error h=A^(-1)R at each level,
with its representative in 1+P^n having norm1. Because 3
is odd, this norm-one representative is unique with residue1.
The graded discrepancy is an additive cocycle; the residual
action is trivial on even trace-zero lines and the order-four
norm-one action on odd F9 planes.

For n=2k, k≥1, write h=1+3^k B mod P^(2k+1), Tr(B)=0.
The discrepancy is in H, the seven-dimensional additive
character space. In a split residue-order-four test the
trace difference modulo 3^(k+1) is
3^k Tr_{F9/F3}(r B). Noncentral r gives injectivity on the
trace-zero line, and its trace is nonzero. Crucially, v123
directly counts both prime-field and quadratic-field factors
at the E1 test places. The two target trace squares are
equal exactly (121,121 at p101; 256,256 at p137), and
the source unordered pairs are identical. The sign fixed
by the nonzero residue determines the matching individual
traces at every depth. Thus all twelve rows annihilate the
discrepancy, and the rank7 test kills it. This works for
every k; E2 is unnecessary.

For n=2k+1, k≥1, on G_L write u−1=Π f modP²,
h−1=3^k Π δ modP^(2k+2), with f,δ F9-linear on V.
Since Nrd(h)=1, Trd(h−1)=−Nrd(h−1) is divisible
by 3^(2k+1), hence by 3^(k+2) including k=1.
The higher cross products are in P^(2k+3), of trace
divisible by 3^(k+2). The leading trace change is therefore
```
Trd(uh)−Trd(u) ≡ 3^(k+1) Tr_{9/3}(bar(f)δ) mod 3^(k+2).
```
The inert-square exact traces and rank21 force this homogeneous
quadratic expression on V^+ to vanish identically.
Polarize with a vector in ker f: δ kills ker f because
f is onto the nondegenerate norm plane. Hence δ=D f, with D
skew for the norm pairing. In dimension2 over F3 the skew
endomorphisms are exactly multiplication by a tracezero scalar
C0. F9-linearity extends δ=C0f to all V.
Conjugating by 1+3^k C, with bar(C)−C=−C0 in F9
and C lifted in the unramified quadratic order, kills this
error on G_L. Its commutator preserves all prior levels since
it commutes with Teichmüller representatives. A remaining
cocycle factors through C4 and vanishes up to conjugation
by 1+P^n (H¹(C4,F9)=0).

This induction improves all levels; the successive conjugators
have depths tending to infinity, hence converge in the
complete maximal order. One source projective halfspin is
globally conjugate to its target, up to exchange. The actual
norm-χ3 representations differ by at most quadratic signs;
the other factor is obtained via conjugation c. Thus the
rank-four systems match potentially.

## 6. Global quadratic twist and every l

The v36 genuine non-CM target has strongly potentially absolutely
irreducible normalized Asai system: the two conjugate QM factors
are geometrically non-isogenous and have non-CM large connected
monodromy. The independent review also rechecked at p199 the
two half-traces −10,4 and the distinct ordinary quadratic fields.
By Schur's lemma on a normal finite extension the rank-four
systems differ globally over F0 by a scalar character, and their
orthogonal pairings force it to be quadratic.
Using the original safe S-squareclass dimension and the
81 nonzero split tests (rank11), v115 kills every possible
quadratic character except 1 or χ_K. The exact nonzero inert
trace 11 at p13,b=12 excludes χ_K. This proves exact equality
over F0 at 3. Compatibility then gives equality of Frobenius
polynomials at every l; Chebotarev and Brauer–Nesbitt give
isomorphic semisimplifications, and the absolute irreducibility
of the target forces the source itself to be irreducible.

Consequently the theorem of Section 1 follows. The algebraic
KS input of v116 (Floccari Theorem 5.11/Remark 3.4) remains
available for geometric half-spin correspondence as a separate
further corollary; the new inert trace lemma removes dependence
on v116 in the comparison theorem itself. We do not present
the stronger Chow-motive isomorphism statement as separately
audited here.

## 7. Exact review boundary

The independent review re-executed the 28/26 exact norm checks,
the 4+3 / 6 Kummer witnesses, the three-rank even and odd
relative norm tests, all 90 even and 34 odd trace rows, the
v114 class-generator and residual squareclass certificates,
v115 scalar rank11, v117 local models, v110 torsion identities,
v112 field, signs and sextic regularity computations. It
independently recounted 99 split and 82 inert first traces,
the quadratic-extension E1 counts, and the p61 control.
All passed. See independent-gpt63-review.md for the full
review and exact matrices. This differentiates the result
from an empirical finite matching: the same finite sets
certify all depths of a ramified quaternion filtration.

The project has now established a verified arithmetic bridge
from this already known genuine Bianchi/QM6 target to a concrete
K3 equation and a reusable conditional finite comparison
method. Finding a suitable K3 for every rational Bianchi
form, or making the inverse search effective without
an already realized motive, is still open.
