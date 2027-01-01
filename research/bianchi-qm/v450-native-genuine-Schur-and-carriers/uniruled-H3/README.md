# Explicit H1 carriers for weight-one summands in the third cohomology of uniruled threefolds

This note isolates a concrete geometric input sufficient to turn an
actual higher-cohomological realization of a Bianchi representation
into an abelian-variety realization. It uses only classical
cohomology operations, not a general Hodge or Tate conjecture.
In particular, it does not claim that the required higher-cohomological
realization is known for every Bianchi form.

## Relation to existing work (priority and scope)

The geometric realization by a first-cohomology carrier is classical
in this setting. In particular, Achter--Casalaina-Martin--Vial,
*On the image of the second l-adic Bloch map*
(arXiv:[2007.07180](https://arxiv.org/abs/2007.07180)), establish the
corresponding canonical second algebraic representative and its Tate
module description for geometrically uniruled threefolds. Their earlier
distinguished-intermediate-Jacobian work
(arXiv:[1611.07471](https://arxiv.org/abs/1611.07471), §1.8, published
in JIMJ 2020) treats maximal coniveau and the condition that CH_0 is
supported on a surface. Our explicit dominant-map and blowup argument
below is an alternative direct derivation for this special class of
threefolds, not a priority claim.

Likewise, the independent simple-carrier compression argument below
is classical in its trace-pairing core. Ribet, *Abelian varieties over
Q and modular forms*, Proposition (3.5), uses the Faltings approach
to the field of traces. The OpenAI preprint *The Fontaine--Mazur
conjecture in Hodge--Tate weights zero and one* (Paper XVII,
[pinned multiplicity corollary and proof](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XVII/paper.tex#L3298-L3355))
also states the same center/Frobenius trace-pairing argument and the
multiplicity divisibility m|n. The present note independently assumes
an actual abelian-carrier occurrence, and does **not** assume or claim
verification of that preprint's conjectural general-realization
argument. The intrinsic Schur ramification identification and
indefinite-quaternion consequence make the application to the
separate Bianchi source sieves precise; they do not supply the
missing initial geometric occurrence.

## The threefold criterion

Let X/K be a smooth projective geometrically uniruled threefold over
a number field. Fix a prime l. Every irreducible summand or subquotient
of H^3_et(X_bar,Q_l)(1) occurs, after one finite extension of K,
in H^1_et of an explicit abelian variety.

Indeed uniruledness supplies, over a finite extension L/K, a
dominant generically finite rational map

    P^1_L x S  -->> X_L

from a smooth projective surface S together with the rational
curve factor. A map initially defined over the algebraic closure
descends to a finite extension since it and the varieties use
finitely many algebraic coefficients; resolve a chosen projective
surface model in characteristic zero. Resolve indeterminacy by
a finite sequence of blowups with smooth centers, obtaining a
smooth projective threefold Y and a generically finite proper
morphism f:Y->X_L. All data exist over a finite enlargement of L.
In a smooth threefold, the only nontrivial centers have codimension
two or three, i.e. smooth curves or points (blowing up a Cartier
divisor is an isomorphism). We allow centers smooth but not
geometrically connected, or enlarge L to split their components.

For a generically finite dominant morphism of smooth projective
varieties of equal dimension, the cohomological push-pull identity
f_* f^* = deg(f) gives an equivariant split injection of rational
l-adic cohomology. The Kunneth formula gives

    H^3(P^1 x S)(1) = H^3(S)(1) + H^1(S).

A hyperplane section class on S defined over L gives, by hard
Lefschetz with its Tate twist, the equivariant isomorphism

    H^1(S) -> H^3(S)(1).

The l-adic blowup formula for blowing up a smooth center Z of
codimension c adds the terms H^(3-2i)(Z)(-i), 1<=i<c.
After twisting by (1), the only possibly nonzero term in a
threefold is H^1(Z) when Z is a curve. A point contributes
nothing. Consequently

    H^3(Y)(1) = H^1(S)^2 + direct sum_Z H^1(Z),

where the sum runs through the smooth curve centers, and all
isomorphisms are G_L-equivariant. For smooth projective S,
H^1(S) is H^1 of its Albanese; for smooth projective curves,
it is H^1 of their Jacobians. Thus an explicit abelian carrier is

    A_L = Alb(S)^2 x product_Z Jac(Z).

The decomposition of H^3(Y)(1) is the first l-adic cohomology
of this A_L. First cohomology of an abelian variety is semisimple
in characteristic zero by Faltings. The injection f^* and any
given occurrence in H^3(X_L)(1) therefore identify the target as
an actual subquotient of H^1(A_L). No standard algebraic-cycle
conjecture is needed. In arithmetic Tate-module normalization,
dualize the displayed cohomological representations consistently
to get the corresponding rank-two Tate-module constituent.

Same result for the interior third cohomology of a smooth open
threefold U whose smooth proper compactification X is geometrically
uniruled: the map H_c^3(U)->H^3(U) factors through H^3(X),
so its image is a subquotient of H^3(X) and the same reduction
applies.

## Consequence for rational Bianchi source occurrence

Suppose a non-dihedral rational parallel-weight-two Bianchi
source with cyclotomic determinant is strongly absolutely
irreducible, and it has the indicated H^3 occurrence (or its
Tate-normalized dual) after a finite extension. The abelian-carrier
criterion from the earlier Tate-tower/adjoint occurrence results
then applies to the actual abelian variety A_L (one can also
Weil-restrict to the original field). Under exactly those
occurrence-descent hypotheses this produces the elliptic/QM
alternative over the original field. If the source's intrinsic
Schur sieve proves every local trace algebra split, the full
division-QM alternative is impossible: at a ramified coefficient
prime, the rank-one quaternion action gives precisely the
division trace algebra. Thus in this case the occurrence is
elliptic, not merely an unspecified higher-dimensional variety.

This is a reduction of one kind of genuine geometric realization
problem to an explicit first-cohomology carrier. It does not
assert that Bianchi sources occur in H^3 of uniruled threefolds,
or even in the appropriate third cohomology of any given Siegel
modular threefold. Those would be additional geometric inputs,
and merely knowing Hodge--Tate weights {0,1} is not a substitute
for the displayed occurrence.

## Related classical coniveau framework

More generally, if an actual cohomological realization in
H^(2r+1)(X)(r) is supplied together with algebraic niveau data,
namely an equivariant realization as subquotient of Gysin
images of H^1 of smooth projective varieties of codimension-r
support (via proper morphisms, including resolutions), it
already supplies an abelian carrier via their Albanese varieties.
The existence of such support data is a separate geometric
assertion, not a consequence proved here of Hodge level one.

For context, see the classical Bloch--Srinivas decomposition
of the diagonal, *Remarks on correspondences and algebraic
cycles*, Amer. J. Math. 105 (1983), 1235--1253, and the theory
of algebraic representatives of codimension-two cycles and
their l-adic realization (Murre, Achter--Casalaina-Martin--Vial).
These results explain why first cohomology is the natural
carrier for the algebraically supported part of third
cohomology. The explicit threefold proof above uses only
Kunneth, push-pull, smooth blowups, hard Lefschetz and
Albanese/Jacobian first cohomology, and makes no priority claim
for these classical implications.

## Addendum: direct compression of any actual H1 occurrence when all local Schur algebras split

This strengthens the conditional consequence above. Suppose an actual
absolutely irreducible compatible source of rank n, with rational
characteristic polynomials at every good place, occurs inside the Tate
module of some abelian variety over K (or after finite extension L/K).
Assume all its local coefficient Schur algebras split.

If the occurrence is only over L, Weil restriction gives an actual
constituent over K by Frobenius reciprocity for induction of Tate
representations. Take a K-simple abelian isogeny factor B containing
the constituent, using Faltings semisimplicity. Write
D=End^0_K(B), F=Z(D), and e^2=[D:F]. Faltings' endomorphism theorem
and semisimplicity identify, after coefficient extension to Q_l-bar,

    V_l(B) = direct sum_(sigma:F->Q_l-bar) W_sigma^(direct sum e),

with W_sigma absolutely irreducible and pairwise inequivalent,
since their centralizer factors are exactly the distinct matrix
algebras M_e. One W_sigma0 is the source.

At a common good place v and every positive integer m,
Tr(alpha Frob_v^m | V_l(B)) belongs to Q for every alpha in F:
indeed alpha specializes to a rational endomorphism of the finite
field reduction, commutes with Frobenius, and the characteristic
polynomial of a rational abelian endomorphism has rational
coefficients. The trace pairing on F/Q is nondegenerate, so this
linear functional is Tr_(F/Q)(alpha tau_vm) for some tau_vm in F.
Comparing after all coefficient embeddings gives

    sigma(tau_vm)=e*Tr(Frob_v^m | W_sigma).

The right side for sigma0 is rational by the source polynomial.
An algebraic number with a rational image under a field embedding
is itself that rational number; hence tau_vm lies in Q. All the
W_sigma therefore have the same good Frobenius power traces
(and hence characteristic polynomials), so by Chebotarev and
Brauer--Nesbitt are equivalent. Pairwise inequivalence forces
F=Q. It follows that dim(B)=ne/2 and V_l(B) consists of e
copies of the source.

At every other coefficient prime p, compatibility and semisimplicity
give over an algebraic closure V_p(B)=r_p^(direct sum e), by the good
Frobenius characteristic polynomials. Since the source has an actual
Q_p form and both sides are semisimple, comparison of rational
characters gives that isomorphism over Q_p itself. Its commuting
algebra is M_e(Q_p) by absolute irreducibility. Consequently
D tensor Q_p=M_e(Q_p) for every finite prime p. Global Brauer
reciprocity then also kills the real invariant, so the central
division algebra D over Q is split and hence D=Q, e=1.

Thus any actual H1 occurrence of such an all-locally-split rational
rank-two source, even if the first carrier had arbitrarily large
dimension and was defined only after finite extension, yields an
actual elliptic curve over K with the entire compatible system.
For general n the simple carrier has dimension n/2. This elementary
trace-center and Brauer argument requires no classification of
endomorphism algebras beyond central simplicity of a K-simple
abelian variety's rational endomorphisms. It does not provide the
initial occurrence in H1; that is the remaining geometric input.

### Rank-two occurrence without the all-local-splitting hypothesis

For rank two, the same argument bounds and identifies the simple
carrier even when some local Schur algebras are division. After the
trace-center argument has forced F=Q, let A_p be the target's local
rational trace algebra, of degree two, either split or division.
Write A_p=M_(2/d_p)(Delta_p), d_p the division index, equal to 1 or 2.

Over Q_p-bar, the carrier representation V_p(B) is a sum of e copies
of the target. The Q_p-linear relations among matrices of group
elements in the target and in V_p(B) are exactly the same
(after scalar extension in this direct sum). Thus the Q_p image algebra
acting on V_p(B) is A_p. Its simple rational module has dimension
2*d_p and becomes d_p copies of the absolutely irreducible target
after scalar extension. Consequently V_p(B) is a direct sum of
e/d_p such rational simple modules and its commuting algebra is

    D tensor Q_p = M_(e/d_p)(Delta_p^op)

by Faltings. In particular the local Brauer index of D is d_p.
The real central simple algebra also has index at most two.
Brauer--Hasse--Noether identifies the global index of D with
the least common multiple of the local indices, so e is at
most two. In the rank-two case this bounds dim(B)=e by two.

If e=2, a definite quaternion algebra at the real place is impossible
when the source is strongly absolutely irreducible. Here is a direct
weight-one proof, avoiding reliance on a classification of abelian
surface endomorphism types.

View the rational H_1 of B(C), of dimension four, as the left regular
D-module (rank one). If D_R is the Hamilton quaternion algebra, its
positive Rosati involution must be the standard conjugation: an
orthogonal involution has the form a -> b^(-1) bar(a) b with b a
nonzero pure quaternion, and a nonzero pure quaternion a
anticommuting with b then satisfies a^dagger=a and
Trd(a a^dagger)=2a^2<0, in contradiction to positivity.
Consequently the alternating polarization form E satisfies
E(a u,v)=E(u,bar(a) v). Setting u=1 in the adjoint relation,
and using the nondegenerate rational quaternion trace pairing, gives

    E(u,v)=Trd(bar(u) v b)

for a unique b in D. Alternation implies bar(b)=-b by the trace
pairing; nondegeneracy gives b!=0. The real complex structure J
commutes the left D action and is therefore right multiplication
by some q in D_R with q^2=-1. In Hamilton quaternions q is purely
imaginary of norm1. Polarization compatibility E(Ju,Jv)=E(u,v)
forces q b bar(q)=b, hence q commutes with b and is
q=+/- b/sqrt(-b^2) in the real centralizer of b.

It follows that right multiplication by the maximal imaginary
quadratic field L=Q(b) commutes with J and is a rational Hodge
endomorphism of H_1(B(C),Q). Such an endomorphism is algebraic up
to isogeny: clear denominators in the rational lattice, obtain a
holomorphic homomorphism of complex abelian varieties, then use
algebraicity of complex abelian variety homomorphisms.
The commuting left D and right L actions yield an injective action
of D tensor L on rational homology (the nonzero action of the
central simple algebra over the maximal subfield L is faithful).
But D tensor L = M2(L), since a maximal subfield splits a quaternion
division algebra. Thus End^0_C(B) contains M2(L), whose matrix
idempotents and off-diagonal maps split B up to geometric
isogeny into the square of an elliptic curve with multiplication by L.
All maps/endos used are defined over a finite extension of the
number field (abelian variety homomorphisms over an algebraic
closure are unchanged by passing to C). After a further finite
extension defining the CM endomorphisms, the elliptic Tate
representation splits into two characters over Q_l-bar.
The rank-two source, a constituent of this square, can therefore
not remain absolutely irreducible over every finite extension.
This contradiction excludes the definite case.

Hence, conditional only on the initial actual H1 occurrence (and
strong absolute irreducibility for the non-CM rank-two branch),
the source is realized by an elliptic curve when e=1 or a
K-simple full indefinite division-QM surface when e=2. Its
division ramified coefficient primes are exactly those at which
the source local Schur algebra is division, and their parity is
even. In particular, an *intrinsically proved* odd number of
division Schur primes would obstruct every such H1 occurrence,
but no parity for arbitrary unproved geometric compatible
systems was assumed. An empty finite candidate set forces
the elliptic branch; a nonempty candidate set is only an
upper bound, not by itself proof of division.
