# Eight exact discriminant-10 QM realizations over Q(sqrt(−170))

The frozen status −1 labels `2.0.680.1-9.1-a,b,c,d` and their
conjugates `2.0.680.1-9.3-a,b,c,d` have upstream metadata −5.
They are exactly realized by the genus-two Jacobians below. The
metadata is only an inverse-search hint; no claim of genuinely
non-base-change forms or worldwide priority is made. These eight
comparisons are strict, using the ordinary full Livné test, not a
preprint-dependent result or a historical dimension enumeration.

## 1. Exact geometry and search

Write K=Q(w), w²=−170, and z²=−10. On the Baba–Granath full
Shimura conic of discriminant10,

    A²+2B²+C²=0,
    (A,B,C)=(12,w,14),     h=(-7w-29z)/20,     h hbar=1/5.

The parameter j=(A²−25B²)/(4A²)=2197/288. In particular the
full-endomorphism square roots sqrt(1−4j)=5w/12 and
sqrt(8j−27)=35/6 lie in K. The explicit quadratic net of v20
is evaluated at this point. Its exact primitive sextic F has
ascending coefficients (constant,w coefficient):

    [(-5374175000,-212324000),(3547824000,-688827000),
     (6528958500,108402000),(0,205004200),(-652895850,10840200),
     (-35478240,-6888270),(5374175,-212324)].

The four level9.1 curves are y²=dF(x), with d respectively
1014w−31980, −2(1014w−31980), 71058w+120900,
−2(71058w+120900). For the four corresponding level9.3 labels
use their exact conjugate equations w→−w. The model.gp arithmetic
confirms that each conjugate label is uniquely determined by the
complete signed prime-permutation comparison, a→a, b→b, c→c, d→d.
The discriminant of F is 2^112·3^12·5^20·13^12. `net.py` verifies
all seven exact coefficients, discriminant, conic and norm directly.

Discovery restricted to the rational conic branch
A²+C²=340 B₀², B=w B₀, with base point (18,−1,4).
The line pencil A=18Q−2Vu, B₀=−Q, C=4Q−2Vv, where
Q=u²+v², V=18u+4v, gives a rational parameterization.
In the bounded primitive integral search |u|,|v|≤2000,
20 split-place trace-square filters (singular reductions unknown)
leave four equivalent parameters (−3:1),(1:3),(5:3),(−3:5),
all j=2197/288 with 18 actual smooth matches; both primes over13
were unknown because the displayed charts were singular there.
The exact signed twist search enumerated the S-squareclasses
at primes above2,3,5,13 (dimension7) and matched the 20 good
stored places outside that support. This is bounded search evidence,
not a global proof; the following complete arithmetic and Galois
comparison is independent of how the model was discovered.

By Baba–Granath, *Genus 2 Curves with Quaternionic Multiplication*
(2008), DOI 10.4153/CJM-2008-033-7, Theorems4.7,4.8,4.10 and
Proposition4.12, the smooth non-CM family has full quaternion order
of discriminant10 defined over K under the displayed square-root
conditions. To verify non-CM and absence of extra endomorphisms,
use the good ordinary reductions over the norms13 and19. Their
rank-two traces have absolute value2; the Frobenius quadratic
fields are respectively Q(sqrt(−3)) and Q(sqrt(−2)). The geometric
reduction end algebras are M₂ of those fields. Specialization
injectivity and the left-division-algebra vector-space dimension
argument (as in D91/D516) force End⁰(A_barK)=B10 fully defined
over K. Faltings yields strong absolute irreducibility of the
rank-two constituent and positivity of the indefinite quaternionic
Rosati gives the alternating cyclotomic form by Morita. Its determinant
is the cyclotomic character. Every quadratic twist preserves full QM.

## 2. Local good support and signed arithmetic

Although the displayed polynomial discriminant is large, the
Jacobian is good at every odd place except possibly the designated
prime above3 (HNF [3,1;0,1], level9.1 for the first four).
The four twist multipliers have rational norm support exactly
{2,3,5,13}, and even relative valuations at every good odd prime.
At the ramified prime over5, x=wX, y=w⁴Y for the first curve gives
a separable degree-six reduction; its rank-two trace is zero.
The other multipliers are even-valuation local twists and checked.

At each of the two split primes above13 there are two distinct triple
clusters. For w=5 mod13 use the affine chart x=6+13X and infinity
chart x_inv=13X; for w=8 use x=13X and x=6+13X. Each y is divided
by the square of a local uniformizer. The two normalized cubics
for each place are separable and yield the same rank-two trace.
All six roots are exactly accounted for in these charts by Hensel's
lemma over the unramified extension. The two depth-one principal
triples are disjoint in the reduced projective line and have even
cluster valuation4. Thus the odd-residue-characteristic cluster
semistability criterion gives stable compact type with two smooth
elliptic components, hence good Jacobian reduction over K. The
same applies at the good prime over3 (w=1), with charts x=1+3X and
x_inv=3X and corresponding y division by local uniformizer squared:
both cubics are x³+x²+1 for the first curve. At every such place
model.gp prints the exact local normalized coefficient valuations,
separable cubics and their rank-two Euler polynomials for all four
curves, with the extra half of relative twist valuation accounted
for. This arithmetic yields all **24 stored good odd signed traces**
per first-level label. Conjugate equations obtain the corresponding
24 good odd traces by exact prime transport, not by merely fitting a
second set of finite traces. The stored good trace at dyadic2 is
not used in the test or claimed as an independent point count;
it will follow from the global equality and local compatibility.

The only possible ramification support of the geometry at coefficient
prime2 is therefore S={the unique dyadic prime, designated prime
above3}. This is exactly the allowed automorphic support. We do not
assume good dyadic reduction or the exponent at bad3 before the
comparison. The semistable cluster criterion here refers to
Dokchitser et al., *Arithmetic of hyperelliptic curves over local fields*,
for odd residue characteristic; no dyadic cluster approximation is
required.

## 3. Strict ordinary Livné comparison on K

For each of the first four actual target systems, residual trace and
determinant are F₂-rational (by Frobenius density), so semisimple
residual representation descends to F₂ by semisimple Brauer–Nesbitt
and finite-field descent. Its finite image in GL₂(F₂) has odd trace
only on order-three elements. All supplied good traces are even.
A possible cyclic-three extension must be in the explicitly bounded
ray class group of K unramified outside S, with tame exponent1 at2
and wild cubic exponent≤2 at the bad split prime3 (the p-adic
logarithm bound). In an S3 case, the sign character must come from
one of the seven nontrivial quadratic K(S,2) classes, and the
quadratic extension's anti-invariant ray-three characters can be
exhaustively enumerated with the full conductor upper bounds (at 3,
1+floor(3e/2), where e is its absolute local ramification).
The exact GP calculation `raycandidates` excludes **every C3 and S3
survivor**, independently of geometric assumptions. The displayed
geometric rank-two systems satisfy the same constraints (also their
2-adic trace algebra is division B10, whose maximal order has
residue F₄). It follows that residual traces on the whole Galois group
are even, not just the sampled Frobenii. Their common determinant is
the cyclotomic character.

The class group of K is C6×C2, certified by PARI's bnf certificate.
The S-squareclass basis is exactly {-1,2,2w−7}, dimension3. Using
all nonempty squarefree monomials of degrees≤3 gives dimension7.
Actual good prime Frobenius vectors from the exact stored target
source, in this basis, are:

| rational prime p | HNF b | vector |
|---|---:|---|
|3|2|110|
|5|0|011|
|13|5|010|
|17|0|001|
|19|1|111|
|31|4|100|
|47|21|101|

All seven nonzero vectors occur, so the **ordinary Livné rank is
7/7**. This uses no new coefficients or projected rank shortcuts.
The same seven actual good comparisons hold for all four first-level
labels; `model.gp` checked each. Over a common finite splitting
extension of Q₂, the ordinary Livné theorem for even residual traces
and equal determinant implies equality of the semisimplified two-
dimensional systems on G_K. It does not require that the characteristic-
zero trace algebra split already over Q₂. Thus each first-level
Jacobian realizes its exact target Bianchi eigensystem, not merely
finite arithmetic coincidence. The full automorphic/Galois-system
conjugation transports each result to its unique level9.3 label,
verified in the pinned exact source rows.

Finally, equality of all good Frobenius polynomials implies by
compatibility and Chebotarev equality at every odd coefficient prime.
Use known away-from-coefficient local-global compatibility at the
bad finite places, including the dyadic prime with an odd coefficient
prime. Full division QM forces potentially good reduction, since a
nonzero semistable toric part of rank at most2 cannot carry a faithful
four-dimensional division algebra action on its rational character
space. Geometric monodromy is zero and purity after potential good
reduction rules out any hidden target Steinberg monodromy (its
Frobenius eigenvalues have ratio q or reciprocal). Consequently
actual Artin conductors and local Euler factors match the target,
including exact good dyadic reduction and target trace0 at that
place. This proves rank-two conductor9.1 (or9.3) and rank-four
conductor its square, without invoking July2026 p-adic-local-global
compatibility. It also completes the one omitted dyadic good trace
via strict global equality, not by a curve-predicted coefficient.

## 4. Reproduction

Python 3, SymPy, PARI/GP 2.17.2:

    python3 restore-source.py
    python3 net.py
    gp -q -f -s 500000000 model.gp
    gp -q -f -s 500000000 livne.gp

`source-manifest.json` pins public Git blobs, row indices and trace
digests. Raw HTTPS can be rate-limited; use locally retrieved public
Git blob bytes with `--blob-dir DIR` and exact SHA verification.
No generated source-data.gp or upstream bulk trace file is part of
the public release. Derived equations, local charts, certified ray
class enumeration and monomial-rank witness suffice to reproduce.
