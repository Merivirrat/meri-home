# v149 — exact rational points on the D212 QM14 genus-seven inverse

Let K = Q(sqrt(-53)) and let R/K be the four-point étale algebra
defined by the polynomial

    P(X) = X^4 + 2X^3 + 2X^2 - 4.

The genus-seven inverse curve of v146 has nonspecial affine equations
for r in R and h in K

    e1(r) = -2,  e2(r) = 2,  e3(r) = 0,
    t = e4(r),  h² = -t,

with the smooth projective normalization at the omitted fibers.
The other marked square - (16t²+13t+8) follows from the discriminant
square, as in v146. The quartic has full S4 splitting group over Q,
discriminant -13568=-53·16², and full A4 group over K. Here and
below the inverse curve is fixed by this particular target étale
algebra; the full level-two construction, marked moduli parameter
normalization, and Prym decomposition are prerequisites proved in
[v146](../v146-qm14-level2/README.md).

**Theorem.** This normalized inverse curve has precisely two K-points:
the displayed generator of R (the root of P) and h=±2. In particular
the only possible parameter is t=-4, giving j14=±2. Its Jacobian has
exact Mordell–Weil rank 5 over K.

This is a complete rational-point calculation on this specified
inverse curve, not a proof of generalized Eichler–Shimura for
arbitrary Bianchi forms. The surfaces and the automorphic data
in this case were already identified in v63.

## 1. The two elliptic twists force the parameter to be rational

Let d denote the root of f(Y)=Y³+Y²+15Y-1 and F=Q(d). The cubic
resolvent is irreducible, F has signature (1,1), field discriminant
-212, and L=FK is its S3 normal closure. The unique quadratic
subfield of L is K. The v146 genus-one quotient and two elliptic
Prym factors give, over L, coordinates s, U=s², Z=1/(1+U) and

    t = (Z+1)²(Z-1)/(4Z) = -U(U+2)²/(4(U+1)²),
    y² = -(4s⁴+11s²+8),
    R0² = d(1+s²).

In this section R0 is a coordinate, not the étale algebra R.
Multiplying these last two equations gives the even genus-two
sextic of the intermediate cover. The two elliptic maps, with
their rational 2-torsion moved to the origin, are

    E_A^(d): Y² = x(x²-3d x+4d²),  x_A = -4d(U+1),
    E_B^(d): Y² = x(x²+5d x+8d²),  x_B = -8d(1+1/U).

The signs of Y are irrelevant in this step. The global points
on the inverse curve induce points on both elliptic curves over L.

The two ranks over F are zero by the exact v146 2-isogeny
descents. Both torsion groups over F are precisely C2, generated
in the shifted models by T=(0,0). Here is an independent exact
torsion certificate. The primes (p,d)=(5,3),(11,6) have good
reduction, with point counts 8,8 for A and 2,12 for B. Thus A's
torsion order divides 8 and B's divides 2, by the prime-to-residue-
characteristic injection at distinct primes. A has just one
rational nonidentity 2-torsion point since sqrt(-7) is not in F.
An order-four point would double to T and then have x=±2d:
indeed x(P+T)=4d²/x(P) and if 2P=T, P+T=-P. At x=2d and -2d
the right hand side is respectively 4d³ and -28d³; these
are nonsquares because neither d nor -7d is square in F.
All field, reduction and square checks are in field_torsion.gp.
Consequently A has no order-four point and torsion exactly C2.

Let c be the nonidentity element of Gal(L/F). For either elliptic
point P, P^c+P belongs to E(F) and hence equals 0 or T. Translation
by T acts by x↦b/x on x(x²+a x+b). Since c fixes d, the two
consequences are

    U^c = U or T_A(U),  T_A(U)=1/(4(U+1))-1,
    U^c = U or T_B(U),  T_B(U)=-8(U+1)/(7U+8).

For example x_A' = 4d²/x_A = -d/(U+1), which gives T_A;
the same calculation with b=8d² gives T_B. If U^c≠U, both
nonidentity transformations must apply, but their difference is

    T_A(U)-T_B(U) = (4U²+11U+8)/(4(U+1)(7U+8)).

The zeros require sqrt(-7), not contained in L since its unique
quadratic subfield is K. They would also give the marked branch
fiber. The poles of these formulas cannot produce a missed
nonspecial point: U=0 gives t=0, U=-1 or infinity gives t=infinity,
and T_B has a pole at -8/7 which cannot equal a finite U^c.
Thus U^c=U, i.e. U∈F, and then t∈F∩K=Q.

The possibility h in K but not Q would mean h=sqrt(-53)·v,
v∈Q*, so t=53v². Its valuation at 53 is odd and nonzero.
If v53(t)>0, the valuation of 16t²+13t+8 is 0; if v53(t)<0,
it is 2v53(t). Both are even. Its real sign is positive because
t>0. Hence -(16t²+13t+8) is neither a rational square
nor -53 times a rational square, contrary to the second marked
condition. Therefore h∈Q and t=-h².

For a nonspecial point, the A elliptic coordinate x_A belongs to
F and is nonzero. Its Y-coordinate changes sign under c:
otherwise the A point would lie in E_A^(d)(F), which consists
of O and T with x=0 (excluded). Thus the A point is on the
quadratic twist over F with q=-53d:

    E: Y² = x(x²-3q x+4q²),  x=-4q(U+1).

Indeed multiplication of x by -53 and y by (-53)sqrt(-53)
is the usual twist isomorphism from the original anti-invariant
point. The same reasoning applies to B, but it will not be
needed for the Chabauty uniqueness argument.

## 2. The A twist has rank exactly one

The two-isogenous curve E' has full rational 2-torsion:

    E': Y² = x(x-q)(x+7q).

This sharpens the earlier 2-isogeny descent rank upper bound 3.
The field F has class number one, certified by bnfcertify.
The global S-squareclass group for the full two-descent has
dimension eight, with S the six primes over 2,7,53, and the
following generators in the PARI integral basis (recorded and
checked by both scripts):

    (-1,0,0), (-1,2,0), (1,-1,0), (0,1,0),
    (-2,0,1), (0,-2,-3), (-1,0,2), (4,2,3).

The unit rank is one and the S-class group is trivial.
All root differences of 0,q,-7q have support in S (checked);
hence unramified squareclasses outside S suffice. The first two
Kummer coordinates (x,x-q) are enumerated, with their exceptional
2-torsion values (q*(-7q),-q) and (q,q*(q+7q)).
The two local squareclass dimensions at the primes over 2 are
3 and 4, since the local degrees over Q2 are 1 and 2. The
Kummer image dimensions are also 3 and 4 by

    |E'(Fv)/2E'(Fv)| = 4·2^[Fv:Q2]

at dyadic places; each of the four other Kummer images has
dimension two. The scripts find actual local points and obtain
these full dimensions, so no search cutoff affects the upper
bound. The log from A_dual_full2.gp uses unit logarithms under
idealstar. The independent_A_dual_rank.gp verifier reuses the
fixed affine witnesses but independently tests all local squares
with nfislocalpower at 2 and residue-field normalized unit
quadratic characters at odd places, not idealstar. It obtains
the complete local Kummer images (8,16,4,4,4,4 elements).
At the real place q<0<-7q, and real points have
x∈[q,0] or [-7q,infinity), so the second squareclass is
positive, including at the 2-torsion points by their exceptional
Kummer values.

Both independent enumerations of all 256² squareclass pairs
leave exactly

    (0,0), (0,66), (48,2), (48,64),
    (65,6), (65,68), (113,4), (113,70).

These are binary masks in the listed generator basis. The
resulting Selmer dimension three proves rank(E/F)=rank(E'/F)≤1.
This rank bound needs no finiteness assumption on Sha. The
explicit point

    Q = (212, 371d²-1060d+3233)

on E has a nonzero p-adic log at p=31 (next section), so it is
nontorsion and the rank is one.

## 3. Three-embedding Chabauty at 31

The prime 31 splits fully in F and hence in K; d reduces to
[6,7,17] in the three embeddings. In the coordinate t the
possibilities are finite modulo 31: a nonintegral t would
make -(16t²+13t+8)/t² reduce to -16, a nonsquare at 31.
All admissible finite t must satisfy the two marked square
conditions. Neither t=0 nor a ramified resolvent value passes
these conditions at 31. The resolvent polynomial

    Z³+Z²-(4t+1)Z-1

must split in all three embeddings since t is rational and
Z∈F with its three conjugates the three pair sums. The scripts
check that every finite t satisfying the marked conditions has
either three distinct residue roots or is irreducible. The
fully split values are exactly t=6,13,27. For each value we
check all permutations assigning the roots to the three
embeddings of d. The local conditions include squareclasses
of U=(1-Z)/Z, d(1+U), and -(4U²+11U+8), since the chosen marked
point has s,y,R0 over L and 31 splits L. This leaves six ordered
triples U, each with eight possible Y-sign triples on E. In
all 48 charts the residues of U are finite, different from
0,-1, and the E-coordinates are finite unramified Y-charts.
No omitted prime-local point above infinity or a branch value
can contribute.

For each chart, write t=t0+31 k. Hensel gives the unique
lift of each U from the relation

    U(U+2)²+4t(U+1)²=0

and each Y-coordinate with the specified sign. These are
analytic functions on the whole residue disc. The E models
have good reduction with respective point counts 40,24,40.
Let the three logs be the elliptic logarithm at each embedding
divided by 31; after multiplying a point by the reduction group
order M, it is in the formal group. Modulo 31 the scaled log
is therefore -x([M]P)/(31 M y([M]P)), with value 0 if the
multiple is the identity. The normalized log vector of Q is

    (19,25,26) mod 31.

Any E(F) point has exact log vector proportional to that of Q
over Q31 because the rank is one. In particular the two
annihilating linear forms reduce, up to overall signs, to

    (25,-19,0), (26,0,-19).

For a fixed chart those scaled annihilator functions have affine
reduction in k. To justify this without a numerical approximation
assumption, choose any integral central lift t0. Hensel and the
nonzero Y-residues ensure that pullbacks of the invariant
differentials have integral power series in T=t-t0. Integration
and division by 31 after substituting T=31k yield factors
31^(n-1)/n for degree n. For n≥2 these are divisible by 31.
The log vector is thus analytic on the whole disc, with nonlinear
coefficients in 31 Z31. If an annihilator has unit slope modulo
31 then it has at most one zero on the disc by subtracting its
values at two putative distinct roots, dividing by their
difference and reducing mod 31.

A_chabauty.gp and independent_A_chabauty.gp perform the exact
two affine-log tests, using the actual formal parameter and two
integer lifts k=2,3 in each case. Both find only the following
two surviving charts, with the sign convention of the independent
script:

    t0  U residues   x residues   Y residues   k mod31   slopes
    27  [25,8,10]    [26,26,26]   [1,20,10]    30        [21,26]
    27  [25,8,10]    [26,26,26]   [30,11,21]   30        [10,5].

All slopes are nonzero. The known Q and -Q map to t=-4 and the
two listed residue charts, by exact substitution and reduction.
Therefore no other t is possible. No 2-primary sieve or
Mordell–Weil saturation is required for this conclusion; the
additional finite subgroup output at the end of A_chabauty.gp
is redundant and not used in the proof.

## 4. The exact global rank (independent of the uniqueness proof)

v146 supplies rank zero for both untwisted curves E_A^(d),
E_B^(d) over F, and exact rank two for the genus-one quotient's
Jacobian over K. We now know rank(E_A^(q)/F)=1. The other
quadratic twist E_B^(q) has rank at most two by the exact v146
isogeny Selmer bounds. We certify equality without floating
height calculations, using its shifted model and 2-isogeny:

    B:  y² = x(x²+5q x+8q²),
    B': y² = x(x²-10q x-7q²).

Let phi:B→B' be the 2-isogeny and phihat its dual. The Kummer
squareclass α_B(x,y)=x for nonexceptional points has kernel
phihat(B'(F)); α_B' has kernel phi(B(F)). Exact points on B
and B' are

    Q_B = (53(d+1)²/2, 1007d²/2+2173d-53/2),
    P' = (-5d²/2+11d-3/2, 361d²/2-508d+47/2).

The latter is a point on B'; its image by phihat is

    R_B = (-47d²-143d+46, -1949d²/2-9153d+887/2),

calculated by phihat(x,y)=(y²/(4x²), y(1+7q²/x²)/8).
The binary Kummer masks in the same global S-generator basis
as §2 are α_B(Q_B)=68, α_B(R_B)=0, α_B(T)=6,
α_B'(P')=1, α_B'(T')=48. The masks, exact point checks and
isogeny identity are verified in independent_B_rank.gp.

Since masks 68 and 6 are independent, any relation modulo
2B(F) among Q_B,R_B,T must have zero coefficients on Q_B and T.
If R_B∈2B(F), then P'∈phi(B(F))+ker(phihat), whose α_B'
image is the group {0,48}, contrary to mask1. Thus all three
classes are independent. B has only one nontrivial rational
2-torsion point because -7 is not square in the cubic field.
Hence dim B(F)/2B(F)≥3 implies rank≥2, giving exact rank2 from
the earlier upper bound. Combining plus/minus ranks in the
quadratic extension L/F gives rank A over L equal to 1 and
rank B over L equal to 2. By the v146 Prym isogeny

    Jac(C_R) ~ Jac(D) × Res_{L/K}(E_A^(d) × E_B^(d))

the exact K-rank is 2+1+2=5.

## 5. Point count on the normalized inverse curve

Above t=-4 the displayed r of R is a known point, with the two
values h=±2. Any other r with the same characteristic polynomial
must also generate R, because the quartic P is irreducible over K.
It would give a K-automorphism of R. The A4 action has trivial
centralizer in S4 (equivalently the point stabilizer C3 is
self-normalizing in A4), so Aut_K(R)=1. Thus r is unique.
The two h-signs give exactly two points on the smooth cover
above this nonspecial t.

The omitted marked branch fibers carry no K-points:
at t=0 the second condition would require sqrt(-8)∈K;
at infinity the marked square root divided by t would specialize
to ±4i, not in K. The two other branch values are the roots of
16t²+13t+8, whose discriminant is -343, and sqrt(-7) is not in K.
This rules out boundary points on the normalization independently
of the affine chart used earlier. The point enumeration is complete.

## Reproduction

Run replay.sh with PARI/GP 2.17.2, or set GP and LD_LIBRARY_PATH
for a custom installation. It uses a fresh temporary directory,
recomputes all six logs, rejects GP errors, and compares the exact
outputs byte-for-byte. The v146 results (Prym decomposition,
rank-zero untwists, B twist upper rank 2, genus-one quotient rank 2)
are explicit prerequisites. Those separate arithmetic rank
certificates are already published in v146.

Methods used here (full descent, Chabauty, and quadratic descent)
are classical. The particular useful simplification is forcing the
marked parameter to be rational through both rank-zero companions
and then sharpening one rank bound by moving to a full-two-torsion
isogenous model. This reduces a genus-seven problem to one rank-one
elliptic curve over a cubic field, and the calculation subsequently
proves the exact inverse points and exact Jac rank.
No claim of worldwide priority is made.
