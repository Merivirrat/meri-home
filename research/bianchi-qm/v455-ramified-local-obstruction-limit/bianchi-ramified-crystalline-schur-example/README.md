# A local ramified crystalline example with actual division Schur algebra

The preceding local finite-flat criterion needs an unramified
coefficient-place local field. Here is an explicit filtered
isocrystal construction showing a more basic limitation:
over **every** ramified quadratic p-adic local field (more generally
every even-degree totally ramified local field), the crystalline
weight-one and cyclotomic-determinant conditions ALONE can
hold for an absolutely irreducible rank-two representation
with rational Q_p traces and quaternion-division Schur algebra
at p. This does not produce a global Bianchi source, a
counterexample to Eichler--Shimura, or an example with any
particular prescribed residual inertia character. Its
geometric context is the classical theory of special
formal quaternion modules/Drinfeld half-plane, not a
priority claim for that theory.

## The filtered isocrystal

Fix any prime p. Let D be the unique quaternion division
algebra over Q_p. In its standard unramified cyclic
presentation, choose the unramified quadratic subfield
E_0/Q_p, uniformizer Pi with Pi²=p, and the relation
Pi*x=sigma(x)*Pi for its nontrivial field automorphism.
The norm of an unramified local extension is surjective
on units, so choose u in O_(E_0)^* with norm -1. Put

    z=u*Pi, z²=-p, Trd(z)=0, Nrd(z)=p.

The **local Galois base field** L can be ANY finite totally
ramified extension of Q_p of even degree, including every
ramified quadratic extension and in particular at p=2.
Its maximal unramified subfield L_0 is Q_p. The invariant
formula for local central simple algebras gives
inv_L(D tensor L)=[L:Q_p]*inv_Qp(D)=0 in Q/Z, so D splits
over L.
The **coefficient** field used later to split the trace algebra
will be the unramified quadratic E_0, not L.

Consider the 4-dimensional Q_p isocrystal M=D with the
Q_p-linear invertible operator phi given by left multiplication
by z, and with a commuting right D action. Its minimal
polynomial is X²+p; all four Newton slopes are 1/2,
so its total Newton number is 2.

Choose a splitting D_L=D tensor L = M2(L). Left
multiplication by z acts on the two-dimensional column space.
Pick an L-line ell in that column space which is NOT stable
under z. Such a line exists: z has distinct eigenvalues
over the algebraic closure, at most two eigenlines, and L
is infinite. The right ideal of matrices with every column
in ell is a simple two-dimensional right D_L submodule.
Use this submodule as Fil^1 in the decreasing filtration

    Fil^0=M_L, Fil^1=matrices with columns in ell, Fil^2=0,

extending at all integer indices in the usual way. This
filtration has Hodge number two and is preserved by the
right D action, but is not phi-stable by construction.
In the compositum L'=L(sqrt(-p)), the two distinct phi
eigenvalues sqrt(-p),-sqrt(-p) give eigenplanes M_+,M_-
which are simple right D_(L') modules of dimension two.
The two projections of Fil^1 tensor L' to these eigenplanes
are nonzero (ell is not an eigenline), hence are
isomorphisms of simple modules. Consequently it is a
graph of a right D_(L')-isomorphism j:M_+->M_-.
This description includes the simpler case
L=Q_p(sqrt(-p)), where one can directly choose any graph
of such an isomorphism.

This filtered isocrystal is weakly admissible. Indeed
t_N(M)=t_H(M)=2. Each nonzero proper phi-stable Q_p subspace
U must be a vector space over the field Q_p[z], since
X²+p is irreducible; thus its Q_p dimension is two.
Its Newton number is one. The maximal Hodge number could
be two only if U_L equals Fil^1; this is impossible since
U_L is phi-stable and Fil^1 is not. Consequently
dim_L(U_L intersect Fil^1)<=1 and t_H(U)<=t_N(U).
This proves precisely all required inequalities.

By Colmez--Fontaine's equivalence of weakly admissible
filtered (phi,N)-modules with semistable representations,
taking N=0 here, this gives a crystalline rational Q_p
representation W_0 of G_L of dimension four, together with
the commuting right D action. The two Hodge filtration
indices of interest are 0 and 1 (each multiplicity two).
We use the usual **covariant Fontaine D_cris** here, in
which the cyclotomic inverse Q_p(-1) has phi=p and
one-dimensional Fil^1. We will take the dual at the end
to obtain the desired cyclotomic rather than inverse-
cyclotomic determinant.

## Exact rational endomorphism algebra and irreducibility

All endomorphisms of the filtered phi-module over Q_p extend
to L' = L(sqrt(-p)). There phi has two distinct eigenplanes, so such an
endomorphism is given by independent endomorphisms X and Y
of M_+ and M_- before requiring filtration preservation.
The condition of preserving graph(j) is exactly

    Y*j = j*X.

Its solution space over L' has dimension four. The rational
endomorphism space has dimension at most four over Q_p
(its scalar extension injects into this L'-solution space).
But it already contains the entire commuting right D algebra,
of dimension four over Q_p. Hence by full faithfulness
of the crystalline functor,

    End_(G_L)(W_0) = D^op.

Identify W_0 as a rank-one right D-module; the Galois image
commuting with that action is a subgroup of left D^*.
Its Q_p-linear span is a unital subalgebra B of D, hence
a division algebra (multiplication by each nonzero element
is injective, hence surjective in the finite-dimensional
subalgebra). If B were proper, its dimension would divide
4 and be at most two, by viewing D as a B-vector space.
It would be a field, and the commuting algebra of its
left regular action on W_0 would have Q_p-dimension
16/[B:Q_p] >=8. This commutes with the Galois image,
contradicting the exact dimension four above. Thus the
trace/image algebra is the entire left D.

After scalar extension to the **coefficient splitting
field** E_0, W_0 tensor E_0 consists of two copies of the
standard two-dimensional absolutely irreducible D-linear
constituent r_0. Absolute irreducibility follows because
the image spans the full split matrix algebra after extension.
The trace of r_0 is the reduced trace of its element of
D, lying in Q_p, and its rational trace algebra is D.

## Cyclotomic determinant and weight-one normalization

The crystalline functor with E_0-coefficients preserves
direct sums, primitive multiplicity idempotents and tensor
operations. Accordingly D_cris(r_0) is a two-dimensional
column factor of M tensor E_0, where phi is the same left
multiplication by z. Its determinant has phi=Nrd(z)=p.
The two Hodge filtration indices of the constituent are
0 and 1: the right-matrix-idempotent projection of the
right module graph(j) has dimension one (equivalently
both copies have equal Hodge indices and the total
multiplicities are two each). Thus the filtered crystalline
rank-one determinant module is precisely that of
E_0(-1), since L_0=Q_p, phi=p and Fil^1 is the full
rank-one space. Full faithfulness gives det(r_0)=chi_p^(-1).

Take r=r_0^vee, with rational regular module W=W_0^vee.
Then:

* r is a two-dimensional absolutely irreducible **local**
  crystalline E_0-representation of G_L;
* its traces are in Q_p, its actual Q_p trace algebra is
  the opposite quaternion D^op (isomorphic in Brauer
  class and Schur index to D), and that index is two;
* det(r)=chi_p, and in the Hodge--Tate convention where
  chi_p has weight +1, r has parallel weights {0,1}.
  In covariant D_cris language these are the corresponding
  filtration indices {-1,0}. This explicitly accounts for
  the convention change and does not infer the determinant
  just from the sum of the Hodge--Tate weights.

Thus the local crystalline condition alone at a ramified
quadratic coefficient place does not force local Schur
splitting. An extra actual ordinary Newton datum does force
splitting by the preceding weak-admissibility argument,
and the unramified finite-flat rank-p residue argument
from the previous note is not contradicted: the local
base field here has ramification index two.

The included exact symbolic check verifies the quaternion
relations, the phi polynomial, the nonstable filtration, and
dimension four of the rational filtered-phi endomorphism
space in explicit matrix realizations for p=2,3,5,7,
using both L=Q_p(sqrt(-p)) and L=Q_p(sqrt(p)).
The general weak-admissibility and representation assertions
are the proof above, not numerical evidence.
