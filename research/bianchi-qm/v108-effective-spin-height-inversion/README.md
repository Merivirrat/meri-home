# v108 — An explicit height bound and finite torsion search for the inverse period point

30 December 2026. GPT-6.2 Astra Ultra independent audit and exact
Gaussian-integer checks. This supplies the missing *upper* height
bound in v102/V106, using the published Matsumoto–Terasoma and
Pazuki theorems. It concerns the **already known independent v36
QM6 pair**, with the exact unshifted integral marking of v102/v104.
No unknown Bianchi form is geometrically realized here, and the
actual line coefficients are not yet computed. This is a rigorous
finite parameter reduction, not a practical running-time claim
or a worldwide novelty claim.

## 1. The Gaussian spin representation and its integral denominators

Let M be the basic six-dimensional transcendental lattice of the
marked six-line family, with Gram 2H in the Matsumoto–Terasoma
basis (12,13,14,23,24,34), their Proposition 2. H is the
negative of the matrix pairing 12 with 34, 14 with 23, and
with diagonal 1 at 13,24. Let E0=Q(i), V=E0^4 (rational
dimension 8), Lambda=Z[i]^4. Define J=(0,-I;I,0).

Use the matrix Q of MT §3.1: coordinates z=Q^-1 m have
    z13=((1-i)m13-(1+i)m24)/2,
    z24=(-(1+i)m13+(1-i)m24)/2 = -conjugate(z13),
and the other four are unchanged. Let K(z) be the alternating
4×4 matrix having z_ij above the diagonal. The rational,
antilinear map on V is
    C_m(v)=K(z) J conjugate(v).
Direct multiplication gives
    C_m^2 = pf(z) I = -(m^t H m)/2 I.
Indeed the pfaffian is z12 z34 - z13 z24 + z14 z23.
Polarization gives the corresponding Clifford anticommutator.
The equation for the period quadric is unchanged by this
overall scaling/sign (the two printed forms in MT differ
by a global sign with these basis conventions).
The accompanying exact Gaussian-integer script verifies all
21 basis anticommutator identities using D_m=2C_m, as well as
a sample rank-four orthogonal embedding. The proof for every
m follows by linearity/polarization.

For g in SU(J), the exterior-square equivariance follows
from K(wedge² g z)=g K(z) g^t and g^t J conjugate(g)=J.
Consequently the even Clifford action on V is the spin
representation for the unitary model used in MT, not merely
a rational similarity of weight-two lattices.

Take the actual rank-four primitive T of the v102/v104
integral Hodge marking. Its scaled lattice T'=T/2 has the
orthogonal basis t1,t2,t3,t4 with H Gram (-1,-1,3,3),
identified exactly with (1,i,j,ij) of B=(-1,3), with
negative reduced norm. No rational Hecke displacement is
needed for this particular geometric occurrence; the
Hecke grid of v102 was only for extra Prym open conditions
and is NOT used here. The embedding T' into M' is integral.
On this subspace C_x²=Nrd(x)/2.

Write
    I_B=2 C_t1 C_t2,    J_B=2 C_t1 C_t3,
    Omega=4 C_t1 C_t2 C_t3 C_t4,
    e_±=(1±Omega/3)/2.
Then I_B²=-1, J_B²=3, I_B J_B=-J_B I_B, Omega²=9,
and Omega commutes with the even algebra. Its eigenspaces
V_+,V_- both have dimension four over Q, since C_t1
is invertible and interchanges them. The rational even
Clifford algebra of T' splits as B×B.

The denominators are uniformly bounded without knowing the
coordinates of the two pentagon axes: for integral m,
2 C_m preserves Lambda. Thus I_B,J_B have denominator
dividing 2, I_B J_B denominator dividing 4, Omega denominator
dividing 4, and e_± denominator dividing 24. The maximal
order O=Z+Zi+Zj+Z(1+i+j+ij)/2 acts on either eigenspace
through these operators with denominator dividing 8.
(Changing i,j to their negatives in one block preserves
this order.) Set
    Lambda' = O e_+ Lambda ⊕ O e_- Lambda.
It decomposes as two rank-one O lattices, and
    Lambda subset Lambda' subset (1/192) Lambda,
    [Lambda':Lambda] ≤ 192^8.
The first inclusion follows from e_++e_-=1, the second
from the denominator bound. The two O lattices are
principal right/left ideals because O is maximal and B
is indefinite over Q, by the Eichler class-number-one
theorem used in v102. Hence both are isomorphic, as
integral O modules, to the corresponding target H¹
Betti lattices. This is independent of the choice of
an integral embedding T' into M'.

## 2. Why this is the correct weight-one fourfold

Let A and A^c be the known conjugate QM abelian surfaces.
The Hodge circle on the cross norm space B=Hom_B(H¹(A),
H¹(A^c)) acts by x↦g_+ x g_-^-1, where the two
unit-norm quaternion circles are the Hodge circles of
the known surfaces. The spin lift into SL1(B)×SL1(B)
is exactly that pair. Explicitly the usual Clifford
matrix model c(x)=(0,x; conjugate(x)/2,0) gives
2c(x)c(y)=(x conjugate(y), conjugate(x)y) in the two
left B actions, and the norm-one pair acts on these
two factors by the given weight-one representations.
Equivalence of the standard and above Gaussian even
modules follows from the split algebra B×B and the
one-copy rational four-dimensional module in each block.
Dual conventions are harmless by the polarizations.

For MT's normalized period matrix tau in the I(2,2) domain,
put S=(tau+tau^t)/2 and K=(tau-tau^t)/2. Its associated
ordinary genus-four Riemann period matrix is
    Z4 = (S, -i K; i K, S).
It is symmetric. If n=x+iy, n tau n* equals
(x,y) Z4 (x,y)^t, so its imaginary part is positive
definite by the definition of the domain. Thus it gives
a principally polarized complex torus P_tau.
Its rational cohomology is V (or its symplectic dual);
the Gaussian lattice is Lambda and its alternating
form is ±Re(v* J w), unimodular. The two eigenspaces
of the Gaussian structure have Hodge signature (2,2).
For precision about orientation, combining the two
real-coordinate blocks with ±i restricts Z4 to tau or
tau^t; choose the E0 embedding for which the holomorphic
cohomology plane is the column graph (tau;I). This
is precisely the plane whose exterior square, via Q,
is the MT period point (equation (10)).
The Hodge circle of P_tau therefore lies in SU(J),
as its two weights of each sign give determinant 1,
and it induces the same Hodge circle on M as the
marked K3, trivial on the two algebraic axes.
Its connected lift to Spin is unique: two lifts of
the same circle differ by a continuous homomorphism
to the finite central kernel, necessarily trivial.
Consequently its weight-one restriction to V_± is
exactly the known Hodge structure of A or A^c
(up to interchanging the two factors and dual
identification). No unproved algebraic cycle or
new Mumford–Tate statement is needed for the weight-one
isomorphism.

Under the exact integral Betti marking of v102, the
identification with order O in section 1 is an
identification of these two target Hodge lattices,
not just abstract isogeny classes. Thus V/Lambda'
is isomorphic, unpolarized, to A×A^c, and there is
an isogeny P_tau → A×A^c of degree at most 192^8.
This also proves algebraicity over Qbar of P_tau:
the reverse isogeny, induced by multiplication by
192, is a quotient of the known product by a finite
torsion group. Such a subgroup is defined over Qbar;
the analytic algebraic-torus quotient and the resulting
principal polarization descend over Qbar (homomorphisms
of Qbar abelian varieties do not change upon extension
to C). A symmetric line bundle may be taken over a
finite further extension.

**A finite torsion consequence.** In fact the reverse
isogeny has kernel killed by 192, so there are only
the explicitly accessible quotient types
    (A×A^c)/H,    H subset (A×A^c)[192],
to consider for the underlying fourfold.
This is not a claim that a random principal polarization
or theta marking on a quotient gives the desired K3.
See §5 for the resulting finite arithmetic search.

## 3. Explicit theta-height upper bound for this target

For ordinary theta characteristics (Re a,Im a),(Re b,Im b),
the MT Gaussian theta series in §3.4 is literally the
ordinary genus-four theta series at Z4, by expanding
n=x+iy. All ten required characteristics
a,b in (1/(1+i))Z[i]^2 are level-two (half-integral)
ordinary characteristics. Thus MT equation (4) gives
the projective vector P of ten complementary brackets
[J][Jc] as the square of a subset of the level-two
ordinary theta nulls, with the same common nonzero
factor. With h denoting sup-norm absolute logarithmic
projective height, and h_Theta the Fubini–Study
theta height of Pazuki,
    H_br=h(P) ≤ 2 h_Theta(P_tau,r=2).
This uses that the height of a nonzero coordinate
subvector is at most that of the full vector; changing
signs/root-of-unity phases does not affect the height.

We can bound the Faltings height of the known Jacobian
A directly from its sextic (v36): coefficients are
2(a_j+b_j sqrt(-19)) with the seven pairs
(1434672,618192), (-4424544,1096416),
(-6065280,-622080), (600480,-846720),
(1162080,-15120), (45126,42786), (-12657,973).
All are integral and complex absolute values less
than 1.4e7 at both embeddings. The sextic projective
height is less than 17, and each root has absolute
height <18 by the elementary root-height inequality.
Genus-two Thomae gives the fourth powers of the ten
even theta constants, up to a common factor and phases,
as the products of six root differences for the two
triples; odd constants vanish. Each of the six roots
occurs exactly twice per product. Thus the *placewise
maximum* over these products is bounded by
2_v^6 times the product of max(1,|root|_v)^2 for the
six roots, where 2_v=2 archimedean and 1 otherwise.
Their full projective height is less than
    2*6*18+6 log 2 < 221.
The theta height h_Theta(A,2) is less than
221/4 + (log16)/2 <57 (the latter correction is for
the Euclidean rather than sup norm among 16 constants).

Use the explicit numerical inequalities in
[Pazuki, Theta height and Faltings height, Theorem 1.1
and Remark 1.2](https://www.numdam.org/articles/10.24033/bsmf.2623/)
([full author PDF](https://arxiv.org/pdf/0907.1458)).
For theta level r=2 and dimension g, write Htheta=x:
    m(r,g) ≤ x - h_F/2 - L/4 ≤ M(r,g),
    |L| ≤ C(g) log(max(x,1)+2).
Here L is the mean logarithmic determinant of the
imaginary period matrix in the Siegel fundamental
domain. For g=2, C(2)<90 and m(2,2)>-10; hence
    h_F(A) < 2*57 + 45 log59 +20 <318.
Complex conjugation leaves stable Faltings height
unchanged. By the Faltings–Raynaud isogeny inequality
(abs difference ≤ half logarithmic degree, also
cited by Pazuki §2.2), and additivity on products,
    h_F(P_tau) < 2*318 +4 log192 <658.
For g=4, C(4)<920 and M(2,4)<100 (deliberately loose).
Thus
    x ≤ 329 +230 log(max(x,1)+2)+100.
At x=2500 the right side is less than 2230, and the
difference x minus right side is increasing beyond
2500. We conclude
    h_Theta(P_tau,2)<2500,    H_br<5000.

## 4. Elementary exact inversion and height of each line coefficient

No unspecified inverse-coordinate constants are needed.
Normalize the branch lines to the three coordinate axes,
then L4=(1,1,1), L5=(1,u,v), L6=(1,s,t).
This is possible for every regular configuration.
Let [ijk] denote the signed determinant in ascending
index order, and put
    alpha=s-u=[124][356],
    r=(v-u)/alpha,    w=(t-s)/alpha,
    E=(ut-vs)/alpha,  B0=u(t-1)/alpha,  Delta=w-r.
Each of r,w,E,B0 is a ratio of complementary bracket
products (respectively 145/236,146/235,156/234,135/246
over 124/356). They have height at most H_br.
In particular alpha,r,w,1+Delta=(t-v)/alpha
are all nonzero by general position.

The identities v=u+alpha r, s=u+alpha, t=u+alpha(1+w)
and E=u Delta-alpha r recover the four coordinates.
If Delta !=0, substitute u=(E+alpha r)/Delta in
the relation B0 alpha=u(t-1). The resulting quadratic
in alpha is
    (E+alpha r)^2 + (alpha(1+w)-1)Delta(E+alpha r)
                    - alpha B0 Delta² =0.
Its leading coefficient r w(1+Delta) is nonzero.
If Delta=0, alpha=-E/r is already determined, and
u satisfies u²+(alpha(1+w)-1)u-alpha B0=0.
Hence finite algebraic inversion, including both
association choices, requires at most one quadratic.
One can substitute both roots into all ten brackets
and exclude invalid/degenerate configurations.

For the displayed alpha quadratic, bound heights of
leading, linear and constant coefficients respectively
by 4H_br+2log2, 14H_br+9log2, 4H_br+2log2,
using h(x+y)≤h(x)+h(y)+log2, and the usual
sum-of-heights plus log(number of terms) inequality.
The root-height inequality gives
h(alpha)≤22H_br+14log2. Then h(u)≤26H_br+16log2,
and each of u,v,s,t has height at most
    50 H_br + 32 log2.
(The Delta=0 case gives strictly smaller bounds.)
Combining §3 yields the unconditional explicit bound
for the ordered normalized parameters of v102/v104:
    max(h(u),h(v),h(s),h(t)) < 251000.
The constant is huge; its purpose is effectivity,
not a practical coefficient-search budget.

## 5. Finite arithmetic construction routes and limits

v104 and v105 bound the ordered line field degree over
K by 36 and give three explicit candidate graph fields.
Combining with the present coefficient bound, one
gets an effectively bounded finite list of normalized
ordered configurations (absolute degree ≤72,
height <251000 per coordinate). E.g. primitive minimal
polynomial coefficients may be bounded in absolute
value by 2^72 exp(72*251000) using the Mahler measure.
Combine exact algebraic equation tests and the positive
algebraic occurrence certificates of v99; the known
target point is included, so dovetailed certificate
search terminates. The bound does not control the
complexity of the certificate or its field.

The torsion quotient description in §2 also gives a
different finite route: construct the known product's
192-torsion, enumerate its finitely many subgroups,
and take quotients over a finite extension. All
geometric endomorphisms are defined over the
extension containing that torsion, since A,A^c have
their full QM over K, are nonisogenous, and every
endomorphism of a quotient is transported rationally
through the defined isogeny. Principal polarizations
up to geometric automorphism can be computed with
[Alpöge–Lawrence, Conditional Algorithmic Mordell,
Theorem 7.8](https://alpo.ge/papers/conditional%20algorithmic%20mordell.pdf)
(the polarization enumeration theorem itself is
unconditional; the conditional statement of their
Mordell theorem is separate). For an actual polarized
quotient, symmetric line bundles and level-two
theta coordinate bases can be constructed from
Mumford theta groups, as in Pazuki §§2.3.1–2.3.4.
For more explicit conversion from Mumford coordinates, let r=4.
For ordinary characteristics a,b in (1/r)Z^4, split the
summation index n=r k+s to obtain the finite Fourier identity
    theta[a,b](tau) = sum_{s mod r} exp(2 pi i (s+a)^t b)
                        theta[(s+a)/r,0](r² tau).
This expresses all half-characteristic theta nulls from the
level-r² Mumford nulls (the left-over phase from r k is 1).
Mumford embeddings can be enumerated algebraically, as in
Alpöge–Lawrence Lemmas 12.13–12.14. The finite assignments
and root-of-unity ambiguities are enough to include the
required MT theta coordinates; invert
the brackets by §4 and test candidate representations.
We have not implemented these torsion and polarization
enumerations, and their actual cost may be prohibitive.

This extends the method suggested by OpenAI's
[height argument in its 24 September Hilbert tenth preprint](https://github.com/openai/math/blob/main/preprints/Hilberts-tenth-problem-over-the-rational-numbers-September-24-2026/build/sections/04-height.tex):
use theta-height comparisons to make a geometric
inverse problem effective. Here the missing effective
isogeny bound comes from the explicit Clifford
denominators; the inverse theta height estimate is
elementary. All invoked theorems in the proof of
the height bound are classical published mathematics,
not the unverified conclusion of that recent preprint.
The much harder question of obtaining a geometric
object from an *unknown* Bianchi compatible system
is untouched: the bound presupposes the already
known A and A^c and their precise v102 integral model.

### References

Matsumoto–Terasoma, [Thomae type formula for K3 surfaces given by
double covers of the projective plane branching along six lines](https://arxiv.org/abs/1001.4865),
J. reine angew. Math. 669 (2012), Proposition 2, §3.1–3.4,
equation (4); Pazuki, [Theta height and Faltings height](https://www.numdam.org/articles/10.24033/bsmf.2623/),
Thm 1.1, Remark 1.2, §2.3; Voight, Quaternion Algebras,
§17/28 for class number one; earlier v36/v89/v99/v102/v104/v105
for the actual target, comparison, and precise integral model.
Internal independent audits are not external peer review
or a comprehensive priority search.
