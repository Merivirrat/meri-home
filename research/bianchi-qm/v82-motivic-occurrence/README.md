# From one geometric tensor occurrence to weight-one abelian realization

This note isolates sufficient *geometric* inputs for the remaining
non-dihedral rational-weight-two Bianchi occurrence problem. It
combines established coniveau/intermediate-Jacobian, André-motive,
and Faltings results with a labelled-Hodge-weight argument that
precludes hidden parallel rank-two constituents of higher Hodge
level. The main new reduction is the tensor-motive criterion in
Section 3. None of these statements proves that an arbitrary
Bianchi form supplies the required geometric input. No worldwide
priority claim is made for these formulations.

## 1. Conventions and the target

Let K be imaginary quadratic, and let ρ_ℓ be the rational
weight-two Bianchi compatible system in our covariant Tate-module
convention, with determinant the ℓ-adic cyclotomic character χ.
Assume strong absolute irreducibility on every finite extension
(the non-dihedral case); for the adjoint or tensor no-go results
assume the projective algebraic monodromy is PGL₂. The geometric
cohomological convention is r_ℓ=ρ_ℓ^∨. The de Rham filtration jumps
of r_ℓ are 0 and 1 at each labelled embedding of K into Q̄ℓ, in
the usual cohomological Hodge convention. Statements about H¹
below use r_ℓ; duality then gives the desired covariant Tate-module
occurrence of ρ_ℓ. The adjoint has jumps −1,0,1 in either convention.

These local conditions need only hold at the *one* coefficient
prime used in the occurrence test. For weight-two Bianchi forms
there is a density-one set of such primes by Allen–Calegari–
Caraiani–Gee–Helm–Le Hung–Newton–Scholze–Taylor–Thorne,
*Potential automorphy over CM fields*, Ann. Math.197 (2023),
Lemma7.1.10 and definition of a very weakly compatible system in
§7.1, together with their displayed formula for H_{π,τ}. Thus no
recent all-ℓ local-global comparison preprint is needed when using
one of these primes. A statement at an arbitrary other prime must
separately ensure the expected labelled de Rham weights.

We use the already verified occurrence/descent result v14/v28:
if ρ_ℓ restricted to a finite extension of K occurs in the
coefficient-extended Tate module of an abelian variety, then
Weil restriction and Frobenius reciprocity give an occurrence
over K. Faltings and rational-character descent isolate a simple
abelian factor with rational endomorphism center and Schur
multiplicity one or two. The result is an elliptic curve or a
full quaternionic abelian surface realizing the rational system.
One-prime equality then gives compatible good Euler polynomials
at every coefficient prime. No merely finite Frobenius match is
called an occurrence in this note.

## 2. Exact geometric coniveau bridge (unconditional once input supplied)

The following are equivalent for ρ_ℓ under these assumptions:

(A) The desired elliptic/QM occurrence over K.

(B) Over some finite L/K there is a smooth projective X/L and some
n≥0 such that r_ℓ|G_L is a constituent, after coefficient extension,
of the deepest geometric coniveau piece

    N^n H^{2n+1}_ét(X_{L̄}, Q_ℓ(n)).

Here geometric coniveau is the sum of images of Gysin maps from
resolution(s) of subvarieties of codimension at least n, or the
classes supported on them. It is not merely the Hodge coniveau.
Theorem A of Achter–Casalaina-Martin–Vial, *Distinguished models
of intermediate Jacobians*, JIMJ19 (2020), 891–918, constructs a
distinguished abelian variety J/L whose H¹ is exactly this piece,
with a split inclusion in H^{2n+1}(X)(n). There is no bound
2n+1≤dim X in this improved result. Proposition1.1 gives an
explicit curve correspondence spanning the piece. Thus (B)
implies (A) by the occurrence/descent theorem. Conversely (A)
gives (B) with n=0 and X equal to the realizing abelian variety.
A single coefficient prime suffices. One can equivalently ask
for a nonzero occurrence in the image of an actual correspondence
from a curve, instead of the entire coniveau space.

The precise place of the open conjectures is now visible:

* A Fontaine–Mazur occurrence assertion might place r_ℓ in an
  étale H^m(X)(n). Purity and weight one force m−2n=1. The good
  characteristic polynomials of the rational Bianchi system are
  monic with integral coefficients (trace integral, determinant
  q): on r these are for geometric Frobenius, matching arithmetic
  Frobenius on its dual ρ. Moreover Hom(r,Q_ℓ(−1))≅r by the
  determinant, so the effectivity condition holds at every such
  good prime in the sense of ACMV. If one uses their formulation
  requiring all unramified primes, also impose effectivity at any
  other unramified primes of the particular restriction; this
  does not follow merely from good-prime traces. The generalized
  Tate conjecture at this one X, degree m, and index n identifies
  the span of effective subrepresentations with geometric coniveau,
  giving (B) for an actual effective subrepresentation. If r is
  only defined over coefficient extension E/Q_ℓ, take the sum of
  all coefficient conjugate subspaces over a finite Galois extension
  E large enough to define the embedding, and descend this invariant
  subspace to Q_ℓ. It is semisimple as a sum of simple subrepresentations;
  rational traces and strong irreducibility make all conjugates
  isomorphic to r. Thus this descended subrepresentation has the
  same effectivity and suffices for the one-subspace formulation.
  If only a subquotient occurrence is known, one additionally needs
  semisimplicity of that cohomology or a sufficient stronger
  generalized-Tate statement on semisimple subquotients. Semisimplicity
  of all smooth projective cohomology is not assumed or asserted here.
* A rational motivated projector whose Betti image has Hodge types
  (n+1,n),(n,n+1) permits the generalized Hodge conjecture for that
  image alone to put it into N^n_B. Betti–étale comparison for actual
  algebraic supports then yields the étale N^n occurrence. One needs
  a consistent projector and comparison of images, not just an
  unrelated Hodge structure with the same dimensions.

These are specializations of the geometric/Hodge/Tate coniveau
filtrations in [ACMV17, §1.2, equations (1.3)–(1.5)]. A weight-one
pure complex Hodge structure alone defines a complex abelian
variety by Riemann's theorem; this does not establish arithmetic
descent or a Galois occurrence. The next section bypasses the
generalized Hodge step in the abelian motivated setting.

## 3. Parallel-weight tensor-motive criterion

**Theorem.** Suppose that, at a coefficient prime as in Section 1,
r_ℓ occurs potentially as an absolutely irreducible constituent
of the ℓ-adic realization of a rational abelian André motive M
of *arbitrary* Hodge level (finite direct sums allowed). Suppose
M satisfies potential Tate endomorphism comparison at this ℓ:

    End_Mot(M_{K̄}) ⊗ Q_ℓ ≅ End_{G_L}(M_ℓ)

for a sufficiently large finite extension L/K containing the
field of definition of the occurrence and all geometric motivated
endomorphisms, with the potential Galois commutant stabilized
(e.g. connected ℓ-adic monodromy). Equivalently impose this
condition for all sufficiently large such extensions. The
natural comparison is the usual realization map. Then ρ_ℓ has
the desired elliptic/QM realization over K.

It suffices that M satisfy the Mumford–Tate conjecture, since M
is abelian motivated and the André theorem identifies its
geometric motivic group with its Mumford–Tate group. Equality
of the two groups after coefficient extension implies the stated
endomorphism comparison once connected monodromy is reached.
This theorem needs no a priori weight-one motivic projector and
no generalized Hodge conjecture; the actual tensor occurrence
and the potential endomorphism comparison are the assumptions.

### 3.1 Why a simple motive containing a parallel constituent has weight one

Work over an algebraic closure of K in the semisimple André
category, and choose a simple geometric motivated summand N of M
whose ℓ-adic realization contains r_ℓ after coefficient extension.
Enlarge L finitely so all projectors, all endomorphisms of N, and
the selected occurrence are defined, and all potential commutants
are stabilized as in the hypothesis. This is possible because
motivated morphisms are described by finitely many algebraic data,
and one needs only finitely many projectors and a basis of each
endomorphism space. We may also enlarge L to contain the normal
closure of the center field introduced below. Strong absolute
irreducibility preserves the occurrence upon further restriction.

An abelian André motive is an object of the tensor category generated
by cohomology of abelian varieties and Tate motives. Its ℓ-adic
realization is semisimple over every finite L by Faltings
semisimplicity of H¹: the identity component of the algebraic
monodromy of a finite direct sum of such H¹ is reductive, so
characteristic-zero tensor products, subobjects and quotient
objects are completely reducible (and one can average over the
finite component group). The potential Tate comparison on M
restricts to N by taking the corner at its motivated idempotent.

Let D=End_Mot(N) be a finite-dimensional division algebra,
center F a number field, and s its Schur index, so [D:F]=s².
Then over Q̄ℓ the exact endomorphism comparison gives

    End_{G_L}(N_ℓ⊗Q̄ℓ) ≅ D⊗Q̄ℓ ≅ ∏_{ι:F→Q̄ℓ} M_s(Q̄ℓ).

Here tensor extension of the commutant is legitimate because
it is the solution of a system of linear equations in finite
dimension; finitely many of them determine the solution space.
Semisimplicity and the double-centralizer description now imply
that each central F-eigensummand is U_ι^{⊕s} for one absolutely
irreducible representation U_ι, and distinct central factors
are nonisomorphic. There is one embedding ι₀ for which
U_{ι₀}≅r_ℓ|G_L. Every labelled de Rham filtration of this fixed
ι₀-eigensummand therefore has jumps 0 and 1, each of multiplicity s.

The de Rham realization D_dR(N/L) is a filtered L-vector space
on which the central field F acts by filtered L-linear endomorphisms.
Since L contains a splitting field for F, it is the direct sum
of filtered central eigenspaces indexed by embeddings j:F→L.
For any one j, choose an embedding τ:L→Q̄ℓ extending the field
embedding ι₀∘j^{-1}:j(F)→Q̄ℓ. The local filtered comparison
at v|ℓ specified by τ identifies the j-eigenspace after scalar
extension by τ with the fixed ι₀-eigensummand of the ℓ-adic
realization, at that labelled embedding. This follows from
functoriality of the de Rham comparison with the motivated central
endomorphisms. Consequently this j-eigenspace has only the two
filtration jumps 0 and 1, each multiplicity s. This holds for
**every** j. Note that an assumption only at one embedding of L
would not give this conclusion; the parallel labelled weights
are essential.

At the chosen Betti embedding L→C, the Betti–de Rham comparison
shows that all first Hodge indices of N lie in {0,1}, both nonzero.
N is pure, and Hodge symmetry forces its weight to be 1. Thus
its Betti Hodge structure is polarizable and effective of weight
one. Its dimension is 2s[F:Q], but no rank bound on M was needed.

### 3.2 Effective weight-one abelian motives really are abelian H¹

We justify this arithmetic step instead of simply invoking the
complex Riemann existence theorem. Let P be any rational abelian
André motive over a number field L whose Betti realization is
polarizable of Hodge types (1,0),(0,1). First work over C. By
Riemann's theorem there is a complex abelian variety A with
H¹(A,Q) isomorphic to P_B. Both P_C and h¹(A) are abelian
motives, and André, *Pour une théorie inconditionnelle des
motifs*, Publ. Math. IHÉS83 (1996), Théorème0.6.2 proves all
Hodge classes on abelian varieties are motivated. This gives
full faithfulness of the Betti realization into polarizable
Hodge structures on the abelian motivated subcategory: morphisms
between direct summands of tensor powers of H¹ of abelian
varieties are Hodge classes of products with Tate twists and
projectors, hence motivated. Therefore the Hodge isomorphism
and its inverse are actual motivated morphisms over C.

For clarity, they can be spread to a finite extension of L. A
motivated correspondence is, by André's definition, represented
by finite data of the form p_*(α∪*β), with algebraic cycles α,β
on the relevant product with auxiliary smooth projective variety
and a polarization specifying the Lefschetz involution *. Take
a finitely generated extension of L̄ over which A, all auxiliary
varieties, polarizations, algebraic cycles, and finitely many
expressions for the isomorphism and its inverse are defined.
Use the full André category (all smooth projective auxiliary
varieties) throughout, so every such expression remains allowed
under the specialization. Spread these over a nonempty smooth integral finite-type base S
over L̄, shrinking so the varieties are smooth projective and
A is an abelian scheme. Take a geometrically connected open
component; the original complex point lies on it. Cycle classes
in the smooth projective families define parallel sections of
Betti local systems after shrinking (cycles can be spread flatly).
Cup products, pushforwards, and the Lefschetz involution are
compatible with base change, and are parallel on these local
systems: hard Lefschetz and the polarization determine the
primitive decomposition and inverses by linear algebra. Hence
the two motivated morphisms define parallel linear maps on the
relevant local systems. The equations for being inverse,
including the constant motivated projector of P, hold in the
original complex fiber and thus everywhere on the connected
complex base. They persist at a closed L̄-point of S, which
exists since S is nonempty of finite type over the algebraically
closed field L̄. The specialized algebraic-cycle expressions
are motivated correspondences realizing inverse maps there.
Since the motive category is faithful under realization, they
are inverse motivated morphisms. All specialized finite data
are defined over a finite extension L'/L. Thus

    P_{L'} ≅ h¹(A'/L')

as rational André motives, and in particular in the ℓ-adic
realizations. This uses motivated correspondences, not a claim
that arbitrary absolute Hodge cycles are algebraic, nor a
particular complex period point with unproved arithmetic field
of definition. The same spreading argument shows geometric
motivated morphisms between fixed varieties can be defined over
some finite extension of the original number field.

One can even descend P itself to h¹ of an abelian variety over L
up to isogeny. Make L'/L Galois. Consider B=Res_{L'/L} A'. Over
L' its motive h¹ is the direct sum of the conjugate abelian
h¹ factors. Take the direct sum of all conjugates of the
isomorphism P_{L'}→h¹(A') and the averaged inverses. Their
compositions on P are the identity, and both maps are Galois
invariant. By André's Scolie2.5 (motivated cycles over L are the
Galois-invariant geometric motivated cycles), they descend to
retraction maps between P and h¹(B)/L. The resulting motivated
idempotent on h¹(B) is an actual rational abelian endomorphism:
over L̄ this follows from full faithfulness of weight-one Hodge
structures for abelian varieties (equivalently the Lefschetz
(1,1) theorem for the corresponding divisor classes), and its
Galois invariance implies definition over L. The image up to
isogeny is an actual abelian variety C/L with h¹(C)=P. This is
the elementary motivic idempotent mechanism also used in
ACMV20, Theorem4.2. For the Bianchi result finite extension and
v28 alone are already sufficient.

Apply this to N in Section3.1, then apply the occurrence/
descent theorem to r_ℓ. This proves Section3's theorem. Moreover,
the rational trace of the Bianchi constituent, restricted to the
finite realizing field, allows v14's rational-character argument
on the simple abelian factor; it forces its center to be Q and
multiplicity one or two. In particular the simple *geometric*
motivated summand N, now an abelian h¹ and simple, has rank 2 or
4 in this rational-trace case, not arbitrarily large rank. This
last rank statement uses the earlier rational-character and
Albert-type classification, not only the Hodge-weight argument.

### 3.3 Actual scope

Commelin, *The Mumford–Tate conjecture for products of abelian
varieties*, Algebraic Geometry6 (2019), 650–677, Theorem10.3
shows the full category of abelian motives satisfying MTC is
Tannakian; Remark10.4 includes K3 surfaces, cubic fourfolds, and
various abelian varieties (including simple prime-dimensional
ones). Thus the theorem applies to actual single-ℓ occurrences
in **arbitrary tensor constructions** of any finite list of such
known motives, including their tensor powers, duals, Tate twists,
and direct summands. It still does not prove an occurrence in
such a list. Nor is MTC by itself an occurrence statement for
an external automorphic Galois representation.

## 4. A rank-rigidity criterion for higher adjoint/Asai occurrences

Here is a related reduction of v17: one need not know the ambient
K3-type object's transcendental rank in advance. Let P be a rational
polarizable abelian André motive over a number field with weight
zero and Hodge numbers h^{1,−1}=h^{−1,1}=1, all other Hodge types
(0,0). Assume its potential Tate endomorphism comparison at the
chosen ℓ (in particular, this holds if MTC is known). Suppose
Ad⁰ρ_ℓ potentially occurs as an absolutely irreducible constituent
in P_ℓ, with the regular labelled jumps −1,0,1 at every embedding.
Then after a finite extension the unique nontrivial simple Hodge
summand T has **rank exactly three** and T_ℓ is the whole adjoint.
Consequently the rank-three spin realization gives the desired
abelian geometry. More generally the rank statement holds for
any strongly absolutely irreducible constituent W having one
positive and one negative nonzero filtration jump at every
labelled embedding of compatible values 1 and −1, and the rest
zero. In the independent Asai case
W=(ρ_ℓ⊗ρ_ℓ^c)χ^{-1}, of rank four and assumed strongly
absolutely irreducible, this forces rank T=4 and the
two half-spin factors recover the original systems as in v17.

**Proof of the rank assertion.** By semisimplicity of polarizable
Hodge structures there is a unique simple summand containing the
one-dimensional nontrivial Hodge line; all other summands are
trivial Hodge structures of type (0,0). The André full faithfulness
makes these into actual geometric motivated projectors. After
finite extension they are defined over L, and the trivial motives
are constant (an isomorphism to Tate motives over the algebraic
closure is motivated and spreads). W, having nonzero Hodge–Tate
weights, occurs in the unique simple nontrivial T. Its endomorphism
algebra E is a field: restriction of a Hodge endomorphism of simple
T to its one-dimensional Hodge line injects the division algebra
End_HS(T) into C, so it is commutative. Define E and all projectors
over L. The one-dimensional highest de Rham filtration line F¹
then admits an injective field action φ:E→L. Under the labelled
embedding τ:L→Q̄ℓ the unique F¹ line carries the E-character τφ.

The E-eigensummands of T_ℓ⊗Q̄ℓ are G_L-stable. A nonzero
projection of the irreducible W to one fixed ψ-eigensummand is
injective, and it must contain the nonzero highest filtration
piece at *every* labelled embedding τ. Thus ψ=τφ for every τ.
Since every embedding of φ(E) extends to an embedding of L,
this forces E=Q. Now potential Tate endomorphism comparison
and semisimplicity yield End_{G_L}(T_ℓ)⊗Q̄ℓ=Q̄ℓ; hence T_ℓ is
absolutely irreducible. Therefore the occurrence is equality,
and rank T=rank W. This proof needs only the endomorphism
comparison, not the full structure theorem of the K3
Mumford–Tate group.

**Spin step in rank three.** The rational polarized weight-zero T
has a rank-three nondegenerate quadratic form after changing the
overall sign if necessary. The Hodge Kuga–Satake construction
produces over C a weight-one abelian Hodge structure H¹(A) on
the even Clifford regular module C⁺(T), of dimension four, with
right action of the rational quaternion algebra D=C⁺(T). Its
Hodge endomorphisms from this right action are actual rational
abelian endomorphisms. The identification of the left Clifford
algebra with the endomorphisms commuting with the right action
is a Hodge tensor isomorphism. The traceless subspace of the left
algebra is ∧²T≅T⊗det T; the polarization and an orientation give
T after trivializing the determinant (a rank-one type(0,0)
abelian motive, constant after finite extension). Since T is
abelian motivated, all these Hodge tensor identifications are
motivated by André. Apply the spread/specialization construction
of §3.2, preserving all these relations and right-endomorphism
actions, to obtain such A over a finite number-field extension.
On its covariant Tate module the commuting D action gives the
standard two-dimensional spin constituent σ (with multiplicity
2). The rank-three traceless adjoint representation is Ad⁰σ;
it agrees with Ad⁰ρ on the chosen finite extension. The
identification of invariant symmetric forms is unique up to scalar
by absolute irreducibility. Over Q̄ℓ make it an orientation-
preserving isometry by scale and, if needed, multiplying by −1.
The adjoint representation identifies PGL₂ with SO₃, so equality
of the adjoints gives projective equality of σ and ρ. The right
quaternionic action can be taken defined over the finite field of
definition (here a finite extension of K). The abelian polarization
and Morita decomposition for the indefinite quaternionic action
give cyclotomic determinant, as already in v14. Alternatively,
without a choice of spin similitude, projective equality gives a
scalar character σ=ρ⊗η; every labelled Hodge–Tate jump of ρ
and of σ is in the two Tate-module weights, forcing η to have
all labelled jumps zero. It is de Rham and unramified outside a
finite set, so local and global class field theory make it finite
order (smooth on ℓ-adic units at ℓ, finite inertia elsewhere,
then a global ray class character). Thus after at most a finite
further extension, the two actual representations agree. In the
exact determinant convention η²=1 directly. Apply v28 descent.

For rank four, the Hodge Kuga–Satake regular module has two
half-spin constituents after splitting the even Clifford center
and scalar algebra; over Q̄ℓ the group description is GSpin₄≅
{(g,h)∈GL₂²: det g=det h}, giving the projective factors of the
orthogonal tensor representation. For the independent-factor
Asai input, the factors are projectively ρ and ρ^c up to swapping,
exactly as in v17; the same finite-character and descent argument
applies. The required Clifford Hodge correspondences are motivated
by abelianity of T and spread as above. We do not claim an Asai
occurrence merely from automorphic induction or transfer.

**Scope.** P may be the primitive H²(1) of any projective K3
surface, or H⁴(2) of a smooth cubic fourfold; both are
abelian motivated by André and satisfy MTC (André 1996a,
Theorem1.6.1; Commelin 2019, Remark10.4). Thus an actual adjoint
subrepresentation, even without an a priori rational rank-three
projector, would suffice. This extends the rank-19 condition
of v17 to any K3-type ambient motive with known endomorphism
comparison. It also gives an explicit obstruction: a larger
transcendental rank in such an ambient motive cannot conceal the
parallel rank-three adjoint. For a K3 the rank-three case forces
geometric Picard number19. For a cubic fourfold, full H⁴ has dimension23 and it
forces the rational (2,2) part of full H⁴ to have dimension20. Rank-four Asai
forces the corresponding ranks18 and19. These are conditional
on actual occurrence, not existence of a new arithmetic surface.

## 5. No-go for rational elliptic tensor constructions

**Theorem.** Let E_1,…,E_m be elliptic curves over Q, including
possibly CM curves. Suppose a strongly absolutely irreducible
rank-two covariant system ρ with determinant χ and projective
monodromy PGL₂, restricted to K, occurs after a finite extension
L/K as a constituent of tensor constructions of the Tate modules
of these rational elliptic curves and Tate objects (allow finite
direct sums, duals, tensor products, scalar extension and
subquotients). Then it is a quadratic twist of the restriction
to K of one of the rational non-CM elliptic-curve systems.
In particular a genuinely non-(twisted)-base-change Bianchi
system cannot be manufactured by these tensor operations alone.

**Proof.** Enlarge L Galois over K so the joint algebraic
monodromy of the product is connected and all geometric
isogenies/endomorphisms are defined. Replace the non-CM curves
by representatives of their distinct geometric isogeny classes.
Serre's open-image theorem for a non-CM elliptic curve makes
its connected derived ℓ-monodromy SL₂. A CM elliptic curve
contributes only toric connected monodromy. For geometrically
nonisogenous non-CM curves the joint connected derived group is
the independent product of the SL₂ factors: apply algebraic
Goursat to the semisimple factors. A diagonal projective link
between two would give equal projective two-dimensional systems
on a finite extension; because they have the same cyclotomic
determinant their ratio is a quadratic character. After one
more finite extension this yields isomorphic Tate modules and
Faltings gives a geometric isogeny, a contradiction. Equivalently
this is the usual independent monodromy theorem for products of
pairwise geometrically nonisogenous non-CM elliptic curves.

The connected reductive joint monodromy has derived simply
connected cover a product of these SL₂ factors. Over Q̄ℓ, an
irreducible two-dimensional representation nontrivial on the
derived group must be the standard representation of exactly
one of these simple factors and trivial on the rest (irreducibles
of a product are tensor products, and the smallest nontrivial
SL₂ dimension is two). The central connected torus acts by
scalars. A two-dimensional irreducible representation cannot
have trivial derived action (a torus has one-dimensional
irreducibles). Hence it agrees projectively on G_L with one
of the E_i. This applies to any tensor or subquotient in the
stated category because it remains an algebraic representation
of the joint monodromy; semisimplicity follows from Faltings.

Conjugate the projective maps so they agree on the normal
subgroup G_L. For g∈G_K the relation on g h g^{-1} with h∈G_L
implies that the quotient of the two projective images of g
centralizes their common dense PGL₂ image of G_L. That
centralizer is trivial, so the projective maps agree on all G_K.
Their ratio is now a scalar character of G_K; determinant equality
forces its square to be one, giving an actual quadratic twist
over K. Classical modularity, cyclic base change and automorphic
quadratic twisting identify it as twisted base change. ∎

More generally, if the connected derived monodromy of a proposed
joint geometric category has no simple factor of type A₁, there
is no nontrivial strongly absolutely irreducible rank-two
algebraic representation in it. This is a necessary monodromy
filter; the existence of an A₁ factor alone is not a sufficient
condition, because a central quotient may exclude its standard
representation. A Kuga–Satake spin lift is precisely an example
where a central lifting step matters. The theorem above does
not rule out using other geometric motives, abelian varieties
over K, or arithmetic construction of previously unknown
spin lifts. It explains why taking products and tensors of
rational elliptic curves cannot by itself reach genuine forms.

## References and exact remaining gap

* J. D. Achter, S. Casalaina-Martin, C. Vial, *On descending
  cohomology geometrically*, Compos.Math.153 (2017), 1446–1478,
  DOI 10.1112/S0010437X17007151, arXiv:1410.5376. Section1.2
  and Proposition1.3 give the three coniveau notions and actual
  curve correspondence.
* Same authors, *Distinguished models of intermediate Jacobians*,
  JIMJ19 (2020), 891–918, DOI 10.1017/S1474748018000245,
  arXiv:1611.07471v2. Theorem A, Proposition1.1, Proposition4.1,
  Theorem4.2 and Corollary4.4 give the strengthened descent and
  splitting of geometric coniveau. See also Theorem B for a
  Hilbert-scheme/Albanese geometric construction.
* Y. André, *Pour une théorie inconditionnelle des motifs*, Publ.
  Math. IHÉS83 (1996), 5–49, DOI 10.1007/BF02698643, Théorèmes
  0.3,0.4,0.6.2,0.6.3 and Scolie2.5. Definitive motivation of
  all Hodge cycles on abelian varieties and Galois descent of
  motivated correspondences.
* Y. André, *On the Shafarevich and Tate conjectures for
  hyper-Kähler varieties*, Math.Ann.305 (1996), 205–248,
  DOI 10.1007/BF01444219, Theorem1.6.1.
* J. Commelin, *The Mumford–Tate conjecture for products of
  abelian varieties*, Algebraic Geometry6 (2019), 650–677,
  DOI 10.14231/AG-2019-028, Thm10.3/Rem10.4,
  https://content.algebraicgeometry.nl/2019-6/2019-6-028.pdf.
* P. Allen et al., *Potential automorphy over CM fields*, Ann.Math.
  197 (2023), 897–1113, DOI 10.4007/annals.2023.197.3.2,
  https://www.math.uchicago.edu/~fcale/papers/Ramanujan.pdf,
  §7.1 definition and Lemma7.1.10; cf. Boxer et al., *The Ramanujan
  and Sato–Tate conjectures for Bianchi modular forms*, Forum Math.Pi
  13 (2025), DOI 10.1017/fmp.2024.29, Lemma6.1.5.
* J.-P. Serre, *Propriétés galoisiennes des points d'ordre fini des
  courbes elliptiques*, Invent. Math.15 (1972), 259–331;
  G. Faltings, *Endlichkeitssätze für abelsche Varietäten über
  Zahlkörpern*, Invent. Math.73 (1983), 349–366. The independent
  monodromy argument in §5 was given above rather than treating
  tensor powers as a source of new automorphic forms.
* For the arithmetic spin argument and previous explicit rank-three/
  rank-four equivalences see v17 and its references to Deligne,
  Madapusi Pera, McAndrew, and the Kuga–Satake construction.

The hardest remaining step is still supplying an actual
geometric occurrence, not proving a new comparison once it is
supplied. Theorems above show exactly what would suffice: one
coefficient prime in deepest geometric coniveau, or in an
abelian tensor motive with potential Tate endomorphism comparison,
or a K3-type adjoint/Asai occurrence in a known motivic setting.
Mere automorphic functoriality, Frobenius signatures, or the
existence of a complex Hodge structure cannot substitute for
these inputs. There is no direct proof of arbitrary non-dihedral
Bianchi occurrence here.
