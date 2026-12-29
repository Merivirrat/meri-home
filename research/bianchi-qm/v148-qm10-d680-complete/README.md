# v148: complete rational points on the D680 full-level inverse curve

Let K=Q(sqrt(-170)). Consider the smooth projective completion C of the
affine genus-five curve

    A^2 = 2(u^2+1),
    B^2 = 17(u^2+2u+5),
    Cc^2 = 10(u^2-2u+5).

Here Cc denotes a coordinate rather than the curve. This is precisely the
marked QM10 inverse curve of v145; in particular, its K-points are rational,
as proved there by descent through the two rank-zero anti-invariant
elliptic twists and the collision test. We use that theorem below, which is
a separate prerequisite. This note completes the rational-point computation:

**C(Q) = C(K) consists of the eight affine points**
    
    u=7, A=±10, B=±34, Cc=±20,

with the signs independent. In particular the marked inverse parameter is
unique: t=(u²+3)^3/(u²-1)^2=2197/36, j=t/8=2197/288.
This is an exact rational-point theorem for the specified residual inverse
curve, not a proof of generalized Eichler–Shimura for arbitrary forms.

Remark: The previous exploratory calculation found 32 Gaussian assignments
and ranks of many elliptic covers. None of those other ranks or any point
search is needed in this final proof.

## 1. Exact primitive Gaussian descent

Set u=a/b with coprime integers a,b, and multiply the equations by b² to
obtain integral squares A0²,B0²,C0². Rational squares which are integers
are integral squares. The first equation rules out a,b of opposite parity,
so both are odd. The points above u=infinity are impossible over Q since
their first homogeneous square equation would be a rational square root
of 2. (The projective model has unramified infinity here since the three
quadratics are monic of even degree.)

Put c=(a+b)/2, d=(a-b)/2. Then gcd(c,b)=gcd(d,b)=1.
The second equation gives

    (B0/2)^2 = 17(c²+b²).

Here B0 is even since B0² is divisible by 4. If c were odd, the right
side would be 2 modulo 4, impossible. Therefore c is even and d=a-c
odd. Now B0/2 is odd; reducing the same equation modulo 8 shows
c²≡0 modulo 8, i.e. c is divisible by 4.

In F=Q(i), use the Gaussian integer factors

    α1 = a+ib,
    α2 = a+(1+2i)b = 2(c+ib),
    α3 = a+(-1+2i)b = 2(d+ib).

The Gaussian integers are Euclidean. For a primitive pair of integers
s,t, the Gaussian gcd of s+it and s-it has no odd prime factor, since
it divides both 2s and 2it. Thus there can be only one of each conjugate
pair of odd Gaussian prime factors in any αk (after its displayed
power of 2 is removed). By taking norms and the three original square
equations, any odd Gaussian prime valuation is even except for exactly
one of the primes over 17 in α2/2 and one of the primes over 5 in α3/2.
At 2, the orders of the Gaussian prime 1+i in α1, α2/2, α3/2 are
respectively 1, 0, 1: a,b and d,b are odd, c even and b odd, and the
norms of a+ib and d+ib have valuation exactly 1 at rational 2.
This proves that the squareclasses (in F*/F*²) are

    α1 ~ (1+i) i^k1,
    α2 ~ 2(4+e i) i^k2,
    α3 ~ 2(1+i)(2+f i) i^k3,

where e,f∈{±1}, k1,k2,k3∈{0,1}. In fact the ratios after removing
the indicated factors are squares of Gaussian integers, up to unit;
there are no omitted primes of denominator.

The congruences fix all three unit exponents. In Z[i]/2, an odd
Gaussian element has residue 1 or i, and its square equals 1.

* α1/(1+i)=c-id≡i modulo 2, giving k1=1.
* α2/2=c+ib≡i, while 4+e i≡i, giving k2=0.
* α3/[2(1+i)]=c/2+i(b-c/2)≡i, since 4|c, while
  2+f i≡i, giving k3=0.

This last congruence is essential: it removes the alternate mask53
before any elliptic rank computation.

## 2. Two elementary residue tests identify the one elliptic cover

At a rational split prime p coprime to 2·5·17, test both embeddings
i↦r and i↦-r, r²=-1 mod p. Let δk denote the three proposed
Gaussian classes from §1. Test every u0 in P¹(Fp), writing
(a0,b0)=(u0,1) or (1,0). The three homogeneous rational square
conditions must be satisfied. Also there must exist a common
s∈{+1,-1} (the Legendre symbol of the scale between the primitive
reduction and (a0,b0)) such that for every k and both embeddings,

    Legendre(αk(a0,b0)) ∈ {0,s Legendre(δk)}.

Allowing zeros is important: this is a necessary filter, not an
unsupported stronger condition at ramified roots. It is valid even
when the reduction of b vanishes, as then we use (1,0).
The short integer-only script independent_gaussian_local.py loops
through all four assignments with the fixed unit exponents. At
p=13,r=5 the possibilities are e=±1,f=-1 with u0=6,7. At
p=29,r=12 they are e=1,f=±1 with u0=7. Combining them leaves only

    (e,f,k1,k2,k3) = (1,-1,1,0,0).

Consequently the squareclass of the product

    g(u)=(u²+2u+5)(u+i)(u-1-2i)

is 17 δ1 conjugate(δ3), since the rational square condition on B
gives u²+2u+5 ~17 and b² is a square. The surviving δ1=-1+i,
δ3=2(1+i)(2-i) give

    17 δ1 conjugate(δ3) = -4(17-34i) ~ 17-34i.

Every rational point on the original curve therefore lifts to
the elliptic quartic

    v² = δ g(u),            δ=17-34i

over F. No assertion is made that an arbitrary point on this quartic
satisfies the original three equations.

Set ρ=-1-2i, D=680-680i, O=-170-170i. The substitution

    X = D/(u-ρ)-O,          Y = D v/(u-ρ)^2

maps it to the elliptic curve

    E: Y² = X(X-e2)(X-e3),
    e2=102-34i, e3=170-510i.

The inverse is u=ρ+D/(X+O); the identity of the two equations is
checked symbolically in independent_chabauty.gp. The point above u=7
is

    Q=(230+70i,-1640-4520i).

## 3. An unconditional rank-one proof

The independent_rank56.gp script uses exact full two-descent, separate
from the exploratory idealstar/logarithm computation. In detail, the
field F has class number 1 (both Gaussian Euclideanity and PARI's
bnfcertify verify this). Let S contain the prime over 2 and both
primes over each of 5 and 17. All three differences of the roots
0,e2,e3 have ideal support in S, which is checked. Thus the given
integral Weierstrass model is good away from S. The unramified
Kummer condition outside S implies that the first two squareclass
coordinates of every E(F)/2E(F) class lie in the 64-element group
with basis

    i, 1+i, 2+i, 2-i, 4+i, 4-i       (ordered).

The five nonunit elements' valuation matrix on S is unimodular, so
these generate all S-squareclasses; the unit i generates the
unit squareclasses. For a non-two-torsion finite point the Kummer
map has coordinates (X,X-e2), the third coordinate forced by their
product. At the two independent 2-torsion points the Kummer images
are (e2*e3,-e2), (e2,e2*(e2-e3)); the identity maps to (1,1).

For each prime in S we enumerate a local squareclass basis by testing
the global representatives and use actual local points to span the
local Kummer image. At the dyadic prime local square tests call
nfislocalpower; at the split odd primes we compute exact valuations
and the quadratic character of the normalized residue using a
Hensel lift of i. Witness square tests are carried out before adding
Kummer vectors to the image. The local squareclass group dimensions
are 4 at the dyadic prime and 2 at each odd prime. For the elliptic
Kummer image the dimensions are respectively 4 and 2: the general
formula for a nonarchimedean local field of characteristic zero is
|E(Fv)/2E(Fv)|=|E(Fv)[2]| times 2^[Fv:Q2] at dyadic places, and
|E(Fv)[2]| elsewhere. This follows from compactness and the formal
group, whose multiplication-by-two index on an open torsion-free
subgroup is the indicated factor; here the full rational two-torsion
has order 4. Hence the displayed independent local points certify
the *whole* image, not merely a subset which might wrongly exclude a
class. The log records representatives, local row-echelon bases, and
the additional witnesses beyond torsion. There is no real-place
condition because F is imaginary.

Enumerating all 64² pairs against these images gives precisely eight:

    (0,0), (0,54), (15,23), (15,33),
    (54,4), (54,50), (57,19), (57,37),

in binary-mask notation for the chosen global generators. This
proves rank at most 1, independently of any assumption about Sha.
Good reductions at primes over 13 (order 16) and 29 (order 36)
show torsion of order at most 4 by the prime-to-residue-characteristic
injection at each prime. The full two-torsion is present, so torsion
is exactly C2². Q reduces to a point of order 12 at i=12 mod 29,
hence Q is nontorsion and the rank is exactly 1.

In addition Q is **3-saturated modulo torsion**: this same
reduction has group order 24, whose 3-primary part has order
3, and the image of Q has order 12. If Q were divisible by
3 modulo the global torsion, its projected 3-primary reduction
there would be zero, a contradiction. Thus the subgroup generated
by Q and the torsion has index prime to 3. No full Mordell–Weil
saturation is needed.

## 4. Elliptic Chabauty at 29

The original three homogeneous equations, together with the quartic
condition at both embeddings i↦±12, leave only u=7 modulo 29;
the script checks all residues and 2 is nonsquare modulo 29,
excluding the nonintegral-u chart. At this value the four candidate
pairs of quartic v-residues are

    (1,6), (1,23), (28,6), (28,23).

They are all nonzero, and D/(u-ρ) is regular in both local
charts. The respective good-reduction elliptic group orders
are M+=(24), M-=(36) and not divisible by p.

Define L+(P),L-(P) as the elliptic logarithms at these embeddings,
using the good integral Weierstrass models and division by M±
after moving the point to the formal group. Mod p² these equal
- X([M±]P)/(M± Y([M±]P)), with value 0 if the multiple is
the identity. The formal group logarithm starts with the parameter
-X/Y; all other terms on pZp have valuation at least 2 at p=29.
The reductions of the normalized logarithm vector (L+/p,L-/p)
of Q are (2,13), so global points must satisfy the exact relation

    L+(P)L-(Q) - L-(P)L+(Q) = 0.

The rank-one proof suffices here even if Q is not a generator.
Use the corresponding exact annihilating linear combination
of the scaled logarithms. The coefficient vector modulo p is
(13,-2). On each residue-pair chart, write u=7+29k and lift
the two v-values by Hensel. The logarithms divided by p have
affine reductions in k; the terms of degree >=2 have coefficients
in pZp. Indeed the chart has nonzero v and all denominators
of the map are units, so the pullback invariant differentials
have integral expansions in u-7, and integrating gives
p^(n-1)/n in degree n after dividing by p, divisible by p
for n≥2. The logarithms are analytic on the entire disc.
The GP computation uses lifts k=2,3 and the elementary formal
parameter formula, not numerical p-adic root fitting. It produces

    v-pair    annihilator mod 29      candidate k mod 29
    (1,6)             13 k                   0
    (1,23)          6+3k                    27
    (28,6)         23+26k                   27
    (28,23)           16 k                   0

All four slopes are units. Therefore the exact annihilator has
at most one zero on each chart: for k≠k', the quotient
(F(k)-F(k'))/(k-k') equals the unit slope modulo p, because
the remaining coefficients of degree≥2 are all in pZp.

## 5. Three-primary sieve excludes both mismatched signs

The two local group orders are 24 and 36. Project to their
3-primary components by multiplication by M±/3^v3(M±).
The images of Q are

    (4,16), (22,13), each of order 3 in the two reductions.

By the proven 3-saturation and the absence of 3-torsion globally,
the 3-primary projections of a global point must be the same
coefficient n modulo 3 times these two vectors. This follows by
multiplying the point by the prime-to-3 index of the subgroup
generated by Q and torsion, then inverting that index in the
local finite 3-groups. For the four residue pairs the script
computes the compatible coefficients:

    (1,6) → {2};    (1,23) → empty;
    (28,6) → empty; (28,23) → {1}.

No assumption on the 2-primary saturation of Q is used. The two
mixed signs are impossible. In the other two residue charts, Q and
-Q (corresponding to u=7) are known exact points, hence the unique
zeros by §4. Thus the original curve has no other rational u.
Substitution in the original equations gives all eight independent
sign choices, completing the proof together with v145.

## Reproduction and mathematical scope

The three independent scripts and their logs are the minimal
certificate. Run `./replay.sh` under Python 3 and PARI/GP 2.17.2
(or set GP and LD_LIBRARY_PATH for a custom PARI installation).
The replay executes in a temporary directory and compares
all three logs byte for byte. It needs no upstream Hecke or
catalogue data and does not invoke GRH or the finiteness of Sha.
The separate v145 rationality result is required for the statement
over K; this proof directly resolves the rational points over Q.

The Gaussian descent, full two-descent, elliptic Chabauty, and
finite Mordell–Weil sieving used here are classical methods.
The useful feature of this exact calculation is the combination
of three dyadic unit congruences, just two split-prime finite
tests, a single rank-one Gaussian elliptic cover, and a
three-primary constraint at the same Chabauty prime. No
worldwide priority claim is made.
