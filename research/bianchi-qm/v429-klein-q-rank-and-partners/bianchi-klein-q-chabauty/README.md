# Both Q Klein control ranks are exactly two; verified rational points and a high-conductor 7-congruent partner

This extends v428, the source-field Fano-septic true-cohomology rank bound, and the v424 source-only Klein quartic construction. The new 7-adic quotient refinement (P7.md in the accompanying package) proves rank at most two for the anti orientation too. Two distinct explicit rational points on each curve, with the verified residual flex-triangle divisor, yield two mod-2 independent Jacobian classes in each accompanying generator package. Consequently both Jacobians over Q have exact rank two, their Mordell–Weil groups are torsion-free, and the displayed divisor subgroups have finite odd index. Chabauty (classical, genus three) is applicable. We bound the total number of rational points of each curve by eleven. We do not yet prove a complete rational-point classification or any generalized Eichler–Shimura conjecture.

The original residual reference is E0:y²=x³−x+1 (Cremona 92b1). The point search recovered two rational points on each twist within primitive projective height 10,000 (in the small models), including an explicit 7-antisymplectic congruent elliptic curve of conductor 686,519,210,084. The latter is outside the Cremona–Freitas systematic conductor≤500,000 database. A targeted exact-coefficient/conductor/j literature search found no prior match; we do not assert worldwide novelty or priority. All previous low-conductor congruences are acknowledged below. The point search is a bounded search, not a proof of no other points.

## 1. Exact identification of the small models

Halberstadt–Kraus, as given in Poonen–Schaefer–Stoll (PSS), [Duke Math. J. 137 (2007), §7.2, equations (7.4) and (7.6)](https://arxiv.org/abs/math/0508174), give the direct/symplectic and reverse/antisymplectic level-7 twists in terms of a,b of E. Use a=-1,b=1. Their models are small enough for effective point searches.

For the direct model F_HK, compute ternary Hessian H, bordered Hessian J, gradient determinant L with primitive scaling. Exact identity J³=kH⁷+lL² modulo F_HK gives k=2484,l=1, hence the normalized modular map j=1728 J³/(kH⁷). The reference point [0:1:0] has j=-6912/23. The source co2 model already has its known reference fiber point. Expand both normalized models to order 6 about those points using t=j−j_ref and the invertible 2×2 implicit-function Jacobian for F=0 and 1728 J³=(j_ref+t)kH⁷. The two formal projective jets give linear equations on the nine matrix entries. The one-dimensional kernel gives

    A = [[0,714,-49392],[44,-4851,215992],[30,0,106428]],

and exact polynomial substitution proves F_HK(A x)=12 co2(x). No approximate coordinate recognition. This step uses the known reference j-fiber point for coordinate optimization, not a blind point search.

For the reverse model F_anti from PSS eq.(7.6), use the duality of the two source canonical eigenspaces. Their exact trace pairing is B=V_+^t G V_−, with V_± from the source degree42 moment data. The dual change of coordinates proportional to (A^t)^−1 B gives

    A_anti = [[0,441,0],[0,0,-16464],[-13,0,-45962]],

and exact substitution proves F_anti(A_anti x)=−3 co1(x). Thus even without an initial rational point on co1 we obtain a certified small model. Its own Hessian-based j-map identity has k=−42049152,l=1.

## 2. Exact bounded searches and elliptic curves

Enumerate primitive projective integer triples of height ≤10000: z>0, |x|,|y|≤10000, 1≤z≤10000, gcd(x,y,z)=1; include infinity chart separately. For each fixed x,z, precomputed root sets for y mod11,13,17,19 give exact CRT candidates, then test the integer equation using 128-bit arithmetic (all terms safely below its range). The direct infinity point [0:1:0] is its only rational point at z=0 because other points would require x²=3y². For the anti model the monic binary quartic at z=0 can have rational roots only among the integer divisors of16; none pass. The two C++ programs are complete for this bounded height.

Direct model: 70,628,485 exact primitive CRT candidates tested; precisely

    [0:1:0], [3:−7:2].

The second point gives j=−4039597907968/612012267 and the signed-lift minimal model [0,1,0,−7709,−295233], conductor13524 (Cremona 13524k1).

Reverse model: 70,696,950 exact primitive candidates; precisely

    [−1:−1:1], [12:−21:20].

The first yields the known Cremona 4692f1, conductor4692, [0,1,0,−1888229,994814775]. The second maps to [−184926:832:39] in source co1 and gives

    j = -69732557692782627974666772964985058147700788848675923698705505437741410997072
        /15676083762934634124952696314607806800370706107768609847011124985825888201.

The j denominator factors as 23³·409⁷·18244903⁷. Reconstruct an exact Weierstrass model from c4³ and c6² via j and (j−1728)/j; identify its scalar quadratic twist by comparing signed mod7 Hecke traces amongst all squareclasses supported on −1,7 and the bad primes of the two curves. There is a unique surviving squareclass, isolated by p47. The minimal curve is

    E*: y²=x³−5444825294699072604486991 x−5762230698120181942688679676469651930.

Its exact minimal discriminant is −2⁸·23³·409⁷·18244903⁷, the prime factors are certified, and its conductor is 2²·23·409·18244903=686519210084. Its residual projective representation is not merely a numerical trace match: independently compute the degree-eight line polynomial from the actual 7-division polynomial (using 7(x(P)+x(2P)+x(3P))), verify irreducibility and the exact cube characteristic polynomial, and find a root in the independently recovered reference octic field using nfroots. The degree8 fields are therefore identical up to isomorphism and their faithful full PGL2(F7) Galois closures coincide. Since Aut(PGL2(F7)) is inner, the two projective representations are equivalent. Their determinants agree, so their linear representations differ by a quadratic character unramified outside the finite support tested above. Exact signed traces distinguish all but the trivial proposed twist, and 2257 additional good-prime trace checks up to 20000 agree. This is an actual mod7 representation equivalence. The point on the PSS reverse modular twist determines the antisymplectic pairing type. It is not an isogeny claim; the conductors differ.

Priority check: [Cremona–Freitas, Global methods for the symplectic type of congruences between elliptic curves, 2022](https://ems.press/journals/rmi/articles/1294841), systematic dataset bounds conductor by 500000; [their mod-7 symplectic list](https://github.com/JohnCremona/congruences/blob/master/mod7_symppairs.m) contains 92b1/13524k1 and [the antisymplectic list](https://github.com/JohnCremona/congruences/blob/master/mod7_antipairs_all.m) includes 92b1/4692f1 and 13524k1/4692f1. Exact Cremona model entries are in [ecdata/allcurves.10000-19999](https://github.com/JohnCremona/ecdata/blob/master/allcurves/allcurves.10000-19999). The high-conductor example is not covered by their stated systematic range. We found no matching published exact conductor/coefficients in targeted searches. Absence in a finite database or in search results does not establish absolute novelty.

## 3. Explicit rank equality and torsion-freeness

The accompanying subpackages contain exact 7-adic upper bound refinement and the two independent divisor class certificates. PSS's §11 triangle cubics provide D0=[R−3P0], whose nonzero true Kummer class lies in the fake descent kernel. For direct, R: 5x³+x−4=0, y=x²,z=1. For anti, R has x polynomial 288561066221x³+484946242697x²+83760067651x−170547037925 and y=(288561066221x²+273890579556x−191546526795)/113270756965,z=1. For each curve D1=[P1−P0] has nontrivial fake descent image: two unramified degree-one places over rational p461 give distinct quadratic residue symbols of its exact evaluated cubic ratio. Hence D0,D1 are independent modulo 2, providing rank≥2 (rational 2-torsion zero). Combined with upper≤2, exact rank=2 for both.

Independently count both source curves over F_{p^m}, m=1,2,3, for p=5,11,17. The finite field construction chooses explicit irreducible degree2/3 polynomials by absence of roots and exhausts every projective point. Smoothness is checked over the algebraic closure by three affine gradient Groebner bases. Newton identities and the genus-3 functional-equation symmetry give the cardinalities
    #J(F5)=156, #J(F11)=1400, #J(F17)=4914
for both. For primes other than 5 and 11, prime-to-residue-characteristic torsion reduction forces torsion order to divide gcd(156,1400)=4; rational 2-torsion is zero. Prime 5 torsion is excluded by #J(F17), and prime 11 torsion by #J(F5). Both groups are torsion-free. The explicit two-dimensional independent divisor subgroups have finite odd index, not asserted saturated at odd primes.

## 4. Rigorous rational point upper bound, including at p=5

For both source quartics p=11 is smooth good reduction with 12 points. Coleman, [Effective Chabauty, Duke Math. J. 52 (1985)](https://doi.org/10.1215/S0012-7094-85-05240-8), then yields #C(Q)≤12+4=16 from rank2<genus3 and 11>6.

We obtain the sharper unconditional 11 bound at p=5 without incorrectly applying the large-prime hypothesis. Both have good reduction and six F5 points, certified by exact gradient Groebner bases and enumeration. Scale a nonzero annihilating differential for J(Q) to integral primitive reduction on the smooth model, possible since rank2<3. For a disk with a rational point choose it as origin; other disks contribute zero rational points. Let m≥0 be the vanishing order of the reduced differential at that residue point. Its integral in a local disk parameter t=5s has first relevant coefficient at degree d=m+1, valuation d−v5(d), because the degree m differential coefficient is a unit. Every coefficient of degree k>d has valuation at least k−v5(k), regardless of lower coefficients. Strassmann gives the largest k with k−v5(k)≤d−v5(d) as a valid upper bound on the number of zeros (or smaller if a lower coefficient has smaller valuation). For m=0,1,2,3,4 the bounds are 1,2,3,5,5. Since sum m over the F5 points is at most deg K_C=4, the total is at most 6+4+1=11 (the single possible extra term occurs at m=3). Exact computation is in local-bound.py. Thus for both orientations,

    2 ≤ #C(Q) ≤ 11,

and all height≤10000 rational points in the stated small models have been found. Exact p-adic annihilating differentials, residue-disk elimination and full saturation at odd primes remain to be done. No complete point classification is asserted.

## Replay

Copy v424 and v428 to their workspaces bianchi-mod7-axis-quartic and bianchi-klein-fano-selmer, and regenerate v424 source axis-control-data.gp. Place this directory as bianchi-klein-q-chabauty. Install PARI/GP, Python/SymPy and C++17. Set GP to desired binary.

    bash bianchi-klein-q-chabauty/run.sh

The accompanying p7 refinement and two generator packages are replayed separately in their own stated workspaces. The anti partner independent audit is a separate GP file and not used by the original reconstruction.
