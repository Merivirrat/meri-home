# Global rational-prime cuts for higher-rank local Schur indices

The earlier rank-two global Schur sieve and the higher-rank local
Hodge--Newton/primary-factor tests admit a common higher-rank
global supplement. It is a restriction on a rational compatible
system, not a geometric realization theorem.

## Hypotheses and statement

Let F be a number field of degree f, and let r be an absolutely
irreducible rank-n p-adic representation of G_F over Qp-bar,
with Qp-valued character and determinant chi_p^k, where chi_p
is the cyclotomic character and k is a nonnegative integer.
For each coefficient prime under consideration assume:
* at finite places away from p the representation is
  quasi-unipotent on inertia and its semisimple inertial
  characteristic polynomials come from rational polynomials
  (in particular, this is a hypothesis on the common
  Weil--Deligne parameter, not merely rational good traces);
* at good places away from p, normalized Frobenius polynomials
  P_v(X) of degree n have coefficients in Z and are independent
  of p, in arithmetic Frobenius normalization.

The rational span of its matrices is a central simple algebra of
degree n (the same rational trace Gram argument as in the earlier
intrinsic Schur theorem). Write it as A=M_m(D), where D is a
central division algebra over Qp of degree d and n=m*d. Thus
d|n is the local Schur index.

For n fixed put

    B_n = lcm{ b >= 1 : phi(b) <= n }.

This is a finite explicitly computable integer: phi(b)^2 >= b/2
follows by multiplying the prime-power factors (the only factor
p^a/phi(p^a)^2 that can exceed 1 is p=2,a=1, when it equals 2).
In particular B_2=12 and B_4=120.

For any positive divisor d>1 of n let m=n/d. For a rational prime
q such that every v|q is good, write e_v=v_v(q) and Q_v=Nv, and
let alpha_(v,j), 1<=j<=n, be the roots of P_v, indexed with
multiplicity. Form the monic integer polynomial

    W_(v,m)(X)=product_(|I|=m) (X - product_(j in I) alpha_(v,j)).

These are the characteristic polynomials of the formal exterior
power of a matrix with polynomial P_v. Now define W_q by taking
the roots of W_(v,m) to their e_v-th powers, then taking the
tensor-product polynomial across all v|q: its roots are

    gamma_(I_v)=product_(v|q) (product_(j in I_v) alpha_(v,j))^e_v
                 with |I_v|=m for each v.

The coefficients are integers, since separately symmetric
polynomials in the roots of each monic integer P_v are integers.
The following integer depends on the source polynomials only:

    C_(q,d)=q * Res_X( W_q(X), X^(d*B_n) - q^(k*f*B_n) ).

**Theorem.** If the local Schur index at coefficient prime p
equals d, then p divides C_(q,d) for every such rational q.

Consequently a nonzero cut gives a finite candidate set of
coefficient primes for each proposed index d>1. The gcd of
several nonzero cuts and the earlier local tests (primary-factor
degrees, actual WD monodromy ranks, Hodge--Tate local degrees,
and Hodge--Newton contacts) may all be combined. The theorem
does not assert that some cut is automatically nonzero for
arbitrary monodromy. If an alternative normalization has k<0,
one may replace the second polynomial by a denominator-cleared
one and keep the factor q; the theorem as stated uses the
usual nonnegative integral normalization.

## Proof

### Reduction of the trace algebra

A compact subgroup of GL_m(D) preserves a free rank-m right
O_D lattice: take the O_D-span of the orbit of a fixed lattice;
compactness bounds this span in a fixed fractional lattice, and
a lattice over the valuation ring of a local division algebra
is free. Thus the Galois matrices may be taken in GL_m(O_D).
The residue division field of O_D is F_(p^d). Reducing the
Galois action gives

    s:G_F -> GL_m(F_(p^d)),     eta=det(s).

For any g, reduction of the degree-n reduced characteristic
polynomial of r(g) is the product over the d residue Frobenius
conjugates of the characteristic polynomial of s(g):

    P_g mod p = product_(a=0)^(d-1) Fr^a(det(X-s(g))).

For explicit justification, use the standard unramified
cyclic-algebra presentation of a degree-d local division
algebra. It contains the unramified field E/Qp of degree d and
a uniformizer Pi with Pi^d=p and Pi*x=sigma(x)*Pi for a
generator sigma of Gal(E/Qp), with

    O_D = direct sum_(j=0)^(d-1) Pi^j O_E.

For d=1 the assertion is immediate. In general the left action
of D on its right E-vector space, with the displayed basis,
is its split degree-d realization. Elements of O_E act
diagonally via the d Frobenius embeddings and Pi acts by a
cyclic shift with one p-entry. Modulo p the latter is strictly
triangular. The same construction on D^m, ordering the d
blocks of size m, gives a block-triangular reduction with
diagonal blocks precisely the residue conjugates of s(g).
Taking characteristic polynomials gives the formula.
Equivalently this is reduction of reduced norm / reduced
characteristic polynomials in a local maximal order.

In particular

    Norm_(F_(p^d)/F_p)(eta(g)) = det(r(g)) mod p,

and eta(g) is the product of a multiset of m roots of P_g
mod p. The latter statement means a choice of m of the n
indexed roots, including multiplicity.

### The unramified-powered determinant

At a prime v not above p, quasi-unipotence of r on inertia
implies that every inertial eigenvalue is a root of unity;
the nilpotent/unipotent part does not affect the characteristic
polynomial or any determinant of its residue factors. By the
rational common inertial characteristic polynomial hypothesis,
a root of unity of order b occurring in it has degree phi(b)
over Q at most n. Thus every such eigenvalue has order
dividing B_n. After reduction the same order divisibility
holds (roots of unity of p-power order may collapse).
Every product of m roots, and in particular eta of an inertia
element, also has order dividing B_n. Hence the finite
character eta^B_n is unramified outside p.

At a place w|p, take the local reciprocity image in G_F^ab
of a rational p-adic unit a in Z_p^*. The composition with
eta is trivial on the pro-p subgroup of Z_p^*, since the
order of F_(p^d)^* is prime to p. Its image is therefore
contained in the unique subgroup of order p-1, namely
F_p^*. (For p=2 the image is trivial.) On that subgroup
the finite-field norm is the d-th power. Local cyclotomic
reciprocity with arithmetic Frobenius sends the image of
a in F_w^* to Norm_(F_w/Qp)(a)^(-1) modulo p.
Consequently on those rational units,

    eta(rec_w(a))^d = a^(-k*[F_w:Qp]) mod p.

This uses only reciprocity and the determinant. It does not
use local-global compatibility at p.

### Global reciprocity

Take q different from p. The principal idele q has trivial
global Artin image under the finite character eta^B_n. At
places dividing q, unramified eta^B_n evaluates it as
eta(Frob_v)^(e_v*B_n). At w|p the local contribution is as
above, and all other local unit contributions vanish because
eta^B_n is unramified there (archimedean contributions have
order at most 2, killed by B_n for n>=2). Raising global
reciprocity to the d-th power and using sum_[w|p][F_w:Qp]=f
therefore gives in F_(p^d)^*

    product_(v|q) eta(Frob_v)^(d*e_v*B_n) = q^(k*f*B_n) mod p.

The characteristic-polynomial reduction formula says that
each eta(Frob_v) is some m-root product among the reductions
of alpha_(v,j). As the Frobenius polynomials are integral and
q!=p, the roots can be reduced after passing to a finite
p-adic splitting extension; their product is a unit. Therefore
one of the listed roots gamma of W_q satisfies

    gamma^(d*B_n) - q^(k*f*B_n) = 0 mod p.

Thus the resultant vanishes modulo p. This proves that p
divides the cut at q different from p; the extra factor q
makes the claim hold also at q=p, without using a Frobenius
polynomial local comparison at its coefficient prime.
This completes the proof.

## Additional exact ray-character sieve at each finite candidate

The same necessary finite-character condition can be substantially
stronger than the resultant test. Suppose a proposed coefficient
prime p and index d>1 remain. Let c_w be the actual Artin conductor
exponent of r at each prime w not above p, or any rigorously known
upper bound for it. Then the residual determinant character eta
must have conductor dividing the modulus

    M_(p,d) = (product_(v|p) v) *
              product_(w not above p) w^floor(c_w/d),

with all real archimedean places included when F is not totally
imaginary. The norm character of eta must equal chi_p^k modulo p,
and for every good prime v not over p its value eta(Frob_v) is
one of the m-root products of P_v modulo p. Therefore the finite
ray class group modulo M_(p,d) gives an explicit enumeration
and elimination test for each proposed index. The norm-character
condition can be checked on group generators through the ideal
norm modulo p raised to k, and the Frobenius-value condition
by the roots of the exterior-power polynomial W_(v,m) reduced
modulo p. These are necessary conditions, not sufficient to lift
an arbitrary resulting character to the full source.

Here is the conductor argument. At w over p, eta has order prime
to p, so kills all principal units and has conductor exponent
at most one. At a prime w not over p, take any inertia
ramification subgroup H on which eta is nontrivial, and choose
g in H with eta(g)!=1. The residue matrix s(g) must have at least
one eigenvalue not equal to 1; every one of its d residue
Frobenius-conjugate characteristic factors then has a root not
equal to 1. Thus P_g modulo p has at least d roots, counted
with multiplicity, not equal to 1. The original characteristic
polynomial has at least d roots not equal to 1 as well.
Consequently codim(r^H) >= d whenever codim(eta^H)=1.
The same inequality is immediate when eta is trivial on H.
Apply it to the tame inertia term and to each positive
ramification term in the Artin conductor formula. The wild
image at w not over p is finite and the usual weighted
codimension terms apply; the possible tame unipotent part of
r does not invalidate the invariant-space inequality. This proves

    a_w(r) >= d * a_w(eta),

and hence the claimed conductor bound. If one has only
semisimplified local-global compatibility for r, use an actual
proven upper bound for its full Artin conductor in this
criterion, rather than silently assuming equality of the
monodromy operators. This recovers the rank-two ray sieve and
gives the corresponding finite test in arbitrary rank.

## When a nonzero cut is guaranteed

For F=Q suppose the Zariski closure of one characteristic-zero
source Galois image contains SL_n. For F imaginary quadratic
suppose instead the joint Galois image of the source and its
conjugate has Zariski closure containing SL_n x SL_n.
Then there exists a good rational prime q (split in the
quadratic case) with a nonzero C_(q,d), for every d>1 dividing n.

Indeed consider the determinant-normalized polynomial
expression in the eigenvalues of the image matrix, or in both
matrices in the quadratic split case. The term q^(k*f*B_n)
can be written as det(g)^B_n or the product of the two
determinants to the B_n-th power respectively. This polynomial
is not identically zero on the assumed algebraic monodromy
subgroup: in the first coordinate take the diagonal matrix

    diag(t, t^2, ..., t^(2^(n-2)), t^(-(2^(n-1)-1)))

with determinant one, and use the identity in the second
coordinate in the quadratic case. Every nonempty proper
subset of the n exponents has nonzero sum of absolute value
at most 2^(n-1)-1. For a generic t, no corresponding
m-root product to its d*B_n-th power equals one. The
resultant expression is a polynomial in matrix entries
because of the exterior/tensor characteristic-polynomial
construction; it is therefore not identically zero on
the actual Zariski-dense image. Continuity and Chebotarev
provide a good rational prime, since the nonvanishing condition
is conjugacy-invariant (also under exchange of the two
coordinates in the quadratic case).

For an explicit finite version, suppose at an auxiliary
prime l the actual residual linear source representation
is over F_l, and in the quadratic case its joint image with
the conjugate contains SL_n(F_l) x SL_n(F_l); over Q simply
assume it contains SL_n(F_l). Require

    l-1 > d*B_n*(2^(n-1)-1).

The same example with t a primitive root of F_l gives a
nonzero resultant over F_l. The degree of the common residual
splitting extension over Q is at most 2*M^2 in the quadratic
case, with M=|GL_n(F_l)| (at most M over Q). Its unramified
support lies in the known support S of the source, coefficient
prime l and field discriminant. Enlarge by the quadratic
field Q(sqrt(R)), R=2*product of odd primes in S, so that
all bad primes ramify there. The resulting degree is at most
4*M^2 and its discriminant at most (4*M^2*R)^(4*M^2)
by the local different estimate (the argument is the same
as in the earlier effective inert-prime theorem).
Unconditional Chebotarev in Ahn--Kwon, Ann. Inst. Fourier
69 (2019), 1411--1458
([Theorem 1.1](https://www.numdam.org/item/AIF_2019__69_3_1411_0/))
gives a good rational prime

    q <= (4*M^2*R)^(4*12577*M^2)

with this resultant nonzero modulo l, hence nonzero as an
integer. In the quadratic case the chosen residual element
lies over the identity in Gal(F/Q), so q is split in F.
No full residual image is asserted for every source, and
this bound is not intended for numerical enumeration.

These sufficient large-image hypotheses cannot simply be
replaced by arbitrary symplectic monodromy or graph images.
For example, in rank four and d=2 the formal exterior square
of a weight-one reciprocal Weil polynomial has a reciprocal
pair of roots whose product is Nv; this often forces zero
terms in every proposed cut, even for genuine symplectic
monodromy. The local tests may still constrain the index.
For n=2 this formula specializes to a resultant version of
the earlier inert and paired power-trace constraints, not
necessarily their sharpest integer gcd: products over all
root choices may introduce redundant factors.

## Exact synthetic test

The included check.py computes B_2,B_4 and the degree-six
exterior-square polynomial of the synthetic reciprocal
Weil polynomial at q=5,

    P=(X^2-X+5)(X^2+2X+5).

Its determinant is 5^2 and its exterior-square polynomial
has a factor X-5, hence the d=2 cut is zero. The d=4 cut
is nonzero, as certified by a coprime remainder calculation
and an exact resultant hash. This is an algebraic test of
the resultant construction, not an assertion that the
polynomial is an automorphic source or that either index
actually occurs.
