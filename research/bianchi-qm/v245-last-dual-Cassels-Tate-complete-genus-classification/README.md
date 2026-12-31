# v245 — Final dual Serre branch excluded: all 192 minimum-genus classes decided

## Completed result

The last unresolved class of the frozen genuine Q-spin catalogue, **D31 5050.10-c**, has minimum curve genus exactly **4**. All 192 classes now have an exact minimum genus: 65 of genus 2, 59 of genus 3, 68 of genus 4. This is a result about realization of the fixed catalogue of previously strictly established Bianchi systems as factors of Jacobians over Q; not a new solution of general Eichler–Shimura, nor a claim of global priority.

The arithmetic step is a rigorous rank-zero proof on a sextic-field elliptic curve, which completes the exclusion of the remaining genus-four Serre double-cover branch. Precisely: in v230 the four alternatives were proved exhaustive for genus-three Jacobian-factor realizations, with two ruled out by rank-zero Jacobian and torsion analysis. v234 ruled out the third by exact 2-adic Selmer–Chabauty. The sole remaining curve is the dual raw model y²=−3131 P9'(u). v237 proved any affine rational point has 64-divisible Abel–Jacobi class, in particular x−T square in the degree-nine root field of the monic normalization. The v240 exact orbit-sum resolvent gives a degree-six field in which the monic curve polynomial factors into irreducibles of degrees 3 and 6. v244 proved the cubic factor elliptic curve has Selmer dimension 2. This is now sharpened to Mordell–Weil group zero by an exact Cassels–Tate pairing.

## Exact arithmetic certificate

PROOF.md describes the construction and use of Fisher's published binary-quartic Cassels–Tate pairing formula. The three normalized covering quartics, conic parametrizations, invariant checks, explicit isomorphism to the sextic cubic, product square root, finite support, and 40 local terms are in models.gp, local.gp, verify.gp and data-dual.gp; the exact candidate elements link to the independently computed Selmer basis in v244. The product of local symbols is −1. Since the 2-Selmer space has dimension two and the pairing is alternating, it is nondegenerate and the rank is zero without finiteness of the full Sha or BSD. Good reductions have 142,172,43 points; prime-to-residue-characteristic torsion injection alone excludes all primes of torsion (also the unramified local formal kernel is torsion-free). Hence E(F)={O}. The 2-primary Tate–Shafarevich group of this auxiliary elliptic curve is precisely (Z/2)^2, without assuming finiteness of its other primary components.

A hypothetical finite rational point of the monic dual branch has x−T square; under the embedding of the root field into the cubic extension of the sextic field it is still square, so taking its norm to the sextic field yields h(x) square. It would supply a finite point of E(F), impossible. The monic branch is odd degree, so its only Q-point is the point at infinity. This proves the final affine-point exclusion, not merely a height or rank heuristic.

## Reproduce and independent verification

With PARI/GP 2.17.2, from this directory:
    gp -fq verify.gp </dev/null
    gp -fq independent-hilbert.gp </dev/null
    gp -fq link-descent.gp </dev/null
    gp -fq root-independent.gp </dev/null
    gp -fq genus-four.gp </dev/null

The root ran each exact verifier in a fresh directory. The main replay is byte-identical to verify.log, with negative pairing product at exactly seven of the 40 places. The independent Hilbert program replaces nfhilbert by elementary odd-place formulas and an exhaustive dyadic conic check; it also returns −1. For a normalized dyadic conic X²−aY²−bZ² with coefficient valuations 0 or 1, a primitive solution modulo π^(2e+3) lifts since a unit coordinate's derivative has valuation ≤e+1; conversely any local solution has a primitive projective representative. Thus the dyadic enumeration is sufficient in both directions. The sextic basis in descent-classes.gp byte-matches the independent v244 full Selmer replay; link-descent.gp verifies exact conversion of both basis elements and their product. root-independent.gp separately verifies 61 local-solubility witnesses, all local uniformizer valuations, odd Hilbert symbols via their elementary formula, irreducibility of both fields, and direct character counts 142,172,43 in the three finite residue fields. It obtains exactly the same −1 product. The supplementary log certifies all of this.

## Genus-four upper bound

The v223/v230 no-genus-two argument applies: a principally polarized surface in the Weil-restriction isogeny class would entail a full conjugate torsion-module gluing at some prime, the prime sieve leaves 3, and the exact nonisomorphism of E[3] and E^c[3] excludes it. Genus one is impossible by dimension. The exhaustive genus-three obstruction of v230 is now completed, since none of its four branches has an affine rational point. The existing v224 V4 construction gives an explicit genus-four curve over Q:

    U²−31 V² = R(x),
    2UV = S(x),

where R=x³−2042280x+1099699848, S=40824x−35231112. The genus-four curve is the smooth projective normalization. Over Q(sqrt(−31)), putting y1=U+sqrt(−31)V and y2=U−sqrt(−31)V gives y1²=f(x) and y2²=f^c(x), f=R+sqrt(−31)S the original strict elliptic model. The two cubics are separable and have disjoint finite roots, verified exactly by genus-four.gp. Their V4 cover of P¹ has seven branch points, hence genus 4 by Riemann–Hurwitz. The third quotient z²=R²+31S² is a smooth genus-two curve. Pullback along the three intermediate quotients gives J(C) isogenous over Q to Res(E) × J(T); v224 proves this algebraically.

Thus the final value is 4, and the 191/192 classification of v229 becomes 192/192. Counts and scope are unchanged apart from assigning the last class to genus 4.

## References and status

Fisher, *On binary quartics and the Cassels–Tate pairing*, Research in Number Theory 8 (2022), Theorem 3.1, Remark 3.3, https://arxiv.org/abs/2208.14977. The three binary quartics are our explicit data from the earlier exact descent, not copied literature examples. All statements above have been internally independently audited; outside peer review and exhaustive literature priority have not been established.
