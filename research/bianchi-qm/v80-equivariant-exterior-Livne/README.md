# Equivariant and exterior-rank refinements of the Livné comparison criterion

The ordinary Livné finite comparison theorem tests every Boolean
polynomial of degree at most three. When the comparison is made over
an odd-degree normal extension, the trace discrepancy has additional
symmetry. There is also a restriction on its highest-degree part:
if cubic, it must be decomposable. Together these give substantially
smaller sufficient test sets. This note proves the criterion directly
from the algebra in Livné's proof. It does not claim an exhaustive
literature-priority result.

## Definitions and theorem

Let G be a profinite group, H an open normal subgroup, and Q=G/H a
finite group of odd order. Write V=H/overline(H²[H,H]), assumed
finite-dimensional over F₂. Let E be any finite extension of Q₂, O
its ring of integers, π a uniformizer, and k=O/(π). Let ρ₁,ρ₂ be
continuous two-dimensional E-representations of G, with equal
determinants, such that on H both traces reduce to zero and both
determinants reduce to one modulo π. Semisimplify when interpreting
conclusions up to isomorphism. Let T be a finite set of elements of H
with exactly equal traces for ρ₁ and ρ₂.

Let P_d(V) be the F₂-space of functions on V of Boolean polynomial
degree at most d and vanishing at 0. If n=dim V, its squarefree
monomial basis has size Σ_{j=1}^d C(n,j). The group Q acts linearly
on V by conjugation, hence on P_d(V). The degree filtration is stable
under linear changes of coordinates because squares reduce to first
powers on F₂. Suppose:

1. The images of T are nonquadratic: evaluation is injective on P₂(V).
2. The space W of Q-invariant elements of P₃(V) vanishing on T has
   no nonzero element whose leading cubic part is decomposable after
   extending scalars to an algebraic closure of F₂.

Then the restrictions of ρ₁ and ρ₂ to H have the same character and
isomorphic semisimplifications. In particular condition 2 holds when
W=0. It also holds when W is one-dimensional and the contraction
rank of the sole nonzero polynomial's leading cubic form exceeds 3.

In condition 2 the degree-three quotient P₃/P₂ is naturally ∧³V*,
where V* is the linear dual. Decomposable means a nonzero scalar
multiple of the wedge of three linearly independent covectors.
Condition 1 makes the leading-part map W→∧³V* injective. For a larger
W, the criterion can be checked by the Plücker equations for Gr(3,V*)
in the projectivized image; emptiness over the algebraic closure is
a sufficient algebraic certificate, e.g. by homogeneous Gröbner
elimination. This is a sufficient test, not a necessary condition
for equality of representations.

If det(ρ₁)=det(ρ₂) on G, the restrictions are equal and absolutely
irreducible, and Q has no character of order 2 (in particular odd
order), then ρ₁ and ρ₂ are isomorphic on G: the one-dimensional
space Hom_H(ρ₁,ρ₂) carries a character of Q, so one is the other's
twist by that character. Determinant equality makes its square 1.

## Proof

Choose stable O-lattices for both representations, which exist by
compactness. Let M be the O-linear span of all pairs
r(h)=(ρ₁(h),ρ₂(h)), h∈H, in the product of two matrix algebras
M₂(O). It is a finite free unital O-algebra of rank at most eight.
Write R=M/πM. Its dimension over k is at most eight. The image Γ of
H in R^× spans R over k and is a finite 2-group: the reduction of each
projection of H in GL₂(k) consists of matrices with characteristic
polynomial (X−1)², so all its individual elements have order dividing
2. The finite residue image is therefore a 2-group, and the kernel of
ambient reduction in GL₂(O) is pro-2 (successive congruence quotients
are additive characteristic-two groups). The product image of H is
pro-2. The map to R^× is continuous because M is a lattice in its
E-span, so πM is open in that span. Thus its finite image is a 2-group.
Equivalently the kernel of R→ambient reduction is nilpotent: if
M^sat is the saturated lattice in the ambient matrix algebra, choose
c with π^c M^sat⊂M; products of c+1 elements of M divisible by π
in the ambient lattice belong to πM. Either argument establishes the
needed finite 2-group property even when O is ramified.

At t∈T the common trace s lies in πO and the common determinant d
is 1 modulo π. Applying Cayley–Hamilton to both projections inside
the pair algebra gives r(t)²=s r(t)−d·1, hence its image in Γ has
square 1. Let Φ=Γ²[Γ,Γ] be the finite 2-group Frattini subgroup.
There is a surjective linear map V→Γ/Φ. Nonquadraticity descends
through every surjective linear map.

We prove that Φ=1. If not, Φ₀=Φ/(Φ²[Γ,Φ]) is nonzero. Indeed
Φ/Φ²[Φ,Φ] is a nonzero F₂-vector space and its coinvariants for the
finite 2-group Γ are nonzero. For completeness, a nonzero module
for a finite 2-group over F₂ has nonzero invariants: take a central
element of order 2, its difference from 1 is nilpotent, hence has
nonzero kernel, and induct on the quotient group acting on that
kernel; apply this to the dual to get nonzero coinvariants. In
Γ/(Φ²[Γ,Φ]), Φ₀ is central of exponent 2. The square of a lift of
v∈Γ/Φ is well-defined in Φ₀ and gives a quadratic map q(v) with
polarization the group commutator. To see the quadratic formula,
choose lifts of a basis of Γ/Φ: the square of their ordered product
is the product of their squares and pair commutators with exponents
the individual coordinate bits and pairwise products. Each
coordinate of q vanishes on all test images, so nonquadraticity
forces q=0. Then the quotient group has exponent 2 and is abelian,
so its Frattini subgroup is zero, contradicting Φ₀≠0. Thus Γ is
elementary abelian and R is commutative.

Choose images γ_i of a basis of V and put x_i=γ_i−1. They commute and
x_i²=0. Every product of four such elements is zero: a nonzero product
x_{i₁}...x_{i₄} would inject the square-zero variable algebra
k[X₁,...,X₄]/(X_j²) into R. To prove the injection, if a nonzero
linear relation among its squarefree monomials exists, choose a
monomial in its support minimal under inclusion, and multiply the
relation by the complementary monomial. The chosen term gives a
nonzero scalar times the nonzero top product; every other term
vanishes. This contradiction gives dimension at least 16, impossible.
Therefore the augmentation ideal I generated by the x_i satisfies
I⁴=0. We obtain the same conclusion with any choices of basis lifts
because Γ is a quotient of V.

Suppose the two traces on H are not equal. The O-linear functional
Λ:M→O given by the trace difference is nonzero; choose m minimal
among valuations of its nonzero values. Since M is spanned by r(h),
this is also the minimum among character differences. Divide Λ by
π^m and reduce modulo π to get a nonzero k-linear functional λ on R.
It kills 1. The function

    f(v)= λ(∏_i (1+x_i)^{v_i})

on V is the normalized trace discrepancy, nonzero because Γ spans
R. It has Boolean degree≤3 since I⁴=0, vanishes at 0 and on the test
images, and is invariant under conjugation by G because both original
traces are characters on G. Thus f belongs to W⊗_{F₂} k; scalar
extension commutes with the finite linear invariance and evaluation
equations. Nonquadraticity implies its cubic part is nonzero.

We now prove the crucial leading-form restriction. Some coefficient
of a cubic monomial is λ(x_i x_j x_k)≠0, so x_i x_j x_k≠0. The same
complementary-monomial injection argument gives an embedded
8-dimensional algebra k[Y₁,Y₂,Y₃]/(Y_i²). Since dim R≤8, this is
all of R. It is local with maximal ideal I, dim I/I²=3, and dim I³=1.
Every γ∈Γ has augmentation 1, since its square is 1 and in the
residue field characteristic 2 the only square root of 1 is 1.
Consequently v↦γ(v)−1 modulo I² is a linear map V⊗k→I/I².
The coefficient of x_i x_j x_k in the discrepancy equals λ of the
triple product of their three linear parts. Products of three are
unchanged by altering a lift by I² because I⁴=0. For a basis of
I/I² this is the determinant of the three component covectors times
the nonzero value λ(Y₁Y₂Y₃). This proves that the leading cubic
form of f is a nonzero decomposable element of ∧³(V*⊗k).
Condition 2 now gives a contradiction. The characters agree, and
Brauer–Nesbitt gives the stated equivalence up to semisimplification.
∎

## Computing the invariant space for cyclic cubic restriction

When Q=C₃, write n=a+2b, where a=dim V^Q and b is the number of
nontrivial two-dimensional irreducible F₂-summands of V. The graded
pieces of the degree filtration are the exterior powers ∧^j V*:
products with a repeated variable have lower degree, and in degree
j the distinct squarefree products transform by the exterior action
in characteristic 2. Because the group order is odd, taking invariants
is exact (average by the group order, which is 1 in F₂). Over F₄ the
eigenvalues of V* are 1 with multiplicity a, ζ and ζ² each with
multiplicity b, where ζ³=1 and ζ≠1. Counting eigenvalue-1 wedge
products gives

    dim P₃(V)^Q = a+C(a,2)+C(a,3)+(a+1)b²+2C(b,3).

For number fields L/K cyclic cubic, with H=G_{L,S_L} and V cut out
by quadratic extensions unramified outside S_L, a=dim K(S_K,2).
Indeed restriction/corestriction on quadratic classes has composition
multiplication by 3, hence is the identity on F₂; every invariant
class over L comes by restriction of its norm, using the same
odd-degree identity. The local valuation parity condition outside S
is preserved under norm and restriction. Pairing with the dual gives
the asserted fixed-space dimension.

For a good prime P of K, include all primes of L above it. If P splits
in L the three evaluation rows of monomials are conjugate: replace
these three rows by their sum to test only invariant polynomials.
If P is inert the unique row is already fixed. (The determinant and
trace at Frob_P³ are determined by those at Frob_P; tr(A³)=tr(A)³−3det(A)tr(A).)
The orbit sum is the Reynolds projection on the dual polynomial
space, and the pairing of invariant polynomials and invariant
functionals is perfect: averaging a functional preserves its values
on invariant polynomials, so any nonzero invariant polynomial is
detected by some invariant functional. Thus equality between the
orbit-sum row rank and the displayed dimension proves W=0. **Always
check full nonquadratic rank first using all ordinary rows.**

If invariant rank is deficient, solve its exact linear kernel.
A nonzero decomposable three-form has contraction map
V→∧²V* of rank exactly 3 (the common kernel of its three independent
covectors). This rank is unchanged under scalar extension. Hence
when W has dimension one, finding contraction rank >3 for its
generator suffices. More generally one can test the Plücker variety.

Optional further restriction: if both residual semisimple
representations on G have the same nontrivial cubic quotient with
trace 1 and determinant 1 outside H, an actual cubic discrepancy
has support of C₃-type 1⊕F₄, not 1³. Indeed in the cubic case M has
full rank eight in its ambient product algebra; conjugation by any
lift g of a generator of Q=G/H preserves M. Its characteristic
polynomial modulo π equals that on the entire ambient product over
E, reduced modulo π, namely (T−1)^4(T²+T+1)^2, from the distinct
residual eigenvalues ζ,ζ² of the two matrices ρ_i(g). Since g³∈H
acts trivially by conjugation on commutative R, this action has
order dividing 3 and its invariant subspace has dimension four.
The filtration by I^j is preserved and gr_j I ≅∧^j(I/I²). If
I/I² were trivial of dimension three the entire graded algebra,
and hence R by exactness of invariants, would be fixed, contradiction.
Over a residue field containing ζ, the leading top wedge is
invariant, so its three eigenvalue weights multiply to 1. The
possibilities are (1,1,1), (ζ,ζ,ζ), (ζ²,ζ²,ζ²), and (1,ζ,ζ²).
Their invariant dimensions on the graded full algebra are 8,2,2,4
respectively. Thus only (1,ζ,ζ²) occurs, corresponding over F₂ to
type 1⊕F₄. The support of the leading
cubic is its dual image in V*. This is optional, not used in the
D43 application.

## A small strict-strength example

Let V=F₂⁵, coordinates (t,x,y,u,v), with C₃ fixing t and rotating
each of the two pairs by (x,y)→(y,x+y). Define the invariant
polynomial f=t·(x+y+xy+u+v+uv) and take T=f⁻¹(0). There are 26
points including zero. The elementary Python certificate
`toy-example.py` gives quadratic rank15/15, ordinary cubic rank24/25
and invariant cubic rank8/9. The unique missing polynomial f has
leading part t∧(x∧y+u∧v), contraction rank5. Thus the refined
test succeeds where even invariant noncubic rank fails. This is
a strict algebraic improvement in the sufficient test conditions.

## Application and sources

A companion D43 computation, undergoing a separate arithmetic replay
and independence audit, reports that ordinary noncubic rank suffices
for 25 labels, the Reynolds test closes four, and the decomposability
obstruction closes six more. In the latter six, the computed missing
invariant space is one-dimensional and contraction rank is 5,5,5,5,6,6.
The standalone algebraic theorem and toy example here do not depend
on that numerical application.

The algebraic foundation is Ron Livné, "Cubic exponential sums and
Galois representations", in *Current Trends in Arithmetical
Algebraic Geometry*, Contemp. Math. 67 (1987), especially Lemma 4.5,
Proposition 4.7 and Theorem 4.3, and the explicit presentation in
L. Dieulefait, A. Pacetti and M. Schütt, "Modularity of the
Consani–Scholten quintic", Documenta Math.17 (2012), 953–987,
Theorem4.3 proof, DOI 10.4171/DM/386, freely accessible at
https://www.famaf.unc.edu.ar/~apacetti/papers/CSmodularity.pdf
(pp.19–20 of the linked version). The primary proof explains the
rank bound, square-zero algebra argument, and Nakayama comparison.
The present refinement rather than the classical theorem uses the
symmetry of the normalized trace discrepancy and the full-rank
case forcing a decomposable top cubic. A targeted literature search
found the ordinary Livné and related quartic refinements, but no
explicit statement of both refinements here; no worldwide-priority
claim is made.
