# v201 — D122 and D143 finite-cover sieves plus D1794 and D1914

Sections 1–3 are for D143, then section 4 treats D122 by a coupled trace-divisor sieve, and section 5 contains two other exact sign certificates. These four new cases bring the total to **77 of the 85 explicit genus-zero-star level-one candidates**. This is a different exact method from v198 and v200. We do not need the defining equation of the characteristic-zero Shimura curve or of any particular quotient. Instead, the Galois branch orbit types and all three good-prime quotient Frobenius polynomials restrict every possible reduction of the biquadratic cover to a finite set; an independent linear-series jet computation rules out the noncanonical quadratic trace class on all survivors.

## 1. Exact characteristic-zero rank and branch inputs

Work with the level-one X143, D=11*13. Its star quotient has genus zero (exact JL all-plus absence), and the three index-two intermediate quotients have:
- Y1=X143/<w11>, genus 4, sign (+,−);
- Y3=X143/<w143>, genus 1, sign (−,−);
- Y2=X143/<w13>, genus 6, sign (−,+).

The attached JL modular-symbol code independently determines the three simple eigenspaces and their exact p=3 Frobenius polynomials:
```
P1=X^8+5X^6+4X^5+13X^4+12X^3+45X^2+81
P3=X²+X+3
P2=X^12−3X^11+7X^10−12X^9+28X^8−64X^7+124X^6
   −192X^5+252X^4−324X^3+567X^2−729X+729.
```
Y1 rank zero follows from central symbol vector [−2,0,0,0]. Good-point determinant counts and the prime-specific reduction bound give |J_Y1(Q)| dividing 7. We aim to show the unique possible nonzero order-seven trace class never occurs as an effective quadratic divisor minus the hyperelliptic fiber.

The branch blocks for Y1 are the w143 fixed CM sets for orders of discriminants −143 and −572, class group cyclic of size 10 for each. After quotienting by w11 (Artin translation by the nontrivial order-two ideal class at 11), each block is a torsor of order five. Both underlying quadratic fields split at p=3, and exact quadratic form calculations show the prime form at 3 has order five in each order. Thus Frobenius at 3 on the ten branch points has cycle type (5,5).

The Y3 branch blocks come from w11 fixed orders −11 and −44 of class number 1 and 3. At inert orientation prime 13 there are two orientations, exchanged by w143; hence quotient by w143 leaves one class-group torsor per order. The prime 3 splits and acts respectively with order 1 and 3, so the four branch points have type (1,3). These statements use Ogg's fixed-point count and [González–Rotger Theorem 5.8 and Lemma 5.9](https://arxiv.org/pdf/math/0612732#page=16); the GP log contains the class groups and exact powers of the prime forms.

At the good prime p=3 the full Atkin–Lehner action has order four prime to 3, with distinct branch loci for the two intermediate covers (cyclic stabilizers and tame fixed loci). Good reduction for X143 and extension of the actions to the smooth proper model give quotient covers over the finite field. The genus-zero star curve splits over F3. Thus use a rational coordinate on its P¹ and write Y1:y²=f1, Y3:y²=f3, Y2:y²=f1 f3 over F3, up to independent squareclasses in f1,f3; the third character of a biquadratic extension is their product. This does not assume any particular choice of the actual characteristic-zero equations.

## 2. Exhaustive finite models

The cycle type (5,5) forces f1 to be ± the product of two distinct monic irreducible quintics (no rational branch at infinity). Over F3 there are 48 monic irreducible quintics, hence 2256 candidates in our fixed chart, including all possible twists. Requiring the exact good-prime P1 retains 48 models.

The type (1,3) forces f3 to be ± an irreducible cubic times a linear factor, or ± a cubic alone if the rational branch point is infinity. Requiring the exact P3 retains 24 models. From the 48×24 pairs, requiring the exact P2 for the product leaves precisely 24 pairs, with 24 distinct f1. All computations use PARI exact finite-field hyperellcharpoly, no heuristic comparison.

## 3. Direct order-seven vanishing-space test

On each of the 48 Y1 models use the hyperelliptic fiber H at infinity. The basis of H⁰(7H), of dimension 11, is
```
1,x,x²,...,x⁷, y,xy,x²y.
```
Any effective noncanonical degree-two divisor E has 7(E−H) linearly equivalent to zero exactly when a nonzero section of 7H vanishes to order 7 at each support point (or order 14 at a doubled point). At finite points the local parameter is t=x−x0 because none of the quintic branch points belongs to F9. Compute y(t) from y(t)²=f1(x0+t) by exact Taylor recursion with invertible 2y0. At infinity use u=1/x, v=y u^5, so multiply each section by u^7; the columns become u^{7-j} and u^{2-j}v. This handles both infinity points and all possible double divisors. For each model, enumerate all points of F3 and F9 directly, form unordered pairs of F3 points including repetitions and Frobenius pairs of the other F9 points, omit exactly the canonical fibers, and form the jet matrix over F3 (both coordinates of F9 equations enforced). Ranks are computed by independent elementary finite field Gaussian elimination, not by a rational-point library.

Every model has #C(F3)=4, #C(F9)=20. There are 18 rational effective degree-two divisors, 14 outside the pencil. Exactly 24 candidate f1 models have two noncanonical divisors with rank 10 (possible order-seven classes); the other 24 have rank 11 for every tested divisor. **Those latter 24 are exactly the full biquadratic-cover survivors from §2.** This is the decisive additional input of Y2's zeta function, not a cutoff search.

Thus the actual reduction of Y1 at 3 admits no noncanonical effective degree-two trace divisor with 7(E−H)=0. A nonzero rational order-seven class in J_Y1(Q) injects under reduction at p=3 (prime to 3); the reduction of a rational effective degree-two trace divisor is again effective and cannot become canonical because its class is nonzero. Contradiction.

Every actual quadratic point on Y1 therefore lies in its hyperelliptic pencil, so its star image is rational. This property pulls back to X143. The calculation addresses all quadratic points, not just a large sample.

## 4. D122 — coupled 3- and 31-torsion finite-cover sieve

Here the full-star curve is rational over the residue field at 3 and the three index-two quotients are Y1=X122/<w61> (genus 2, sign −,+), Y2=X122/<w2> (genus 3, sign +,−), and Y3=X122/<w122> (genus 1). The exact JL output in jl122.gp/log gives rank-zero for both Y1 and Y2, rational torsion upper bounds 3 and 31 respectively, and the good p=3 polynomials
```
P1=X⁴−X³+3X²−3X+9,
P2=X⁶+X⁵+4X⁴+8X³+12X²+9X+27,
P3=X²+2X+3.
```
For a genuinely nonstar quadratic point on X122, both trace divisors downstairs on Y1 and Y2 must be noncanonical. Thus they give nonzero torsion classes of exact orders 3 and 31 respectively.

Ogg counts and the same Shimura reciprocity input give branch blocks for the three nontrivial involutions: w2 contributes one rational branch point (CM discriminant −8; −4 has no optimally embedded points); w122 contributes five-cycle (disc −488, cyclic class group10 modulo the order-two action of the ramified prime, p3 split and its class has order5); w61 contributes one singleton and one two-cycle (disc −244, class group C6 modulo the ramified ideal order2). For the last block p3 is inert, so Frobenius acts by inversion followed by a translation on the cyclic three-element class-group quotient, giving one fixed point and one two-cycle. The sets are disjoint by tame AL actions in good reduction.

Normalize the rational w2 branch point to infinity and rational w61 branch point to 0. Then over F3, f1=± irreducible quintic, f3=±x times monic irreducible quadratic, and f2=f1*f3. Exact P1 retains 12 f1 and P3 retains 2 f3; exact P2 selects only two tuples, printed in d122.log. This uses all normalized models, since the two marked rational branch points allow the required coordinate choice over F3, and both scalar twists have been included.

An independent finite-field jet computation (jet122.py/log) tests all 17 noncanonical effective rational degree-two divisors on each of the two Y2 models (#C(F3)=5, #C(F9)=17, 21 effective rational degree-two divisors). In genus 3, H⁰(31H) has 60 columns {1,x,..,x³¹, y,xy,..,x²⁷y}; impose order31 at each point, or62 at a doubled point. At ramified finite points (y=0), use y as local parameter and solve f(x(t))=t² by its unit derivative. At nonbranch points use x−x0 with the square-root recursion; at infinity scale by u^31 and use the even sextic/octic infinity chart as appropriate (here degree8). The only six possible order-31 divisors per model have rank59:
- (0,0)+(r,±1) for r=1 in model 1 or r=2 in model 2;
- twice (r,±1);
- twice either rational infinity point.
All other noncanonical divisors have full rank60. No nonrational residue pair survives.

We exclude these via Y1. Both normalized models have f1(0)=2 and f1(r)=1. In the first type the two distinct rational residue points in Y2 cannot be the reductions of conjugates at an inert or ramified prime of the quadratic field; inertia or Frobenius would send either rational residue point to itself. Thus the quadratic field must split 3, and the full X122 point reducing to base 0 would have rational reduction on Y1, impossible since f1(0)=2 is nonsquare in F3. In the double-infinity type, both points lift to the single ramification point at infinity on Y1, hence its reduced trace is the hyperelliptic fiber. In the doubled r type, opposite signs of Y1's y-values also give H; same signs give a double at (r,±1), for which the independent genus-two H⁰(3H) jet computation yields rank5 (no order-three trace class). In either case the hypothesized nonzero global 3-torsion class cannot occur. Reduction of rational torsion, including 3-primary, is injective for an abelian variety with good reduction over Q3: its kernel lies in the formal group on 3Z3, where [3] raises the minimal valuation by precisely one (its linear term is 3x, terms of degrees 2 through p−1 divisible by p, and higher terms have higher valuation), hence is torsion-free. Prime-to-3 injection is standard. This justifies excluding all classes that reduce to H even at the prime equal to one torsion order.

Thus a nonstar quadratic point would force incompatible residue classes on the two quotients; none exists. No explicit characteristic-zero model required. The coupled method is strictly stronger than testing only one quotient.

## 5. D1794 and D1914

The same equation-free JL/CM-block method of v198 gives D1794 at sign (−,+,−,−), sorted primes (2,3,13,23), with genus3, exact rank zero and rational torsion upper bound4. The Ogg branch blocks are (6,1),(13,1),(598,2),(1794,4) so rational 2-torsion rank2 saturates this upper bound. Independent d1794.gp/log.

D1914 at sign (−,+,+,+), sorted primes (2,3,11,29), genus5, exact rank zero and rational torsion upper bound4, satisfies the v200 small-torsion lemma (n≤4≤5), and also the Ogg block lower bound rank2. Independent d1914.gp/log. Both exclude all non-CM quadratic points with nonrational star. 

## Reproduction and status

The root independently replayed the class-group and JL computations (jl143.gp/log), all finite models (d143.gp/log) and a separate native Python implementation of the F9 jet-rank computation (jet143.py/log), checking all 48 models and the exact survivor indices. This is an equation-free finite-place method exploiting all three quotient L-polynomials to exclude spurious reduction models. For D122 the independent root replay checks both model tuples, all 34 noncanonical divisor candidates in Y2, and the conflicting Y1 reductions. For D1794 and D1914 the exact sign computations are attached. These proofs are project-level deductions; no worldwide first-discovery claim. They exclude four additional full QM discriminants by v195, not a general reverse occurrence theorem.
