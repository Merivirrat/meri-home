# Two exact discriminant-26 QM surfaces over Q(sqrt(−1259))

These are frozen status −1 labels 2.0.1259.1-9.1-a and 9.3-a,
upstream metadata −26. We construct Jacobians with all quaternionic
endomorphisms defined over K, verify their good local charts, and prove
their exact equality with the labelled automorphic compatible systems.
No rational-list completeness, conjectural modularity, or p=2 ramified
local-global preprint is used. We make no claim of genuine non-base
change or worldwide-first priority.

## 1. Full Shimura point, reconstruction and quaternionic endomorphisms

Let w²=−1259, K=Q(w), and a=(1+w)/2. Guo–Yang, *Equations of hyperelliptic Shimura
curves* (arXiv:1510.06193), Example 33 and Appendix A Table 5, give the
canonical full curve X26 with
`y²=−2x⁶+19x⁴−24x²−169`, w26(x,y)=(x,−y).
In their normalization the full Atkin–Lehner Hauptmodul is s=x²,
taking CM−52, CM−8, CM−11 to 0,∞,1. Thus on X26/w26 the normalized
Lin–Yang Table 6 coordinate is j=x (with selection of the sign of
the CM−11 point), and (x,y)=(−5,4w) is an exact full K-point.
Lin–Yang, *Quaternionic loci in Siegel's modular threefold*
(arXiv:1807.00466), Appendix A [5,2,21] W=2 and Appendix B X_26^2,
give the corresponding principally polarized QM locus with j=−5.
Both signs of the full quotient coordinate have full K-lifts; we use
the chosen Lin–Yang component/coordinate, not merely a trace fingerprint.

The explicit normalized Mestre conic/cubic reconstruction in
mestre.gp uses the exact formula in §5 of Lin–Yang,
i1=2^13*3^5*s6^5/s5^6, i2=2^9*3^5*s2*s6^3/s5^4,
i3=2^7*3^4*(4*s2*s6+s3*s5)*s6²/s5^4.
If H is a primitive integral multiple of the Mestre conic L,
the verified rational matrix P satisfies
Pᵗ H P = s diag(1,26,6295), s=det(H)/(26*6295).
The reference conic point is q=(−1259,−8w,−9).
The pencil construction and every exact sextic coefficient are replayed.
The primitive sextic F, increasing-degree coefficient pairs (constant,w coefficient), is

[[-222714130560094279,4318368957424288],[133568738336149644,6811668414572712],[111353121360593949,-1546388976884880],[-13784281449714200,-795523560274384],[-4149616147805877,62889804401280],[216773605190604,9398387421096],[11202971621471,-271953108368]]

For 9.1-a use y²=(7898250−118173a)F(x); for 9.3-a use its
conjugate equation w→−w, a→1−a.
The script verify-invariants.js computes exact transvectants
in independent quadratic BigInt arithmetic and matches all three
Lin–Yang absolute Igusa invariants directly, with nonzero I2, I10
and covariant determinant. See v65 for the general quaternion-norm
reference-conic point lemma; here the simpler explicit axis point
already suffices.

The geometry has actual full K-defined QM, not only geometric
QM. First, the maximal order in division B26 embeds geometrically
because these precise Igusa invariants are on its indicated Shimura
locus. The good Jacobian reduction at the designated good split3 (absolute rank-two
trace1) and smooth good split7 (absolute trace2) are ordinary. Their distinct
ordinary Frobenius fields Q(sqrt(−11)) and Q(sqrt(−6)) imply
End⁰(A_barK)=B26: a larger algebra has dimension a higher multiple
of4 as a left B26-vector space, injects into both M₂ of these
quadratic fields (each dimension8), and equality would force
incompatible centers. Thus non-CM. Both primes2 and13 are inert in K; the quaternion algebra B26 therefore splits over K.
Apply Jordan, as stated in Rotger–de Vera-Piquero §2.3 Thm2.13,
DOI 10.4153/CJM-2013-020-3, to the actual full X26 K-point, to get
a K-defined QM pair with a maximal-order embedding into End_K.

The geometric compatible principal polarization of the Lin–Yang
locus has Rosati b→μ⁻¹ bar(b)μ, μ²=−26. It descends as a morphism:
for a K-polarization λ0, λ0⁻¹λ lies in the full K-defined end algebra.
The polarized automorphism group is ±1. A finite-order Rosati-unit
of reduced norm+1 commutes μ and so is a root of unity in Q(sqrt(−26)).
A real matrix of determinant−1 and finite order has square1; in a
division algebra this forces ±1, a contradiction to determinant−1.
Consequently our K-model Jacobian (same geometric pp surface)
differs from that pp pair by a quadratic twist, preserving the
full K-defined quaternion algebra. Morita applied to the compatible
positive Rosati and alternating polarized Tate pairing gives the
rank-two representation with cyclotomic determinant and rank-four
Tate polynomials its square. Faltings and End⁰=B26 imply absolute
irreducibility after every finite field extension.

## 2. Good odd local charts and all signed trace data

The exponents and support of the exact untwisted discriminant norm
are 2^92·3^144·5^24·313^60·1259^10. The multiplier introduces
no extra primes. The following good odd local charts cover every
auxiliary place outside the actual bad split3. Write π for the
exact uniformizer supplied by the prime ideal in GP.

* At good split3 (HNF b=2), divide y by π^13 for the outer chart.
  Its reduction has exactly one triple factor x−1, and the other
  three roots simple; removing the square factor yields a smooth
  elliptic quartic. At the inner chart x=1+π²X, divide y by π^16;
  the separable cubic has trace−1, equal to the outer component.
* At split5 b=4, the outer reduction has one triple factor x−3,
  and three simple roots. The inner chart x=3+π²X, divide y by
  π³, gives a smooth cubic. At split5 b=0, use two disjoint
  triple charts centered4 and2, x=center+πX, y division π².
  Both elliptic traces at either place are 0.
* At inert313, x=30a+302+313X, divide y by 313³; normalized
  sextic is squarefree over F_(313²). At ramified1259 divide y by
  π; the resulting sextic is squarefree.

In each two-component case model.gp checks both exact relative
valuations, triple factor and matching center when nested, separate
root discs when disjoint, and cubic/quartic squarefreeness. Hensel
over an unramified extension places all six roots in these discs.
The cluster semistability criterion at odd residue characteristic
(Dokchitser–Dokchitser–Maistret–Morgan, arXiv:1808.08580, Thm1.8)
applies: each principal cluster has integral depth and even ν
(as seen in the exact square y normalizations), stable type is
compact, hence good Jacobian. The two elliptic characteristic
polynomials agree exactly, giving rank-four polynomial the square
of the rank-two polynomial. The other good odd primes have smooth
original sextic. Conjugate labels use actual ideal conjugation,
not an assumed prime order. All 23 stored good odd signed traces
and all additional 13 good signed traces match each label.

## 3. Four independent modular-symbol rank and extra-Hecke certificates

At each of the two levels we compute exact modular symbol
correspondences using bianchi-progs on relative homology with
trivial central character, ambient dimension89, cuspidal
dimension45, denominators1. At each of the two primes
1000003,1000033 the necessary principal operator equation
T(P3b)χ(17.1) (respectively T(P3a)χ(21.2) for the conjugate)
with eigenvalue−1 reduces the ambient dual space directly
89→1. Saturating the actual characteristic-zero eigenline in the
integral dual lattice gives a nonzero primitive vector mod p
satisfying these equations, so the projected line is its actual
reduction. The independent Python verifier checks exact nonzero
minors and the full kernel. Cl(K) has odd order15 so every ideal
class is a square, and all the added actual scalar operators are
T(R) or T(R)χ(A), as central character is trivial. Their recovered
scalar residues give unique signed lifts by Hasse's bound; both
test primes independently give exactly the same actual added traces.

The 13 additional test primes at level9.1, as (norm,HNF b), are
(79,29),(107,2),(109,3),(121,0),(167,56),(353,299),(361,0),
(367,171),(367,195),(419,161),(419,257),(619,72),(809,304).
Their conjugates are independently extracted at level9.3.
All are exact actual target Hecke values recovered via the
operator calculations, not predictions from the curve.
Every comparison is replayed in model.gp.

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

For both labels, the 23 stored good odd traces give 15 odd values. A possible S3 quadratic sign character would
vanish on all of these odd-trace Frobenii; the complete
K(S,2) basis obtained from certified class arithmetic has zero
annihilator. Thus the residual trace field must be a cyclic cubic
L/K. Cubic ray characters at the permitted support are enumerated
exactly (at residue3 conductor exponent ≤floor(3e/2)+1 by local
unit cubes; at residue2 any cubic ramification is tame).
Every good odd Hecke parity imposes either trivial or nontrivial
value in this ray group. There is a unique candidate line.
The code preserves the exact BNR group object from which the
character coordinates were computed, since rebuilding a ray class
group may change its generator basis. It independently checks that
the generated field has exactly three automorphisms fixing K,
relative discriminant norm16, and the correct *split versus inert
parity at every actual stored good odd prime*.
Here the exact residual field is
L: x⁶+64x⁴+1024x²+5036=0, disc=−16·1259³.
The certified class group is C30×C6. There is one totally ramified prime over inert2 and one inert prime over the designated bad3. L(S,2) has dimension7, obtained from unit and S-unit generators and the two remaining even class relations.
Every stored and added test prime is explicitly lifted to all
prime ideals of L above it, with actual residue degree1 or3.
Restrict both 2-adic systems to G_L: residual traces are identically
even, determinant equal and all Frobenius traces at these primes
agree by the actual comparisons. At relative degree3 convert a to
a³−3qa; determinant becomes q³. The vectors of quadratic evaluations
of an exact S-squareclass basis have monomials of degrees1,2,3
forming a matrix of rank 30 on the stored probes, and rank63/63
after the true additional Hecke probes, separately for each label.
This is the full noncubic hypothesis in Livné's theorem (not a
weakened statistical criterion). It proves equality of semisimple
restrictions. Strong absolute irreducibility of the geometric
side on G_L gives Clifford descent; a difference character on
Gal(L/K)=C3 with equal determinant is trivial.

Compatibility and Chebotarev now also identify the odd-coefficient
Tate representations. Division QM forces potentially good
reduction (a semistable toric part of rank≤2 cannot carry B26 on its
rational character lattice). At any finite place choose a different
odd coefficient prime for ordinary local-global compatibility.
Even semisimplified compatibility suffices to establish the exact
conductor: geometric WD monodromy is zero, and after potential good
reduction its Frobenius is pure weight1. Any hidden Steinberg
monodromy would give eigenvalue ratio q or q⁻¹, impossible.
Thus the exact rank-two conductor is the stated level9.1 or9.3,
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
node verify-invariants.js. Generate rank.in and rank-conj.in from
input.gp and input-conj.gp. Compile the corresponding C++ sources
like v59/v64 using public bianchi-progs object files and libraries
(SCALAR_OPTION=2 long; arbitrary precision INT field/ideal
arithmetic independent), and execute from its code/ folder.
Run verify-restricted.py on each of the four generated .rows files;
the compact rank certificates preserve the exact minor ranks and
matrix/kernel file digests. The numerical outputs can be regenerated
without relying on an external form-dimension catalogue.
