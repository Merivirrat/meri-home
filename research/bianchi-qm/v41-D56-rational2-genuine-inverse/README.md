# v41 — D56: four genuine inverse realizations using rational 2-torsion

28 December 2026 (UTC+8). Both discovery and proof scripts independently replayed and all four public trace rows checked. This is a different construction mechanism from the irreducible residual S3 index-form methods of v39–v40.

Let K=Q(w), w²=-14, discriminant -56, and pi=3w-1 of norm 127. The target is 2.0.56.1-127.1-a, a weight-two rational Bianchi newform with trivial central character at the prime level (pi), HNF [[127,42],[0,1]]. Its complete 100 stored signed coefficients occur in JohnCremona/bianchi-data, newforms/newforms.14.1-1000, blob e0a637569ed924578d1e6b290abeaa81d63b0286 lines72–75. The explicit elliptic curve

    E: y²+(1+w)xy=x³+(9-w)x²+(-5+2w)x

has c4=713-188w, c6=7094w-12551 and j=(19572924w+158987681)/16129. It has rational 2-torsion point (0,0), since generalized Weierstrass negation fixes this point. PARI/GP verifies conductor (pi) and all 100 signed Hecke coefficients using the standard prime order by norm then increasing HNF b for split ideal (p,b+w). At split 3 the w=1 chart is nonminimal; elllocalred gives a smooth reduction with coefficients [2,1,0,2,0] and trace 2. The other split-3 trace is -2. This provides mod5 Frobenius discriminant -8, nonsquare mod 5. Caraiani–Newton, arXiv:2301.10509v4, Theorem 7.1(1) independently proves E modular. Split 5 has traces -4 and 0, ordinary and supersingular respectively, so E is not geometrically isogenous to its conjugate. This is a genuine non-potential-base-change example.

## The rational-2 j-S-unit construction

The even stored traces suggested trying rational 2-torsion; they alone do not establish that the target has such a geometric realization. If an elliptic curve has a rational point of order two, write a model y²=x³+A x²+B x with this point at (0,0) (char 0), B(A²-4B)≠0. Set z=A²/B. Then

    j=256(z-3)^3/(z-4).

For an odd prime outside the prescribed bad support, good reduction implies j integral. If z had negative valuation, j would have valuation 2v(z)<0. And if z-4 had positive valuation, z-3 would be a unit, making j nonintegral. Thus z-4 must be an S-unit for S consisting of the dyadic prime and (pi). Certified class/units arithmetic gives O_{K,S}^×=<-1,2,pi>. In particular z=4+s*2^m*pi^n (s=±1), with n≠0 for multiplicative bad reduction at (pi).

The unique dyadic prime has normalized v(2)=2 and pi a unit. The target has ordinary good reduction at 2, and we search such curves; consequently v(j)=0. If m<0, v(z)=v(z-3)=2m and v(j)=16+4m, forcing m=-4. If m=0 then z is a unit with residue 1 in F2, so z-3 has positive valuation and v(j)>0. If m>0 then z has positive valuation, z-3 is a unit, and v(j)=16-2m, forcing m=8. Therefore only two powers of 2 are possible, independent of the exponent of pi.

The actual bounded modular sieve d56-rational2-sieve.py checks 2*2*6000=24000 parameter tuples, m∈{-4,8}, s∈{±1}, 0<|n|≤3000, using 93 good odd degree-one prime trace-square tests (split or ramified). For j not 0 or 1728 modulo p, all curves with this j have the same trace square (quadratic twisting changes sign), which is computed directly over F_p by y²=x³+3k x+2k with k=j/(1728-j). Special j or undefined reductions are conservatively left unfiltered in this discovery sieve. Only two tuples survive: (-4,+1,2) and (8,+1,-2), representing z=4+pi²/16 and z'=4+256/pi²=4z/(z-4). The second parameter is that of the 2-isogenous quotient of the first. This bound is not asserted exhaustive over n.

Take the first z=(-61-6w)/16. The model y²=x³+z x²+z x has correct j but additional additive primes 5,13. Enlarge the twist support to these primes. Its S-squareclass basis is (-1,2,-w-6,3w-2,3w-1) and the twist d=16w-54 is the unique one matching the 100 signed rows, having exact conductor (pi). Under short invariants its scaling by u=(w-44)/6 yields c4,c6 of the small E exactly. This produces an equation from finite arithmetic and local support, not from extrapolation.

## Rigorous exclusion of residual order-three image

Use the weight-two Galois representation of the target with trace field Q, determinant cyclotomic and local-global compatibility, unramified away from 2 and (pi), by [Berger–Harcos](https://arxiv.org/abs/0707.1338) and [Varma](https://arxiv.org/abs/1411.2520). Its semisimplification can be compared with the Tate module of E. At level (pi) the local automorphic component is Steinberg with unramified twist: central character trivial excludes conductor-one principal series (equal character conductor exponents) and supercuspidal conductor at least two. Thus at this place the 2-adic representation has trivial finite inertia part and unipotent inertia. Its residual image at the bad prime has order at most 2. This argument only needs the finite WD inertia compatibility at the odd prime (127), not a good-reduction assumption on the target.

For a dimension-two rational-trace 2-adic representation, a split local Schur algebra gives a lattice over Q2 and residual image in GL2(F2)=S3. A division local Schur algebra has maximal order residue F4; its reduced trace modulo2 is the trace from F4, restricting the possible nonzero residual trace to a cyclic order-three quotient. If the characteristic-zero representation becomes a sum of characters over a quadratic field, rational traces again imply residual trace trivial or cyclic C3 (recover the two characters from traces against an element with distinct eigenvalues). Thus the only obstruction to identically even trace is a cyclic C3 image or an S3 image.

A cyclic C3 representation is unramified at 127 by the unipotent inertia observation. At the dyadic prime the residue field is F2, so an abelian cubic character cannot be wild (residue characteristic 2) or tame (q-1=1). It would be unramified everywhere, impossible since Cl(K)=C4.

For a residual S3 image its nontrivial sign quadratic extension M/K is unramified outside S. The certified S-class group of K is C2, and K(S,2) has dimension four with basis (-1,2,pi,2+w). Here (2+w)=P2*P3²; the latter detects the nontrivial S-class 2-torsion. The replay independently checks all fifteen nontrivial products are nonsquares. It computes all fifteen absolute quartic fields of these squareclasses via resultants (biquadratic compositum if the squareclass is rational) and exact polredabs. Each has a certified 2-primary class group, and every dyadic residue degree is one; exact polynomials, discriminants, class groups and local degrees are printed. For the cubic extension above M inside an S3 field, the inertia at 127 is killed by passage to M (order-two subgroup maps injectively to sign). At primes above 2 a tame cubic abelian character of M would require residue degree even; none has this. Thus the cyclic cubic would again be unramified everywhere, impossible by the certified class tables. This excludes every S3 case, not merely those detectable by finite traces.

Consequently the target residual trace is identically even. E likewise has identically even trace modulo2 because its rational order-two point makes the residual representation reducible over F2. We do not infer target rational 2-torsion solely from its finite trace parity.

## Exact Livné comparison

The two representations have equal cyclotomic determinants, both traces zero modulo2, and are unramified outside S. Livné's 2-adic comparison theorem (as applied to Bianchi forms in Dieulefait–Guerberoff–Pacetti arXiv:0804.2302, §4) reduces equality of their semisimple representations to exact trace and determinant agreement on a noncubic set in Gal(K_S/K), where K_S is the maximal elementary 2-extension unramified outside S. Here the four squareclasses above identify this finite group with F2^4. The full set of nonconstant squarefree monomials of degree at most three has dimension 14. The following exact quadratic symbol rows have full rank 14 on these monomials:
    
    p,w residue, bits, common trace
    3,2,1110,-2
    3,1,1111,2
    5,4,0100,-4
    5,1,0111,0
    7,0,1010,0
    13,5,0101,4
    19,9,1100,-6
    23,20,1001,0
    59,35,1101,-6
    61,13,0110,8
    71,25,1000,0
    79,12,1011,-8
    113,72,0001,14
    11,inert,0011,10.

At the prime above 3 dividing 2+w, normalize by 3² before taking the quadratic residue symbol. All fourteen traces agree exactly with the stored target and point counts (ellap). The replay constructs the monomial matrix and verifies rank 14. Thus Livné gives global equality of semisimple 2-adic systems; strong multiplicity one then identifies the modular representation of E with the target. This is an exact inverse realization rather than an inference from finite matching alone.

## Other labels

The genus quadratic character of K is represented by 2 (prime discriminant factor 8 of -56), unramified over K. Twisting E by 2 gives label 127.1-b. Its conjugate gives 127.2-b, and twisting the conjugate by 2 gives 127.2-a. The conjugate level has HNF [[127,85],[0,1]]. All four exact conductors and 100-entry signed coefficient rows are checked. The same residual-field exclusion and noncubic test applies after twist or transported by conjugation, so all four labels are rigorously identified. Their geometric non-potential-base-change property is preserved by quadratic twisting and conjugation.

Reproduce:
    python d56-rational2-sieve.py
    gp -q -f d56-replay.gp

This solves concrete catalogue entries; no exhaustive classification or general conjecture is claimed.

The pinned [missing_curves.txt](https://github.com/JohnCremona/bianchi-data/blob/73d00de01edf963b8ed144f0ac8a9f9460155a96/missing_curves.txt), blob a964907680bac2b277128d5a7b50dc37caf551cb, explicitly lists 127.1-a/b and 127.2-a/b as non-twisted-base-change forms with no known curve having their traces. Exact label and j-numerator queries yielded no prior mathematical realization; this remains catalogue evidence, not comprehensive priority verification. The independent run of the discovery script returned 93 tests, 24000 tuples, and the same two survivors.
