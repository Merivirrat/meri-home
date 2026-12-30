# v222 — explicit genus-two realization of 51 genuine paramodular spin motives

This gives smooth projective genus-two curves over Q (specified by affine hyperelliptic equations with smooth completion) whose Jacobians are Q-isogenous to 51 of the 166 pairwise nonisogenous abelian surfaces of v220. There are 36 direct 2-gluings and another 15 after a single K-defined degree-two isogeny; D=-31 contributes 33 and D=-59 contributes 18. The underlying Bianchi representations were strictly matched globally in v217 and v219. The class of these spin motives is therefore realized on the H¹ of an actual curve over Q. This does not prove the general occurrence conjecture, and does not claim priority: 2-gluing over K is classical; we use an explicit descent specialization and a certified batch of examples.

## A constructive descent lemma

Let K/Q be imaginary quadratic, c complex conjugation. Let E/K have E and E^c geometrically nonisogenous (in particular not geometrically isomorphic). Write E: y²=F(x), F monic separable cubic. If the field N=K(E[2]) is stable under c, there is a c-compatible G_K-equivariant matching of the three roots of F and F^c. Indeed, view c as an actual order-two automorphism of the algebraic closure, and let H be the image of G_K acting on the three roots (one of the groups 1,C2,C3,S3). Since N is stable under c, c induces an automorphism of H of order dividing two; it is implemented by an element A of S3 with A²=1. For 1 or C2 take A=1, for C3 take 1 or a reflection, and for S3 use that all automorphisms are inner and its center is trivial. Composing the actual conjugation matching with A gives a G_K-equivariant matching whose conjugate is its inverse. Conversely, an equivariant matching identifies the kernels of the two residual permutation representations, so N is c-stable.

Every matching of three distinct roots induces a unique projective linear fractional transformation M. G_K-equivariance gives M in PGL2(K); conjugate-inverse gives M^c M=1. The matching cannot be affine, since that would yield a geometric isomorphism of the elliptic curves. Normalize its lower-left coefficient to one and write M(t)=u+k/(t+s). The conjugate-inverse identity gives s^c=-u and k^c=k. Put F1(t)=F(t-s) and d=F1(0). The shifted corresponding roots satisfy t t^c=k in the sense of the chosen matching; hence

F1^c(T) = T³ F1(k/T)/d,    d d^c=k³.

All shifted roots and k are nonzero; k is rational positive since K is imaginary. Write F1(T)=sum f_i T^i.

Consider C0/K: Y²=F1(d^c X²). It is a smooth genus-two curve, with degree-two maps
pi1=(d^c X²,Y) to E_F1,
pi2=(k/(d^c X²),Y/(d^c X³)) to E_F1^c.
The displayed reciprocal identity makes these maps exact. The map to its conjugate
sigma(X,Y)=(1/(kX),Y/(d^c X³))
satisfies sigma^c sigma=1 and pi1^c sigma=pi2. Set w=(d/k)X and theta=sqrt(-|D_K|). Then w transforms to 1/w, Y transforms to (d/d^c)^2 Y/w³. The quantities
z=theta(w-1)/(w+1),  V=d² Y/(w+1)^3
are invariant. Consequently the descended model C/Q has explicit rational sextic

V² = d^4/(2 theta)^6 sum_{i=0}^3 f_i gamma^i (theta+z)^{2i} (theta-z)^{6-2i},
gamma = d^c k²/d².

Over K these changes are invertible birational maps. The sextic has squarefree projective branch divisor, and no conic/Torelli descent condition is needed. The two elliptic maps are exchanged by conjugation, so the product of their pushforwards descends to a Q-homomorphism J(C) -> Res E. The pullbacks of regular one-forms are nonzero multiples of X dX/Y and dX/Y, linearly independent. Thus this homomorphism is an isogeny. In fact the degree is four: composing with the dual pullback map, diagonal entries are [2] and cross entries vanish since the elliptic curves are geometrically nonisogenous. The product degree is 16 and the two maps have the same degree by duality with the canonical principal polarizations.

This is an explicit sufficient criterion for a degree-four genus-two realization of Res E. Failure for a chosen model means no c-compatible 2-torsion matching for that model, not that its Q-isogeny class has no Jacobian.

## Exact construction and verification

- glue.gp independently replays the full 166-model test. For an irreducible cubic it searches all roots of F^c in one cubic root field of F, producing precisely the equivariant matches; in factorization type (1,2) it pairs the rational roots and searches both quadratic conjugate possibilities; for (1,1,1) it tests all six permutations. The matrices are extracted by exact linear algebra on rational coordinates. The script verifies the homogeneous cubic transform, conjugate reciprocity, norm identity, rationality and nonzero discriminant, then minimizes/reduces the rational curve over Q. All 36 direct successes reproduce the listed compact equations.
- neighbors.gp tests every distinct-j 2-power isogenous representative returned by PARI's exact isogeny algorithm on the remaining 130. The 15 additional successes are all degree 2; each is independently checked by shifting an actual K-rational 2-torsion root, applying the standard quotient formula y²=x(x²+A x+B) -> y²=x(x²-2A x+A²-4B), depressing the cubic, and exhibiting a square scaling to the PARI representative. The resulting Res surfaces are Q-isogenous to those originally established, so their Jacobians realize the same spin representations.
- genus2.tsv: 51 equations y²+Q(x)y=P(x), coefficient vectors in descending powers, one per distinct isogeny class. exact-model-check.py checks both exact replay logs against the final models, all 51 match. glue.log and neighbors.log contain exact coefficients including M, k, d and the 2-isogeny witnesses.
- Independent direct C++ point counting in F_p and F_{p²}, not PARI's hyperelliptic charpoly routine, matches all 2,141 full good quartic Euler factors through p=199 (970 split, 1,171 inert). Of these 1,153 (970 split, 183 inert) are also direct matches against the pinned Bianchi source trace-derived spin polynomials of v220, without computing E at those primes. Counts skip p=2, ramified p and singular reductions of the chosen curve equation. The global proof is the explicit isogeny above, not these finite checks.
- 115 classes remain without a direct 2-gluing or one of the tested 2-power isogenous representatives. This does not exclude other gluing degrees or principal polarizations.

For reproduction (PARI/GP 2.17, Python/SymPy, C++17), run gp -q glue.gp > glue.log; gp -q neighbors.gp > neighbors.log; python exact-model-check.py. Then python make-e-gp.py; gp -q euler.gp > euler.log; python prepare-extended.py; g++ -O3 count.cpp -o count; ./count < count-extended-input.txt > count-extended.log. For the pinned-trace-only comparison: python prepare.py; ./count < count-input.txt > count.log.

## Prior literature

- E. Howe, F. Leprévost, B. Poonen, *Large torsion subgroups of split Jacobians of curves of genus two or three*, §3 (classical explicit 2-gluing), https://arxiv.org/abs/math/9809210.
- T. Berger, L. Dembélé, A. Pacetti, M. H. Şengün, *Theta lifts of Bianchi modular forms and applications to paramodularity*, Theorem 4.1, https://arxiv.org/abs/1404.5142. This supplies the theta-lift link, not the general geometric occurrence theorem.
- See also Bröker–Howe–Lauter–Stevenhagen explicit gluing literature for higher degrees. The numerical models, exact specialization and descent certificates here should be treated as research output pending independent external priority review, not as a general first theorem about 2-gluing.
