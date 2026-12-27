# Direct geometric realization of rational dihedral Bianchi systems

## Scope and statement

Let K be an imaginary quadratic field and let π be a cuspidal
cohomological representation of GL2(A_K), of parallel weight two,
trivial central character, with rational Hecke eigenvalues. Use the
algebraic normalization in which the good Euler polynomials are
X²−a_P X+Norm(P). Suppose π has a nontrivial quadratic self-twist
χ of K (equivalently π is dihedral). Let L/K be its quadratic
field.

Then:

1. L is biquadratic over Q. There is another imaginary quadratic
   subfield M≠K of L, and R=L^+ is real quadratic, L=KM.
2. The Hilbert class field H_M is contained in L. In particular
   h(M)≤2. The inducing algebraic Hecke character has values in M
   in the indicated normalization.
3. If h(M)=1, π is geometrically realized by an elliptic curve
   over K, a CM twist of an elliptic curve over Q with maximal
   CM order O_M. This includes quartic/sextic twists when M has
   extra units.
4. If h(M)=2, one can construct an elliptic curve C/L and a
   K-simple abelian surface A=Res_{L/K}C with
   L(A,s)=L(π,s)^2. No elliptic curve over K realizes π.
   End_K^0(A) is a division quaternion algebra. We make no
   assertion here that it is indefinite or that this particular
   restriction surface is principally polarized.

This addresses only the dihedral/CM case of the reverse
Eichler–Shimura question. It neither proves the non-dihedral case
nor a density statement. Classical extra-twist CM surfaces with
class number one or two were explicitly studied by Cremona (1992).
The point below is to give a direct proof from a rational induced
Bianchi Hecke system, without assuming a particular classical
J0(N) descent in advance. No priority claim is made.

## Proof

### A. Infinity type and the CM field

By quadratic automorphic induction (the self-twist characterization
of dihedral GL2 cusp forms), π=AI_{L/K}(θ) for an algebraic Hecke
character θ of L in the stated weight-one motivic normalization.
The two inducing characters are θ and θ^σ for
σ∈Gal(L/K); they are distinct by regularity/cuspidality. After
choosing an archimedean embedding, the infinity exponents of θ
at the two embeddings of L above each embedding of K are 0 and 1,
in some order. Equivalently one may take the compatible algebraic
Galois characters and the two distinct Hodge–Tate weights in the
convention where the cyclotomic determinant has weight one.

By the Artin–Weil theorem on algebraic Hecke character infinity
types (Molin–Page, arXiv:2210.02716, §4, citing the original
sources), these exponents lift from the maximal CM subfield of L.
If L were not CM, its only possible maximal CM subfield would be
K: its degree is four and it already contains K. A norm-lift from
K would have equal exponents on both embeddings over each
embedding of K, contradicting regularity. Hence L is CM.
As it contains an imaginary quadratic field K, it equals K·L^+:
the real quadratic field L^+ intersects K in Q and their
compositum already has degree four. Thus L is biquadratic, with
a second imaginary quadratic field M.

Label the embeddings of L by pairs of signs on K and M. Write
the exponents n_{++}, n_{+-}, n_{-+}, n_{--} in {0,1}. Regularity
gives n_{++}+n_{+-}=n_{-+}+n_{--}=1. Purity of an algebraic Hecke
character on a CM field gives equality of the sums on
complex-conjugate pairs, so
n_{++}+n_{--}=n_{+-}+n_{-+}=1. For this degree-four case the same
equality follows by applying the type to a non-torsion totally
positive unit of the real quadratic subfield R, raised to a power
congruent to 1 modulo the conductor. Thus n_{++}=n_{-+} and
n_{+-}=n_{--}: the type depends only on the sign on M. Choose
the labeling of M's two embeddings so that the type is the pullback
of (1,0) along Norm_{L/M}, replacing θ by its conjugate if necessary.

For precision, use ideal-character convention consistent with good
arithmetic Frobenius eigenvalues. For a principal ideal (α) with
α congruent to 1 modulo the conductor, θ((α)) is the specified
Norm_{L/M}(α) or its conjugate depending on the selected type.
If an idèle-class convention uses the inverse Artin map, invert the
archimedean and ideal-character convention together. We keep
the one whose polynomial is X²−a_P X+Norm(P). The two possible
choices of complex embedding only interchange θ and its conjugate;
they do not affect the class-field argument below.

### B. Class-number bound and field of values

Choose a rational prime p splitting completely in L and outside
the finite exceptional set. Let \(\mathfrak Q\) be a degree-one prime of L over
p, P=𝔔∩K and q=𝔔∩M. Put z=θ(𝔔). Automorphic induction at the
split prime P gives

  z²−a_P z+p=0,

so [Q(z):Q]≤2. Take a positive integer m which kills the ray
class of 𝔔 modulo the conductor; 𝔔^m=(α) with α congruent
to 1 modulo the conductor. Because the infinity type is the
M norm type, z^m=Norm_{L/M}(α) (or its complex conjugate). Its
ideal in M is q^m (or qbar^m). These are distinct from any
rational principal ideal, since p splits in M and q≠qbar.
Thus z^m belongs to M but is not rational. Therefore
Q(z^m)=M⊂Q(z) and z∈M. Ideal factorization of z^m then shows
(z)=q (or qbar), so q is principal.

Every Artin class of Gal(H_M L/L) occurs as Frobenius of a
degree-one prime of L: apply Chebotarev to the normal closure
over Q, taking an element fixing L and restricting to the
prescribed automorphism. A rational prime realizing this
conjugacy class splits completely in L; choose a prime in
the normal closure with the specified Frobenius element.
Since its prime q in M is principal by the preceding calculation,
its Frobenius on H_M is trivial. Thus Gal(H_M L/L) acts
trivially on H_M, and H_M⊂L. In particular
h(M)=[H_M:M] divides [L:M]=2.

The same argument with the finite ray class field of L, rather than
H_M L, gives a degree-one prime of L (over a rational prime
splitting completely in L) in every ray ideal class. Its
θ value belongs to M as above. Every ideal prime to the conductor
differs from one of these representatives by a principal ideal
congruent to 1 modulo the conductor, whose θ value is in M by
the infinity-type relation. Thus all ideal-character values
of θ belong to M.

### C. Geometric character and descent when h(M)=1

By complex multiplication, there is an elliptic curve C0 over
H_M with maximal CM order O_M and Hecke character θ0 of
M-norm infinity type after restriction to L. All CM endomorphisms
are defined over L, which contains M and H_M. The character may
be chosen using either embedding of M, so choose the one matching
the type of θ. Its values belong to M (main theorem of CM,
or equivalently the one-dimensional M-linear Tate character).

If h(M)=1, choose C0 over Q with rational j for O_M and
view it over K and L. It is CM by M and its Hecke character over L
has the same infinity type and values in M. Since θ/θ0 has zero
infinity type, it is finite order; denote its Galois realization
on G_L by η. It takes values in the roots of unity μ(M).
Cyclotomic determinant of both induced two-dimensional
representations implies η^σ=η⁻¹ on G_L. In addition, for
s∈G_K\G_L, the determinant of an induced representation at s
is minus the inducing character evaluated at s². Thus equality
of determinants gives η(s²)=1.

The action of G_K on Aut(C0,0)=μ(M), viewed geometrically, is
trivial on G_L and complex conjugation (inversion) on s outside
G_L. Consequently η extends as a crossed 1-cocycle c on G_K
with values in μ(M): put c(h)=η(h) for h∈G_L and c(s)=1.
The consistency of this definition is exactly
η(shs⁻¹)=η(h)⁻¹ and η(s²)=1. This is easily checked on the two
cosets. By the classification of twists of an elliptic curve
by H¹(G_K,Aut(C0,0)), c defines an elliptic curve C/K.
Choose the inverse cocycle if needed according to the selected
CM embedding/action convention, so that the inducing
character of C is θ. Thus its representation is Ind_{L/K} θ,
and by automorphic induction its Euler factors, hence its
L-function, agree with π.

When μ(M)=±1 this cocycle is an ordinary quadratic character
of G_K. When M=Q(i) or Q(√−3), it is a quartic/sextic CM
twist in this general crossed-cocycle sense.

### D. Restriction surface when h(M)=2

Choose C0 over H_M=L with maximal CM order O_M and the matching
M-norm character θ0. The same finite-order quotient η=θ/θ0
takes values in μ(M)=±1 (the fields with extra units have class
number one). Twist C0 over L by this quadratic character,
giving C/L with Tate characters θ and its M-conjugate barθ.
Weight-one purity in this normalization gives θ·barθ equal
to the cyclotomic character, whereas the determinant of
Ind_{L/K}θ on G_L is θ·θ^σ. Hence barθ=θ^σ.

The restriction of scalars A=Res_{L/K}C has dimension two.
Over an algebraic closure of the coefficient field its Tate
representation is

  Ind_{G_L}^{G_K}(θ ⊕ θ^σ)
       ≅ (Ind_{G_L}^{G_K}θ) ⊕ (Ind_{G_L}^{G_K}θ).

This gives L(A,s)=L(π,s)^2, also at bad finite places by the
local class-field/induction description (one may choose a
different coefficient prime from the place under consideration).

There is no elliptic curve over K realizing π. Indeed if E/K
had this representation, Faltings and the preceding construction
would make E geometrically isogenous to the CM elliptic curve C
(a constituent of A over an algebraic closure of K), so E has
CM by some order O in M. Its j-invariant lies in K. The degree
[Q(j):Q] is the ring class number h(O), a multiple of h(M)=2
(the proper ideal class group of O surjects on Cl(O_M)). Hence
h(O)=2, since [K:Q]=2. All singular moduli of an order of class
number two are real: complex conjugation acts by inversion
on the ideal class group of order two, fixing each CM j-value.
This forces j∈K∩R=Q, contradiction to degree two.

Finally A is K-simple, since a dimension-one K-isogeny factor
would furnish such an E. Faltings identifies the scalar extension
of End_K^0(A) to an algebraic closure of any coefficient field
with the centralizer of the absolutely irreducible rank-two
constituent occurring twice, namely M2. Thus End_K^0(A) is a
central simple Q-algebra of degree two, and simplicity of A
makes it division. This is the asserted quaternion algebra.
Its real ramification and a polarization description have not
been determined by this argument.

## Sources and scope relative to previous results

* Quadratic self-twist characterization / cyclic base change
  and automorphic induction: Arthur–Clozel, Simple Algebras,
  Base Change and the Advanced Theory of the Trace Formula
  (1989). For the specific imaginary-quadratic GL2 formulation
  see also the introduction on the dihedral case in the literature
  on Galois representations of Bianchi forms.
* Pascal Molin and Aurel Page, Computing groups of Hecke
  characters, arXiv:2210.02716, §4 (Artin–Weil theorem on
  algebraic infinity types).
* Main theorem of complex multiplication for elliptic curves;
  standard CM theory of singular moduli, ring class fields,
  CM Tate characters and their twists.
* J. E. Cremona, Abelian varieties with extra twist, cusp
  forms, and elliptic curves over imaginary quadratic fields,
  JLMS 45 (1992), 404–416, DOI 10.1112/jlms/s2-45.3.404.
  Already gives the class-number-one/two CM phenomenon and
  explicit constructions for Q-simple classical J0(N) factors
  with extra twist.
* J. Cremona, L. Dembélé, A. Pacetti, C. Schembri, J. Voight,
  On rational Bianchi newforms and abelian surfaces with
  quaternionic multiplication, arXiv:1907.12103, DOI
  10.1007/978-3-030-80914-0_11 (2022), §2 and §8:
  records earlier CM examples including M of discriminants
  −15, −24 (field −6), and −35; their CM realization
  phenomenon was already known.
* The present direct argument starts on the induced Hecke
  character rather than assuming a specific classical extra-twist
  factor. It is a complementary derivation and a constructive
  framework for the CM comparison step, not a claim to have
  discovered the known class-number phenomenon.

Review status: internal mathematical audit of the proof; not peer-reviewed. The theorem is a direct derivation within the known dihedral/CM scope. A literature search found previous closely related constructions and class-number restrictions, so priority is deliberately left unclaimed.
