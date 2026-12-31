# v239 — Class-field tower implementation of the compressed one-count test

This note combines v238's fixed-coset linear comparison with the marked-branch residual structure of v136. It replaces the general-purpose Hermite enumeration by explicit elementary abelian class-field towers in the rank-eight basic-complement setting. It is a finite certificate for potential occurrence at a candidate, not a solution of the global search.

## 1. Setup and residue hypotheses

As in v136 §4 let L contain K and the marking of all thirteen branch nodes of a regular two-conic/two-line K3 candidate. Fix S containing places over 2,3, ramification of the target and all bad/nonregular reductions. Let M be the rank-eight normalized basic complement; the marked saturated lattice is 2 times a unimodular lattice and M mod 2 is trivial (v134/v136). Work at coefficient 2, with a rational Q₂ form of W0 and a stable Z₂ lattice, just as in v136. This finite comparison does not require the distinguished Bianchi representation to have the full strong monodromy at coefficient 2: compatible good characteristic polynomials transfer the exact trace condition on a positive-density set to any coefficient prime satisfying v235.

Let L₁/L be the maximal elementary abelian quadratic extension unramified outside S; let L₂/L₁ be the corresponding maximal elementary abelian cubic extension, unramified outside primes over S. Both are effectively constructed by class field theory and normal over L because the defining property is invariant under conjugation. The v136 Schur algebra discussion proves that on G_{L₂} the joint image of M and W0 is pro-2, using the split S₃ residual cases or the unit group of a local quaternion order with residue group F₄^×. We deliberately use only the pro-2 conclusion, not a presumption that every chosen reduction lattice is already trivial modulo 2.

## 2. First force a trace-separating coset

Put C=8+4=12 for the rank-eight carrier and choose a degree-one split ordinary prime v₀ of L as in v238 with y₀=Tr W0(g₀)=a_v a_cv/p₀. Take n so all integers −C,…,C are distinct mod 2^n and 2y₀ is not congruent to any j, |j|≤2C, mod 2^n.

Define successive extensions by the maximal elementary abelian quadratic extension unramified outside places over S of the current field. Starting with L₂, at most two such steps force the joint image modulo 2 to be trivial: the M mod-2 block was already trivial, and any finite 2-subgroup of GL₄(F₂) is conjugate into the upper unitriangular group. The algebra of strictly upper triangular 4×4 matrices N satisfies N⁴=0. Squares and commutators of 1+N lie in 1+N²; a second Frattini restriction lies in 1+N⁴=1. Every finite elementary abelian quotient at each step corresponds to a class-field subextension of the maximal extension being used, so the restriction indeed lands in the Frattini subgroup. This applies even if the initial W0 lattice's mod-2 image was a nontrivial 2-group.

If both actual stable lattices are explicitly verified trivial mod 2 on L₂, these two conservative steps can be omitted. After triviality mod 2, each further elementary abelian quadratic extension forces a kernel congruence modulo one more power of 2: (1+2^k A)²≡1 mod 2^(k+1), and commutators have the same or stronger divisibility for k≥1. Thus n−1 further steps suffice. Denote the resulting field by F_n, normal over L, and put H=G_{F_n}. The uniform bound at this stage is n+1 quadratic steps after L₂. On the coset g₀H all tests passing h_p²≡u_p² mod p must satisfy the same exact trace relation Tr M−ε Tr W0=m, by the v238 separation proof. There is no need for H to be the *full* kernel of the matrix reductions; containing only a smaller normal subgroup works.

## 3. Seven more elementary quadratic layers suffice for the linear algebra

Take

    R_H=span_{Z₂}{ (M(h),W0(h),1): h∈H }.

It is a finite free algebra of rank r≤8²+4²+1=81. Its quotient R_H/2R_H is spanned by a finite 2-group Γ (the image of the pro-2 group H). Let I be the image of the augmentation ideal of F₂[Γ] in this quotient algebra. That ideal is nilpotent: a finite 2-group algebra in characteristic 2 has augmentation radical, and its descendents form a strictly decreasing chain until zero, so I^r=0. Group images lie in 1+I; squares and commutators of 1+I^a lie in 1+I^(2a).

Pass successively to another maximal elementary abelian quadratic extension, unramified outside primes over S, seven times, since 2^7=128>81. At every stage the image of the restricted Galois group lies in the Frattini subgroup of the current finite image (all exponent-two abelian subquotients are unramified outside S and are killed by the maximal extension). The I-depth doubles each time, hence the final group acts trivially in R_H/2R_H. All towers are normal over L by maximality and S-stability. This is the same rigorous rank/augmentation mechanism of v136, now applied to the *linear* comparison algebra of rank 81 instead of its virtual cubic algebra of rank 22560.

Call the universal resulting extension D/L. It depends only on L,S,n, not on X. For every conjugacy class of Gal(D/L) choose a good place of L of absolute degree one. If the v235 squared trace congruence holds at every selected place, the small-algebra coset linear-functional argument of v238 applies with H₁=G_D (it suffices that this subgroup acts trivially in R_H/2R_H), so the exact relation holds on g₀H. By finite Chebotarev, the degree-one Frobenius places of L whose coset lies in the conjugacy class of g₀H form a positive-density set. The exact trace relation is rational and is independent of coefficient prime on that set. Thus v235 at a strong irreducibility coefficient prime gives potential geometric occurrence. Conversely its rank-four rigidity and finite scalar-sign descent give the same squared congruences at all good primes for actual potential Asai occurrence in X. This certificate is complete for the fixed candidate, not an unconditional existence or practical global enumeration algorithm.

### Step count

After the initial elementary-quadratic and elementary-cubic extensions:
- at most 2 quadratic layers to dispose of a pro-2 residual GL₄(F₂) block;
- n−1 layers for the precision-2^n coset;
- 7 layers for the linear comparison algebra.

Thus the conservative total is n+8 further quadratic layers, or n+6 if residual matrix triviality is verified already at L₂. This remains large, but is an explicitly computable class-field tower, not a search over every Galois extension up to the enormous Hermite bound. It requires one base-residue-field count at each test place instead of p,p²,p³ counts in v136.

## 4. Exact target probe optimization

The D31 5050.10-c model from v230 is used solely to illustrate the finite precision parameter, not to claim a new curve. For the rank-eight case C=12 the integers j in [-24,24] cover every residue modulo 32; the sign-selection condition therefore needs n≥6 regardless of choice of v₀. For the full-H² illustration C=26 the interval [-52,52] covers all residues modulo 64, forcing n≥7.

The exact PARI driver ordinary-probes.gp searches good split rational primes for the known model, using both elliptic traces at the primes of K. It finds:
- rank 8, C=12: p₀=97, traces (14,−1), u=−14, so 2y₀=−28/97≡36 mod64. This residue lies outside [-24,24] mod64, and the integers −12,…,12 are separated. Thus n=6 is optimal for this target and these requirements (the conservative class-field implementation uses 14 further quadratic layers, or 12 with verified initial residual triviality).
- full H² illustration, C=26: p₀=211, traces (23,5), u=115, so 2y₀=230/211≡66 mod128, outside [-52,52] mod128. Thus n=7, optimal for the linear-coset separation. This second example is for the general Hermite version of v238 unless the needed full-H² pro-2 lattice hypothesis is provided separately.

The displayed traces and congruences were calculated directly from exact E/K; the script finds these small probes and checks their valuations. For a different ground field L, degree-one admissibility may force a changed choice of rational p; the general selection argument remains valid by density. No prior p₀ may be reused without this check.

The proof is a specialization/combination of the project’s independently audited v136 and v238 methods. The new benefit is a single-count finite certificate with a reduced linear comparison algebra and a fully specified class-field implementation. No world-first claim.
