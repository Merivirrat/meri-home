# Extension of the realized-QM density bound beyond split 2 and 3

The v70 proof shows that for a fixed imaginary quadratic K with h_K>1,
the full non-CM division-QM branch has only finitely many twist-minimal
K-isogeny classes whenever all full maximal-order Shimura curves of
genus at most one with B split by K have finitely many K-points.
This gives Q_K(X)=O_K(sqrt(X)) and, with the universal denominator lower
bound, the same conditional density-one implication under the generalized
Eichler–Shimura dichotomy. Here we make the criterion explicit and give
exact additional field examples.

## 1. Exhaustive low-genus discriminants

For squarefree D the full Shimura curve has genus

    g(D)=1+prod_{p|D}(p-1)/12
             -prod_{p|D}(1-Kronecker(-4,p))/4
             -prod_{p|D}(1-Kronecker(-3,p))/3.

With r an even positive number of ramified primes, g<=1 implies

    prod(p-1)<=7*2^r.

For r>=6 even the six smallest distinct primes give product
1*2*4*6*10*12=5760>7*2^6; each further prime multiplies the
left side by more than 2. Hence only r=2,4 need be checked,
and every prime in an eligible product is <=113 by the product
bound. The exact finite enumeration in verify.py (Kronecker at
2 included) gives

    genus 0: D=6,10,22;
    genus 1: D=14,15,21,33,34,46.

If B is split by K, no rational prime dividing D splits in K.
Thus the v70 argument applies immediately to every h_K>1 field
whose splitting primes hit each of those nine discriminants.
The three inclusion-minimal hitting sets are

    {2,3}, {2,5,7,11}, {3,5,7,11,17,23}.

Indeed if 2 splits, only D=15,21,33 need additional split primes:
3 handles all, otherwise 5,7,11 are all needed. If 2 does not
split, D=6,10,22,14,34,46 force the third displayed set.
This extends the split-2-and-3 sufficient condition without
extra arithmetic hypotheses.

## 2. Rank-zero criterion for genus-one exceptions

Let h_K>1. Suppose the three genus-zero B are all excluded by
the splitting condition. For each remaining genus-one D, let
J_D=Jac(X_D). If rank J_D(K)=0, then X_D(K) is finite:
it is either empty, or after choosing one K-point is a torsor
identified over K with J_D, which has finite group of K-points
by Mordell–Weil. For K=Q(sqrt(d)), decomposition of
J_D(K) tensor Q into invariant and anti-invariant
subspaces for conjugation gives

    rank J_D(K)=rank J_D(Q)+rank J_D^(d)(Q).

Thus rank-zero tests on six rational elliptic curves and their
quadratic twists suffice. Jordan's finite-discriminant theorem
and Faltings handle every higher-genus possibility.

The exact six Jacobians are obtained from González–Rotger,
*Non-elliptic Shimura curves of genus one*,
J. Math. Soc. Japan 58 (2006), 927–948,
[arXiv:math/0612732](https://arxiv.org/abs/math/0612732),
Theorem 3.4, Table 1 and the Jacobian labels following it.
For each quartic a x^4 + b x^3 + c x² + d x + e, the invariants

    I=12ae-3bd+c²,
    J=72ace+9bcd-27ad²-27b²e-2c³

give Jacobian y²=x³-27I x-27J. The exact invariant ratio test
in verify.py shows the following small Weierstrass models
(with [a1,a2,a3,a4,a6] convention) are isomorphic over Q to those
Jacobians, with scale 6 or 12:

    D14 [1,0,1,-36,-70]
    D15 [1,1,1,-10,-10]
    D21 [1,0,0,-49,-136]
    D33 [1,1,0,-11,0]
    D34 [1,0,0,-103,-411]
    D46 [1,-1,0,-170,-812]

All six have rational 2-torsion. Completing the square and
moving a rational 2-torsion point to the origin gives the
integral model

    E: y²=x³+A x²+B x.

Its rational 2-isogenous curve is

    E': y²=x³-2A x²+(A²-4B)x.

The two standard 2-isogeny descent maps alpha,alpha' send
a finite point with x nonzero to its x-coordinate squareclass,
the identity to 1 and the distinguished 2-torsion point
to the squareclass of the linear coefficient B (respectively
A²−4B). For any rational point of E, the image squareclass
has a squarefree signed representative t dividing B.
Indeed an odd valuation at a prime not dividing B would
contradict the valuation of y², whether x has positive or
negative valuation. If x=t(U/V)^2 with coprime integers U,V
and x nonzero, substituting shows

    W² = t U⁴ + A U² V² + (B/t) V⁴

has an integral solution (the square on the right is an integer,
and a rational square root of an integer must be integral).
The standard 2-isogeny descent identity is

    2^(rank E(Q)+2)=|alpha(E(Q))|*|alpha'(E'(Q))|.

We give finite upper bounds for the two images by excluding
candidate t using a real obstruction or an obstruction modulo
a prime power p^k. Because U,V are coprime, at least one is a
p-unit. Scale that coordinate to 1 (homogeneity); it suffices
to check the two charts v=1, u arbitrary and u=1, v a
multiple of p. The companion script verifies by exhaustive
finite residue arithmetic that each excluded t cannot be a
square in either chart. In all supplied certificates the product
of the remaining image-size bounds is at most 4, proving rank 0
by the displayed identity. This is a rigorous finite local
descent test, not a numerical analytic rank or a BSD assumption;
the discovery GP rank scan is not used in verification.

## 3. Seven additional exact fields

For the following seven fields, all genus-zero cases are excluded,
at least one genus-one B remains allowed by splitting, but every
remaining J_D(K) has rank zero by the exact descent certificates.

| Discriminant d_K | Class number | Allowed genus-one D |
|---:|---:|---|
| -87 | 6 | 15 |
| -159 | 10 | 33 |
| -231 | 12 | 21,33 |
| -447 | 14 | 15 |
| -951 | 26 | 33 |
| -1167 | 22 | 15,33 |
| -1959 | 42 | 33 |

None satisfies the original split-2-and-3 pair condition.
The verifier independently checks fundamental discriminants,
class numbers via exact reduced positive quadratic forms,
Kronecker splitting symbols, the allowed list, and all local
rank certificates for both base Jacobians and twists. It verifies
the exact isomorphism of the small Jacobian equations to the
primary quartics by the invariant scaling relations above.

Hence in each of the seven fields the v70 upper bound

    Q_K(X)=O_K(X^(1/2))

holds unconditionally for actual full non-CM division-QM forms.
Its comparison to the genuine denominator is also unconditional;
density one among all genuine rational Bianchi eigensystems
continues to depend on the geometric dichotomy of the preceding
theorem.

The preceding PARI scan of fundamental discriminants up to 2000
found additional promising rank-zero cases, but the published
seven are the ones with the elementary local certificates here.
No claim of exhaustion of fields, all twists, or worldwide
priority is made.

## Reproduction

Run python3 verify.py. It uses only the supplied exact
certificate.json, local.py and Python's standard library.
The discovery.gp/log are optional provenance and not needed
for the proof. No numerical L-values or unverified rank database
are used. The local descent identity is the usual rational
2-isogeny descent (see Silverman–Tate, *Rational Points on Elliptic
Curves*, chapter III). The full Shimura genus formula and Jordan
finiteness input are as in v70.
