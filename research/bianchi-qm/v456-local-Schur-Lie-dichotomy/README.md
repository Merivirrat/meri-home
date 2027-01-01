# Local image dichotomy for weight-one division Schur algebras

The v454 crystalline residual test and v455 local ramified example
suggest a complementary invariant that only requires the actual
weight-one Hodge--Tate condition and cyclotomic determinant. It gives
a structural restriction on a hypothetical division Schur branch, not
a new automorphic local-global compatibility theorem.

Let D/Q_p be a quaternion division algebra and let

    rho : G_L -> D^*

be a continuous local restriction of a rational trace rank-two source.
Its reduced determinant is the cyclotomic character, and after extension
to a coefficient splitting field the standard representation has
parallel Hodge--Tate weights {0,1} (the convention in which chi_p
has weight +1). L is any finite extension of Q_p. No crystallinity
or actual geometric realization is assumed.

Then exactly one of the following alternatives holds:

1. The local image and its inertia image are open subgroups of D^*.
2. After finite local base extension L'/L the image is in a quadratic
   subfield E^* of D, with Lie algebra E. In a fixed embedding of E
   into the coefficient algebraic closure, E embeds into L'. On an
   open subgroup of units of L', the abelian character, pulled back
   by local reciprocity, is the norm N_(L'/E) or its conjugate, up
   to the common reciprocity/Hodge--Tate inversion convention.
   In particular the two constituent characters have complementary
   nonparallel labelled Hodge--Tate weights, grouped by the two
   embeddings of E.

The result includes p=2, because the Lie algebra argument is over Q_p.
The potential torus alternative is a classical local algebraicity /
Lubin--Tate phenomenon; the statement here packages it in terms of
intrinsic source Schur obstruction.

## Lie algebra calculation

A closed subgroup of a p-adic linear Lie group is analytic. Let h be
the Lie algebra of the compact image in D^*. The Lie bracket on D is
[x,y]=xy-yx. Write D=Q_p + D^0 where D^0 is reduced-trace zero.
The symmetric form B(u,v)=-Trd(uv)/2 on D^0 has anisotropic quadratic
form, since B(u,u)=Nrd(u) is nonzero for u != 0 in a division algebra.
The bracket of pure quaternions is pure and orthogonal to both
arguments, by the cyclic reduced trace identity.

If h is noncommutative, there are x,y in h whose pure projections u,v
are independent, with [u,v] nonzero. The restriction of B to span(u,v)
is nondegenerate: a vector in its radical would be isotropic.
Consequently u,v,[u,v] span D^0. The projection of h onto D^0 is
all of D^0, and the brackets of its lifts span D^0 itself. For
example in a quaternion basis i,j,k=ij with nonzero i²,j²,
[i,j]=2k, [j,k]=-2j² i, [k,i]=-2i² j. Thus D^0 is contained in h.
The differential of the reduced determinant is nonzero on h since
the cyclotomic character has open image, hence h=D. The image is
therefore open in D^*.

Similarly the inertia Lie algebra i_h is an ideal of h (inertia is
normal in G_L). Its reduced trace is nonzero, because the cyclotomic
character on local inertia has open image. It cannot be contained in
the center. Otherwise sufficiently small open subgroups of inertia
image are scalar (use the local logarithm). The adjoint representation
would have finite inertia image, hence after finite base extension
be unramified. An unramified p-adic representation has Hodge--Tate
weights zero; the three-dimensional adjoint of the given rank-two
representation has weights {-1,0,1}, contradiction. A noncentral ideal
of D's Lie algebra with nonzero reduced trace is all D: take a
nonzero pure component of an element; its brackets with D^0 span
its orthogonal complement, then brackets span D^0, and the trace
gives the center. Hence inertia image is also open.

## Toric case and labelled Hodge--Tate weights

If h is abelian, it is contained in the centralizer of any noncentral
element it contains, a quadratic field E in D. It cannot be central
by exactly the same adjoint argument, now already for the full local
image, which would be potentially scalar. Apply the local exp/log
correspondence: an open subgroup of the image is contained in E^*.
Its inverse image is an open subgroup of G_L, corresponding to a
finite extension L'/L. The two-dimensional constituent of rho|G_L'
then splits as the two conjugate one-dimensional E-valued characters
(extend coefficients if necessary), since E is a separable quadratic
subfield. Its character eta is Hodge--Tate because the property is
inherited by direct summands.

Use classical local algebraicity of Hodge--Tate characters in the
precise form of Brian Conrad, *Lifting global representations with
local properties*, [Proposition B.4 and its preceding discussion](https://math.stanford.edu/~conrad/papers/locchar.pdf#page=32).
The map L'^* -> E^* pulled back by local Artin reciprocity agrees
on sufficiently small unit groups with a Q_p-morphism of the two
Weil-restriction tori. For the chosen embedding of E, the exponents
n_tau indexed by embeddings tau:L' -> Q_pbar are (up to one common
sign) the labelled Hodge--Tate weights, here 0 or 1. The tuple is
invariant under Gal(Q_pbar/E).

If E is not contained in L' as embedded local fields, then E and
L' are linearly disjoint (E/Q_p is quadratic and Galois). There is
only one orbit under Gal(Q_pbar/E) on embeddings of L', so all
n_tau are equal. The conjugate character would have the same
constant weights, contrary to the two distinct weights at every
embedding. Thus E is contained in L'. There are exactly two
orbits, indexed by the restriction of tau to E, each with
[L':E] embeddings. The weights of the conjugate character are
obtained by interchanging the two orbits. Distinctness at every
embedding forces one orbit's weights to be 0 and the other's 1.
This is exactly the exponent pattern of the relative norm to E
or its conjugate. Reversing the common Artin normalization inverts
the character and does not change the conclusion. The image on
small units under either norm is open in the unit group of E
(e.g. the logarithmic derivative is the surjective field trace).
Thus h=E in this case. This also proves the two alternatives are
mutually exclusive, by Lie dimension.

## Consequences and limitations

If the actual local Galois representation is potentially reducible
over a coefficient field, then the Q_p-linear span of the
corresponding open subgroup's image cannot be D: otherwise its
coefficient scalar extension spans M_2 and acts irreducibly.
Any proper unital Q_p-subalgebra of a quaternion division algebra
is a field of degree at most two. Thus after that extension it is
the toric branch above, a direct sum of conjugate characters. In
particular:

* Potentially ordinary reducibility with one parallel weight-zero
  character and one parallel weight-one character excludes D,
  without any hypothesis about actual crystalline Frobenius.
* A restriction that is reducible but not semisimple over a
  splitting coefficient field also excludes D.
* A division branch with non-potentially-abelian local image has
  open inertia image in D^*. In particular finite projective
  inertia is incompatible with the regular Hodge--Tate weights.

These are restrictions on actual local Galois representations, not
on a numerical automorphic U_p value. Applying the ordinary
alternative directly to a Bianchi form still requires a theorem
that supplies the corresponding actual local ordinary Galois
filtration. No extra source rows are counted here. Classical
p-adic analytic subgroup theory and local algebraicity are explicit
inputs, so the package makes no priority claim for the ingredients
or an unconditional general geometric occurrence theorem.
