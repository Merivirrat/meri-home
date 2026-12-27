# Exact QM6 realizations of the two D91 level 784 labels, with a new mixed-Hecke comparison step

This concerns the two frozen status −1 rational weight-two Bianchi labels
`2.0.91.1-784.1-b` and `2.0.91.1-784.1-c` in v46, whose upstream base-change
indicator is −6. They are **not asserted to be genuine non-base-change forms**.
The exact geometric realization and labelled global comparison below are new
within this project, with no claim of worldwide priority. In particular the
metadata indicator is not used to prove the quaternion algebra or descent.

## 1. Explicit surface construction

Write K=Q(w), w²=−91, a=(1+w)/2. Use the Baba–Granath discriminant-6
Shimura conic A²+3B²+C²=0 and v19's explicit descent with z²=−6:

    (A,B,C) = (8,3,w),       h=(-24-2w+(-8+w)z)/5.

Here h hbar=2, where bar means z→−z. The parameter j=(4B/(3A))²=1/4.
In particular sqrt(j)=1/2 and sqrt(−(27j+16))=w/2 both lie in K.
The explicit descended sextic is F(x), coefficients in ascending order
as pairs (constant,w coefficient):

    [(-519048,-33534),(1008936,-105462),(714420,126360),
     (-717120,20790),(3780,-23760),(36216,1278),(-1692,239)].

The exact equation for b is y²=(20−5a)F(x); for c it is
 y²=(10a+135)F(x). Jacobians are the claimed surfaces.
The polynomial F has discriminant 2^6·3^30·5^30. The script net.py
expands the linear net from the conic and norm data, checks the seven
coefficients including passage to the primitive representative, and
checks this discriminant exactly. The norm descent and passing to a
primitive representative only change an allowed quadratic twist.

The bounded discovery step was a rational-conic parameter sieve:
parameterize by the pencil of lines through (-4,-5,-1) on
A²+3B²−91C₀²=0, where C=w C₀. For integral homogeneous numerators and
denominators |u|,|v|≤2000 with gcd=1, the other conic point is
Q·(−4,−5,−1)−2(−4u−15v)(u,v,0), Q=u²+3v².
At each selected split prime, precompute the sextic net over its
projective residue parameter and count points over the residue field.
Treat singular reductions as unknown, not as rejection. All survivors
having at least half the selected smooth trace-square tests have the
same j=1/4; the four equivalent parameters are (−2:1),(−1:2),(3:2),(6:1).
The smallest matching representative satisfies 91 smooth comparisons.
This is a bounded discovery procedure, not a proof of exhaustion of
all Shimura moduli points. The subsequent global test is independent of
this search and its use of squared trace data.

Baba–Granath, *Genus 2 Curves with Quaternionic Multiplication*,
Canadian J. Math. (2008), Theorems 3.10, 3.14, 3.17 and Proposition 3.18
(DOI 10.4153/CJM-2008-033-7), imply full geometric QM by the maximal
order of discriminant 6, defined over K under the two square-root
conditions above, for the generic non-CM family. We check smoothness
and exclude geometric CM separately: at good split primes of norms 5
and 19 the rank-two Frobenius traces have absolute values 1 and 3,
respectively, so both reductions are ordinary and their rank-two
Frobenius quadratic fields are Q(sqrt(−19)) and Q(sqrt(−67)).
The geometric reduction end algebras are M₂ of these fields; the
ordinary elliptic Frobenius factor is absolutely simple and its
endomorphism field does not change over the algebraic closure.
Specialization of endomorphisms is injective at good reduction.
Any end algebra strictly larger than the full division quaternion
algebra B would have Q dimension a larger multiple of 4, because
it is a left B-vector space. Its dimension would therefore be 8,
forcing equality with both eight-dimensional reduction algebras,
whose centers are different. Thus End⁰(A_barK)=B and all of B is
already defined over K. In particular the rank-two constituent is
absolutely irreducible after every finite base extension by Faltings.
A polarization has positive orthogonal Rosati on indefinite B;
Morita decomposition of its alternating form gives the rank-two
constituent an alternating cyclotomic form. Its determinant is exactly
the cyclotomic character, and the rank-four Tate polynomial is the
square of the rank-two polynomial.

## 2. Exact arithmetic before global comparison

The ratio of twisting elements is a+1, which has norm25. At p=5 its
valuation at one split prime is 2 and the other 0. For b, at a=4
mod5 use x=−2+5X and y divided by the local uniformizer to the fourth
power; at a=2 mod5 use x=X and y divided by the square of the local
uniformizer. These give smooth sextic charts with rank-two traces −1
and +1 respectively. For c the first y exponent is 5 and the second
is unchanged; traces are +1 and −1. At the inert p=3 use x=3X,
y=27Y in both cases: separable sextic with Euler polynomial
 (X²+9)². At the ramified prime over 7 the untwisted F is smooth, and
each twist multiplier has odd valuation, so both surfaces are
quadratic twists of good reduction by a tame ramified quadratic
character, rank-two conductor exponent 2. All other odd primes are
good because the displayed discriminants and multipliers have no
other odd support. No assumption about dyadic conductor is made at
this stage. The rank-two systems are unramified outside S={prime
above2,prime above7} for coefficient prime2. The model.gp replay
checks **all 98 stored good signed traces per label**, using the
explicit charts at 3 and 5, as squares of characteristic polynomials.

## 3. Residual cubic field and the almost-complete Livné test

The actual target's semisimplified mod-2 trace and determinant are
F₂-valued: rational trace and cyclotomic determinant extend to the
whole Galois group by continuity and Frobenius density. A semisimple
finite-field representation with this rational characteristic
polynomial descends to F₂ by semisimple Brauer–Nesbitt and finite-field
descent (equivalently use the degree-two trace algebra, or the
reducible-character trace equations). Thus its nontrivial residual
trace can come only from C3 or S3 in GL₂(F₂). The sign of any possible
S3 extension is a quadratic character unramified outside S and
vanishes on every odd-trace Frobenius. Exact K(S,2) enumeration gives
zero-dimensional sign kernel (64 odd good traces), ruling out S3.
The geometric constituent obeys the identical argument; alternatively
at coefficient prime2 the quaternion division algebra has residue
field F₄ and its units give the same cyclic quotient. This is a
trace/representation argument, not an assumption of residual ordinary
elliptic reduction.

The remaining C3 extensions are ray characters on K, of conductor
exponent at most 1 at 2 and 7: order3 is prime to their residue
characteristics. The complete cyclic-three ray class computation
leaves exactly one character kernel (a character and its inverse)
consistent with all stored trace parities. The resulting cubic field
L/K is given by the absolute polynomial

    x^6−3x^5+14x^4−23x^3+44x²−33x+9.

Its discriminant is −12057136, class group of order 2, and unramified
outside the prescribed support over K. Its exact embedding of K,
certified S-unit generators and S-class group are computed in livne.gp.
The squareclass space of L with primes of S inverted has dimension 7.
Use all monomials of degrees 1–3 in the seven F₂ Frobenius evaluations
(dimension 63). The rank from stored good primes, together with all
primes above them in L, is **62/63**. Where a prime has relative degree
3, its trace follows exactly from a³−3qa, since both systems have
trace a and determinant q over K. We do not claim this near-full
rank proves equality.

## 4. Acquiring one missing target trace by a principal mixed operator

The first useful additional K-prime can be taken to have norm619
and HNF [619,170;0,1], i.e. 619.1 in the prime order. It is
nonprincipal (class group of K=C2), so a direct principal T(P)
calculation is unavailable. The known good prime Q=5.1 is also
nonprincipal with actual signed target traces −1 and +1 for b,c.
Their product P Q is principal and coprime to the level; P and Q
are distinct. For trivial central character the integral principal
Hecke operator T(PQ) is T(P)T(Q), with eigenvalue a_P a_Q.
This is the exact public `HeckePQOp` correspondence in bianchi-progs
20261210, hecke.cc, not a trace predicted by geometry.

The full relative dual homology at level784.1 has dimension244.
Using the integral modular-symbol lattice and the outer-space
projection certificate of v59, imposing the principal character
operator chi(5.1)=1 cuts to dimension107; imposing T(Q²)=−4 cuts
to dimension1. These are necessary equations in both characteristics
1000003 and 1000033, with denominator1. Both target eigensystems
have nonzero principal homological component (Cremona–Thalagoda–
Yasaki arXiv:2502.00141v2, Proposition3.6). Their respective
prescribed principal signatures are identical, so both lie on
this same unique line. The rank upper bound is in the saturated
integral dual lattice, as in v59, and does not rely on published
newspace dimensions or rational-list completeness. The two modular
ranks are independently verified by verify-restricted.py; compact
exact rank and determinant data in rank-certificates.json.

On that one-dimensional projected line T(PQ) has scalar −6 in both
characteristics, denominator1. The actual integer eigenvalue has
absolute value at most 4 sqrt(619·5)<223 by the weight-two Hasse
bounds, hence this residue has a unique integer lift −6. Divide by
actual a_Q=−1 or +1 to obtain the **actual target** traces +6 for b
and −6 for c. Separate genus-two finite-field computation at P
checks exactly those traces and squared Euler polynomials, but is
not used to set the Hecke operator or its eigenvalue. This mixed
operator acquisition is useful in other nonprincipal-prime cases.

The additional Frobenius in L has squareclass vector
(1,0,0,1,0,1,0) in the GP basis, and increases the ordinary Livné
monomial rank to **63/63**. Both two-dimensional 2-adic systems
can be considered over a common finite splitting coefficient
field. Their determinants agree and their residual traces on G_L
are identically zero. The ordinary (not projected or conjectural)
Livné noncubic criterion therefore proves equality of semisimplified
restrictions to G_L. By the strong absolute irreducibility of the
geometric constituent on G_L, Clifford theory implies the two systems
over K differ by a character of Gal(L/K) of order dividing3. Equal
determinants force its square to be trivial, hence it is trivial.
This proves exact labelled global comparison for each surface, not
merely finite trace coincidence.

The conductor is now independently recovered without computing wild
2-adic reduction directly. The equality at coefficient prime2 gives
equal good Frobenius polynomials everywhere outside the finite S.
Compatibility and Chebotarev imply equality also at any odd
coefficient prime. Use the known local-global compatibility for
regular algebraic cuspidal Bianchi forms at places away from that
coefficient prime (at least semisimplified WD). Full quaternionic
multiplication guarantees potentially good reduction: after
semistable extension a positive-dimensional toric part would carry
a faithful B action on a Q-space of dimension ≤2, impossible for
a division algebra of degree2. Thus geometric monodromy is zero
and Frobenius over a finite good reduction extension is pure weight
one. A hypothetical nonzero target Steinberg monodromy would force
Frobenius eigenvalues of ratio q (or its inverse), incompatible with
those equal weights. Consequently target and geometric inertial
factors, monodromy and Artin conductors agree, including at dyadic
prime2 by an odd coefficient prime. The rank-two conductor ideal
is exactly the specified 784.1, and rank-four conductor its square.
No July 2026 p-adic local-global compatibility preprint is needed.

## 5. Reproduction

Python 3, SymPy, NumPy, PARI/GP 2.17.2 and public bianchi-progs/eclib
20261210 (FLINT 3.6, NTL, GMP, MPFR). Run:

    python3 restore-source.py
    python3 net.py
    gp -q -f -s 500000000 model.gp
    gp -q -f -s 500000000 livne.gp
    gp -q -f -s 500000000 input.gp > rank.in

Compile extract-hec.cc with the same include paths, object files and
link libraries as public bianchi-progs moreap, SCALAR_OPTION=2 (long),
consistent with the v59 tested long variant; field and ideal arithmetic
remain exact arbitrary precision INT. Reduced modular operands have
size below 1000033, products below 2^40; the independent rank verifier
checks the accumulated dot-product bound dimension×p²<2^62. From the
public bianchi-progs code folder (for its geodata) run the executable
with absolute paths `extract-hec rank.in rank-output-prefix`, then
verify both exported .rows files using verify-restricted.py. For our
small ambient dimension244 these are fast. The two exact extra
scalar calculations and ranks are recorded in rank-summary.log.
Source metadata and SHA digests are pinned in source-manifest.json.
Raw public source bytes can be restored with `--blob-dir DIR` if
raw HTTPS is rate-limited, always with Git SHA verification. Do not
publish generated source-data.gp, rank.in, or raw source blobs. Rank
matrices are locally generated and reproducible; the release keeps
compact verification digests instead of bulky arrays.
