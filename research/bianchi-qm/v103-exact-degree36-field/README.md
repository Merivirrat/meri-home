# v103 — Exact degree-36 field in the normalized period model; explicit quartic field candidates

30 December 2026. Continuation of v102; this is an independent
finite Galois computation and sharpening of its *ordered projective
line coefficient* bound for the chosen integral normalization.
Independent GPT-6.2 Astra Ultra audit replayed the Frobenius witnesses,
the cross-lattice action and the field argument. The target remains
the geometrically known independent v36 QM6 pair.
No explicit six-line coefficients realizing this pair are recovered.
The degree claim is specific to the marked integral lattice choice
in v102; it is NOT a lower bound for all possible polarizations,
integral embeddings, or arbitrary target K3 models.

## 1. Full mod-2 image over the cubic residual compositum

For A=Jac(y²=2F(x)) the v36 exact sextic, the Galois permutation
action on its six Weierstrass points is the action on J[2]
under the faithful S6≅Sp4(F2) representation. The full O-action
commutes with Galois, and the local right-maximal-order module
is rank1, so the actual mod2 representation lies in
    (O_2/2O_2)^× ≅ F4 ⋊ F4^× ≅ A4.
The quotient F4^× is the residual cyclic cubic eta (up to inverse);
kernel V4 is the additive radical 1+P2 modulo 2O2. Likewise for A^c.
Here E=LL^c, F=E^{ker(eta/eta^c)} as in v90/v101.
On G_E both residual cubic characters vanish, so the joint
full mod2 image is in V4×V4.

We now show it is the WHOLE V4×V4, using two exact good-prime
witnesses from the original sextic. In residue fields of sizes
199 and947 the split prime embeddings of w=sqrt(-19) yield:

|p|w mod p|sextic factor degrees|
|--:|--:|---|
|199|58|1,1,2,2|
|199|141|1,1,1,1,1,1|
|947|270|1,1,1,1,1,1|
|947|677|1,1,2,2|

All are squarefree of degree6. Both primes are good by
v36 discriminant. At each pair of conjugate primes both
cubic residues vanish (the permutation order is 1 or2, so
its order-three quotient is trivial). Thus each Frobenius
is an element of G_E. They give respectively (nonzero,0)
and (0,nonzero) in V4×V4. Under G_F both characters are
equal and nontrivial, hence conjugation by an element
with common order-three residue cycles the three nonzero
elements of each V4. The image of G_E is normal under G_F,
so contains both complete pure factors, hence their product.
This is not inference from traces alone. witnesses.py
independently computes gcd with x^p−x and x^(p²)−x in the
residue polynomial rings, in addition to factoring.
residual2.py gives a larger illustrative catalogue of cycles.

## 2. The cross-discriminant character and exact field in v102 normalization

With Lattice L2=Z2+P2 embedded in B_2 and form −2Nrd, the
target integral cross action is x→g_+ x g_-^(-1), equal
reduced norms. Over G_E, both unit residues are1, and
on L2/2L2 the image lies in V4 (kernel S4→S3) as in v102.

This action is determined by the two classes in O2/2O2.
Indeed if the lifts differ by 1+2u and 1+2v with equal
norms, their trace parities agree. Hence u−v mod P2
belongs to F2, and for x∈L2 with scalar residue,
2(ux−xv)∈2L2; the higher error is in 4O2⊂2L2.
Every class in 1+P2/2O2 admits a norm-one lift: adjust
the norm of an arbitrary lift using 1+2O2 of the unramified
quadratic suborder (unit principal norms onto 1+2Z2).
Each *pure* factor maps injectively into V4 on the
discriminant, because a nontrivial class acting on x=1
already changes it by a nonzero P2/2O2 class.
The two pure factor actions commute; their maps to the
common V4 are isomorphisms. Thus the entire joint action
on the rank4 discriminant is the sum of those two maps,
and its kernel is the graph of an isomorphism V4→V4.

It follows that the discr action has order4 over E.
Over F the additional common order3 rotation acts
nontrivially on c^perp/<c>≅F4 (see v102), so the image
is the full A4, not just an order3 subgroup or semisimplified
trace condition. Orbits on the six lines for the relevant
pointwise pentagon class stabilizer are transitive, and the
forced pentagons split into two orbits of six. The 15 pair
intersection nodes have orbit sizes12 and3 (orbits.py explicit
binary star code enumeration); none of these provides a
degree prime-to-3 zero-cycle over F.

Let X be the precise v102 normalized rank18 period construction
with integral Hodge isometry j:T_X(1)≅L⊂W. Let
K0=K(b,s,lambda,k) for its ordered projective line coordinates.
The graph kernel J in G_E has index4, and by v102
G_J fixes the ordered projective tuple, using the 3-place
sign-corrected discriminator gluing. Conversely, K0 defines
the ordered branch lines, and the double cover with that
equation is geometrically identical over a finite scalar
extension; v89 marked obstruction forces E⊂K0.
For sigma fixing the ordered tuple, there is a geometric
isomorphism from X to X^sigma respecting the branch labels.
Compare its Hodge isometry on T to f=(j^sigma)^(-1)j.
Their ratio is an isometric Hodge endomorphism of W.
The independent target has End_Hdg(W)=Q (equivalently the
joint independent rank-two monodromy factors), so the ratio
is ±1. Mod2 this sign disappears. Since the labeled branch
isomorphism transports the basic N lattice by the same
permutation as sigma, it forces trivial relative action on
M/2M and T/2T (v89 primitive gluing), hence g_sigma^W
must have trivial action on the discriminator at2.
This gives the converse inclusion G_K0⊂J. Thus equality
of fields for this exact integral normalization:
    K0 = E_cross,   [E_cross:E]=4,   [K0:K]=36.
The result strengthens the coefficient bound to equality
for THIS period choice; an arbitrary different integral
lattice identification or Hecke level may give a different
field. We do not assert the K3 scalar/actual comparison
cycles are defined over K0, or that K0 equals any exposed
number field chosen before solving periods.

## 3. Finite explicit list of candidate quartic extensions

We can now replace an arbitrary field-of-degree-36 search by
a small list of explicit fields for the integral setup.

Use the v36 irreducible absolute sextic
    P(T)=T⁶+2T⁵+T⁴−188T³−169T²+190T+9311,
    a(T)=(-1591+395T−74T²+16T³−3T⁴+T⁵)/388.
This is L with a²−a+5=0 and w=2a−1. Its conjugate L^c is
represented by a root U of the same P with
    a(U)=1−a(T)
in the compositum E (degree18 over Q). Over L the v36
actual branch sextic has exactly three irreducible quadratic
factors. SymPy exact algebraic coefficient factorization
and a replay multiplication check are supplied in
factor_compact.py and radicands.json. The discriminants
d1,d2,d3 are independent nonzero characters except for their
one product-square relation (verified exact factorization of
Y²−d1*d2*d3). Since the V4 image is full, all three squareclasses
are distinct. The file radicands.json includes exact linear/
constant coefficients and compact rational-square-scaled integer
polynomials r_i(T) representing those discriminants. The
conjugate fields use r_i(U).

The full 2-division compositum over E has Galois group
V4×V4 from §1, so these two groups of quadratic squareclasses
span independent 2D subspaces over F2. Each isomorphism
between them, i.e. each of the six permutations pi of their
three nonzero characters, gives a degree-four extension
    E_pi = E(sqrt(r1(T) r_pi(1)(U)), sqrt(r2(T) r_pi(2)(U))).
The third paired product follows from the first two.
All six fields are distinct by the graph subgroup description.
The exact normalized ordered coefficient field of §2 is one
of these six, and the correct cross map must commute with
the common C3 action under G_F: once orientation is calibrated,
only three equivariant pairings are possible. The explicit
degree36 field candidates are thus given by algebraic equations,
not merely an upper bound; which pairing corresponds to the
actual Hodge marking and which parameter it carries have NOT
yet been determined. No fixed F descent follows: full A4
action has no immediate zero-cycle splitting argument over F
from the branch-line or node orbits just counted. Over E
the residual permutation image is a 2-group so the earlier
conditional split-plane argument applies after compatible
descent data are constructed.

This is an arithmetic refinement for a known geometric target.
It does not identify an unknown Bianchi form or solve the
abstract period-to-coordinate evaluation. A useful next step
is to use these explicit fields with the actual theta/Prym
arithmetic inverse map of v99/v102, or solve the F descent
Brauer cocycle rather than search all algebraic numbers of
unbounded degree.

Replay:
    python residual2.py
    python witnesses.py
    python orbits.py
    python factor_compact.py
    python factor_in_L.py
All computations use the project v36 sextic supplied in the
scripts. No third-party file is reproduced. No worldwide
priority claim.
