# Four exact discriminant-26 QM surfaces over Q(sqrt(−89))

These are frozen status −1 labels 2.0.356.1-9.1-a,b and 9.3-a,b,
upstream metadata −26. We construct Jacobians with all quaternionic
endomorphisms defined over K, verify their good local charts, and prove
their exact equality with the labelled automorphic compatible systems.
No rational-list completeness, conjectural modularity, or p=2 ramified
local-global preprint is used. We make no claim of genuine non-base
change or worldwide-first priority.

## 1. Full Shimura point, reconstruction and quaternionic endomorphisms

Let w²=−89 and K=Q(w). Guo–Yang, *Equations of hyperelliptic Shimura
curves* (arXiv:1510.06193), Example 33 and Appendix A Table 5, give the
canonical full curve X26 with
`y²=−2x⁶+19x⁴−24x²−169`, w26(x,y)=(x,−y).
In their normalization the full Atkin–Lehner Hauptmodul is s=x²,
taking CM−52, CM−8, CM−11 to 0,∞,1. Thus on X26/w26 the normalized
Lin–Yang Table 6 coordinate is j=x (with selection of the sign of
the CM−11 point), and (x,y)=(2,w) is an exact full K-point.
Lin–Yang, *Quaternionic loci in Siegel's modular threefold*
(arXiv:1807.00466), Appendix A [5,2,21] W=2 and Appendix B X_26^2,
give the corresponding principally polarized QM locus with j=2.
Both signs of the full quotient coordinate have full K-lifts; we use
the chosen Lin–Yang component/coordinate, not merely a trace fingerprint.

The explicit normalized Mestre conic/cubic reconstruction in
mestre.gp uses the exact formula in §5 of Lin–Yang,
i1=2^13*3^5*s6^5/s5^6, i2=2^9*3^5*s2*s6^3/s5^4,
i3=2^7*3^4*(4*s2*s6+s3*s5)*s6²/s5^4.
If H is a primitive integral multiple of the Mestre conic L,
the verified rational matrix P satisfies
Pᵗ H P = s diag(1,26,445), s=det(H)/(26*445).
The reference conic point found is
q=(15397/12584−29w/110,2581/12584+173w/2860,10359/62920).
The pencil construction and every exact sextic coefficient are replayed.
The primitive sextic F, increasing-degree coefficient pairs (constant,w coefficient), is

F356=[[-13779404815679320,-2632333819518832],[-12313579986953832,164339667571200],[-3409365017579604,175810221638040],[-11747111388400,81560304435104],[-31573506144534,4959412999860],[6061762780062,840964945920],[-270046256845,59604462302]];

For 9.1-a use the curve y²=(26942w−89356)F(x); for 9.1-b replace
the multiplier by its negative. For 9.3-a,b use respectively the
conjugate equations w→−w. The script verify-invariants.js computes
the exact transvectants in quadratic BigInt arithmetic independently
of the GP reconstruction and matches all three Lin–Yang absolute
Igusa invariants directly, with nonzero I2, I10 and covariant determinant.

A useful general conic step is implemented in qpoint. For a<0,
a rational division quaternion algebra (a,b) split by Q(w), w²=−D,
has a rational solution (u,v,t,s) to
a u²+b v²−ab t²+D s²=0. The pure norm form is anisotropic,
so s≠0; normalize s=1. In generators i²=a,j²=b, ij=−ji,
α=ui+vj+tij has α²=−D. The norm of α−w is zero over K.
If t=0, (-w,u,v) lies on X²−aY²−bZ²=0. Otherwise
(α−w)(v+ti) has zero ij coefficient and yields the explicit point
(aut−vw,uv−tw,v²−at²). Its last coordinate is positive,
so it is nonzero. The same formula applies whenever a rational
normalized norm solution is supplied. This replaces a merely
heuristic search for a conic point on a coordinate axis.

The geometry has actual full K-defined QM, not only geometric
QM. First, the maximal order in division B26 embeds geometrically
because these precise Igusa invariants are on its indicated Shimura
locus. The smooth good reductions at split5 (absolute rank-two
trace1) and split7 (absolute trace2) are ordinary. Their distinct
ordinary Frobenius fields Q(sqrt(−19)) and Q(sqrt(−6)) imply
End⁰(A_barK)=B26: a larger algebra has dimension a higher multiple
of4 as a left B26-vector space, injects into both M₂ of these
quadratic fields (each dimension8), and equality would force
incompatible centers. Thus non-CM. Prime2 ramifies and 13 is
inert in K; the quaternion algebra B26 therefore splits over K.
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

The exact untwisted discriminant norm is
2^68·3^120·89^10·1151^60; both multipliers have no extra prime
support. At the good split Q-prime3 (HNF b=2), set
x=1+π²X and divide y by π^6, π the uniformizer specified by
the actual prime ideal in GP. At ramified89 divide y by its
uniformizer. At the two split primes1151 (HNF b=1093 and58),
respectively divide y by π², and set x=641+πX and divide y
by π³. These are all smooth sextics. Every coefficient valuation,
squarefreeness and local Euler polynomial is checked exactly in
model.gp. The conjugate labels use the conjugate prime permutation,
computed by exact ideal arithmetic, rather than an assumed order.
At all the other good odd places the original sextic is smooth.
For each of the four labels, the script verifies all 23 stored good
odd signed traces, and all additional 14 good signed traces below.
No wild dyadic good-reduction assumption is needed yet.

## 3. Four independent modular-symbol rank and extra-Hecke certificates

For each of the two levels, the stored exact target eigensystem
lives in the integral dual of relative Bianchi homology with
trivial central character. The computed ambient dimension is 53,
cuspidal dimension18, denominators1. At each of the two primes
1000003,1000033 the successive projected necessary equations for
the two operators χ(2.1) and T(P2)χ(7.1), with eigenvalues1 and0,
have dimensions 53→27→1. Every actual integral eigenfunctional
reduces to this outer space (saturate its Q-line in the integral
dual lattice, and use pivot-normalized bases). The extra trace
operators act on this actual reduced line. Both labels at the same
level satisfy all the same imposed principal equations: the script
checks equality of the trace on every square ideal class and
equality of squared traces on every nonsquare class.

If an extra prime R is principal or of square class, the operator
is T(R) or T(R)χ(A) correcting by A², with scalar a_R
since central character is trivial. Otherwise choose a stored
prime Q of the same square-class genus, with nonzero a_Q and Q≠R.
The mixed coprime operator T(RQ), possibly corrected by χ(A),
has scalar a_R*a_Q. Each actual reduced scalar is uniquely
lifted to its signed rational integer by Hasse's bound; divide by
the actual stored a_Q for the label in question. The bianchi-progs
code checks exact norm and HNF prime ordering for every input row,
and the Python verifier independently proves nonzero modular minors,
complete kernel dimensions and the pivot-normalized multiplication
in both steps. At each level both test primes give identical added
scalar values. This does not use a table's asserted completeness,
nor curves to predict target coefficients.

The 14 additional test primes at level9.1 (norm,HNF upper right)
are (89,0),(121,0),(151,45),(157,15),(157,142),(211,79),
(211,132),(233,12),(233,221),(359,98),(359,261),(401,134),
(503,194),(797,388); level9.3 uses their conjugates, with
independently extracted actual values. The signed actual trace
comparisons for both twists at each level are in model.log.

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

For all four labels, the same stored 23 good odd traces give
17 odd values. A possible S3 quadratic sign character would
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
relative discriminant norm1, and the correct *split versus inert
parity at every actual stored good odd prime*.
Here the exact residual field is
L: x⁶−2x⁵−x⁴+10x³+82x²−8x+16=0, disc=−356³.
The certified class group is C4. There are three primes over2 and
one over the designated bad3. L(S,2) has dimension7, obtained from
unit and S-unit generators and the remaining even class relation.
Every stored and added test prime is explicitly lifted to all
prime ideals of L above it, with actual residue degree1 or3.
Restrict both 2-adic systems to G_L: residual traces are identically
even, determinant equal and all Frobenius traces at these primes
agree by the actual comparisons. At relative degree3 convert a to
a³−3qa; determinant becomes q³. The vectors of quadratic evaluations
of an exact S-squareclass basis have monomials of degrees1,2,3
forming a matrix of rank 25 on the stored probes, and rank63/63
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
