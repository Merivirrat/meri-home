# Four exact discriminant-14 QM realizations over Q(sqrt(−53))

The four frozen status −1 labels are 2.0.212.1-9.1-a,b and
2.0.212.1-9.3-a,b, upstream metadata −14. They are realized by explicit
genus-two Jacobians with full quaternionic multiplication defined
over the stated field. Both level pairs receive independent full
ordinary Livné comparisons; no recent local-global preprint,
historical newspace dimension or rational-list completeness assumption
is used. This is new within our project, no worldwide priority or
genuineness claim.

## 1. Exact geometric reconstruction from X14

Let K=Q(w), w²=−53. González–Rotger (*Non-elliptic Shimura curves of
genus one*, arXiv:math/0612732) give X14:

    Y²=−X⁴+13X²−128.

A rational-X bounded search of primitive fractions |u|,|v|≤2500,
checking −f(u/v)/53 is the square of a rational number, gives the
small admissible point X=−8,Y=8w. For the compatible principal
polarization quotient X14/w14, use Lin–Yang's Hauptmodul j=X/4
(as normalized in v23 against their Ex.30–31, Table6 and CM divisors);
here j=−2. The ambiguity j→−j comes from the other Atkin–Lehner
choice of point. Both signs matched the trace squares in a preliminary
bounded sieve; the negative one gives the smaller exact model and
is the one proved below. This search does not claim to exhaust all
points or determine a proof from trace squares.

Lin–Yang (*Quaternionic loci in Siegel's modular threefold*,
arXiv:1807.00466), Eq.(17), give the three absolute Igusa invariants
on this component. We use the exact Mestre linear conic/cubic
formula of v24, setting r4=I4/I2²=i2/i1, r6=I6/I2³=i3/i1,
r10=I10/I2⁵=1/i1. The rational normalized Mestre conic has matrix L.
Instead of finding a point by a large height search over K, the new
explicit construction computes a rational matrix P satisfying

    PᵗLP = s diag(1,14,159),   s=det(L)/(42·53).

It successively solves exact rational quadratic forms for a vector
of L-norm s, then in its L-orthogonal complement a vector of norm
14s, then normalizes the final orthogonal line to norm159s. The
code checks both the exact isometry and last rational square.
The reference conic has K-point (−53,−2w,−1). The pencil through it
with direction (T,1,0), using the diagonal bilinear form, gives a
quadratic homogeneous parameterization G(T). Apply P to G and
substitute into the exact Mestre cubic. The resulting primitive
sextic F has ascending coefficients in the (1,w) basis:

    [(-49883176,-5647152),(-78387848,10756480),(50392188,8470728),
     (25596032,-2337888),(-3183922,-812812),(-723450,43008),
     (12667,5026)].

`mestre.gp` constructs and verifies each rational isometry/point
and the exact coefficients with a nonzero discriminant. The
independent `verify-invariants.js` computes all transvectants,
I2,I4,I6,I10, covariant nondegeneracy, and the three absolute
Igusa equalities directly against Lin–Yang at j=−2. This verifies
Mestre inversion itself, not only its output trace fingerprint.
The equations for a,b at 9.1 are y²=−wF(x), y²=wF(x);
those at 9.3 are the corresponding conjugate equations w→−w.
The initial S-squareclass fit (dimension6) uses bad-prime support
from the sextic discriminant and candidate level; the unique signed
classes match all 95 stored good traces outside that support.

## 2. Why the full quaternion algebra is defined over K

The geometric point just reconstructed belongs to the component
of principally polarized surfaces obtained from X14/w14 with a
compatible quaternionic Rosati ρ_μ(b)=μ^{-1}bar(b)μ, μ²=−14.
The reconstructed pp Jacobian is geometrically isomorphic to that
point by its exact absolute invariants, in the nondegenerate case.
Non-CM follows independently from the good ordinary reductions at
split norms13 and17: their rank-two trace absolute values3 and1
give distinct quadratic Frobenius fields Q(sqrt(−43)) and
Q(sqrt(−67)). The geometric reduction endomorphism algebras are
M₂ of these ordinary elliptic fields. Specialization injectivity
of End⁰ and the left B14-vector-space dimension show any geometric
endomorphism algebra strictly larger than B14 would have dimension8
and be equal to both eight-dimensional algebras, impossible by
their different centers. Hence End⁰(A_barK)=B14, non-CM.

The full X14 point is K-rational, not merely its image in genus-two
moduli. The quaternion algebra B14 ramifies exactly at2 and7.
Here 2 ramifies in K and 7 is inert, so local degrees2 at both
ramified quaternion primes imply B14⊗K is split. Jordan's theorem,
as precisely stated by Rotger–de Vera-Piquero, *Galois Representations
Over Fields of Moduli and Rational Points on Shimura Curves*,
Canadian J. Math., DOI 10.4153/CJM-2013-020-3, §2.3 Thm2.13,
therefore supplies an actual pair (A,ι:O14→End_K(A)) over K
representing this non-CM X14 point. This is not an assumption that
any geometrically quaternionic moduli point descends its endomorphisms.

We must still account for the principal polarization and our
specific Jacobian form. Choose a K-polarization λ0 on the Jordan
surface A (as an actual projective abelian variety over K). The
geometric principal λ associated with the quotient/moduli point
has λ0⁻¹λ∈End⁰(A_barK)=B14; by full QM on the Jordan pair it is
defined over K. Thus λ is also defined over K as a morphism. For
this compatible polarization, Aut(A,λ)=±1: let α be a polarizing
unit of finite order. The Rosati equation is
μ⁻¹bar(α)μα=1. If reduced norm is +1 it forces α to commute with μ,
so α is a root of unity in Q(sqrt(−14)), hence ±1. The only other
norm possibility for a unit of finite order is −1; its matrix over
R has finite order and determinant−1, hence eigenvalues +1 and−1,
which would imply α²=1, impossible for a noncentral element of a
division algebra. Therefore the K-form of the pp Jacobian from
our sextic differs from (A,λ) by a quadratic cocycle valued in ±1.
All endomorphisms still descend, since ±1 centralizes B14.
This explicitly proves full quaternionic multiplication of our
actual Jacobian defined over K. Faltings then gives strong absolute
irreducibility of its rank-two constituent on every finite base
extension. The positive orthogonal Rosati and polarization give a
rank-two alternating cyclotomic form by Morita, hence determinant
is exactly cyclotomic and the full Tate polynomial is its square.

## 3. Exact support and local signed comparisons

The sextic discriminant norm has prime support 2,3,7,53, and the
twist ±w introduces no other prime. At the inert prime7, substituting
x=7X and dividing y by 7³ gives a smooth sextic over F49 with
rank-two trace0. At the ramified53, y division by uniformizer w
gives a smooth sextic, again trace0. Both twists are verified in
model.gp. At the good split prime3 (w=1) the sextic reduction has
one triple at x=1 and three other simple roots. For the triple,
substitute x=4+9X and y=3³Y in the curve for a: a separable cubic
over F3. The outer normalized component is the quartic obtained
by dividing the original reduction by (x−1)²; it is squarefree
of degree4 and its Euler polynomial equals the inner one,
X²+X+3 (trace−1) for a, and X²−X+3 (trace+1) for b. Hensel's
lemma in the inner chart and at the outer simple roots accounts
for all six roots in an unramified extension, with invariant
principal triple depth2 and even cluster valuation6. Thus the
odd-residue cluster semistability criterion gives stable compact
type with two elliptic components, hence good Jacobian reduction;
see Dokchitser et al., *Arithmetic of hyperelliptic curves over
local fields*. The other prime3 is the designated bad-level
prime and does not enter the allowed good places. No assertion
about dyadic good reduction is needed yet. The geometric coefficient-
2 system is unramified outside S={unique prime above2, actual
prime above3 of the specified level}. The same holds for target.

All **98 stored good odd traces for each of the four actual labels**
are directly checked (squared characteristic polynomials). At
9.3 we pull back each prime through w→−w and evaluate the original
charts; this directly handles the fact that the 100-entry source
cuts the final split pair at rational prime503. It would not be
valid to assume the source's finite list is invariant under
conjugation. The stored dyadic good trace is zero for all labels;
that is recovered by strict global equality below, not supplied
as an independent local curve prediction.

## 4. Full ordinary Livné certificates

At coefficient prime2, the residual semisimple traces and
determinants are F₂-rational by continuity and Frobenius density.
As in D91/D516, semisimple finite-field descent reduces the residual
image possibilities to GL₂(F₂). Every potential S3 sign character
lies in K(S,2) and is killed by the actual odd-trace primes. Exact
S-squareclass enumeration gives sign-kernel dimension0, with 71
odd stored good traces each, so S3 is impossible. This remains
an argument about the actual automorphic target before geometry,
not a hypothesis about its endomorphisms. For the geometry the same
trace constraints hold (also B14 is division at coefficient prime2,
with residue F4). All possible cyclic cubic ray characters, using
full allowed tame/wild conductor bounds, leave exactly one kernel,
the unramified Hilbert class cubic of K. Its absolute polynomial is

    x^6−4x⁴−6x³+57x²−94x+62,

of discriminant −212³ and class group C2 certified by PARI.
Call this L. Its S-primes above the actual bad prime3 and dyadic2
are explicitly computed in livne.gp, which derives the full S-unit
and S-class squareclass basis (dimension7). On restriction to G_L,
both systems have globally even residual trace and equal cyclotomic
determinant. Every actual good K-prime yields matching characteristic
polynomials in L (for relative degree3 trace becomes a³−3qa).
The standard ordinary noncubic rank for all monomials of degree1–3
is **63/63** on the actual 9.1 source rows. For the 9.3 labels, pull
back their actual source primes by conjugation and independently
obtain **63/63** on the same L after pullback; the final p503 test
comes from the *other* prime than the 9.1 test. This explicitly
avoids inferring equality of conjugate labels from a truncated list.
Both members of a level pair have the same residual parity and
actual signed geometric matches, so each uses the full rank test.

The ordinary Livné comparison theorem over a common finite splitting
coefficient field proves equality of the semisimplified restrictions
to G_L. By strong absolute irreducibility and Clifford theory,
the systems over K differ at most by a character of Gal(L/K)=C3.
Their equal determinants force that character to be trivial.
The geometric systems are thus exactly modular with the actual
labelled Bianchi eigensystems. For the 9.3 levels the comparison is
on the pulled-back representations, then conjugate back.

Compatibility and Chebotarev give equality also at any odd
coefficient prime. Use away-from-coefficient local-global
compatibility at finite places, in particular the dyadic place via
an odd coefficient prime. Full division QM forces potentially good
reduction, for a nonzero semistable toric part of rank≤2 cannot
carry faithful B14 action on its rational character space. The
geometric WD monodromy is zero and potential good Frobenius pure
weight one, so nonzero target Steinberg monodromy (ratio of
Frobenius eigenvalues q or q^{-1}) is incompatible. Thus both local
Euler factors and Artin conductors match including good dyadic2
trace0. Exact rank-two conductor9.1 (or9.3) follows; rank-four
Jacobian conductor is its square. No July2026 p-adic LGC theorem
is needed.

## 5. Reproduction

Python3, PARI/GP2.17.2 and Node.js with BigInt:

    python3 restore-source.py
    gp -q -f -s 500000000 mestre.gp
    node verify-invariants.js
    gp -q -f -s 500000000 model.gp
    gp -q -f -s 500000000 livne.gp

Source metadata pins every actual public Git row and trace digest.
If raw HTTPS is rate limited, restore with `--blob-dir DIR` from
locally retrieved public Git blob bytes, checking hashes. Do not
publish generated source-data.gp or upstream bulk trace arrays.
No new Hecke values are needed in this case. The exact reconstruction
and finite-field local charts are independent of the subsequent
complete global comparison.
