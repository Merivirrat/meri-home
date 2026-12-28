# Four exact discriminant-15 QM surfaces over Q(sqrt(−1767))

These are frozen status −1 labels 2.0.1767.1-9.1-a,b,c,d,
upstream metadata −15. We construct Jacobians with all quaternionic
endomorphisms defined over K, verify their good local charts, and prove
their exact equality with the labelled automorphic compatible systems.
No rational-list completeness, conjectural modularity, or p=2 ramified
local-global preprint is used. We make no claim of genuine non-base
change or worldwide-first priority.

## 1. Full Shimura point, reconstruction and quaternionic endomorphisms

Let w²=−1767, K=Q(w), and a=(1+w)/2. Guo–Yang,
*Equations of hyperelliptic Shimura curves* (arXiv:1510.06193),
Example32 (matching Jordan's original model) gives the full X15

    3Y²+(X²+3)(X²+243)=0.

The canonical full Atkin–Lehner Hauptmodul s=X² has s(CM−12)=0,
s(CM−3)=∞, s(CM−7)=81. Thus the normalized Lin–Yang Table5
Hauptmodul is j=X²/81. Our full K-point (X,Y)=(135,252w)
satisfies the displayed equation and maps to j=225. Lin–Yang
*Quaternionic loci in Siegel's modular threefold*
(arXiv:1807.00466), Appendix A [5,0,12], W=4 and Appendix B
X_15^1 give the precise polarized QM component used here.
The rational x-coordinate search and finite trace-square sieve
selected this point; the proof below establishes the actual target.

Use the direct exact Mestre conic/cubic formulas as in v65.
If H is a primitive integral multiple of the Mestre conic L,
the verified rational matrix P satisfies
Pᵗ H P = s diag(1,15,5301), s=det(H)/(45*1767).
The reference K-point is q=(−1767,−11w,4).
Parameterize the reference conic by the pencil, transform by P
and substitute in Mestre's cubic. The primitive sextic F has
increasing degree coefficients (constant,w coefficient):

[[-17199099212589,869898729150],[52792320478140,678927438486],[19643363341101,-755298546750],[-10182744122040,-170917039436],[-1473670658115,43710447330],[176948970300,3825470550],[7296163875,-169177250]]

The four equations for 9.1-a,b,c,d are y²=δF(x), where
respectively

    δ_a=−4190a−59750,
    δ_b=−1334670a−77071830,
    δ_c= 444890a+25690610,
    δ_d= 12570a+179250.

The exact GP reconstruction checks all coefficients and the
nonzero discriminant. The independent BigInt script computes
transvectants and verifies the three absolute Igusa invariants
directly from Lin–Yang's s2,s3,s5,s6 formula for this component,
with I2,I10 and the covariant determinant nonzero.
All four models are quadratic twists of the same geometric pp
surface, so the following field-of-definition argument applies
simultaneously.

The geometry has actual full K-defined QM, not only geometric
QM. First, the maximal order in division B15 embeds geometrically
because these precise Igusa invariants are on its indicated Shimura
locus. The smooth good reductions at split11 and13 (absolute rank-two
trace2 at each) are ordinary. Their distinct
ordinary Frobenius fields Q(sqrt(−10)) and Q(sqrt(−3)) imply
End⁰(A_barK)=B15: a larger algebra has dimension a higher multiple
of4 as a left B15-vector space, injects into both M₂ of these
quadratic fields (each dimension8), and equality would force
incompatible centers. Thus non-CM. Prime3 ramifies and prime5 is
inert in K; the quaternion algebra B15 therefore splits over K.
Apply Jordan, as stated in Rotger–de Vera-Piquero §2.3 Thm2.13,
DOI 10.4153/CJM-2013-020-3, to the actual full X15 K-point, to get
a K-defined QM pair with a maximal-order embedding into End_K.

The geometric compatible principal polarization of the Lin–Yang
locus has Rosati b→μ⁻¹ bar(b)μ, μ²=−15. It descends as a morphism:
for a K-polarization λ0, λ0⁻¹λ lies in the full K-defined end algebra.
The polarized automorphism group is ±1. A finite-order Rosati-unit
of reduced norm+1 commutes μ and so is a root of unity in Q(sqrt(−15)).
A real matrix of determinant−1 and finite order has square1; in a
division algebra this forces ±1, a contradiction to determinant−1.
Consequently our K-model Jacobian (same geometric pp surface)
differs from that pp pair by a quadratic twist, preserving the
full K-defined quaternion algebra. Morita applied to the compatible
positive Rosati and alternating polarized Tate pairing gives the
rank-two representation with cyclotomic determinant and rank-four
Tate polynomials its square. Faltings and End⁰=B15 imply absolute
irreducibility after every finite field extension.

## 2. Good odd local charts and all signed trace data

The exact untwisted discriminant norm is
2^236·3^34·5^24·7^84·19^10·31^10; all four multipliers
introduce no extra prime support. At every auxiliary odd place
outside the designated ramified3, the explicit charts are as follows.

* At inert5, there are two disjoint triples, one finite centered
  3a+1 and the other at reciprocal coordinate x'=1/x centered0.
  In each chart use center+5X and divide y (or y/x³ in the
  reciprocal chart) by 5². Both reductions are smooth cubics,
  with same elliptic Euler polynomial (for the first multiplier
  trace −10 over F25, with the corresponding twist signs checked).
* At split7 HNF b=4, outer x=6+πX, y division π³; inner
  x=5a−9+π³X, y division π⁶. At split7 HNF b=2, outer
  x=5+πX, y division π³; inner x=28a−2179+π³X, y division π⁶.
  The outer normalized sextics have exactly one linear triple
  factor; the other roots simple. Removing the square of this
  factor yields an elliptic quartic. The inner chart is a
  separable cubic at the correct reduced triple center.
  Both elliptic traces are 0 at either split7 place.
* At ramified19 and31 simply divide y by the corresponding
  uniformizer; the normalized sextics are smooth.

All center, depth and coefficient valuation checks, squarefree
components and exact point-count polynomials are implemented
in model.gp. Disjoint or correctly nested triple discs contain
all six roots by Hensel over an unramified extension. The odd
residue cluster semistability criterion (Dokchitser–Dokchitser–
Maistret–Morgan, arXiv:1808.08580, Thm1.8) applies to the integral
principal depths and even ν exhibited by these square chart
normalizations. The associated reduction is of compact type
with good Jacobian. The remaining good odd primes have smooth
sextic directly. Every one of the four labels has all 23 stored
good odd signed traces and all four added odd traces verified.
No assumption is made about the wildly nonminimal dyadic charts
before global comparison.

## 3. Two-prime rank certificate and four acquired target traces

At the sole level9.1, whose prime over3 is ramified, compute
the exact homological principal Hecke correspondences with
trivial central character. The ambient relative homology
dimension is 394, cuspidal dimension299, denominators1.
At both primes 1000003 and1000033 the three necessary projected
operator equations

    χ(601.1)=1,
    χ(19.1)=1,
    T(P2a²)χ(2.2)=−1

have successive dimensions 394→242→129→1. The nonzero
trace genus span is all 4/4 classes. The exact modular minors
and normalized kernels are independently checked with the Python
verifier. Every characteristic-zero target eigenvector meets
the integral dual generator lattice in a primitive line, whose
nonzero reductions lie in these projected necessary kernels.
Thus the actual target line reduces to the unique line found.
The same necessary eigenvalues hold for the other three labels:
the model script verifies equality of the trace on every square
ideal class and equality of trace squares on every nonsquare
class at every actual stored good prime.

The four additional true Hecke probes (norm,HNF b) are

    (157,45), (173,44), (197,88), (241,49).

For the first the actual scalar comes from T(P157) with
a square-class correction. For each remaining prime we use
the same-genus nonzero stored prime Q (norm2,11,13 respectively)
and, if needed, central χ(A), so the coprime mixed principal
operator's scalar is a_P a_Q. Its signed integer lift is unique
by Hasse, and each label's actual known a_Q determines a_P,
with no use of a geometric trace prediction. Both mod primes
give the same four scalars [10,−10,40,−36] for the common
principal line. All four models' corresponding signed rank-two
Frobenius traces are independently checked.

## 4. Unconditional global comparison

We use the actual two-dimensional 2-adic representation of each
weight-two rational Bianchi system with trivial central character,
unramified outside 2 and its level, trace a_P and determinant
N(P) at good odd primes. For a rational-trace degree-two
representation, its irreducible Q2 trace algebra is either split
or quaternion division (trace pairing); in the first case its
residual image lies in GL₂(F₂)=S3. In the division case a compact
group in the division algebra preserves a maximal order, and
the semisimplified residual trace character factors through its
residue field F4×, cyclic order3. In the reducible case the
characters either have repeated rational eigenvalues or lie in a
common degree≤2 extension, as follows by solving for each
character from tr(h),tr(gh) with g having distinct eigenvalues.
Reduction therefore gives the same alternatives for odd trace:
nontrivial C3 in residue F4× or a 3-cycle in GL2(F2).
This applies also to the characteristic-zero QM constituent,
without any elliptic-realization assumption.

Here all 23 stored good odd traces of each actual target and
the candidate geometry are even. This alone would not prove
that their residual traces are everywhere even. Complete class
and ray arithmetic does prove it: certify Cl(K)=C16×C2 and
K(S,2)=⟨−1,−7a+213,2,3⟩, with S the two split dyadic primes
and the ramified3 prime. A residual C3 would require a
nontrivial cubic ray character satisfying all of the exact
stored parity equations. There are none. Any S3 residual image
would have a nontrivial quadratic sign character in the same
four-dimensional squareclass space: all 15 possibilities are
enumerated. For each sign extension M/K, the order-three
anti-invariant ray characters of M allowed by the same ramification
and parity constraints are also enumerated. Each list is empty.
The cubic conductor bound at residue3 is floor(3e/2)+1
by local unit cubes (and degree-three ramification at residue2
is tame); the sign character is unramified outside S. In the
S3 case the cyclic cubic restriction to the sign extension
cannot have tame 3-ramification over a ramified sign place of
residue characteristic2, since wild inertia is a normal 2-group
of its inertia image, whereas S3 has no normal C2 and its tame
quotient is cyclic. This is the raymod bound used in the code.
The enumeration preserves the original ray class group objects
when returning character coordinates, and in this case all
possible cubic lists are empty. It uses no elliptic-only local
filter. Both compatible systems therefore have everywhere even
residual traces. (At a reducible residual representation of
dimension2 over F2, any remaining 2-group has even trace.)

The actual 2-adic geometric and target representations have
equal cyclotomic determinant and agree at all tested Frobenii
by the exact signed point-count and Hecke computations.
With the certified four-dimensional K(S,2) basis, the
nonconstant multilinear monomials of degrees≤3 form a
14-dimensional vector space. The stored tests give rank10;
adding the four genuine Hecke probes yields rank14/14,
independently for each of the four labels. This is precisely
Livné's noncubic criterion over K itself, with no residual
extension necessary. Thus the semisimple 2-adic representations
coincide globally.

Compatibility and Chebotarev now also identify the odd-coefficient
Tate representations. Division QM forces potentially good
reduction (a semistable toric part of rank≤2 cannot carry B15 on its
rational character lattice). At any finite place choose a different
odd coefficient prime for ordinary local-global compatibility.
Even semisimplified compatibility suffices to establish the exact
conductor: geometric WD monodromy is zero, and after potential good
reduction its Frobenius is pure weight1. Any hidden Steinberg
monodromy would give eigenvalue ratio q or q⁻¹, impossible.
Thus the exact rank-two conductor is the stated level9.1,
with rank-four conductor its square. In particular its good
dyadic trace follows from the established global equality.
The proof does not depend on any recent unverified p-adic LGC
preprint.

## 5. Reproduction

Python3, NumPy, Node.js BigInt, PARI/GP and the public bianchi-progs/
eclib versions 20261210 (FLINT3.6, NTL, GMP, MPFR). First restore
the exact public source rows with restore-source.py, using optional
--blob-dir for independently retrieved SHA-pinned bytes. Do not
publish generated source-data.gp or rank inputs; upstream licence
was not established.

Run gp -q -f -s 1000000000 for mestre.gp, model.gp, livne.gp and
node verify-invariants.js. Generate rank.in from
input.gp. Compile the corresponding C++ source
like v59/v64 using public bianchi-progs object files and libraries
(SCALAR_OPTION=2 long; arbitrary precision INT field/ideal
arithmetic independent), and execute from its code/ folder.
Run verify-restricted.py on each of the two generated .rows files;
the compact rank certificates preserve the exact minor ranks and
matrix/kernel file digests. The numerical outputs can be regenerated
without relying on an external form-dimension catalogue.
