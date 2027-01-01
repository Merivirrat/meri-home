# A low-degree source-field trace model of the two level-7 Klein quartic twists

We construct the two oriented full-level modular twists X_r(7) from
a prescribed full PGL2(F7) projective residual representation and its
cyclotomic determinant, by an explicit **trace-fourth-power** form on
two three-dimensional subspaces of a degree-42 field. The control
performs the entire construction without constructing the degree-336
projective splitting field or degree-2016 linear division field, and
its inverse stage does not use a reference elliptic equation.

The classical Klein quartic and its modular identification are due
to Klein and the detailed model in [Elkies, The Klein quartic in
number theory, §§1,4](https://uat-library.msri.org/books/Book35/files/elkies.pdf).
Explicit constructions of twists and rational-point calculations
already exist in [Poonen--Schaefer--Stoll, Twists of X(7) and primitive
solutions to x²+y³=z⁷, Duke Math. J. 137 (2007)](https://arxiv.org/abs/math/0508174),
and more recent algorithms include [Explicit 7-torsion in the
Tate--Shafarevich groups of genus 2 Jacobians](https://arxiv.org/abs/2405.11693).
No priority claim is made for constructing the modular twist itself
or for the Weil representation. The contribution here is the
concrete signed-axis trace form and the exact low-degree source-field
computation via a finite projective marking, with no splitting-field
descent matrix to reconstruct.

This is a global equation for the finite-level inverse problem, **not
a proof that either quartic has a K-point for a general input**.
The mathematical control below is over Q; its degree-eight source
field is supplied (generated offline from a known elliptic curve).
A general finite Hecke-only field-enumeration theorem is explained
in §5, but the full Hecke-only enumeration of that particular P8
is not implemented here.

## 1. Signed involution-axis representation and trace projectors

Let G=PGL2(F7), N=PSL2(F7). Fix an involution s in N, for instance
the projective matrix [[0,-1],[1,0]]. There are 21 such involutions.
Its centralizer H in G has order sixteen, the normalizer of a
nonsplit torus C8. Choose a generator R of that torus. The
character chi0 of H, equal to +1 on C8 and -1 on its other
coset, gives the 21-dimensional signed-permutation representation
```
W=Ind_H^G chi0.
```
Its underlying signed labels can be obtained by conjugating R:
for some representatives of G/H choose R_i=g_i R g_i^-1.
Every conjugate of R is exactly one of the R_i or R_i^-1,
giving 42 labels; elements of H outside C8 invert R. Equivalently
these are the 42 non-rational lines P¹(F49)\P¹(F7), where
conjugation over F49 swaps each pair. The full quotient
G/ker(chi0)=G/C8 has degree 42. Replacing chi0 by its other
extension differing by determinant sign only changes this signed
model by a scalar sign on G, hence does not change either
projective quartic.

Write q=sqrt(-7). The two irreducible complex degree-three
characters chi± of N have values on the classes of orders
1,2,3,4,7a,7b:
```
chi+ = (3,-1,0,1,(-1+q)/2,(-1-q)/2),   chi- = conjugate chi+.
```
These and the fact that they are the only degree-three
characters can be found in Elkies §1.1 (or the ATLAS character
table). The class 7a is the class of the upper translation
[[1,1],[0,1]], and inversion exchanges the two 7-classes.

Let P+ and P- be the usual central character projectors onto
these constituents of W restricted to N. Put
```
P=P++P-,          T=q(P+−P-).
```
These are rational matrices: the character sum is integral
and q times the character difference is integral, since the
difference is nonzero only on the two 7-classes. Explicitly
each projector is 3/168 times the sum of character values at
g^-1 times W(g). Exact finite group calculations in group.py
verify
```
P²=P, rank P=6,   PT=TP=T,  T²=−7P,
W(g)P W(g)^-1=P,  W(g)T W(g)^-1=Legendre(det g) T,
56P and 56T are integral.
```
The checks use every one of the 336 projective matrices,
and evaluate the two degree-three characters on all 168
elements of N. Each occurs exactly once. The two eigenspaces
of T/q on the image of P are precisely the two canonical
three-dimensional modules (multiplicity one).

## 2. The actual trace quartic and arithmetic identification

Let K be a number field with prescribed cyclotomic-determinant
r and full projective G image. On G_K the character of
sqrt(-7) is the quadratic character of det r. Let F/K be the
degree-42 field cut out by the stabilizer C8 of an oriented
label. Its nontrivial K-automorphism iota corresponding to
inversion of R has fixed subfield of degree 21. The signed
space descends to
```
W_K = { f in F : iota(f)=-f }.
```
Over the splitting field, its 21 signed coordinate values
are f at a choice of one oriented label per inverse pair.
The rational operator P is invariant under arithmetic
descent, and T/q is too: T transforms by determinant sign
and the same sign acts on q. Thus both intersections
U±=ker(T/q ∓1) in the image of P descend to dimension-three
K-spaces. For an element f of either space, the explicit
quartic equation is simply
```
C±:  Tr_(F/K)(f^4)/2=0.
```
Over a splitting field this is the sum of the fourth powers
of all 21 signed coordinate functions. The equation is
projectively well defined independently of their signs.

The group.py certificate verifies that the restriction of this
quartic to a canonical eigenspace is nonzero. The degree-four
invariant space there has dimension one, verified by exact
averaging of the Sym^4 character (using its symmetric-power
recurrence). An explicit eigenbasis gives a smooth quartic:
all three affine gradient Groebner charts are the unit ideal.
The second quartic is its coefficient conjugate. Equivalently
the classical Klein quartic is the unique invariant quartic
line in each of these canonical modules.

The **arithmetic** identification is as follows. Geometrically
the full-level curve X(7) is the Klein quartic, with deck group
N of order 168. Its automorphism group is exactly N (the
Hurwitz bound for genus three). On its canonical projective
plane the action is one of the two three-dimensional
canonical representations (duality can interchange the
signs). The two orientations of a prescribed residual module
correspond to the two labeled actions interchanged by the
outer automorphism of N. Thus there are geometric equivariant
isomorphisms from our two quartics to the two paired twists.
The Galois conjugation on deck labels, on the modular twist,
is conjugation by projective r(g), by the moduli definition
of a level identification. It is exactly the same on the
signed-axis descent spaces above. Hence each Galois conjugate
of an equivariant isomorphism is again equivariant with that
same labeled action. Its uniqueness follows since the
centralizer of N inside Aut(X(7))=N is trivial. The isomorphism
therefore descends to K. The sign of q fixes an ordering of
the two orientations; without that choice the unordered
pair is intrinsically determined. In particular this argument
identifies the K-forms, not only their geometric isomorphism
class.

A noncuspidal K-point on the corresponding quartic is a point
of the prescribed oriented level-7 modular twist. One can
recover its j-invariant by the usual ternary Klein invariants
and then correct the scalar quadratic character of a standard
j-model by signed source mod-7 traces. The actual global
point problem on these genus-three curves remains separate.

## 3. Exact P8-only control: the 28-block design selects the projective marking

The offline degree-eight field input is the rational-line
permutation field of E:y²=x³−x+1. To verify the control's
full projective image, its p=79 trace -6 gives a nontrivial
unipotent projective order 7 by the discriminant valuation
one at 7; its p=5 trace -2, normalized square 5 and
nonsquare determinant, gives projective order 8
(the ratio eigenvalues is primitive eighth order in F49).
A subgroup of PGL2(F7) having both orders has order divisible
by 56. An index-6 or index-3 subgroup is impossible by
the coset action: a faithful map into S6/S3 is excluded by
the factor 7 in the group order, and the only nontrivial
proper normal quotient is C2, which cannot act transitively
on 6 or 3 cosets. The index-two PSL subgroup has no order
eight element. Hence the image is full.

The offline line-field.gp computes the degree-24 x-division
polynomial scaled by 7 and the line generator
```
beta_L = 7 (x(P)+x(2P)+x(3P))
```
at any nonzero P in that line. Its degree-24 characteristic
polynomial is the cube of the irreducible integral degree-8
polynomial
```
P8=x^8−4116x^6+518616x^5−4537890x^4+152473104x^3
    −2566159988x²+4802902776x−3268642167.
```
**The inverse stage starts here**, with only this P8 field
and the knowledge that its group is projective PGL2(F7).
It does not read the elliptic equation or x-division data.

Label the eight rational lines by P¹(F7). PGL2(F7) acts sharply
3-transitively. It has two orbits on the unordered four-subsets
of these eight points, of sizes 28 and 42. The orbit B of
{1,2,4,8} in the supplied numbering has size 28. The
independent block-audit.py enumerates all 40320 permutations
of the eight letters: the stabilizer of that block design
is exactly PGL2(F7), and its orbit under S8 has 120 patterns.
For roots beta_i of P8, properly labeled under this group,
the block sum
```
b = sum_{block B_i in B} product_{i in B_i} beta_i
```
is rational (Galois invariant) and integral. The elementary
root bound |beta_i|<128 gives |b|≤28*128^4=7516192768.
At distinct rational primes where P8 splits into eight
different roots, enumerate the 120 coset block values and
combine all candidate residues by CRT, rejecting integers
outside the bound. The first three such primes
10031407,10040507,10042523 leave successively
120→4→1 candidates, uniquely
```
b = -1815156.
```
This is an exact selection because the genuine rational
block invariant must pass these congruences. At a later
split prime a unique coset realizes this value (otherwise
skip that prime). The chosen labeling is correct up to
PGL2 action. The control checks unique labeling for the
first 100 such primes, with no elliptic data.

The sign field is recovered equally exactly: the ordinary
permutation sign on the eight-line action equals
Legendre(det), and the polynomial discriminant is
```
disc(P8)=-7*c²,
c=15382895716023784103328625939023550448658284544.
```
Thus at each labeled split prime choose
q=(product_{i<j}(beta_j-beta_i))/c, a known square root of -7.
Changing the marking by PGL2 changes the sign of q exactly
as it changes T. An overall sign convention may swap the
two orientations, which does not affect the unordered pair.
This removes the need for a Weil pairing or division
polynomial in the inverse field computations.

## 4. Degree-42 field and moment matrices by rigorous integer CRT

For the 42 oriented order-eight cycle labels u, define
```
r_u = sum_i beta_i² (beta_{u(i)}-beta_{u^-1(i)}).
```
It is anti-invariant under inversion, and an algebraic
integer. Over a split prime with the block labeling above,
compute all 42 residues; skip a prime with a coincidence.
Their product polynomial is rational integral by Galois
invariance and even by inversion. In the control the
reconstructed polynomial P42 has degree 42, is monic,
even, and irreducible. Thus it is exactly the desired
axis field, not a subfield obtained by a collapsed label.

The arithmetic descent operators on its anti-inverse
space can also be computed with only split-prime
labelings. Put f_j=r_u^(2j−1) for j=1,...,21.
For the rational trace pairing G_ij=Tr(f_i f_j)/2,
compute the two moment matrices
```
AA_ij = 56 Tr(f_i P f_j)/2,
BB_ij = 392 Tr(f_i (T/q) f_j)/2.
```
They are rational integers: 56P,56T integral,
7/q=-q integral, and the signed-coordinate sum is
Galois invariant. At a split prime let M be the 21×21
matrix of f_j values on the chosen signed labels, then
AA=M^t(56P)M and BB=(7/q) M^t(56T)M, reduced mod p.
The bound |r_u|≤Zb=16*128³ follows from the line
root bound. Taking cmax the maximum absolute entry
of 56P or 56T, the moments and all coefficients of P42
are bounded by the exact integer
```
Bd = 3*441*cmax*Zb^82 +(1+Zb)^42
```
(the 3 bounds |7/q|). Accumulate residues modulo a
product of distinct rational split primes larger than
2 Bd. Each centered integer lift is checked against Bd,
so uniqueness against the actual algebraic integer is
rigorous. In this control the bound has 2066 bits and
89 primes (product 2081 bits) suffice. No full splitting
field is constructed or represented.

With the exact symmetric powers of P42, compute G in the
odd-power basis. The genuine rational operators are
G^-1 AA/56 and G^-1 BB/392. Independently check their
idempotent/involution relations, rank six of P, the
trace-pairing selfadjointness of P and skewadjointness
of T/q. Taking either three-dimensional eigenspace
and computing its trace-fourth form gives the actual
Klein quartic equations over Q.

There is also a compact exact computation using
cyclic differences
```
r_(u,m) = sum_i beta_i^m (beta_{u(i)}-beta_{u^-1(i)}),
m=2,3,4.
```
Their projected eigenvectors, scaled by 784 to clear
denominators, are
(7·56P ∓ q·56T) r_m, collectively denoted F_m.
The two 21×3 matrices have rank three at the first
accepted split prime, so both are actual independent
bases in the respective eigenspaces. For the search
we also allow cyclic steps 2 and 3 (nine proposed
columns); both choices select columns [1,4,7],
which are the above three m values with step one.
The bound on each F_m value is 210*cmax*16*128^5, so its
moments against the odd powers and quartic multinomial
coefficients lie within the already used Bd (checked).
Compute those moments and all fifteen quartic
coefficients separately modulo the same primes and
reconstruct by CRT. Recover each basis in the exact
degree-42 trace field using G^-1 times its moment
matrix; verify its eigen-relation and dimension.
Recompute all fifteen fourth-power trace coefficients
in that field and compare exactly against the CRT
results. The primitive coefficients are much smaller
than the raw power-basis equations, at most 20 decimal
digits, stored in compact-data.gp, with monomials in
the supplied order. Both exact compact equations pass.

The independent classical ternary-covariant script klein-jmap.py
also reconstructs the normalized j-maps. Let H be the degree-six
Hessian of the quartic F, J the degree-fourteen bordered Hessian
(of the Hessian of F with the gradient of H), and L the degree-21
Jacobian determinant of gradients of F,H,J. Each is normalized
to its primitive coefficient polynomial. Their divisors on the
smooth quartic are respectively the cusp orbit (24 points),
the order-three orbit (56), and order-two orbit (84), by the
classical Klein invariants (Elkies §1.4) or by their nonzero invariant
restrictions and the possible orbit sizes. Exact coefficient
comparison modulo F gives J^3=k H^7+l L². For source-only
orientations minus/plus the constants (k,l) are respectively
(24334,27), (23/4,27/4). Thus j=1728 J³/(k H⁷), normalized
at the order-two orbit. The identities and full maps are stored
in klein-jmap.log and jmap-data.gp. No rational-point claim is
needed for this map computation.

**Independent comparison:** for the original reference
E only, axis-reference.gp obtains the finite-field
labeling using actual 7-torsion point addition and Weil
pairing. It has the same rigorous CRT bounds. Only
after the source-only inverse above is completed does
compare-labels.gp compare their outputs. The degree-42
polynomial, rational P moments, and compact basis data
agree exactly; the S moment matrix changes overall sign,
so the two compact eigenbasis labels and quartics swap.
This is precisely the harmless sqrt(-7) orientation
choice. There is no dependence of the source-only
inverse on that reference-assisted computation.

## 5. Finite termination of the source projective-field stage from Hecke data

Suppose the prescribed mod-7 projective representation has
full image PGL2(F7), finite known ramification support S,
and determinant sign the quadratic cyclotomic character.
Its rational-line permutation field has degree eight.
At each finite place, apply the standard local different
bound e-1+e v_K(e) to each local factor of total degree ≤8
and sum with residue degrees, as in the companion
bianchi-projective-quintic proof. Outside S the field is
unramified, so this gives an effective discriminant bound
and a finite Hermite enumeration in principle. For
semistable v not dividing 7, projective inertia is either
trivial or order-seven unipotent, acting on the eight
lines as one fixed point plus a 7-cycle; the tame
relative exponent is then 0 or 6. Retain degree-eight
fields with Galois group PGL2(F7) and the prescribed
quadratic sign field.

Different projective splitting fields with full image
and common sign have joint image the fiber product over
C2 by Goursat's lemma: PSL2(F7) is the only nontrivial
proper normal subgroup of PGL2(F7). Over the common
sign kernel the pairwise images are therefore PSL2²,
and for a finite collection of pairwise distinct fields
the joint simple factors are independent by the same
subdirect product argument as in the mod-5 companion.
At a good Chebotarev prime one may arrange a projective
order-three element for the target and identity for
every wrong candidate. Their normalized trace squares
mod7 are respectively 1 and 4. Hence an adaptive
source Hecke test separates all wrong splitting fields
and terminates for a complete finite list. Repeated
scalar/unipotent Frobenius is not an obstruction to
this separation. Equal splitting fields give the
same projective representation up to automorphism of
PGL2(F7), which is inner: the restriction to its
characteristic PSL subgroup gives Aut(PSL)=PGL by the
classical group description, and the centralizer of
PSL is trivial. Its degree-eight rational-line field
is then determined up to isomorphism. If K is imaginary
quadratic, higher absolute residue-degree primes can
be omitted by the ordinary prime-counting estimate.

This proves a finite effective source projective-field
stage, not a practical exhaustive field enumeration
at arbitrary conductor. Given the resulting P8, a
nonseparating block invariant in another example can
be replaced by a generic polynomial invariant of the
same block stabilizer; one can enumerate separators
and test for distinct values. The actual block invariant
in the control has a unique CRT integer and unique
labels, so no generic replacement is needed. The
degree-42 trace construction and quartic equation above
then address the source modular twist. Neither this
finite field recovery nor the equation solves the
higher-genus rational-point obstruction.

## Replay

bash bianchi-mod7-axis-quartic/run.sh from the common workspace root.
It regenerates the offline degree-eight field, verifies the finite
group projectors and invariant quartic, then uses only P8 and the
source-only block data in the inverse axis computation. It performs
the exact compact trace calculation and verifies the independent
reference-assisted comparison afterwards. All GP errors are rejected.
