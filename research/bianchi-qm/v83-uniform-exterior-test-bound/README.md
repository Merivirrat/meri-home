# A uniform finite test-prime count for cyclic cubic residual comparison

A corollary of v80's equivariant Livné theorem gives an explicit
bound on the **number of actual number-field primes** needed for
comparison when the common residual field is cyclic cubic. It also
gives a Hecke-only finite twisted-base-change test, without knowing
an abelian or rational classical source. The bound is not a bound
on the largest prime norm. The ordinary theoretical comparison and
twist/base-change criterion are classical; no worldwide-priority
claim is made for this optimization.

## 1. Statement

Let K be a number field, S a finite set of places including dyadic
and archimedean places, and L/K a cyclic cubic extension unramified
outside S. Let S_L be all places over S, and let M/L be the
compositum of all quadratic extensions unramified outside S_L.
By Kummer/class field theory and S-unit/S-class finiteness,

    V=Gal(M/L) ≅ F₂ⁿ,      Gal(L/K)=C₃.

The field M is normal over K since S_L is invariant. Write
V≅F₂ᵃ⊕(F₄)ᵇ as F₂[C₃]-module; the nontrivial two-dimensional
irreducible module is denoted F₄ and n=a+2b. Equivalently

a=dim_F₂ K(S,2),
where K(S,2) denotes the quadratic squareclasses unramified outside S:
restriction and norm identify invariants of L(S_L,2) with K(S,2)
because [L:K] is odd (respect real places, if any, included in S).

There exists an effectively selectable set T_K of primes of K,
all outside S and **split in L**, of cardinal at most

    B(a,b)=a+C(a,2)+C(a,3)+(a+1)b²+2C(b,3)−a·C(b,2). (1)

For any two continuous two-dimensional representations of G_K
over a common finite extension of Q₂, both unramified outside S,
with equal determinant globally, and whose restricted residual
traces on G_L are zero and residual determinants one, equality of
both characteristic polynomials at all primes in T_K implies
equality of their characters on G_L. If the restrictions are
absolutely irreducible, they are isomorphic on G_K: the difference
is a scalar character of C₃ and equal determinant forces trivial.
This applies in particular when the common semisimple residual
field is exactly L with image C₃ and cyclotomic determinant.
The set is chosen using only K, S and L, independent of the two
input representations or their Hecke coefficients.

This count uses both the invariant-rank and exterior-rank
parts of v80 with an explicit structured deficient-rank test set.
The simpler invariant-full-rank bound is the same expression
without the final subtractive term; §2 proves that the full
ordinary quadratic rank follows automatically in that case.
For example:

| n | a | b | ordinary full cubic polynomial dimension | bound B(a,b) |
|---|---|---|---|---|
| 4 | 2 | 1 | 14 | 6 |
| 5 | 3 | 1 | 25 | 11 |
| 7 | 3 | 2 | 63 | 20 |
| 8 | 4 | 2 | 92 | 30 |
| 8 | 2 | 3 | 92 | 26 |
| 10 | 2 | 4 | 175 | 47 |

The comparison is with the usual elementary upper bound obtained
by choosing one point per independent ordinary cubic monomial;
ordinary noncubic comparisons can also sometimes use fewer primes
by counting several primes of L over one K prime.

## 2. Proof of the test count and effective selection

Let P_d(V) denote the space of Boolean polynomials of total degree
≤d vanishing at 0. For v∈V, write ev_v for evaluation as a linear
functional on P_d(V). The ev_v span the full dual. The C₃ orbit
of any such evaluation is induced by the conjugation orbit of v.
Indeed, the conjugacy class in Gal(M/K) of v∈V is exactly its
C₃ orbit, since V is abelian. Chebotarev realizes each orbit by the
Frobenius of some prime P of K outside S; this P splits in L
because its image in Gal(L/K) is trivial. The three primes over
P in L supply the three conjugates of the evaluation (they coincide
if the orbit has one point). We can choose a prime for each selected
orbit by enumerating primes and computing Frobenius or quadratic
residue symbols in the finite field extension M/L. The procedure
terminates by Chebotarev. This provides existence and a direct
effective algorithm, though it makes no bound on the largest
norm needed.

Write

    d_inv=dim P₃(V)^C₃
         =a+C(a,2)+C(a,3)+(a+1)b²+2C(b,3).

These follow from the degree filtration, whose associated graded
pieces are exterior powers of V*, exactness of invariants for the
odd-order group, and eigenvalue multiplicities 1:a, ζ:b, ζ²:b
over F₄, as in v80. Note that the pairing of the invariant
polynomial subspace with the invariant dual is perfect by Reynolds
averaging.

Choose greedily at most d_inv orbits whose Reynolds-summed
evaluation rows span the invariant dual of P₃. At every step
some orbit increases rank unless the invariant dual is already
spanned, because the ordinary evaluations span the full dual and
Reynolds projection maps onto invariants. We now prove that
**for C₃ this condition alone already implies full ordinary
quadratic completeness** on the same orbits. Therefore no extra
primes are needed to meet the full nonquadratic precondition of
v80 in the invariant-full-rank case.

Let W₂ be the subspace of P₂(V) vanishing on the union of selected
orbits. It is stable under C₃ by construction. If W₂≠0, extend
scalars to F₄ and choose a nonzero eigenvector f for a character λ
of C₃ (the generator is semisimple of order3). If λ=1, f is an
invariant polynomial of degree≤3 vanishing at all test points,
contradicting the invariant-full-rank condition, which remains
injective after scalar extension. If λ≠1, choose a point v∈V with
f(v)≠0. Such a point is not fixed by C₃, because evaluating the
eigenrelation at a fixed point would give f(v)=λf(v).

Over F₄, the eigenparts of V⊗F₄ for ζ and ζ² are Galois conjugate.
Since v is an F₂-rational vector with nonzero nontrivial part,
its projections to both these eigenparts are nonzero. In
particular a linear form ℓ on V⊗F₄ of the reciprocal character
λ^{-1} can be chosen with ℓ(v)≠0: a dual eigenform of character
λ^{-1} pairs nontrivially with the λ-vector eigenspace, and all
linear forms on that eigenspace occur. Then fℓ is a nonzero
C₃-invariant Boolean polynomial of degree≤3, vanishing on all
selected orbits since f does. This again contradicts invariant
completeness. Thus W₂=0. The proof uses specifically the pair of
Galois-conjugate nontrivial characters of C₃ and does not claim
the implication for arbitrary odd groups.

We have established both full ordinary degree≤2 rank and full
invariant degree≤3 rank, the two conditions of v80 (with zero
missing invariant space), using at most d_inv primes. When
invariant cubic rank is deficient in general, this
argument does not imply full quadratic rank: v80's additional
exterior-rank obstruction still requires verifying the
nonquadratic precondition separately.

This proves the simpler bound d_inv. We now reduce it further
using an explicit exterior-rank obstruction when a≥1,b≥2 (if
a=0 or b≤1 there is no subtractive term).

## 2.1 An explicit uniform exterior-rank improvement

Choose fixed coordinates t_1,…,t_a on the trivial summand and
b coordinate pairs (x_i,y_i) on the F₄ planes, with the same
order-three action (x,y)→(y,x+y) on every pair. Let

    h_ij=x_i y_j+y_i x_j,       1≤i<j≤b.

These degree-two polynomials are C₃-invariant since the simultaneous
action on each pair is a determinant-one matrix. Let Z₀ be the
common zero set of all h_ij: every nonzero pair lies on the same
F₂-line. It is the union of the three b-dimensional subspaces
x=0, y=0, and x=y. Let Z⊂V consist of all points with all t=0,
together with all points whose nontrivial-plane coordinates lie
in Z₀. This set is C₃-stable.

We claim that the exact kernel of ordinary degree≤3 evaluation on Z
is

    W=span_F₂{ t_k h_ij : 1≤k≤a, 1≤i<j≤b }.        (2a)

First, any degree≤2 Boolean polynomial in the plane coordinates
vanishing on Z₀ has zero constant, purely-x, purely-y, and linear
terms, by restricting to y=0 and x=0 (each of these is a full
binary vector space). Its remaining expression is Σ A_ij x_i y_j.
Restricting to x=y forces A_ii=0 and A_ij=A_ji, by independence of
squarefree linear and quadratic monomials. Thus the kernel is
exactly the span of h_ij, and the degree≤1 kernel is zero.
Now write any degree≤3 polynomial vanishing on Z as a sum of
squarefree t-monomials with coefficients in the plane coordinates.
The coefficient independent of t vanishes identically, because
Z includes the entire t=0 slice. Every coefficient of nonzero
t-degree d vanishes on Z₀: for each plane point in Z₀ the polynomial
is zero at every possible t tuple, hence each coefficient is zero.
For d≥2 its degree is ≤1, so the coefficient is identically zero.
For d=1 it has degree≤2 and hence belongs to span h_ij. This
proves (2a). Its independent monomials give dim W=a·C(b,2),
and all of W is invariant, with no nonzero quadratic. The proof
is linear over F₂ and works after every field extension of
characteristic two.

The top cubic form of any nonzero f∈W over any such field is

    ω=Σ_k t_k∧q_k,       q_k=Σ_{i<j} A^k_ij(x_i∧y_j+x_j∧y_i).

At least one q_k is nonzero. The b×b coefficient matrix A^k is
alternating (symmetric, zero diagonal in characteristic two); a
nonzero alternating matrix has rank at least two. The full
alternating bilinear matrix of q_k on the 2b-dimensional plane
subspace is block [[0,A^k],[(A^k)^t,0]], so its rank is at least
four. Contracting ω with the vector dual to that fixed coordinate
t_k gives exactly q_k. A decomposable three-form has contraction
by any vector of rank at most two, so ω cannot be decomposable,
even after scalar extension. We also obtain a stronger exclusion:
ω cannot be divisible in the exterior algebra by any nonzero
linear form ℓ in the nontrivial plane-coordinate subspace. If
ω=ℓ∧η, contraction by the fixed t_k-dual (zero on ℓ) would give
q_k=ℓ∧ι_tk η, of rank at most two, contradiction.

Select greedily at most d_inv−a·C(b,2) C₃-orbits in Z whose
Reynolds-summed rows span the full invariant evaluation space
of Z. This dimension is exactly d_inv−dim W by (2a), so the
invariant kernel on our selected test orbits is precisely W.
The ordinary degree≤2 kernel is zero as well: otherwise extend
scalars to F₄ and choose a nonzero quadratic-or-lower eigenpolynomial
f vanishing on the selected orbits. Its character cannot be trivial
since W has no quadratic. As above, a reciprocal nontrivial
linear eigenform ℓ can be chosen nonzero at a point where f is
nonzero. Then the nonzero invariant polynomial fℓ of degree≤3
belongs to W. Its leading cubic must be nonzero (W has no lower
degree elements) and divisible in the graded exterior algebra
by ℓ, which is precisely what we excluded. Contradiction. Thus
these selected orbits meet the ordinary nonquadratic condition,
and every nonzero missing invariant cubic is excluded by the
exterior-rank condition of v80. Chebotarev gives one actual K
prime per selected orbit as before. This proves the bound (1).

The independent finite-space script `verify-construction.py`
checks six small (a,b) including (3,2),(4,2),(2,3),(2,4): the
ordinary cubic kernel has exactly the stated dimension, the
invariant greedy selected orbit count equals (1), and the
selected orbits have full quadratic rank. The proof above is
uniform and is not inferred from these numerical examples.

At all selected primes of K the three primes of L have residue
degree one, so their Frobenius characteristic polynomials are
exactly those supplied at the K prime, not newly inferred data.
Apply the equivariant comparison on G_L. If the restrictions
are absolutely irreducible, the one-dimensional Hom_{G_L}
space carries a character of Gal(L/K), making one full
representation the other's scalar twist. Equality of determinants
and odd order force this character trivial, finishing the proof.

## 3. Application: finite Hecke-only twisted-base-change test

Let K be imaginary quadratic, c its nonidentity conjugation, and
ρ a rational weight-two Bianchi system with trivial central
character and strongly irreducible non-dihedral projective
monodromy. Suppose the residual semisimplifications at 2 of
ρ and ρ^c have common cyclic cubic field L (the exact fields can be
certified by the class-field procedure studied in v31/v81; simply
claiming finite parity agreement is not enough). Work over a
common finite 2-adic splitting coefficient field; scalar extension
does not change the rational Hecke traces. Let S contain both
representations' ramified places, 2 and the archimedean places.

If ρ^c is a scalar twist of ρ, equal cyclotomic determinants force
the twisting character δ to be quadratic. It is unramified
outside S because both representations are. Enumerate its possible
classes in the finite K(S,2) squareclass space. Twisting by δ does
not change residual semisimplified trace at 2, so the **same**
test set of (1) works for every candidate δ: one need only compare

    a_{cP}(ρ) = δ(P) a_P(ρ),       P∈T_K.       (2)

All entries in (2) must be actual signed Hecke coefficients at P
and cP, not predictions from a putative geometric model. If a
conjugate prime is not already stored, compute its actual Hecke
coefficient. At a zero trace the other coefficient must be zero;
at a nonzero trace, reject unequal squares, otherwise (2) is just
a linear sign equation over F₂ in the basis of K(S,2). Thus the
candidate search can be linear rather than enumerative. A matching
character proves global twist equivalence by the theorem; if none
exists, it proves global failure of twist equivalence, not merely
failure to locate rational classical coefficients in a table.

The last automorphic step is established: Cremona–Dembélé–Pacetti–
Schembri–Voight, *On rational Bianchi newforms and abelian surfaces
with quaternionic multiplication*, arXiv:1907.12103, Remark6.6,
explicitly invokes Lapid–Rogawski, *On twists of cuspidal
representations of GL(2)*, Forum Math.10 (1998), 175–197, and
Ramakrishnan, *Modularity of the Rankin–Selberg L-series, and
multiplicity one for SL(2)*, Ann.Math.152 (2000), 45–111. The
criterion says twist equivalence of a Bianchi form with its
conjugate forces twisted base change or induction of a character;
the latter is excluded by the non-dihedral hypothesis. Conversely
a twisted-base-change form is projectively conjugate invariant.
Thus this is a rigorous decision procedure for the twisted-base-
change property in the specified common residual C₃ setting.
It does not replace the exact residual-field check. Different
residual fields immediately obstruct twist equivalence at 2.
The test proves existence of a classical source but does not
recover that source's Hecke label or claim its coefficients rational.
The classical source is weight two and may have nonrational
coefficients; v14's abelian-occurrence theorem handles any such
finite-order twist of a classical base change via the modular
abelian variety and Weil restriction.

For completeness, here is a direct Galois-and-idele explanation of
the finite-order descent step in the strongly non-dihedral case.
If ρ^c≅ρ⊗δ then δδ^c is a self-twist, necessarily trivial: a
nontrivial scalar self-twist would yield an intertwiner commuting
projectively with a dense PGL₂ image. Thus δ is invariant. Since
K is imaginary, complex conjugation has order two and splits
G_Q/G_K. An intertwiner T of the projective conjugate system has
T²=1 projectively, again by density, and extends the projective
representation to G_Q. On the idele class group C_K, the fixed
subgroup C_K^c is precisely the image of C_Q by idelic Hilbert 90.
The restriction of δ to C_Q is trivial on norms, so by class
field theory is either trivial or χ_K. The latter would force
a_P=0 at every good inert rational prime p (the p-uniformizer
evaluates to −1 under δ while the trace is fixed by conjugation).
For such p the extended projective Frobenius would satisfy g⁴=1:
its square acts as projective Frob_P of trace zero. This is a
closed conjugacy-invariant condition on the nonidentity coset of
G_K in G_Q, hence would hold on that whole coset by Chebotarev.
Its image is Zariski dense in PGL₂ (a translate of the dense
G_K image), contradiction with the proper closed condition g⁴=1.
Thus δ is trivial on C_K^c. The identity component of C_K is
C×/O_K^× (the finite-idele quotient is profinite; K× is discrete
in finite ideles because its intersection with integral units is
finite). Conjugation acts trivially on the positive real part and
by inversion on its circle; H¹(C₂,C_K^0)=0 by the surjectivity of
squaring on the circle. Hence every fixed class of the profinite
A=C_K/C_K^0 lifts to a fixed class of C_K. The character δ is
trivial on A^c, so θ(ca/a)=δ(a) defines a continuous finite-order
character on the closed subgroup (c−1)A. Choose an open subgroup U
of A whose intersection with (c−1)A lies in the kernel of θ;
the resulting character of a subgroup of the finite abelian
quotient A/U extends to that quotient. Pulling back gives a
finite-order ψ with ψ^c/ψ=δ. The twist π⊗ψ is conjugate invariant;
cyclic base-change descent gives a classical source of the same
weight. This reproduces the known criterion in the case at hand;
it is not asserted as a new result.

The quantitative novelty here is only the explicit test-prime
selection bound (1), using v80's equivariant quadratic/cubic and exterior-rank
structure. This does not solve generalized Eichler–Shimura in
the genuinely non-base-change case. In that case (2) may fail,
providing a rigorous classification but not geometric occurrence.
