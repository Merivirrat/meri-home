# Polynomial-conductor squared-Hecke test for the twisted-base-change branch

The previous explicit Chebotarev/adjoint-order test gives a
numerical but enormous finite stopping bound for the genuine
versus twisted-base-change question. A classical analytic
method gives much better polynomial growth in the conductor.
The ingredients are the Gelbart--Jacquet adjoint lift, effective
strong multiplicity one, and the now established Ramanujan
theorem for the relevant GL2 forms. The geometric conclusion
is the same classical cyclic descent/modular Jacobian/carrier
compression argument as in the preceding projective-descents
note. No priority is claimed for those ingredients.

## Statement

Fix an imaginary quadratic field K and let pi be a cuspidal
parallel-weight-two Bianchi representation, with trivial central
character, rational good Hecke traces, and level/conductor ideal
n. Assume it is non-dihedral and that its associated rank-two
compatible Galois system is strongly absolutely irreducible
with Zariski-dense projective monodromy (as in the preceding
occurrence criterion). Write c for conjugation of K and
N = Norm(n), and let

    S = { places dividing n or c(n) },
    R_S = product_(v in S) Nv = Norm(rad(n*c(n))).

For every epsilon > 0 there is an effectively computable
constant C(K,epsilon) such that it suffices to compare the
two exact squared Hecke coefficients

    a_v(pi)^2 and a_(c(v))(pi)^2

at all simultaneous-good split rational primes

    q <= C(K,epsilon) N^(18+epsilon).

If all agree, pi is a finite-order-character twist of cyclic
base change from a weight-two classical newform over Q.
Consequently, under the same carrier-compression hypotheses as
the preceding note, it has an actual elliptic or indefinite
division-QM abelian-variety realization over K. If its local
Schur algebras all split, that realization is elliptic.
If even one pair differs, the source is not twisted base
change.

More precisely, let Q be an upper bound on the extended
analytic conductors of the two adjoint lifts Ad(pi) and
Ad(pi^c). One may take Q = max(2, C_arch*|disc K|^3*N^2)
in the standard completed-L-function convention, with
C_arch depending only on the fixed archimedean weight and
degree (or just use C_K*N^2 for the fixed field). For the
same conclusion it suffices to test through

    C(K,epsilon) min(Q^(9+epsilon)*R_S^epsilon,
                     Q^(6+epsilon)*R_S^(9+epsilon)).

The second expression can help in fixed bad-support/high-level
families. If the actual adjoint conductor is known directly,
use it rather than the displayed upper bound. Extra specified
primes may be inserted in S, with R_S adjusted. The constants
here are effective in the analytic theorem's sense; no numerical
value of C(K,epsilon) is extracted in this note, and these
exponents do not imply that a particular short catalogue has
already reached the stopping bound.

## From split squared traces to adjoint equality

Gelbart--Jacquet's symmetric-square lifting for GL2 gives the
automorphic representation

    A = Ad(pi) = Sym^2(pi) tensor omega_pi^(-1)

on GL3 over K. It is cuspidal since pi is non-dihedral, and
it is unitary with trivial central character. Its conjugate is
Ad(pi^c), by the local/unramified functorial construction and
strong multiplicity one. At a good place v, the original
unitarily normalized GL2 Satake parameters are proportional
to roots alpha,beta of

    X²-a_v X+Nv.

The adjoint Satake parameter has eigenvalues
alpha/beta, 1, beta/alpha. Its monic characteristic polynomial
is determined by the trace a_v²/Nv-1 (the product is one, and
the eigenvalue set is reciprocal). Hence equality of squared
traces at a good place and its conjugate is equivalent to
equality of the unramified GL3 local components of A and A^c
there. At an inert or ramified rational prime, the place of
K is fixed by c and the comparison is automatic. At a split
rational prime outside the simultaneous bad support, Nv=q and
the prescribed comparison is exactly the remaining one.
No Galois reconstruction or Schur splitting hypothesis is
needed for this analytic reduction.

## Analytic conductor control

For a finite place v of K, let (r,N_0) be the two-dimensional
complex Weil--Deligne parameter of the source local component.
Its determinant is unramified on inertia since the central
character is trivial. Use the local symmetric-square/adjoint
compatibility of the Gelbart--Jacquet lift and the standard
equality of the local Artin conductor of the Weil--Deligne
parameter and the automorphic conductor exponent.

We claim the sharp-enough local bound

    a(Ad(r,N_0)) <= 2*a(r,N_0).

If N_0=0, the inertia action of the Weil parameter is finite
and semisimple. On every inertia ramification subgroup H,
a nonzero fixed vector would give a trivial one-dimensional
summand; the complementary one-dimensional summand is also
trivial by determinant one. Thus dim(V^H)=2 or 0. In the
former case the adjoint action is trivial, and in the latter
its invariant codimension is at most 3. In every case

    codim(Ad(V)^H) <= (3/2)*codim(V^H).

Sum these inequalities in the tame and wild Artin conductor
formula. This proves the claim when monodromy is zero.

If N_0!=0 it is a rank-one nilpotent. The finite inertia
matrices commute with N_0, because the unramified WD norm
character is trivial on inertia. Its matrix centralizer in
GL2 consists of scalars times unipotent upper triangles in a
Jordan basis. A finite-order such matrix in characteristic
zero must be scalar. Thus the adjoint inertia action is
trivial, and ad(N_0) on sl2 has rank two (directly on the
standard root vectors and diagonal). Its conductor exponent
is exactly two. The original WD conductor formula

    a(r,N_0)=a(r)+dim V^I-dim (ker N_0)^I

gives a(r,N_0)>=1: if source inertia is trivial the last
difference is one, and otherwise the finite scalar inertia
already gives codimension two. This proves the claim.

This is an inequality for the local **automorphic**
Weil--Deligne parameter, so it is not dependent on complete
p-adic local-global compatibility of the associated Galois
representation at its coefficient prime. It also avoids
assuming the Galois monodromy operator is the automorphic one.

Taking norms gives N(f_Ad) <= Norm(n)^2. At the complex
archimedean place, the weight-two adjoint parameter has fixed
three characters (the two opposite ratios and the trivial
one); hence the archimedean gamma-conductor factor is fixed.
The extended analytic conductor in the cited analytic
multiplicity-one theorems is its finite conductor including
the base discriminant power times the product of the fixed
archimedean gamma factors 1+|b_j|. For GL3 over K this is
bounded by C_arch*|disc K|^3*N^2. Also
R_S <= Norm(n*c(n))=N².

## Published effective strong multiplicity one bounds

First, as a less precise but established polynomial bound,
Brumley, *Effective multiplicity one on GL(N) and narrow
zero-free regions for Rankin--Selberg L-functions*,
Amer. J. Math. 128 (2006), 1455--1474,
[Theorem 7](https://webusers.imj-prg.fr/~farrell.brumley/Research_files/EffMult1.pdf)
(printed pp. 1469--1470), proves that two unitary normalized
cuspidal GL_d representations with analytic conductor bounded
by Q are equal if their local components agree at every prime
outside a finite set S up to Q^B, provided |S| is bounded by a
constant times log Q. Here S can be chosen as the simultaneous
bad set for the **source** pi and pi^c, not only for the
adjoints: |S| <= log_2(R_S) <= 2 log_2(N), so it has the
required logarithmic size (take Q>=2 and >=N if necessary).
This gives a bound polynomial in N with constants depending
on the fixed field, without invoking Ramanujan.

For the precise displayed exponent we use Song Wang,
*Multiplicity one theorems, S-version*, Science China Math.
58 (2015), 233--256, DOI
[10.1007/s11425-014-4924-x](https://doi.org/10.1007/s11425-014-4924-x),
[published PDF](https://files.sciengine.com/pdfs/1674-7283/26LAwFcojTy36r8vi.pdf),
Theorem 1.3 and its Ramanujan remark (p.235), and Theorem 4.1
(p.251). This is explicitly an S-effective result: if distinct
unitary cuspidal GL_d representations have analytic conductors
<=Q and their unramified Satake exponents satisfy Ramanujan,
there exists a distinguishing finite place v outside S with

    Nv <= C(K,d,epsilon)
         min(Q^(d²+epsilon)*R_S^epsilon,
             Q^(2d+epsilon)*R_S^(d²+epsilon)).

The constants are effectively computable according to the
theorem. The paper proves its more general displayed
H>2R estimate; the stated Ramanujan consequence follows by
taking an arbitrarily small positive upper exponent R, then
choosing H small for the first bound or large for the second,
and absorbing arbitrarily small extra exponents into
epsilon. This is not the variant of other multiplicity-one
results that requires equality at ramified local components:
Wang's statement explicitly gives v outside S.

For weight-two GL2 over a CM number field the required
Ramanujan property is a theorem of Allen--Calegari--Caraiani--
Gee--Helm--Hung--Newton--Scholze--Taylor--Thorne,
*Potential automorphy over CM fields*, Annals of Mathematics
197 (2023), 897--1113,
[Corollary 7.1.14](https://annals.math.princeton.edu/2023/197-3/p02).
It concerns weight zero in their algebraic-weight convention,
which is the parallel-weight-two case here. In particular
pi has tempered local components; the adjoint local
parameters obtained from the tempered GL2 parameters are
tempered, and at every unramified adjoint place have
unit-modulus Satake eigenvalues. More general parallel weights
are treated by Boxer--Calegari--Gee--Newton--Thorne,
*The Ramanujan and Sato--Tate conjectures for Bianchi modular
forms* ([arXiv:2309.15880](https://arxiv.org/abs/2309.15880)),
also published, not needed for this weight-two application.

Apply Wang with d=3 to A and A^c. If they differ there is a
distinguishing place outside S within the displayed bound.
It cannot be fixed by conjugation and is thus over a split
rational prime. The squared trace differs at that prime by the
reciprocal GL3 Satake argument. Conversely, if no such prime
differs, the adjoint lifts agree globally. Substituting
Q<=C_K*N² and R_S<=N² in the first Wang bound, and choosing
his epsilon sufficiently small compared to the final
epsilon, gives C(K,epsilon)*N^(18+epsilon).
The discriminant factor may be kept explicit as
|disc K|^(27+3epsilon) in the Q^(9+epsilon) expression,
but Wang's constant also depends on K, so this is not a
uniform varying-field bound with an absolute implied constant.

## Actual geometry on the identified branch

For completeness, adjoint automorphic equality implies equality
of the adjoint Galois characters by the known good-place
compatible-system trace formulas and Chebotarev. Their
irreducible adjoints and dense projective monodromy give a
projective conjugacy (automorphisms of PGL2 are inner).
Therefore rho^c differs from rho by a quadratic character,
using the equal cyclotomic determinants. Strong absolute
irreducibility forces its invariance under c (as explained
in the preceding effective projective descent note).
The classical Lapid--Rogawski/Ramakrishnan twist descent,
or the finite idele-character construction in that note,
removes the character. The invariant cuspidal GL2 form
descends to a classical weight-two newform (cyclic base
change). Over a finite extension killing the twisting
character, its representation occurs in a modular Jacobian
factor; Weil restriction supplies an actual abelian carrier
over K. Faltings's carrier compression gives the elliptic/QM
alternative as before. This last step uses neither the new
preprint on weight-one geometric realization nor a general
Eichler--Shimura theorem.

This is a quantitative certification criterion for the already
classically understood twisted-base-change branch. A large
collection of equal squared Hecke coefficients below an
unverified stopping bound is not claimed to be a certificate
by itself. The bound does not settle the genuine
non-base-change occurrence problem.
