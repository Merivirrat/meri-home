# v223 — exact Jacobian-in-isogeny-class criterion, 51/166 classification, and infinite non-Jacobian paramodular families

## Statements and scope

Let K be an imaginary quadratic field, c an order-two complex conjugation in G_Q, and E/K an elliptic curve with E and E^c not geometrically isogenous. In particular E is non-CM. Let B=Res_K/Q E.

**Theorem (finite criterion).** The Q-isogeny class of B contains the Jacobian of a smooth projective genus-two curve over Q if and only if there exists a prime l and an elliptic curve E' in the K-defined l-primary isogeny neighborhood of E satisfying the following field condition:

- l=2: K(E'[2]) is Galois over Q.
- l odd: K(E'[l]) is Galois over Q and c is central in its Galois group over Q.

Only finitely many primes l need to be considered; the condition is decidable by exact operations on finite fields, number fields and elliptic isogenies. This criterion is in the particular imaginary quadratic, geometrically nonisogenous-conjugate setting. It is not a general solution to the problem of genus-two Jacobians in all abelian surface isogeny classes.

**Catalogue corollary (exact).** Among the 166 pairwise distinct Q-isogeny classes in v220, exactly 51 contain such a Jacobian (the explicit curves in v222); the other 115 do not. This excludes *every* Q-isogenous Jacobian, not just the direct 2-gluing procedure.

**Infinite family corollary (unconditional).** For every imaginary quadratic field K there are infinitely many pairwise nonisogenous genuine modular elliptic curves over K, up to identifying conjugate pairs, whose Weil-restriction Q-isogeny classes have no genus-two Jacobian. Their weight-two paramodular theta lifts produce infinitely many genuine rational spin-motive classes with abelian-surface realizations but no genus-two Jacobian realization over Q. The modularity is proved via the mod-5 criterion of Caraiani–Newton, not assumed. Below are explicit arithmetic-progression families for four K.

This work uses classical gluing, descent, Tate modules and existing modularity theorems. The exact criterion/application and catalogue are project results; we have not established worldwide novelty or obtained external peer review. It is not a proof of generalized Eichler–Shimura. In particular, the non-Jacobian conclusion does not contradict the paramodular conjecture, which asks for an abelian surface and not necessarily a Jacobian.

## 1. Necessity: arbitrary principal polarization and arbitrary gluing degree

Suppose a principally polarized surface (A,lambda)/Q is Q-isogenous to B. Over K there are two unique elliptic subvarieties E1 and E2=E1^c (up to their inclusions), respectively K-isogenous to E and E^c. Indeed the geometric simple factors of B_K are nonisogenous and hence are the only possible elliptic subvarieties; they descend to K by the given isogeny. Complex conjugation swaps them. Let f:E1 x E2 -> A_K be addition. Because Hom(E1,E2)=0, f^*lambda is the product of integer multiples of the canonical principal polarizations, say n1,n2; conjugation gives n1=n2=n. The map f has degree n² by taking degrees of polarizations. Its kernel Gamma is a maximal isotropic subgroup of E1[n] x E2[n]. Since both inclusions into A are embeddings, the projections of Gamma to each factor are injective. Its size n² thus makes it the graph of a group-scheme isomorphism alpha:E1[n]->E2[n], an anti-isometry for the Weil pairing, with alpha^c alpha=1 by descent of the kernel. If n=1 the polarization is geometrically a product, so A cannot be a smooth genus-two Jacobian.

For any prime l dividing n, restriction gives a conjugate-compatible anti-isometry on l-torsion. To see the anti-isometry even when l² divides n, take symplectic bases at level n relative to the same primitive root of unity. The matrix of alpha has determinant -1 mod n; multiply bases by n/l to get the compatible level-l bases, and reduce its matrix modulo l. Do NOT directly restrict the potentially degenerate pairing at level n.

At l=2, the equivariant isomorphism identifies the kernels of the two residual Galois representations. Thus the 2-torsion field is stable under c, hence Galois over Q.

At odd l, let c_E:E1[l]->E2[l] be the actual complex-conjugation map (on geometric points), with conjugate inverse c_E^{-1}. It is anti-symplectic, since it inverts roots of unity. Write alpha_l=c_E A0. The endomorphism A0 of E1[l] has determinant +1, and alpha_l^c alpha_l=1 implies A0²=1. In SL2(F_l) for odd l, this forces A0=+I or -I. Therefore c_E itself is G_K-equivariant, which says r(cgc)=r(g) for all g in G_K. Its torsion field N=K(E1[l]) is Galois over Q and the element c in Gal(N/Q) is central. Equivalently, N has a totally real subfield of index two. In particular any intermediate field L containing K is c-stable and has a subfield of degree [L:Q]/2; this follows from centrality of c in the Galois group (not just from normality of N).

Any K-isogeny from E to E1 factors via its G_K-stable l-primary kernel followed by a prime-to-l isogeny. The latter induces a conjugation-compatible isomorphism of the l-torsion representations, including on the corresponding conjugate curve. Thus one of the l-primary neighbors E' already has the necessary field property.

## 2. Sufficiency

For l=2, stability of the 2-torsion splitting field gives the c-compatible matching and explicit degree-four Jacobian construction in v222.

For odd l, centrality of actual c means c_E is G_K-equivariant and c_E^c c_E=1. Its graph in (Res E')_K[l] is maximal isotropic for the l-Weil pairing on the product, and is G_Q-stable. Quotient by this graph over Q to obtain a principally polarized surface, with pullback polarization l times the product polarization. The quotient restricts injectively to each elliptic factor; induced polarization has degree l on each embedded elliptic curve. Since the geometric factors are nonisogenous and unique, this polarization cannot be a product principal polarization (which would restrict with degree one on each factor). Hence it is geometrically indecomposable. By the standard genus-two principally polarized surface trichotomy / Torelli descent (González–Guàrdia–Rotger, Theorem 3.1) it is isomorphic, as a principally polarized surface over Q, to the Jacobian of a smooth genus-two curve over Q. This is why the field conditions are sufficient, not merely obstructions.

## 3. Finite algorithm

If a gluing prime l is possible then r_E mod l and its conjugate are isomorphic. Therefore at any good split rational p not equal to l,
l divides a_v(E)-a_cv(E).
The latter differences are unchanged throughout the K-isogeny class. Since E and E^c are nonisogenous over K, the Tate isogeny theorem and Chebotarev imply differences are nonzero at infinitely many degree-one primes: degree-two primes have density zero among primes of K. Find two distinct split rational primes with nonzero differences by a terminating search. The candidate l lie in a finite union of prime factors of the differences and the exceptional rational primes p themselves (exclude a probe with p=l, but test it against the others). Additional probes can shrink the list.

For each candidate l, enumerate all rational cyclic order-l subgroups of every reached curve using division polynomials / exact finite field extensions and apply Vélu quotients. A finite graph is obtained because a K-isogeny class is finite up to K-isomorphism (Faltings). In this non-CM setting equal j among K-isogenous curves implies K-isomorphism: any nontrivial twist acts on the rank-one geometric Hom group by a nontrivial sign, eliminating K-isogenies. Thus dedup by exact j is legitimate. Check each l-torsion splitting field and, for odd l, c centrality in its absolute Galois group. These are finite algebraic computations. Positive cases give a quotient ppav and an algorithmic Jacobian criterion; v222 gives explicit equations for its l=2 subclass. No height heuristic or numerical analytic rank assumption is needed.

## 4. Exact catalogue proof

The 166 nonisogenous-conjugate hypotheses are independently established by good split-prime reduction witnesses in nonqcurve.log: one ordinary versus supersingular reduction, or two ordinary reductions with distinct rational Frobenius endomorphism fields. Such reductions cannot be geometrically isogenous. This also excludes CM. Source model comparisons are in v217/v219/v220.

The 51 positives have explicit models in v222. For the remaining 115:

- BFS2 over rational 2-isogenies starts from all 130 direct failures of v222. Complete graph class-size histogram is {1:58,2:63,4:7,6:2}. Exactly the same 15 further classes admit a matching; all 115 remaining fail at every vertex. Every rational 2-root gives the explicit standard quotient, and BFS exhausts graphs, independently of PARI's isogeny-matrix output. The geometric non-CM hypothesis justifies j-deduplication.
- The trace-sieve uses the pinned 100 signed source values and every fully available good split rational prime. The gcd of the nonzero differences has histogram 1:55,2:51,3:3,4:6. Testing all potential l, explicitly dropping the probe with p=l, leaves only l=3 for D31 5050.10-c, D31 5058.1-a and D59 1044.1-a.
- Each of those has exactly two 3-primary isogeny vertices. BFS3 uses the short cubic y²=x³+Ax+B and exact rational roots r of x^4+2Ax²+4Bx-A²/3 (the x-coordinate of a cyclic order-three subgroup); the resulting Vélu quotient is y²=x³+(-9A-30r²)x+(-27B-42Ar-70r³). Each graph terminates after two vertices. At every vertex that quartic has a unique rational root and irreducible cubic; a root of the cubic gives a degree-six field over Q containing K inside K(E'[3]). The six reduced absolute defining polynomials in bfs3.log have no cubic subfield, by exact nfsubfields; independent-field-check.gp also enumerates their full subfield lattice. This contradicts central c. Hence none of the remaining candidates can glue at 3.

These are exhaustive tests, not limited to small gluing degrees: any composite n would produce a prime l|n in the criterion. Exactly 51/166 classes contain a smooth Q-Jacobian.

## 5. Infinite genuine modular families over every K

Fix any imaginary quadratic K. Its intersection with Q(zeta_25) is Q because the unique quadratic subfield of Q(zeta_25) is real. Choose distinct split rational primes p,q>5 with p=6 mod25 and q=1 mod5, by Chebotarev. At the two primes over p prescribe elliptic good reductions with traces 2 and 1; over q prescribe traces 1 and 0. Such finite-field curves exist by Waterhouse's trace classification (ordinary traces 1,2 and supersingular trace 0 for prime fields). Select short Weierstrass equations over the finite fields, then use CRT in O_K for coefficients A,B of y²=x³+Ax+B. Vary either coefficient by multiples of pq, keeping the other nonzero and varying j nontrivially. This produces infinitely many distinct j; all are nonsingular because the prescribed reductions are good. Ordinary vs supersingular at q excludes geometric isogeny to the conjugate, and hence CM. The two split-prime trace differences are both 1, so every possible prime l is excluded (even l=p or q by the other probe). No Q-isogenous genus-two Jacobian exists.

For modularity, use the trace-2 place at p and trace-1 place at q, both Frobenius elements in G_{K(zeta_5)}. At p the mod-5 characteristic polynomial is (X-1)^2, and #E(F_p)=p-1 has 5-adic valuation one, so Frobenius is not the identity (otherwise all 25 geometric 5-torsion points would be rational); it is a nontrivial unipotent with unique invariant line over F5. At q the polynomial is X²-X+1 with nonsquare discriminant 2 mod5; this Frobenius preserves no F5-line. Since any common invariant line over the algebraic closure would have to be the first element's unique F5-line, the restriction to G_{K(zeta_5)} is absolutely irreducible. Caraiani–Newton Corollary 6.1.1(2) proves modularity for all these E over any imaginary quadratic K. Lemma 6.1.3 gives central character and local-global compatibility; elliptic Frobenius weights give the required tempered normalized local representations for the BDPS theta lift.

Faltings ensures infinitely many K-isogeny classes since there are infinitely many j; restriction to K shows at most two conjugate K-classes can map to a given Q-isogeny class. Hence infinitely many genuine rational paramodular weight-two spin systems have abelian-surface realization but no smooth Q-Jacobian. This strengthens the distinction between geometric occurrence as an abelian variety and occurrence as a Jacobian.

Explicit examples of entire families are in general-family.log:
- K=Q(sqrt(-31)), a²-a+8=0: A=787-2227a, B=293+120a+5371n; p=131,q=41.
- K=Q(sqrt(-59)), a²-a+15=0: A=3643-2937a, B=2857-2015a+7421n; p=181,q=41.
- K=Q(sqrt(-23)), a²-a+6=0: A=590+217a, B=298+151a+1271n; p=31,q=41.
- K=Q(sqrt(-7)), a²-a+2=0: A=1406-281a, B=1511+427a+3091n; p=281,q=11.
Here n ranges over Z. The finite-field point-count and CRT scripts independently construct the coefficient classes. A smaller Q(i) example (modularity already known for every elliptic curve over Q(i)): A=-1-7i, B=-7-2i+65n, traces (0,1) at both split primes 5,13; family-conductors.log records first 16 exact conductors and levels.

## References and priority

- E. Howe, F. Leprévost, B. Poonen, *Large torsion subgroups of split Jacobians of curves of genus two or three*, §3, https://arxiv.org/abs/math/9809210.
- R. Bröker, E. Howe, K. Lauter, P. Stevenhagen, *Genus-2 curves and Jacobians with a given number of points*, LMS J. Comput. Math. 17 (2014), §4, for the classical gluing description, https://doi.org/10.1112/S1461157014000461.
- J. González, J. Guàrdia, V. Rotger, *Abelian surfaces of GL2-type as Jacobians of curves*, Theorem 3.1, https://arxiv.org/abs/math/0409352 (standard descent trichotomy; their Q-curve setting has geometrically isogenous conjugates, unlike this note).
- A. Caraiani, J. Newton, *On the modularity of elliptic curves over imaginary quadratic fields*, Corollary 6.1.1(2), Lemma 6.1.3, https://arxiv.org/abs/2301.10509.
- T. Berger, L. Dembélé, A. Pacetti, M. H. Şengün, *Theta lifts of Bianchi modular forms and applications to paramodularity*, Theorem 4.1, https://arxiv.org/abs/1404.5142.
- W. Waterhouse, *Abelian varieties over finite fields*, Ann. Sci. École Norm. Sup. (4) 2 (1969), 521–560, Theorem 4.1.
- G. Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*, Invent. Math. 73 (1983), 349–366.
