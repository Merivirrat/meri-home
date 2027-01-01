# An intrinsic source-only local Schur-index sieve for rational weight-two Bianchi forms

This is a geometric-realization-independent statement about the compatible
Galois representations themselves. It does **not** assume or conclude
generalized Eichler--Shimura. In particular it does not identify a global
quaternion algebra, nor assert parity of the number of local Schur
obstructions. The standard ingredients are the local rational trace algebra,
local and global class field theory, and Mok's published local-global and
Hodge--Tate compatibility; the canonical-character gcd is the same identity
used for geometric full-QM surfaces by Arai. The point here is that the
method works directly for the source's local division trace algebra.

## Theorem

Let K be imaginary quadratic and pi a cohomological cuspidal automorphic
representation of GL2 over K of parallel weight two and trivial central
character, whose normalized good Frobenius characteristic polynomials are

    X^2-a_v X+Nv,     a_v in Z.

Use the arithmetic Frobenius convention, so the two-dimensional p-adic
representation has cyclotomic determinant. If a different convention is
used in a reference, pass to the dual with consistently normalized
Frobenius and determinant; this does not affect any inertia-order or
weight-zero argument below.

For every rational prime p, suppose the corresponding representation
r_p over an algebraic closure of Q_p is absolutely irreducible.
For these Bianchi cuspidal inputs, the existence, irreducibility,
WD semisimple local-global compatibility and Hodge--Tate weights
are the statements of C.P. Mok, *Galois representations attached to
automorphic forms on GL_2 over CM fields*, Compos. Math. 150 (2014),
Thm1.1, Thm1.2, Prop5.16 and Thm5.17, arXiv:1109.5392v4,
https://arxiv.org/abs/1109.5392 . The trivial central character satisfies
his condition (Char). We only need the weight-zero multiplicity one
and the semisimplified Weil--Deligne comparison away from p.
No de Rham assumption or conjectural monodromy compatibility is used.

Define the local trace algebra A_p over Q_p as the algebra generated
by the matrices r_p(g). Then it is central simple of dimension four,
and hence either M2(Q_p) or a quaternion division algebra D_p.

If A_p is division, all of the following hold:

1. p is nonsplit in K.
2. For every good v away from p, if a_v^2-4Nv is a nonzero square in
   Q_p then A_p is not division (thus there can be no such v under
   the division hypothesis).
3. At every rational prime q with good indicated places, p divides the
   cut C_q defined by

       q split:    T12(a_v,q)-T12(a_vbar,q)  (both good)
       q inert:    q*(T12(a_v,q^2)-2*q^12)
       q ramified: q*(T24(a_v,q)-2*q^12).

   Here T_n(t,N) is the integral power trace recurrence, T0=2, T1=t,
   T_(n+1)=t*T_n-N*T_(n-1).
4. If pi has any finite place v of conductor exponent one, p must be
   the rational residue characteristic of v.
5. There must exist an ordinary finite ray class character eta of order
   dividing p^2-1 with values in F_(p^2)^*, of modulus dividing

       m_p = rad(p O_K) * product_(v not|p) v^floor(c_v/2),

   where c_v is the automorphic conductor exponent, such that

       eta^(p+1) = mod-p cyclotomic,
       eta(Frob_v)+eta(Frob_v)^p = a_v mod p

   at every good v away from p.

Thus whenever a finite set of cuts C_q has nonzero gcd G, every division
Schur prime belongs to the finite set of prime divisors of G. Apply
(1),(2),(4),(5) to this set. If the surviving set is empty, then every
r_p actually admits a two-dimensional Q_p model, and by compactness a
G_K-stable free Z_p lattice of rank two. This is an unconditional
local-coefficient descent conclusion under the preceding published
compatibility hypotheses, even if no elliptic curve is known.

**Do not replace “empty” by “at most one”.** An even ramification set
is required for a *global* indefinite quaternion algebra, but the
existence of such an algebra with completions A_p is not part of this
theorem.

## Proof

### A. The trace algebra and the split-prime Hodge--Tate test

For every g in G_K, trace r_p(g) lies in Q_p: good Frobenius traces are
rational integers and Chebotarev density, continuity and conjugacy
invariance extend this to all g. Choose four r_p(g_i) which are a basis
of M2 over an algebraic closure (absolute irreducibility and Burnside).
Their trace Gram matrix is rational and invertible, by the nondegenerate
trace pairing. Tracing all other image matrices and all basis products
against this basis shows that their coordinates lie in Q_p. Hence their
Q_p-span is the image algebra, of dimension four; base change to the
algebraic closure is M2. This proves central simplicity.

If p splits K, suppose for contradiction that A_p=D_p is division.
Give the four-dimensional Q_p-vector space V=D_p the Galois action
by left multiplication through r_p, with commuting right D_p action.
Over a finite splitting field of D_p this representation is a sum of
two copies of r_p. At a place v|p we have K_v=Q_p. Since r_p is
Hodge--Tate with each of its weights zero and one (up to convention)
of multiplicity one, the Hodge--Tate invariant space

    (C_p tensor_(Q_p) V)^(G_(K_v))

has dimension two over Q_p. Indeed tensoring with the finite coefficient
splitting field commutes with invariants, and the corresponding
weight-zero multiplicity doubles. Its natural commuting unital right
D_p-module structure is impossible, because every nonzero right
module over the division algebra has Q_p-dimension at least four
(and divisible by four). This proves (1) using only Hodge--Tate
compatibility, not the de Rham comparison.

A nonscalar element of a division algebra has irreducible reduced
quadratic characteristic polynomial (or else the factorization into
distinct linear terms would give zero divisors). This proves (2).

### B. The residual canonical character intrinsic to D_p

The compact image in D_p^* lies in the unique maximal-order unit
group: its valuation image is a compact subgroup of the discrete
torsion-free valuation group, hence zero. Write the standard
local cyclic presentation D_p=L+L Pi, with L/Q_p unramified quadratic,
Pi^2=p, Pi b=b^sigma Pi; any unit has integral coefficients in
O_L+O_L Pi. The quotient by the maximal ideal is F_(p^2).
Let eta be the reduction of r_p to this finite field's multiplicative
group. For any g, the formulas

    Trd(b+c Pi)=Tr_(L/Q_p)(b),
    Nrd(b+c Pi)=Norm_(L/Q_p)(b)-p Norm_(L/Q_p)(c)

show after reduction that

    eta(g)^(p+1)=bar chi_p(g),
    eta(g)+eta(g)^p=tr r_p(g) mod p.

This holds also for p=2.

### C. The order-twelve inertia constraint without a geometric carrier

At any finite place v of residue characteristic different from p,
Grothendieck's monodromy theorem gives quasi-unipotent inertia.
A division algebra contains no nonidentity unipotent elements, so
the action of inertia has finite image. Its determinant is one.
For a fixed inertia element i its eigenvalues are roots of unity
zeta,zeta^(-1), of a common order n.

Its trace t=zeta+zeta^(-1) is in fact a rational integer, not just in Q_p.
Here is an argument that does not require choosing Aut(C)-equivariance
normalizations separately. At every rational coefficient prime r
different from the residue characteristic of v, rationality of all
good Frobenius traces extends by Chebotarev to every group element.
Mok Thm1.1/Prop5.16 identifies the trace on the Weil group of the
semisimple WD representation with the same complex local Langlands
parameter at v. On inertia this agrees with the trace of the Galois
representation itself: the unipotent correction commutes with the
finite inertial Weil action and does not change its trace. Thus the
same algebraic number t admits an embedding into Q_r for every such r.
Its field Q(t) is a real cyclotomic Galois extension of Q. A nontrivial
such extension has infinitely many unramified rational primes with
nontrivial Frobenius (Chebotarev), and at those primes cannot embed into
Q_r. Consequently Q(t)=Q. Hence t is an integer, and
t in {-2,-1,0,1,2}, so n is in {1,2,3,4,6}. Every original
inertial element has order dividing 12; the same is true after
reduction. In particular eta^12 is unramified at every v not|p.

### D. Principal rational ideals and the integer cuts

For a rational q != p and each P|p, apply local Artin reciprocity
with arithmetic Frobenius convention to the rational unit q^-1.
The restricted eta character on Z_p^* kills its pro-p subgroup:
its image is of order dividing p-1, hence is contained in F_p^*.
Using the norm relation in B and local reciprocity under norm gives

    eta(rec_P(q^-1))^2
         = bar chi_p(rec_P(q^-1))
         = q^[K_P:Q_p]  in F_p^*.

Since eta^12 is unramified outside p, global reciprocity applied to
the principal idele q yields

    product_(v|q) eta(Frob_v)^(12 e_v)
       = product_(P|p) eta(rec_P(q^-1))^12
       = q^12  in F_p^*.

No classification of the local character at p is needed. This is
the canonical rational-principal-ideal identity, now proved directly
from the source trace algebra rather than from a QM surface.

If q splits, each of the two e_v is 1. The product identity and the
cyclotomic norm relation make the two eta(Frob)^12 conjugate over F_p.
Their traces are T12(a_v,q), T12(a_vbar,q) modulo p, hence the
first cut vanishes. In this split case q=p was already excluded
by (1). If q is inert, the sole e_v=1 and eta(Frob)^12=q^12; its trace
is 2q^12 and the characteristic polynomial norm is q^2, giving the
second cut. If q is ramified, e_v=2 and eta(Frob)^24=q^12, giving
the third. In the last two cases the extra q factor allows q=p,
where the principal-unit calculation was not applied. Every cut is
therefore divisible by p.

### E. A special local factor, and the sharper finite ray-character sieve

For trivial central character, a GL2 local conductor exponent one
means an unramified quadratic twist of the Steinberg representation:
for principal series the two inducing characters are inverses and
their conductor sum is even, supercuspidals have conductor at least
two, and a ramified twist of Steinberg has conductor at least two.
At such v, Mok's semisimple local-global comparison already gives
the arithmetic normalized Frobenius polynomial
(X-epsilon)(X-epsilon*Nv), epsilon=+/-1. In particular
the discriminant (Nv-1)^2 is nonzero square in Q_p for every p not
equal to the residue characteristic. This is incompatible with
division. No assertion about the full monodromy operator is needed.
This proves (4), and two exponent-one places of different rational
residue characteristics suffice for all-p splitting.

For (5), consider a finite v not|p. Under the division hypothesis
the WD monodromy is zero by C. Its underlying inertia representation
is the semisimple local parameter of pi, so its Artin conductor is
no larger than c_v (the full automorphic Weil--Deligne conductor can
also include the nonnegative monodromy term). For every ramification
subgroup on which eta is nontrivial there is an element g of the
original division-algebra image with g !=1. Then r_p(g)-1 is
invertible (a nonzero element of D_p), so the two-dimensional
invariant subspace under that subgroup is zero. Thus each invariant
codimension contributing to the Artin conductor of eta is bounded
by half the contributing rank-two codimension. Apply the same
Artin conductor weights to obtain

    a_v(eta) <= floor(a_v(r_p)/2) <= floor(c_v/2).

At v|p, eta takes values in a group of order p^2-1 prime to p,
so it kills wild inertia and its conductor exponent is at most one.
The finite-order character therefore factors through the precise
finite ray modulus m_p in (5). Its trace/norm constraints are the
reduction identities in B. Enumerating all characters of that finite
ray group of order dividing p^2-1, and retaining only those satisfying
these norm and trace equalities, is an entirely finite necessary test.
A surviving character is not sufficient to establish that A_p is
division; an empty candidate list proves it splits.

## Scope

Mok's theorem applies to trivial central character and the stated
cohomological weights. The argument assumes the ordinary compatible
Galois representations with rational good Frobenius coefficients;
it does not identify a global motivic coefficient algebra. For a
source lacking absolute irreducibility, apply the theorem only
after that hypothesis has been settled, rather than assuming the
trace Gram matrix is invertible.

If the source's all-p rational descent is proved, this removes a
specific arithmetic ambiguity more strongly than the geometric
division-QM exclusion, but it does not construct an elliptic curve,
a motive, or an abelian variety with the compatible system. In particular,
the global Eichler--Shimura conjecture is not a consequence of this
coefficient descent alone.
