# v224 — sharp minimum-curve-genus hierarchy for genuine Weil restrictions

## Results

Let K be imaginary quadratic and E/K be an elliptic curve geometrically nonisogenous to E^c. Let B=Res_K/Q E. Define the minimum curve genus mu(B) to be the minimum genus of a smooth geometrically connected projective curve C/Q such that B is a Q-isogeny factor of J(C). This is weaker than requiring the entire Jacobian to be isogenous to B except in genus two.

**Theorem:** mu(B) belongs to {2,3,4}. Every one of the three values occurs infinitely often over every imaginary quadratic K, among genuine elliptic curves whose modularity is proven unconditionally and whose spin systems arise from rational weight-two paramodular theta lifts. The genus-two criterion is v223. The following genus-three obstruction and explicit genus-four construction establish the sharp hierarchy.

**Catalogue:** Among the 166 distinct B classes of v220, the exact minimum genera are 51 at genus 2, 57 at genus 3, 55 at genus 4; three remain unresolved between 3 and 4. We construct explicit Q-curve models for all 115 classes not realizable as genus-two Jacobians, including genus-three curves for 57 and genus-four curves for 58. These models have the Bianchi spin motive as a Jacobian factor by an exact algebraic isogeny, not only numerical agreement. The other component is explicit as a genus-one or genus-two hyperelliptic quotient.

No worldwide priority claim: the multiple-cover Jacobian decomposition and modularity inputs are classical. The specific obstruction, sharp simultaneous infinite-family construction, and finite catalogue are project results pending external review. This is related to geometric occurrence but does not prove the general reverse Eichler–Shimura conjecture.

## 1. Universal upper bound (explicit V4 fiber product)

Write E over K as y²=f(x), f monic separable cubic. Let theta=sqrt(-|D_K|). By translating x by a suitable integral multiple of theta, arrange that f and f^c have disjoint finite roots: a common root imposes one of finitely many root-difference equalities, so the shift search terminates. They share the branch point at infinity. Consider the normalization of the fiber product over K:

y1²=f(x), y2²=f^c(x).

It is geometrically connected: the two quadratic function-field extensions are distinct and have disjoint finite branches. The V4 cover of the projective line has 7 branch points, inertia order 2 at each, so Riemann–Hurwitz gives 2g-2=-8+14=6 and g=4. (At the common infinity, the diagonal involution is inertia.) Write f=R(x)+theta S(x), R,S rational polynomials. Under conjugation the equations exchange, and invariant U=(y1+y2)/2, V=(y1-y2)/(2theta) satisfy the explicit Q-affine equations

U²-|D_K| V²=R(x),  2UV=S(x).

Their smooth projective normalization is a curve C/Q, genus 4. The third V4 quotient is T/Q: z²=f f^c=R²+|D_K| S², squarefree sextic, genus 2. The three nontrivial characters of V4 give the pullback decompositions of regular differential forms, of dimensions 1,1,2. The maps to E,E^c are exchanged by conjugation and the map to T is defined over Q. Consequently J(C) is Q-isogenous to Res E x J(T). This is an algebraic proof of the factor realization.

If E has a K-rational 2-torsion point, write f=x(x²+A x+B0). When the two quadratic factors f/x and f^c/x have disjoint roots, there are two common branch points, 0 and infinity, hence 6 branch points and g=3. The third quotient is T: z²=(f/x)(f^c/x), monic squarefree quartic, genus 1 (rational infinity). The same character/decomposition proof gives J(C) ~ Res E x T over Q. In particular if each of E and E^c has exactly one rational 2-torsion point, the two quadratic polynomials are irreducible over K; sharing one root implies equality and hence E geometrically isomorphic to E^c, a contradiction. Thus this genus-three construction applies to such a curve.

## 2. Genus-three trace obstruction (does not assume absolute irreducibility mod l)

Suppose J of a smooth genus-three curve over Q has B as a Q-isogeny factor. By Poincaré reducibility over Q, J is Q-isogenous to B x F for an elliptic curve F/Q. Over K there are three unique geometric elliptic subvarieties E1,E2=E1^c,F1, pairwise geometrically nonisogenous (F1 is K-isogenous to F_K; if it were geometrically isogenous to E1, conjugation would also make it isogenous to E2). Let f:E1 x E2 x F1 -> J_K be addition of these embedded subvarieties.

For the canonical principal polarization lambda on J, f^*lambda is diagonal with positive integer multiples n,n,m of the canonical elliptic polarizations; off-diagonal Hom vanish, conjugation makes the first two equal. Its kernel H is maximal isotropic in E1[n] x E2[n] x F1[m] for the product Weil pairings, so H^perp=H. Each H intersection with a coordinate factor is trivial because the individual maps to J are embeddings. The projection H -> E1[n] is surjective: the annihilator of its image is precisely H intersect E1[n], zero, by self-orthogonality. Projection H -> E2[n] x F1[m] is injective, as its kernel is precisely that same intersection.

Suppose l divides n, and take l-primary components. There is a quotient of H_l equal to E1[l^a] and an embedding of H_l into E2[l^a] x F1[l^b], a=v_l(n), b=v_l(m). As finite G_K-modules, some simple constituent of E1[l] therefore appears in E2[l] or F1[l]. (Multiplication by l filters the prime-power torsion with successive factors equal to the prime torsion; Jordan–Hölder applies.) All of these are two-dimensional mod-l representations with the same cyclotomic determinant. Sharing a simple constituent implies their semisimplifications are isomorphic: a dimension-two common constituent is the whole representation, and if the constituent is dimension one, the other character is fixed by the determinant. This reasoning works equally well in the reducible case.

Consequently E1[l]^ss agrees with E2[l]^ss, or with F1[l]^ss, and in the latter case conjugation also gives E2[l]^ss ≅ F1[l]^ss because F is defined over Q. Thus, in either case, the two conjugate semisimplified residual representations are isomorphic. For every split good rational p != l, the trace difference a_v(E)-a_cv(E) is divisible by l. All of these properties are invariant under K-isogeny at the semisimplified level (stable-lattice Jordan–Hölder).

If there is no such prime l, then n=1. In that case H lies entirely inside F1[m] and has trivial intersection with it, so H=0 and m=1. Then J geometrically has the decomposable product principal polarization, impossible for the Jacobian of a smooth geometrically connected genus-three curve.

This proves: if the finite trace sieve of v223 has empty candidate-prime set (now including 2), then B is not even a factor of a Q-genus-three Jacobian. Combined with the upper bound, mu(B)=4. In particular, two split-good trace differences equal to 1 exclude all possible l, including a probe equal to l by using the other probe. No large image assumption is needed.

## 3. Exact finite catalogue and constructive output

The 51 positive genus-two cases of v223 have mu=2. Among the other 115, the 57 whose 2-isogeny graph has more than one vertex have rational 2-torsion and exactly one rational root (all direct full-2 cases glue). Hence the explicit genus-three construction and v223 exclusion prove mu=3 for them.

The other 58 have no rational 2-torsion. The exact pinned-source trace sieve (including l=2 and excluding p=l appropriately) has no candidate prime for 55, so the genus-three obstruction proves mu=4. The three unresolved labels, 31 5050.10-c, 31 5058.1-a, 59 1044.1-a, have surviving l=3. We do not claim a complete exclusion or construction at genus three for them.

classification.tsv contains the result for each pair, and classify.py recomputes it from the independently verified earlier data. fiber.gp gives the exact affine model of C/Q and third quotient for each of 115 classes. The coefficient arrays in fiber-models.tsv are descending powers for R,S and h=R²+|D|S² (divide by x² for genus three). Thus the two equations above reconstruct the first curve and z²=h gives its complement. Each h is monic squarefree with degree 2g-2, and the genus-three h has nonzero constant term. fiber.log includes completed-square root translations and shift witnesses.

The independent finite-field test check-fiber.py evaluates the actual fiber-product counts and quotient counts over F_p and F_{p²}, and compares with the v220 spin source polynomials. 639 good label/prime pairs (315 genus-three and 324 genus-four) pass both point-count identities; every one of the 115 labels is covered. Independent point counting uses quadratic characters including the norm character in the inert case, replaces the shared affine node at 0 by the actual normalized count 1+chi(h(0)), and counts two rational points at infinity. This is a supplementary test of explicit equations; the global Jacobian factor identity is the V4 algebraic proof.

## 4. Infinitely many each of mu=2,3,4, with modularity over every K

**mu=4.** The v223 families impose split-good trace differences 1 at two distinct rational primes and prove modularity by the mod-5 condition of Caraiani–Newton. The stronger genus-three obstruction above applies to every member. Hence all have mu=4. This strengthens the earlier assertion that they merely lacked a genus-two Jacobian.

**mu=3.** Choose distinct split rational primes p=6 mod25 and q=1 mod5, both >5, and a further split prime t=1 mod4, t>5. Existence follows by Chebotarev and compatibility of the congruences with K (K intersects Q(zeta25) trivially; splitting and t=1 mod4 can both be required). Over p prescribe traces 2 and 0 at its two primes, over q prescribe 4 and 2. All these finite curves exist by Waterhouse and each has even group order, hence rational 2-torsion. Write them as y²=x(x²+A x+B0). Over the two primes of t prescribe A=0 and choose B0 nonsquare at one, square at the other, both nonzero. These are nonsingular local models; t=1 mod4 ensures delta=A²-4B0 has the same respective nonsquare/square signs.

Use CRT on A,B0, hold B0 nonzero fixed and vary A by multiples of pqt. Globally B0 and delta are nonsquare, and neither quadratic squareclass is c-invariant (opposite signs at the primes of t). Every E has exactly one rational 2-torsion point. Its standard rational 2-isogeny quotient E': y²=x(x²-2Ax+delta) also has exactly one, since its quadratic discriminant is 16B0. Each vertex has exactly one rational order-two subgroup, so the entire 2-primary isogeny graph consists of these dual vertices (any higher 2-power isogeny factors into a path through them). Their torsion fields K(sqrt(delta)) and K(sqrt(B0)) are both nonstable under c. Differences 2 at both p and q exclude every odd gluing prime by v223. Thus no genus-two Jacobian exists; the explicit rational-2 genus-three fiber product proves mu=3.

Modularity is unconditional: at p trace 2 gives a nontrivial mod-5 unipotent since p-1 has valuation one at 5; at q trace 4 has mod-5 characteristic discriminant 4²-4=12=2 mod5 nonsquare, and both Frobs lie in G_{K(zeta5)}. As in v223 the restricted mod-5 representation is absolutely irreducible, hence Caraiani–Newton Corollary 6.1.1(2). Trace 2 versus 0 at p distinguishes ordinary from supersingular conjugate reductions, excluding CM and geometric conjugate isogenies.

**mu=2.** Choose large distinct split rational primes p=81 mod100, q=121 mod180. These congruences are compatible with K: quadratic characters of Q(zeta100) have conductors supported in 4,5 and p=1 mod20; those of Q(zeta180) are supported in 4,3,5 with q=1 mod60. Thus the specified cyclotomic elements act trivially on any possible quadratic intersection K. At p prescribe trace 2 on both primes; at q prescribe traces 2 and 6. All are ordinary, with even traces and group orders divisible by 4. Such ordinary isogeny classes contain curves with full rational 2-torsion: (pi-1)/2 is an algebraic integer, and by Waterhouse's Theorem 4.2 an ordinary finite-field isogeny class admits an endomorphism order containing this algebraic integer (one may choose the order generated by it, which contains pi). Then pi-1 is divisible by 2 as an endomorphism, so all E[2] are rational. Write the finite-field equations as y²=x(x-u)(x-v), and lift u,v by CRT, varying u with v nonzero fixed. Full rational 2-torsion gives the genus-two condition of v222/223 and hence mu=2.

The two ordinary Frobenius fields at q are Q(sqrt(1-q)) and Q(sqrt(9-q)); their 3-adic squareclass valuations differ because q=4 mod9. Thus E and E^c are geometrically nonisogenous and E has no CM. At p trace2 gives nontrivial mod5 unipotent as before; at q trace6 equals1 mod5 and gives nonsplit characteristic polynomial, so modularity follows from the same CN criterion. The CRT family contains infinitely many distinct j, because j as a function of the varying root u is nonconstant. Likewise j is nonconstant in the mu=3 family as A varies. Faltings finiteness of a K-isogeny class then proves infinitude of Q-isogeny classes of their Weil restrictions.

families.py constructs and counts explicit CRT choices for D=31,59,23,7, with coefficient families in families.log. These are proof certificates for the small finite-field inputs, not a numerical assumption about the infinite family. Modularity and paramodularity use the primary theorems stated in v223; the same normalized finite/local elliptic Frobenius weights supply the BDPS tempered hypothesis.

## References

- D. Mumford and standard Poincaré reducibility/dual-isogeny theory; V4 Jacobian decomposition is also a standard special case of group-action idempotent relations (Kani–Rosen).
- E. Howe, F. Leprévost, B. Poonen, explicit split Jacobian gluing, https://arxiv.org/abs/math/9809210.
- W. Waterhouse, *Abelian varieties over finite fields*, Thms 4.1 and 4.2, https://www.numdam.org/article/ASENS_1969_4_2_4_521_0.pdf.
- A. Caraiani, J. Newton, *On the modularity of elliptic curves over imaginary quadratic fields*, Corollary 6.1.1(2) and Lemma 6.1.3, https://arxiv.org/abs/2301.10509.
- T. Berger, L. Dembélé, A. Pacetti, M. H. Şengün, Theorem 4.1, https://arxiv.org/abs/1404.5142.
