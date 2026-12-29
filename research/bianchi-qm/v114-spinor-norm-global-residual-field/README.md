# v114 — Cyclotomic spinor norm, exact global residual half-spin field, and 56 further complete local factors

30 December 2026. Root calculation, independently checked by native
GPT-6.2 Astra Ultra. Follows v112's explicit six-line model over the
cubic F0=Q(b), b³+172b−516=0 and v113's determinant theorem. Set
K=Q(sqrt(−19)), F=KF0. This is **a global residual-field identification**
for the candidate and known v36 QM6 pair, not merely an assertion from
matching finite traces. The proof uses a fully replayable finite
S-squareclass certificate over the cubic F0, not over the degree-6 or
degree-24 fields. Equality of the full characteristic-zero
compatible systems remains open in this project.

## 1. Universal spinor-norm character

Use q(v)=(v,v)/2 on the Tate-normalized H², and write [c] for
a local square class. The spinor norm sn_l is a continuous
homomorphism O(H²(1)) -> Q_l^*/Q_l^{*2}. The ordered six-line
coefficient locus U and the discriminant D=product of twenty
triple minors are as in v113 (here D denotes the discriminant
function, not a particular lattice). Then
    sn_l(H²(1)) = [chi_l] * [−1]^{epsilon_D},
    epsilon_D(g)=0 or 1 according to the quadratic character of D.
This equality is on the arithmetic etale fundamental group of U.

Proof: each triple-concurrency meridian, computed explicitly in
v113, reflects a vanishing class of square −2, hence its spinor
norm is [−1]. The Kummer classification of quadratic characters
of U (coordinate ring a localized UFD) applied to each component
of the elementary abelian square-class group shows that the ratio
of the spinor norm and [−1]^{epsilon_D} comes from G_Q.
Calibrate at the six rational tangents of a conic, the exact
Kummer Jacobian model used in v113. The exceptional classes are
rational, and normalized ∧²H¹(J)(1) gives the SO6 action. For
a symplectic similitude g of multiplier m=chi_l or its inverse,
m^(-1)∧²g lifts to Spin6=SL4 over Q_l(sqrt(m)) by scaling g by
sqrt(m^(-1)), since det(g)=m². The central lift cocycle is the
class [m]=[chi_l]; a scale of the quadratic form does not change
the spinor norm on SO. This determines the arithmetic character.

In the candidate, D has squareclass −19 (v113). Over the ordered
splitting field composed with K, the 16 basic divisor classes
are fixed, as are the two additional split-conic axes for the
untwisted model. Restrict over F; the ordered extension has group
A4 and has no nontrivial elementary abelian 2 quotient, so the
spinor-norm identity descends:
    sn_l(T_X(1)) = [chi_l] over F, for every l.
The −43 twist does not change this identity: the rank-four
transcendental lattice has square discriminant; sn_l(−I)=1.
Equivalently, the two additional axes both change sign under the
quadratic twist, and their q-norm product is (−3)², a square.
The rank-18 divisor determinant remains +1, as used in v113.
All first-trace formulas in v112/v113 count the untwisted model
with its fixed axes and then twist the transcendental trace.

This use of spinor norms is classical. It is complementary to
cyclotomic spinor-norm descent in the recent quantitative
Shafarevich preprint, *Effective and Quantitative Shafarevich
Bounds for K3, Enriques, Hyperkähler, and Two-Quadric Varieties*,
[Hexagon 2612.01120, Lemma 5.2](https://hexagonmath.org/2612.01120v1).
We are not invoking that preprint's effective-height hypotheses
or claiming priority for the general spinor-norm mechanism.

## 2. Whole Euler factors from a single trace

At a good F-place of norm q, write the weight-two local quartic
as T⁴−t T³+e2 T²−q² t T+q⁴. Rational Clifford discriminant is
square; the two rank-three adjoint components are defined over
each Q_l by the two half-spin sides. Write
    x=q(1+tr Adj_1), y=q(1+tr Adj_2).
They satisfy x+y=(e2+2q²)/q, xy=t², 0≤x,y≤4q by purity and
the eigenvalues of SO4. The roots are rational: the discriminant
of this quadratic is a square in every Q_l for l not the residue
characteristic, and a nonsquare rational number cannot have this
property. At the residue prime the Newton-over-Hodge inequality
for Hodge numbers (1,2,1) gives q|e2; hence x,y are integer roots.
Use either
    det(1+g)=(x+y+2t)/q, det(1−g)=(x+y−2t)/q
on normalized T, with g=Frob. If t≠0, write x=d u²,y=d v² for a
positive squarefree integer d. At least one determinant is
nonzero. The spinor norm formula for det(1+g) nonzero
(sn(g)=[det((1+g)/2)]), or the same formula for −g when needed
(sn(−I)=1), gives [d/q]=[q] in each Q_l, l not residue
characteristic. Thus d=1. If t=0 then one x or y is zero;
if the other is nonzero the same det(1+g) argument makes it a
square, and if both vanish the statement is trivial.

Consequently the two adjoint parameters really are integer
squares, not just compatible complex eigenvalues:
    t=a1*a2,    |a_i|≤2 sqrt(q),    e2=q(a1²+a2²)−2q²,
for some signed integers a1,a2. These are NOT independently
constructed weight-one representations; the statement is a
local restriction on all candidate Euler factors.

Apply to the 99 split-K degree-one places already counted in
v112. A Hasse-bounded factorization of the nonzero |t| is unique
at 60 places (20 rational primes); all have the target e2.
Four of those were already checked directly in v112. Therefore
**56 additional distinct complete local factors** are now
certified without extension-field point counts. Together with
v112's 18 directly counted factors and v113's 82 inert-K
factors, this gives 156 distinct complete degree-one comparisons.
The histogram of unordered admissible pairs is 60,18,12,9 for
1,2,3,4 possibilities. See unique_factors.py and log.

## 3. Residual half-spin quartic, and descent of the discrepancy

The integral T-lattice at 3 is the maximal order O in the
ramified quaternion algebra B=(-1,3), with bilinear form −2Nrd
in the lattice convention of v102. Write P for its radical;
O/P=F9. The discriminant group is P^(-1)/O, of order9. The
3-primary divisor discriminant is generated by the two
orthogonal −6 conic axes (the basic rank16 part is 2-primary).
Primitive gluing in unimodular K3 cohomology gives scalar action
on the T discriminant group (trivial for the untwisted model,
the same sign on both axes for the twist).

A proper isometry is x -> u x v^(-1), with equal reduced norms.
Scale both by a common Q3 scalar. Odd norm valuation would
induce the nontrivial F9/F3 semilinear involution on P^(-1)/O,
incompatible with scalar action there. Thus representatives can
be chosen in O^*. Write r_u,r_v in F9^*. On P^(-1)/O, the action
has multiplier r_u³/r_v; since it is scalar epsilon in {±1},
    r_v = epsilon r_u³.
The projective residual characters are therefore mutually inverse
in F9^*/F3^* = C4. Write psi for either, the other is psi^(-1).
Its square is the residue norm character nrd(u) mod3; by §1
this equals cyclotomic mod3. On O/P the multiplier is
epsilon*r_u^(-2); on P/P² it is epsilon. Hence the trace of
normalized T mod3 equals
    epsilon*(Tr_F9/F3(r_u^(-2))+2).
When q≡1 mod3, psi has order1 or2, distinguished exactly by
whether this trace is nonzero or zero. The scalar twist sign
does not affect that distinction.

There is also a descent relation under c ∈ G_F0 outside G_F:
determinant is −1 (v113), so c is a proper isometry composed
with quaternion conjugation J. On P^(-1)/O, J is scalar −1:
for a pure uniformizer Pi, and a in the unramified quadratic
subfield, bar(Pi^(-1) a)=−Pi^(-1) a. Thus the proper part again
has unit representatives, and conjugation by c swaps the two
projective factors (inner conjugacy by a residue unit has no
effect in commutative F9^*). Consequently psi^c=psi^(-1).

For the known v36 QM pair, the explicit nonzero P3 torsion
calculation in v110 yields the projective residual C4 extension
    L3=K(z), z⁴−30z²−3=0.
It has the same norm-square cyclotomic mod3, and conjugation
inverts its cyclic character (with s²=−3, choose z²=15+2ws,
w²=−19; sigma(z)=s/z, sigma(s)=−s; complex conjugation
inverts sigma). Its discriminant is supported at 2,3,19.
Let psi0 be one choice of generator character for this target
over F. Then eta=psi/psi0 has order at most2, is invariant
under c, and descends to a quadratic character over F0:
embed F0 in R using its real embedding and take actual complex
conjugation fixing F0; it has order2. Extend eta with value +1
there (the alternative differs by chi_K). It is unramified
outside S={places above 2,3,5,7,19,43}, since both source and
target are unramified there and K/F0 is too.

Thus **only quadratic S-squareclasses of the cubic F0** need be
checked, not quartic ray characters over a sextic field.

## 4. Exact finite S-squareclass certificate

Put d=(b²+8b+12)/14. (1,b,d) is an integral basis, with trace
discriminant −140524=−2²·19·43². Multiplication matrices verify
closure. The polynomial of d is d³+22d²+104d−558, Eisenstein at
2; shifting d by 7 gives x³+43x²+559x+1591, Eisenstein at43.
Both local rings are maximal, and 19's discriminant exponent is
one, so the order is globally maximal. Signature (1,1), Minkowski
bound (6/27)*(4/pi)*sqrt(140524)<107.

For each rational p≤106 or in S, choose an integral power
generator of index prime to p (the code explicitly checks the
basis determinant) and factor its polynomial mod p. Retain all
prime ideals of norm≤106 and all above S: 29 columns total,
10 in S. They generate the class group by Minkowski. For each
principal relation the norm and exact residue tests show
which prime ideals divide. The script either has just one
prime over p dividing, in which case its valuation is
v_p(Norm)/f, or the sum of the residue degrees of the dividing
primes equals v_p(Norm), in which case each has exponent one;
otherwise it discards the relation. This avoids guesses about
ambiguous valuations. The 10 S columns plus 19 exact principal
relations give full F2-rank 29. Hence Cl(O_S)/2=0, and since
the class group is finite, Cl(O_S)[2]=0.

The kernel of valuations mod2 outside S is therefore precisely
O_S^*/O_S^{*2}, of dimension |S|+(r1+r2−1)+1=12.
For evaluation, take the 42 exact v112 degree-one places with
p split in K and p≡1 mod3. At all these places, the source and
target residual orders agree by §3 and the exact trace counts.
Independently, the target quartic factors as (2,2) at 18 and
(1,1,1,1) at 24 places, exactly the order-2/order-1 distinction
from the target trace. Thus eta has evaluation +1 everywhere
on this test list.

Ten explicit S-units give independent F2 evaluation vectors:
    −1, 2, 5, 7, 43, b−d, b, b+2d, 3b−d, 1−b.
Their signed norms are
    −1, 8, 125, 343, 79507, −42, 516, 11172, 7182, −343.
All are supported on S, and the exact residue evaluation
matrix has rank10. Since −19 and −3 are independent rational
squareclasses in the odd-degree cubic, and vanish at every
test because K and Q(sqrt(−3)) split there, the entire kernel
is exactly their span. Therefore eta on G_F is trivial or
chi_(−3). Since psi0²=chi_(−3) over F,
    psi = psi0 or psi0^(-1).
In particular the candidate and target have the SAME global
projective residual C4 kernel over F, the field F(z).

The replay script sunit_basis.py, full output and
sunit_certificate.json contain every generating relation and
evaluation witness. The independent.py script separately replays each
relation with Hensel valuations and independently obtains the same ranks.
No class group software or unproved
GRH bound is used; the Minkowski bound is unconditional.

## 5. Boundary

This is a genuine global mod-P3 projective residual statement,
plus the spinor norm and additional complete local factors;
it is not yet a global equality of the l-adic transcendental
representation and Asai system. Over the now explicitly common
quartic field F(z), all four rank-three adjoint systems are
congruent to trivial mod3 on their trace-zero quaternion-order
lattices in semisimplification. A rigorous finite comparison
still requires either coherently labeled adjoint factors
(or a larger unlabeled comparison) and actual finite
Frobenius coverage. Do not claim the characteristic-zero
identification, a new independent Bianchi eigensystem, or
generalized Eichler–Shimura.
