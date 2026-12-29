# v94 — The norm–trace parameter surface is a cyclic twist of the modular K3 of discriminant 12

29 December 2026. Continued with ordinary Dot tools, no further GPT-6.3 Work calls. This connects the v90 equations to an existing modular surface, gives a rigorous infinite rational-curve production mechanism and finds new local trace matches outside the v91 curve excluded in v93. It does not yet identify a rank-four compatible system globally, solve the generalized Eichler–Shimura conjecture, or claim world-first publication priority.

## 1. The true two-dimensional parameter space

Keep the fields of v90–v93: K=Q(sqrt(-19)), F=K(theta), theta³−theta²−57theta+551=0, E=FR with R=Q(alpha), alpha³+alpha²−14alpha+8=0, and sigma the cyclic generator of E/F. Write z=xi and set

    s=z²+3, n=(z²−1)².

The core of the v90 equations is the genus-one family C_z given in the projective plane Tr(x)=s h by

    N(x)=n h³.

In split coordinates x0=x,x1=sigma(x),x2=sigma²(x) this is x0+x1+x2=s h, x0 x1 x2=n h³. The plane h=0 meets it in three flexes whenever the curve is smooth. There are two distinct issues: a point on C_z with h=1, and the separate norm condition N(A)=(z−1)². The latter is equivalent to z−1 belonging to the norm group: F*/N(E*) is killed by 3, so squaring is an automorphism on this quotient. If a C_z point exists then (z−1)(z+1) is a norm, so satisfying either individual condition implies the other. The v91 seed already supplies A and all subsequent operations below keep that A.

**Hilbert 90 removes the apparent extra choices of A.** If A' = A r with N(r)=1, choose u in E* with r=u/sigma(u). The F-linear diagonal coordinate change over E, (X,Y,Z) -> (u X,sigma(u)Y,sigma²(u)Z), changes M=A X+Y+C Z after division by sigma(u) into A' X+Y+C' Z with C'=C/sigma(r)=x/sigma(A'). The product of norms is multiplied by N(u)^2, an actual square. Hence this is an F-isomorphism of the norm double planes, not just equality up to twist. The argument also works for split finite étale cyclic cubic algebras. The moduli problem for this chart is therefore genuinely about x and z, conditional on the one norm-group constraint.

Over E split the cyclic coordinates. On x1 != 0 put

    X=-n h/x1, Y=n x0/x1.
    J_z : Y²+s X Y+n Y=X³.                           (1)

The inverse on h=1 is x0=-Y/X, x1=-n/X, x2=s-x0-x1. This directly proves geometric irreducibility for generic z and identifies the Jacobian of C_z, as explained below.

The discriminant and c4 of (1) are

    Delta=n³(s³−27n)
         =(z²−1)^6 z²(z²−9)²,
    c4=s(s³−24n).

The minimal elliptic surface over P¹_z is a K3: the coefficients have degrees 2,4 as sections of L and L³ for L=O(2); at infinity with u=1/z we use X_scaled=u⁴ X,Y_scaled=u⁶ Y and obtain c4 a unit and discriminant order 6. At finite bad points, c4 a unit and the discriminant vanishing orders give I6 at ±1, I2 at 0, ±3. The total Euler number is 24, and the minimal surface has trivial canonical bundle and H¹(O)=0. Shioda–Tate gives rho=20 and MW rank 0, since 2+3(6−1)+3(2−1)=20. There is a rational 3-torsion T=(0,0), a flex, and three 2-torsion points with X coordinates

    e0=−(z−1)², e1=−(z+1)², e2=−n/4.

Indeed after completing the square U=Y+(s X+n)/2 the cubic is (X−e0)(X−e1)(X−e2). These points supply order 12. The trivial-lattice discriminant has absolute value 6³·2³=1728; the square of the torsion-group order divides it. The only larger order divisible by 12 would be 24, requiring order-4 torsion. No nonzero 2-torsion point is divisible by 2 over C(z) because e0−e1=4z and e2−e0=−(z−1)^3(z+3)/4 are nonsquares. Therefore the full geometric section group is Z/2 × Z/6, already defined over Q(z).

**Existing literature identification (not a novelty claim):** Bertin, Garbagnati, Hortsch, Lecacheux, Mase, Salgado and Whitcher, [*Classifications of elliptic fibrations of a singular K3 surface*](https://arxiv.org/abs/1501.07484), §3.3 eq. (3.7), gives precisely (1), its modular interpretation, and its transcendental lattice diag(2,6). The source studies 52 elliptic fibrations of that same geometric K3. The new connection here is its specific cyclic twist as the v90 norm–trace parameter space, and how its group law supplies additional norm double planes.

## 2. Descent as a nontrivial 3-isogeny torsor

The cyclic permutation of x0,x1,x2 acts on the smooth plane cubic without fixed points: a fixed projective vector with h != 0 would give all x_i equal, forcing s³=27n; with h=0 a nontrivial cyclic eigenvector has nonzero product. With the flex x1=h=0 as origin, its image under the cyclic permutation is another flex, corresponding to T or −T depending on orientation. An automorphism of an elliptic curve without fixed points is translation, since for a nonidentity linear part 1−a is an isogeny and the fixed-point equation would have a solution over the algebraic closure. Thus the descent is by translation by ±T. In particular the Jacobian descends to the untwisted (1) since translation is identity on Pic^0.

The generic C_z over F(z) is a torsor of exact period and index 3. Over E(z) its points identify with the section group of (1); all geometric sections are rational over Q(z), so the nonidentity translation by T fixes none. Hence there is no F(z)-point. The infinity hyperplane provides a degree-three divisor and splits over E, so period=index=3. Equivalently, if phi:J_z→J_z/<T> is the 3-isogeny, then a smooth specialization C_z has a point over F iff the fixed cyclic character of E/F, with the chosen sign, lies in the image of the connecting homomorphism

    (J_z/<T>)(F) -> H¹(F,<T>)

from the exact isogeny sequence. This condition concerns a given z; it is not a rank conjecture or proof of existence. It suggests more efficient arithmetic descent than blindly enumerating triples.

As a consequence, the parameter surface is geometrically the **known singular K3** of discriminant 12, but its fibration over F has no generic section. This K3 is the *parameter* surface, distinct from each rank-18 double-plane K3 parametrized by its points.

## 3. Infinitely many new rational multisections, with an exact non-torsion certificate

Let P(q) be the image by (1) of v91's explicit x(q) and z(q) in E(q). Its Galois transformation (under the cyclic descent, with one fixed orientation) is translation by T. Therefore for any integer m congruent to 1 mod 3 and any F-rational torsion shift S on J, the map

    P(q) -> [m]P(q)+S

commutes with descent; using the inverse above produces x_{m,S}(q) in E(q) satisfying the same norm and trace constraints, with z(q) unchanged. Keep A(q) from v91, obtain C_{m,S}(q)=x_{m,S}(q)/sigma(A(q)) and form the norm double plane. This is a rational construction of points on the **twisted** parameter surface, not the erroneous practice of adding arbitrary points directly to a genus-one curve without choosing a group law. Over the generic smooth fiber the new x never lies at infinity because E/F remains a field. In general exclude specializations of all denominators, line degeneracies, and maintain the signed pentagon identities. The signs agree on the nonempty open of this geometrically integral surface by the v90/v91 identity (the two possibilities form closed factors, and v91 tests the correct nonzero factor).

The point P(q) has infinite order. We give a small exact specialization certificate. Use q=0, v=v0=(-14+45alpha+3alpha²)/86, and (1) with the v91 formulas. At two completely split good primes of R, reduce P(0) in the completed-square model U²=(X−e0)(X−e1)(X−e2). Direct finite group addition gives:

| prime | alpha | z | (X,U) | #J(F_p) | exact order |
|---:|---:|---:|---:|---:|---:|
|41|23|17|(1,25)|36|18|
|97|25|53|(95,21)|96|24|

Both reductions are good because z avoids 0, ±1, ±3 mod p. If P(0) were torsion its prime-to-p component would inject under good reduction. The 2-primary part of its order cannot be both 2 and 8. Thus P(0) is infinite order and so is P(q). Exact addition and the point count, including extra check primes, are in order.py.

For m≡1 mod3 the rational maps q↦x_{m,0}(q) are pairwise distinct over the same z(q). The latter map is nonconstant of degree six by v92; each image curve contains at most six points over a generic z if parametrized by q, so infinitely many distinct images occur. A finite union of irreducible bad-locus curves cannot contain them all. Consequently infinitely many distinct rational multisections of the parameter K3 give nondegenerate norm-plane families, solving the algebraic realization equations (not modular identification). Their union is Zariski dense in the parameter surface. We do not assert that the generic double plane on every single multisection has exact Picard number 18; the signed nondegenerate locus gives at least 18, and exact rank and arithmetic identification must be certified for individual constructions.

## 4. Entire regular two-dimensional local chart at 13: positive trace matches

In the notation of v93, use k=F169, k3=k[alpha] where alpha³+alpha²−14alpha+8=0 is irreducible, coefficients encoded a+b*w as a+13b, w²=−19. Enumerate all nonzero x∈k3 with Tr(x)−3 a square and N(x)=(Tr(x)−4)^2 and both possible z. There are 28,539 affine pairs before omitting the five exceptional z=0, ±1, ±3. Choose A by a norm table, which entails no loss by Hilbert 90. Quotient by cyclic permutation of x and arithmetic conjugation over F13; both preserve the point count of the descended double plane. There are 4,688 representative pairs outside the five excluded fibers. Check all 20 line minors and the signed identities and conic scalars: all 4,688 are regular in the test.

To accelerate exact counts, compute H=[U^12 V^12 W^12] f^6 for f=N(X)N(M) using homogeneous products of the norm cubics. Since f^84=f^6(f^6)^13, the analogous coefficient at (168,168,168) is H^14: in each exponent i+13j=168 the nonnegative i are congruent to 12 mod13; their sum is 36, forcing all i=12. Summation over projective coordinates gives the coefficient modulo 13 (each nonzero power sum contributes −1 and dividing the nonzero homogeneous vectors by 168 contributes another −1). The conic correction vanishes mod13. Thus the tensor trace is congruent to H^14. Target ±121 gives the two possible residues ±4. Of 4,688 regular representatives, 778 pass this congruence. For each, exact point counting as in v93 gives the rank-four trace, after subtracting 169(c1+c2). **15 representatives, comprising 84 actual pairs, pass the trace condition, with t=+121.** An independent direct cubic norm evaluation on every projective point for all 15 verifies the exact character sums. This is not a full Euler polynomial test. The exhaustive code, exact counts and logs are supplied.

In particular the third rational 2-torsion shift (e2) of v91 has six q values over F13 passing the regular trace check:

    q=3,6,8 with z=2,
    q=5,7,10 with z=11.

These are two of the 15 orbits and arise on a new multisection obtained by the explicit lifted group law, not an arbitrary local x. Every such q residue lifts to F, and the same rational formulas then give trace 121 at that place. The target at 13 is not obstructed by the entire two-dimensional chart, in contrast to v93's result for the original single parameter curve. The source iterate13.cpp also checks up to 30 iterates of [-2] and translations; congruences13.cpp derives the exact congruence classes of m for the v91 seed and the locally admissible x values by finite group addition.

## 5. Additional prime 59 tests; no global match yet

At 59 the original R splits and F has residue field F59², target trace ±256. We tested all regular x,z whose entries in the split coordinates are in F59: for the 3,078 trace–norm pairs outside the five exceptional z there are 868 regular cyclic orbits and 158 degenerate orbits. None of the 868 passes even the Hasse norm condition ±20 modulo59. This is stronger than the previous rational-q filter, but excludes only **regular F59-valued split data** (not all F59²-valued data).

The e2-shift of v91 (all affine q in F59²) has 3,432 regular q,49 bad; 96 pass the Hasse test, sixteen cyclic/conjugation orbits of size6. None of the 16 exact traces is ±256. The [-2]-modified seed followed by shifts e0 and e1 has 3,420 regular q,61 bad in each case,108 Hasse survivors per shift and 18 exact orbits each, none matching ±256. These finite exclusions do not cover degeneration or all possible m. They illustrate the distinction between removing the inert-13 obstacle and satisfying further primes.

In addition, fixing each of the four actual z residues of the original 59 trace-match orbits, we enumerated all split triples x over F59² by setting x0 and solving the quadratic for x1,x2. Of 14,100 raw triples, 4,684 cyclic orbits are regular and 16 degenerate; 144 pass the Hasse congruence, and 16 cyclic orbits have exact trace −256 (fixed_xi59.cpp, fixed_xi59.csv). All their possible cyclic orderings were tested against multiples of the four v91 representative local points.

The four original v93 p59 trace-match orbit representatives q=537,408,636,79 (encoding a+59b for sqrt(40)) give first-component elliptic-group orders 28,28,28,84. congruences59.cpp finds m classes for which [m]P+S reproduces that same local point; target_congruences59.cpp extends the test to all trace-matching triples at those four z values. The classes with a shift that also matches 13 do not have simultaneous congruence solutions (the m parity fails for the computed representatives). This is not a statement about all z in F59² or all other geometric constructions. Hence one must allow further local x points, not merely preserve the old four residue orbits. 

Next: exploit the 52 elliptic fibrations in the cited work to look for other fibrations compatible with the cyclic descent, or compute actual 3-isogeny descents / rank jumps on J_z; in the current fibration, use the new infinite multiplication multisections with independent local Euler conditions. Do not claim that passing traces proves global equality. The independent local count plus the algebraic arguments are internal verification, not external peer review.


## Reproduction

Run from this directory (C++17, Python with SymPy):

```sh
python3 order.py > order.log
g++ -O3 -std=c++17 sieve.cpp -o /tmp/v94-sieve
/tmp/v94-sieve >matches.csv 2>run.log
g++ -O3 -std=c++17 verify13.cpp -o /tmp/v94-verify
/tmp/v94-verify >independent13.csv 2>independent13.log
g++ -O3 -std=c++17 torsion_translate.cpp -o /tmp/v94-t
/tmp/v94-t >translated.csv 2>translated.log
g++ -O3 -std=c++17 iterate13.cpp -o /tmp/v94-i
/tmp/v94-i >iter13.csv 2>iter13.log
g++ -O3 -std=c++17 congruences13.cpp -o /tmp/v94-c13
/tmp/v94-c13 >congruences13.csv
g++ -O3 -std=c++17 full_rational59.cpp -o /tmp/v94-r59
/tmp/v94-r59 >rational59.csv 2>rational59.log
g++ -O3 -std=c++17 hasse59.cpp -o /tmp/v94-h59
/tmp/v94-h59 >survivors59.csv 2>hasse59.log
g++ -O3 -std=c++17 exact59.cpp -o /tmp/v94-e59
/tmp/v94-e59 >exact59.csv 2>exact59.log
for shift in 0 1; do
  g++ -DSHIFT=$shift -O3 -std=c++17 neg2hasse59.cpp -o /tmp/v94-n59
  /tmp/v94-n59 >neg2survivors59.csv 2>neg2-hasse-$shift.log
  g++ -DSHIFT=$shift -O3 -std=c++17 neg2exact59.cpp -o /tmp/v94-ne59
  /tmp/v94-ne59 >neg2-exact-$shift.csv 2>neg2-exact-$shift.log
  mv neg2survivors59.csv neg2-survivors-$shift.csv
done
g++ -O3 -std=c++17 fixed_xi59.cpp -o /tmp/v94-f59
/tmp/v94-f59 >fixed_xi59.csv 2>fixed_xi59.log
g++ -O3 -std=c++17 congruences59.cpp -o /tmp/v94-c59
/tmp/v94-c59 >congruences59.csv
g++ -O3 -std=c++17 target_congruences59.cpp -o /tmp/v94-tc59
/tmp/v94-tc59 >target_congruences59.csv
```

base.cpp and original59.cpp are unmodified v93 arithmetic helpers included solely for reproducibility; their main functions are renamed by the including files. The warnings about those renamed unused main functions do not affect the executed programs.
