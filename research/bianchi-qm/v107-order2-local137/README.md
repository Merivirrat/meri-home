# v107 — Local order-two orbit chart and ten complete p137 matches

30 December 2026. Independent GPT-6.2 Astra Ultra audit and exact
finite-field computations. This addresses a *different* local
decomposition group in the corrected A4 descent of v104. No
global line coefficients or new Bianchi form have been realized.

## 1. The target and actual order-two decomposition

At (a,b)=(12,84) of F at 137, v105 quartics of shifts 0 and 1
have factor degrees 2,2, whereas shift 2 splits completely.
Thus we must realize a nontrivial order-two Frobenius for the
first two candidates (the third requires a different chart).
The quadratic extension is unramified: the residual sextic
splitting fields arise from good QM abelian surfaces at 137.
The nontrivial permutation on the six lines is conjugate to
(24)(36) in the pointwise-pentagon A4 stabilizer.

Direct counts of the v36 genus-two sextic at a=12,126 give
#C=106,170 and half-traces 16,-16. The target unnormalized
rank-four data are t=-256, e2=32606, t2=324:
    P(X)=(X+137)^2*(X²−18X+18769).
Unlike the p61 factor, this factor contains normalized
roots of unity. It **does not certify exact geometric
Picard number 18** at this prime.

## 2. Normalized C2 chart and two-equation elimination

Let theta²=d be a nonsquare in the base finite field.
Use line equations
    L1=X, L5=Y,
    L2=Z+theta(X+Y), L4=Z−theta(X+Y),
    L3=Z+(u0+theta*u1)X+(v0+theta*v1)Y,
    L6=Z+(u0−theta*u1)X+(v0−theta*v1)Y.
This chart covers general-position configurations with
the prescribed labeled action. L1,L5 are fixed and every
other line has nonzero Z-coefficient (otherwise a triple
concurrence at X=Y=0). Removing the two base-field parts
of L2 by shifting Z and rescaling X,Y over the base yields
the displayed form. Both imaginary coefficients are
nonzero, otherwise L2,L4 and one fixed line concur.
Similarly u1,v1 are nonzero.

The exact determinant calculation in c2_tangencies.py
applies v90's two tangent discriminants, with the
Cramer's rule rows in order L4,L5,L6. Apart from the
nonzero factor 4d(v0+theta(v1−1))², the first tangent
equation has rational expression
    f=(v1+1)²u0²
       +2u0v0[(v1−1)−u1(v1+1)]
       +(u1−1)²v0²+4d[u1(v1+1)−v1].
The difference of the two equations factors as
    -4(u1−v1)(u0 v0−d u1 v1−d).
The minus/orthogonal sign branch numerator in the
unnormalized permutation products is exactly
    2T−P−R−4Q =
       -4(v0+theta(v1−1))(u0v0−d(1+u1v1)).
The other prefactor is nonzero by general position.
Consequently the correct signed locus has equations
    f=0,   g=u0v0−d(1+u1v1)=0.
This gives a quadratic-per-pair enumeration rather than
a four-dimensional brute search. Our code enumerates
both tangent branches first: loop v0,v1; if u1=v1,
solve f as a quadratic in u0. Otherwise use
u0=d(1+u1v1)/v0 and solve f as a quadratic in u1;
v0=0 gives u1=-1/v1 and a separate quadratic in u0.
The zero-polynomial case is handled explicitly.
Every candidate is checked for all 20 nonzero triple
determinants and actual v88 signed identities in the
quadratic splitting field. The algebra was independently
replayed, with the raw determinant row order verified.

## 3. Finite counts and exact trace determination

Take p=137, d=3. We obtain:
    simultaneous tangent solutions             36992
    regular orthogonal signed branch           18492
    both conic lifts split over Fp²            18492
    necessary first-trace candidates            128
    projective + twist classes over Fp²          14

Here the branch product is
    XY * N(Z+theta(X+Y)) *
         N(Z+(u0+theta*u1)X+(v0+theta*v1)Y).
Character sums over all F137 points are computed directly.
The order-two permutation fixes exactly nodes 15,24,36:
resolved H² trace is S+4p and the basic NS trace is 4p.
The two difference axes are Galois-stable, with signs ±
because the permutation preserves the two pentagon
discriminator classes (v89). This relation holds on
reduction by specializing the signed class identities
on the lifted regular rank-18 family, even with a
Picard jump at the finite prime. Thus
    t1=S−p(ε1+ε2).
Since ε1+ε2 is one of -2,0,2, a necessary first-trace
test is t1 in {±256}. Every one of the 128 hits
has S=-530. Over Fp² all 15 nodes fix, and the two
axis signs square to +, so
    t2=S2−2p².

The 128 hits are classified by 720 permutations: after
normalizing the first four lines, take the two final
projective coordinate pairs and the quadratic class
of the scalar of the branch product. This yields 14
classes, already distinct even ignoring the scalar
entry; a representative suffices for the Fp² count
because its square class is included.

Direct exact counts over F137² (field theta²=3) give
10 representatives with S2=37862, t2=324, and four
with S2=103074, t2=65536 (excluded). The ten acceptable
classes comprise 96 of the 128 labeled chart candidates.
Independently evaluated two accepted representatives
(0,16,63,77) and (2,133,117,15), using an alternate
extension eta²=5 with theta=24eta and additive character
rolls; both give the same S2=37862. This second method
does not reuse the root count algorithm.

For the ten classes the first trace is determined
without a conic-sign guess. S=-530 gives possible
t1=-256,-530,-804. The last violates |t1|≤4p=548.
The middle, combined with t2=324, gives
e2=(530²−324)/2=140288 > 6p²=112614, impossible
for four weight-two Frobenius eigenvalues.
Thus necessarily ε1=ε2=-1, t1=-256 and e2=32606.
The nonzero e2 forces positive determinant sign by the
reciprocal pairing. Each accepted configuration
realizes the full target local polynomial, without
a twist at this prime.

All 128 first-trace configurations have rank-two
Jacobian of (f,g) mod137 (target137.py). Thus matching
points are smooth and Hensel lift in the local
unramified order-two chart, retaining the nondegenerate
signed branch and local reduction. This is compatible
with each graph field that has this local decomposition
group (shift0 or shift1 at (12,84)); it does not
imply a global solution with those local prescriptions.
No Picard upper bound at 137 is inferred from the
two normalized roots -1.

## Reproduction

    python c2_tangencies.py
    g++ -O3 -std=c++17 c2_sieve137.cpp -o /tmp/c2_sieve137
    /tmp/c2_sieve137 > hits137.csv 2> c2_sieve137.log
    python target137.py
    g++ -O3 -std=c++17 classify137.cpp -o /tmp/classify137
    /tmp/classify137 < hits137.csv > reps137.csv 2> classify137.log
    g++ -O3 -std=c++17 count137square.cpp -o /tmp/count137square
    /tmp/count137square 14 < reps137.csv > reps137square.log

The separate count137square.log records an initial four
raw candidates as a cross-check (not the canonical reps).
The main output is reps137square.log. The base norm
and all finite-field operations use exact integers.
