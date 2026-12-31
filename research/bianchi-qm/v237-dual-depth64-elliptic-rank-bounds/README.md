# v237 — Remaining dual Serre branch: 64-divisibility and two lower-dimensional Chabauty targets

v234 ruled out three of the four v230 rational-point alternatives. This note does **not** eliminate the fourth. It proves a genuinely stronger necessary divisibility bound for any finite rational point on that final genus-four curve, and constructs two auxiliary elliptic curves over a degree-nine field with rigorously computed ranks strictly below the field degree, a favorable elliptic-Chabauty condition.

## 1. A hypothetical point has an Abel–Jacobi class divisible by 64

See DUAL-NOTE.md for the proof and the exact finite-group calculation. Root independently recalculated the local degree-one parameter disk: the monic dual model has e=3 at both primes over 2 and root valuations 4,7; the nonzero global Selmer upper-bound class from v230 is locally trivial. The same Stoll formal disk method as v234 therefore yields ν₂([P−∞])=v₂(t) at x=t⁻², not emptiness. All 16 local halves are precise to 200 coefficients; an independent exact rational solution of each of the eight quarter systems has certified error of order at least 94 (maximum local ideal valuation 24). This rules out odd-order classes at any finite allowable parameter. Irreducibility excludes rational 2-torsion.

The finite-field 2-primary groups used in DUAL-NOTE.md were independently generated with Cantor arithmetic and additional checks that every reduced divisor satisfies A|(F−B²), and their orders verified by direct enumeration of all curve points over F_{p^j}, j=1,2,3,4 (independent-count.gp, count.log). Newton identities and the reciprocal functional equation give #J(F_11)=24192, #J(F_13)=26208, #J(F_19)=176256; the exact 2-primary orders are 128,32,128. For the hypothetical deepest primitive global division Y, the nonzero Selmer class z restricts to the local coset in those groups. The full coset multiplication/reduction comparisons at exponents d=1,...,8 reproduce:
- p=11: 11000111,
- p=13: 00111111,
- p=19: 01111111.

Together with the v230 exclusion at d=0, this forces d≥6. Since the whole rational Kummer image at 2 is zero, ν₂(P−∞)≥7, hence v₂(x)≤−14 in the dual monic normalized coordinate. This is a global 64-divisibility and local parameter restriction, not a bound on the absolute height or a proof of nonexistence. For sufficiently large d, a zero reduction at any fixed finite prime remains possible.

## 2. Exact elliptic-cover ranks over a degree-nine field

See elliptic-proof.md. Because a hypothetical Abel–Jacobi class is already globally 2-divisible, the element x−θ is a square in the degree-nine root algebra. Over that field the defining polynomial factors 1+4+4; taking norms of squares from the other root fields gives two monic quartic genus-one curves with rational-coordinate constraints. The quartic-to-Weierstrass formula and rational 2-isogeny models in the proof are exact.

Both j-invariants have degree nine and are nonintegral, so the elliptic curves are non-CM and cannot descend up to isomorphism to a proper subfield. The 2-isogeny descent algorithm uses actual local point witnesses, exact local Hilbert-pairing duality, local isogeny index formula and the certified class number one. It is an upper-bound computation, never a claim that the surviving Selmer spaces equal the Mordell–Weil quotient. The known second infinite point on each quartic is non-torsion (exact elliptic identification/ellorder), and the L-torsion groups are C₂. For the isogeny index formula the relative minimal-model differential factors are u_E'/u_E for the initial Vélu isogeny and 2u_E/u_E' for its dual; this explains the orientation of the two computed local image dimensions. The global support restriction includes all prime ideal factors of a,b, not just their rational norms.

Independent root replay with changed random seed 733 (instead of 235), sample cap 400 (instead of 300), all local-prime uniformizer valuations explicitly checked equal to 1, and class number certification produced exactly the same four Selmer upper-bound dimensions (4,2) and (7,1). Therefore 1≤rank E₁(L)≤4 and 1≤rank E₂(L)≤6. Both ranks are strictly smaller than [L:Q]=9, with room for elliptic-Chabauty methods. The dyadic restriction on the surviving bound spaces is not injective, and full generators/saturation or another exact Chabauty argument remain necessary; a rank bound alone is not such an argument.

This note excludes no further branch. It narrows and changes the arithmetic of the sole remaining problem, with independently reproduced exact local computations and two potentially effective elliptic Chabauty reductions. No claim of global priority.

Reproduce all drivers from the v230 directory containing data-dual.gp:
    gp -q ../v237-dual-depth64-elliptic-rank-bounds/independent-count.gp
    gp -q ../v237-dual-depth64-elliptic-rank-bounds/dual-root.gp
    gp -q ../v237-dual-depth64-elliptic-rank-bounds/ell-root.gp
The original independently developed drivers are also included. No raw upstream records are required.

References: Stoll, *Chabauty without the Mordell–Weil group* (https://arxiv.org/abs/1506.04286); Bruin, *Chabauty methods using elliptic curves* (https://doi.org/10.1515/crll.2003.076).
