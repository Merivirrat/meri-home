# Source Frobenius tests for coefficient splitting and exact QM controls

These are **necessary geometric realization tests**, not a proof of generalized
Eichler--Shimura. The finite experiments below use four previously constructed
or published full-marked quaternionic surfaces and one elliptic control.
Neither a new Bianchi label nor a new global mod-7 realization is claimed.

## 1. The local rational Schur algebra

Let a strongly absolutely irreducible two-dimensional characteristic-zero
Galois representation have rational traces and cyclotomic determinant,
with projective Zariski monodromy PGL2 at the coefficient prime r. Its
local rational trace algebra is a central simple algebra A_r of dimension
four over Q_r: choose four image matrices forming a basis over the
algebraic closure; the trace Gram matrix is invertible and rational,
and tracing products against this basis shows that their multiplication
and every image matrix have rational coordinates. Thus A_r is either
M2(Q_r) or the quaternion division algebra.

For an ordinary good degree-one prime v of norm l != r, write its
Frobenius polynomial as X^2-t_v X+l and d_v=t_v^2-4l. Then:

* If d_v is a nonzero square in Q_r, A_r splits. A division algebra
  cannot contain a nonscalar element with a separable split quadratic
  reduced characteristic polynomial (the two linear factors would give
  nonzero zero-divisors).
* Conversely, if A_r splits, such v exist at positive density.
  The compact projective image is infinite, hence has nonzero
  p-adic Lie algebra, stable under the Zariski-dense adjoint action.
  Simplicity gives the full PGL2 Lie algebra and therefore an open image.
  In a sufficiently small split diagonal neighborhood of the identity
  one finds regular split elements, and the conditions of nonzero square
  discriminant and nonzero trace are open. Chebotarev produces infinitely
  many degree-one good primes in this open condition (primes of
  higher absolute residue degree have density zero). For l>4 the Hasse
  bound and t_v!=0 imply ord_l(t_v)=0, i.e. ordinary reduction.

So this is an exact characterization from *all* source traces under the
stated monodromy hypotheses. A finite successful sample certifies splitting,
but lack of a witness in a finite sample is not a proof of ramification.

For an actual surface A with full K-defined multiplication by an
indefinite quaternion division algebra D, an ordinary good reduction
has rational characteristic polynomial (X^2-t_v X+l)^2, and is isogenous
over the finite residue field to E_v^2. This follows from the finite-field
isogeny classification (the quadratic Weil number is ordinary, so its
simple Honda--Tate factor is an elliptic curve). Put L_v=Q(sqrt(d_v)).
Specialization embeds D into End^0_{F_l}(A_v)=M2(L_v), and extension
of scalars gives an isomorphism D tensor L_v = M2(L_v), by central
simplicity and dimension. Thus each ramified prime of D is nonsplit in
every ordinary Frobenius field. At a split coefficient prime r, Morita
gives A_r=M2(Q_r); at a ramified one, the Galois action on the rank-one
D_r-module is in the opposite quaternion algebra, so by absolute
irreducibility the trace algebra is D_r^op itself.

## 2. Rational-prime character gcd and actual models

Combine the splitting witnesses with the canonical-character trace gcd
from the companion rational-prime-gcd note. For a rational prime l,
both good split places give T12(t,l)-T12(t',l); an inert good place
gives l*(T12(t,l^2)-2*l^12); a ramified good place gives
l*(T24(t,l)-2*l^12). Here T_i is the power-trace recurrence.
Every ramified prime of a full candidate D divides all such integers;
the l factor in nonsplit cuts retains the case coefficient prime = l.
These are specializations of Arai's rational principal ideal identity,
arXiv:1409.3317; see the companion proof. We use no unproved absence of
split witnesses: the known geometric ramification sets are independently
available for these controls.

Models in models.gp (ascending sextic coefficients, s^2=-d):
* CDPSV, "On rational Bianchi newforms and abelian surfaces with quaternionic
  multiplication", equation (7.4), D=15 over Q(sqrt(-7)).
  Primary PDF: https://www.famaf.unc.edu.ar/~apacetti/papers/BianchiExample.pdf .
* Previously published project's v13 QM15 over Q(sqrt(-183)), lambda_a=61-s.
* Previously published project's v68 QM15 over Q(sqrt(-1767)), label 9.1-a.
* Previously published project's v307 QM10 seed over Q(sqrt(-3)).
* Independent genuine known Q(i) elliptic control from v418,
  y^2=x^3+(-2-i)x-1-i.

Exact reduction checks in scan.gp: at all rational split primes
3 <= l <= 2000 and both embeddings, discard nonsmooth reductions and
supersingular traces; PARI hyperellcharpoly must equal the square of a
quadratic Weil polynomial. The elliptic control uses ellcard.
For every coefficient prime in
2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53, the first witnessed
nonzero Q_r-square discriminant is recorded. This finds all split primes
in that list for all controls and no contradictory witness at independently
known ramification primes.

unified.gp then computes all usable rational-prime cuts through 211
(including inert and ramified places), directly counting over F_l or
F_(l^2), never substituting another row of a source table. Its resulting
gcds and surviving prime lists after Frobenius split and K-splitting tests:

| control | ordinary degree-one checks | cuts | gcd | candidates |
| --- | ---: | ---: | ---: | --- |
| CDPSV QM15, d=7 | 280 | 44 | 120960 | 3,5 |
| v13 QM15, d=183 | 286 | 44 | 17280 | 3,5 |
| v68 QM15, d=1767 | 266 | 41 | 17280 | 3,5 |
| v307 QM10, d=3 | 292 | 42 | 4320 | 2,5 |
| Gaussian elliptic | 288 | 45 | 64 | empty |

Only the known required division discriminants survive in the four QM
controls; the elliptic control excludes every indefinite division-QM
alternative represented by this source. The latter does not, by itself,
construct its elliptic curve: that curve is provided as the control.

### Relation to mod-7 orientation tests

The same scan records ordinary degree-one places where
d_v=-7*f_pi^2 and all primes of f_pi other than 7 are quadratic
residues mod 7. There are 8,10,10 such places for the three QM15
controls respectively. Examples are (l,t)=(11,4),(401,34),(37,6)
respectively. These supply Frobenius fields and conductors of exactly the
type relevant to the earlier local orientation criterion. They do not yet
produce an actual source-only orientation conflict, because a consistently
paired global mod-7 reference module for each QM15 surface was not
reconstructed in this experiment.

There are zero such instances for the QM10 control, necessarily:
Q(sqrt(-7)) splits 2, whereas every ordinary Frobenius field of a full
QM10 surface must split D10 and therefore cannot split 2.

## 3. A finite-depth Schur obstruction from marked product traces

This optional test needs strictly more input than individual Hecke traces:
it needs the traces of two *marked group elements* and their product,
together with their determinants. The same information can be obtained
from suitably identified classes in a finite representation quotient.
No claim that isolated unmarked Frobenius traces immediately give these
products is made.

For odd p, let x=tr(g), y=tr(h), z=tr(gh), d=det(g), e=det(h).
Set D_x=x^2-4d, D_y=y^2-4e and
N=D_x D_y-(2z-xy)^2. If D_x !=0, put

    u=g-x/2, v=h-y/2,
    w=v - (2z-xy)/D_x * u.

The traceless Cayley--Hamilton identities give
u^2=D_x/4, uw=-wu, and w^2=N/(4D_x).
When both squares are nonzero they span the trace quaternion algebra.
If D_x has even valuation and nonsquare unit part, then
L=Q_p(u) is unramified quadratic. In the split algebra M2(Q_p),
any map anticommuting with u is the semilinear map a*sigma on the
one-dimensional L-vector space; its square is Norm(a), of even
valuation. Consequently odd valuation of N/(4D_x) is impossible
in M2(Q_p).

This proves a genuine finite-precision obstruction. If integral x,y,z,d,e
are supplied modulo p^n, with

    n > v_p(D_x),   n > v_p(N),

and exact chosen integral lifts satisfy the nonsquare-unit and odd
valuation conditions, then **no compatible pair of matrices over
Z/p^n Z can have those marked traces and determinants**. Indeed any
hypothetical matrices admit arbitrary Z_p matrix lifts; all five
invariants still have the prescribed residues, and their integral
polynomial discriminant and N have the same exact valuations and unit
squareclasses. The preceding rational-matrix contradiction applies
to those lifts. This needs no delicate normalization of the actual
finite matrices.

Conversely, for the actual open projective image in the division algebra,
choose an unramified quadratic generator U with square a nonsquare unit,
and a quaternion uniformizer Pi with Pi^2=p times a unit and U Pi=-Pi U.
The projective elements 1+p^m U and 1+p^m Pi lie in the image for all
large m. For linear representatives differing by rational scalars, the
squareclasses of D_x and N/(4D_x) are unaffected. Hence a marked
trace-product search for these conditions eventually finds a finite-depth
obstruction at every division prime, provided the required marked
products can be queried. This is the elementary quaternion trace identity
and unramified norm valuation criterion, not a new classification theorem.

## Replay

From the scratch repository root, with PARI/GP installed, run
run.sh (or give a GP executable as its first argument). It removes only
generated data/log files in this package, then rebuilds exact tables.
Files data.gp and unified-data.gp contain full witnesses and cuts.
