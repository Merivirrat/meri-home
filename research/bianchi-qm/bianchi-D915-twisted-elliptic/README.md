# Four actual elliptic realizations of D915 level (9): correction of the pinned fake-curve classification

Let K=Q(a), a²−a+229=0, so the fundamental discriminant is −915. Put

    g = 3a+29,
    E0/Q: y²=x³−(375/61)x−250/61.

For d∈K*, let E_d/K be its ordinary quadratic twist:

    E_d: y²=x³−(375/61)d² x−(250/61)d³.

Then the following four curves have conductor ideal (9), norm 81, and their full semisimple compatible Galois systems agree with the indicated rational Bianchi forms:

| label | d | short coefficients A,B over K |
|---|---|---|
| 2.0.915.1-81.1-b | −g | −1125a+7500, 9000a−660250 |
| 2.0.915.1-81.1-c | 3g | −10125a+67500, −243000a+17826750 |
| 2.0.915.1-81.1-d | −5g | −28125a+187500, 1125000a−82531250 |
| 2.0.915.1-81.1-e | 15g | −253125a+1687500, −30375000a+2228343750 |

The four Bianchi rows are non-CM-coded, bc=-1 (twists of rational classical base-change), and are all listed among the fake curves/status −1 in the pinned John Cremona [missing_curves.txt](https://github.com/JohnCremona/bianchi-data/blob/73d00de01edf963b8ed144f0ac8a9f9460155a96/missing_curves.txt). The repository's current default file checked on January 1 still lists them, and its connected ecnf-data file `IQF/curves.2.0.915.1` at blob 5b18dec0e97003e6c7c7ea63c941c0626d69c7cc contains only the distinct 81.1-a isogeny class, not b/c/d/e. The present four exact identifications therefore correct that specific catalogue classification. We found no earlier exact models by targeted label searches but do not claim absolute priority. No upstream catalogue edits or external announcements are made here.

## 1. Discovery from the Hecke data and exact curve arithmetic

The v444 intrinsic source-only Schur sieve, extended to the remaining fields, eliminated all local Schur obstructions for these four labels. More specifically the remaining possible p=2 was removed by an exact cubic ray-character sieve (see §2 below). This is consistent with elliptic realization and incompatible with a full division-QM surface. We then sought a rational j, since the source flag indicates a twisted base change of a rational classical newform.

Enumerate j modulo each good split rational prime from the absolute elliptic trace squared (the two special j residues 0 and 1728 retained conservatively), and at the good ramified prime 61. A rational j for an elliptic curve good outside 3 is integral outside 3, so test j=m/3^n, |m|≤10^10, 0≤n≤13. The exact CRT screen `jsearch.py` leaves only 0, 1728 and 3375 among integral candidates. The first two are CM values. This is a bounded discovery search, not a theorem excluding all other heights or denominators. Taking j=3375 gives the displayed E0, which has distinct ordinary Frobenius fields at good split primes 7 and 11 (trace absolute values 3 and 2), so it is non-CM.

For S the primes over 2,3,5,61, the certified class group of K is [4,2]; its S-class group is [2]. The S-unit generators together with −1 are [-1,2,3,5,1−2a]. One extra squareclass comes from g=3a+29, whose ideal is I²·P61, I=(7,a+5), the order-two S-class generator. The six squareclasses therefore generate K(S,2); direct exhaustive enumeration of their 64 products finds the four displayed conductor-(9) twists. The discovery completeness is only for this finite squareclass space and chosen j. The proofs only need the four successful twists.

The exact PARI check uses the pinned input SHA 2c5e6856f79177777ec6e953d1a1f7c7212f7535 and all 26 signed Hecke traces for each label, in the same absolute norm and HNF ordering as the earlier D915 v76 comparison. Their conductors are exactly (9) and signed trace arrays equal the four distinct rows, including the bad prime over 3. Classical modularity of E0 over Q, cyclic base change to K, and quadratic twisting give modularity of these actual curves, but the finite trace matches are NOT used as a substitute for global identification. That is proved in §§2–3.

## 2. Residual S3 identification from the source, not a geometric assumption

Use Mok's published rank-two compatible Galois representations with rational trace, cyclotomic determinant, and local-global compatibility away from the coefficient prime. The v444 intrinsic Schur theorem applies. At p=2 a division trace algebra would give a canonical character to F4*, hence a residual trace of a character and its inverse. Likewise if the split integral reduction had semisimplification of cyclic order three, its cyclic cubic extension would have the same parity condition. Such a character has ray modulus dividing (6): at the prime over 2 its order 3 is tame, conductor exponent ≤1; at the prime over 3 the trace representation has two nontrivial characters whenever the cubic character is nontrivial. Its conductor exponent is bounded by half of the rank-two Artin conductor, no larger than half the source exponent 4. This follows from the usual inertia-invariant conductor formula and the fact that reduction cannot increase the Artin conductor at residue characteristic distinct from 2. For the division case the equally strong bound is proved intrinsically in v444. Unramifiedness away from the conductor and coefficient prime is from Mok.

The exact ray group for (6) is [12,6]; all 9 cubic characters (including trivial) are enumerated. The norm-7 odd trace, norm-11 even trace, and norm-19 even trace eliminate them all (9→6→2→0). Mod-2 trace is nontrivial, so the only remaining semisimple residual type of a two-dimensional model over F2 is the full absolutely irreducible GL2(F2)=S3. This also independently rules out a division Q2 trace algebra.

Its sign quadratic character is an S-squareclass for S={primes over 2 and 3}. The independently certified S-squareclass dimension is 4. The evaluations at the good primes of odd trace (residual rotations of order 3) have rank 3. Their annihilator is exactly the nontrivial sign class −5: using the certified basis [2,3,−1,3a−20], the one kernel vector (0,1,0,1) corresponds to 3(3a−20); dividing it by −5 gives the square ((23−a)/5)². Thus the sign field must be K(√−5). Independently a certified ray calculation over K with modulus (8)P3 leaves the same unique nontrivial quadratic extension.

Over the sign field the S3 rotation kernel is cyclic cubic and has modulus dividing the product of the primes above 2 to exponent 1 and the primes above 3 to exponent 4. The tame bound at 2 is immediate; at 3 each ramification index is 2 and the local logarithm identifies sufficiently deep principal units, so U4 consists of cubes (U2 logarithm, multiplication by 3). The norm of this modulus is 26244. PARI certifies the absolute class group [4,4] and ray invariants [36,36,6,3,3]. The 121 inverse-pairs of nontrivial cubic characters are all enumerated. For a K prime split in the sign field, the rotation character must be nontrivial precisely at odd source trace; for an inert prime the square of its transposition is the identity, so the cyclic residue character on the unique lifted prime must be trivial. Signed-position root evaluation leaves exactly one inverse-pair of characters. An independent unordered-pair computation, imposing the exact sign involution anti-invariance, leaves the same unique cyclic cubic field.

For E0, and hence every quadratic twist, the cubic 2-division polynomial is x³−375x/61−250/61. Its cubic line field is generated by a root of x³−15x−16, with an explicit isomorphism given by −25x²/61+40x/61+250/61. The latter polynomial is irreducible over K, with discriminant 6588=36·183 and squareclass 183=−5 in K*/K*². The exact source trace parities show the same unique residual S3 splitting field for the four actual curves. Thus the mod-2 matrix representations are conjugate (all automorphisms of S3 are inner).

## 3. All-depth global comparison (Faltings–Serre line-field criterion)

Apply the v218 cubic-line criterion for two 2-adic representations with common absolutely irreducible S3 reduction and equal cyclotomic determinants. The discrepancy class at the first possible unequal level lies in H¹(G_(K,S),sl2(F2)). The S3 adjoint decomposes into the scalar line and the two-dimensional augmentation of the 3-line permutation module. By Shapiro, the latter maps injectively into H¹(G_(L,S_L),F2), where L is the cubic line field. As proved in v218, at a good residual transposition the trace equality forces its fixed-line evaluation and degree-two lifted evaluation zero, and at residual rotations the cubic lifted evaluation is zero. The scalar component is undetectable at transpositions but its evaluations at rotations vanish by the exact good traces. Full rank of the lifted line-field tests and rank dimension−1 of the K tests at rotations thus permit a first-discrepancy inner correction.

Here the cubic line field has exact absolute polynomial

    X^6 +93X^4 −202X^3 +4221X² −1158X +18436.

The precise K embedding is in `discrepancy.gp/log`. PARI certifies K class [4,2], S-class [4], and the cubic line field class [12,2,2], S-class [12,2]. The K(S,2) basis has dimension 4; L(S_L,2) has dimension 8. Both bases include the necessary nontrivial S-class 2-torsion generators by exact principal-ideal relations solved modulo the certified ordinary class group invariants. This matters: assuming that the S-classes are odd would be incorrect here. Each relation is verified by exact ideal equality. At every good place among the pinned 26, independent finite field quadratic residue evaluations give:
- rotations: scalar rank **3/4**, kernel exactly the sign squareclass just proved;
- all nonidentity line-field lifts: rank **8/8**, zero kernel.

The sign times the scalar identity is itself an inner coboundary (conjugation by an order-three residual rotation gives the scalar sign change at reflections); the augmentation part is already zero in cohomology. The proposition therefore rules out a first unequal congruence level. Inductively all 2-adic congruence depths agree up to conjugacy, yielding exact characteristic-zero representation equality. No assumption of completeness of the rational newform subspace and no numerical trace coincidence is sufficient or used. The equality of the 2-adic semisimple compatible systems implies equality of character polynomials at all good places, hence equality of the entire compatible systems by compatibility and Chebotarev.

There are four separate global identifications since their exact signed traces differ, even though they are quadratic twists of a common rational E0 and not genuine non-base-change forms. The construction is unconditional under the published Galois-representation theorems, and not an assertion of the universal generalized Eichler–Shimura conjecture.

## Reproduce

Pin the public bianchi-data at commit 73d00de01edf963b8ed144f0ac8a9f9460155a96 in the indicated temporary checkout; no raw inputs are republished.

    python bianchi-D915-twisted-elliptic/source.py
    python bianchi-D915-twisted-elliptic/jsearch.py
    gp -q -f bianchi-D915-twisted-elliptic/twists.gp
    gp -q -f bianchi-D915-twisted-elliptic/verify.gp
    gp -q -f bianchi-D915-twisted-elliptic/c3.gp
    gp -q -f bianchi-D915-twisted-elliptic/residual.gp
    gp -q -f bianchi-D915-twisted-elliptic/discrepancy.gp

See the earlier published project proofs [v218](../v218-line-field-Shapiro-effective-comparison/README.md), [v444](../bianchi-intrinsic-schur-gcd/README.md), and [v76](../v76-D915-independent-principal/README.md) for the independent comparison lemma, intrinsic Schur criterion, and source prime ordering. The companion D915 residual folder contains a second independent sign/cubic ray and actual polynomial check.
