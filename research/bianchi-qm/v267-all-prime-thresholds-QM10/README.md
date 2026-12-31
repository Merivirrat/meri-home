# v267 — sharp all-coefficient-prime thresholds and application to sixteen rational QM Bianchi systems

We extend v264 from ℓ=2 to every coefficient prime ℓ≠p. The same sixteen pinned Waterhouse exceptions in v262 all turn out to be **previously constructed and strictly compared QM10 cases in this project**: eight D43 forms in [v81](../v81-D43-35-equivariant-QM/), four D228 forms in [v34](../v34-D228-exact-global-identification/), four D408 forms in [v38](../v38-D408-independent-Hecke-rank/). The exact matching labels are enumerated in scope.json. Thus this is a new application of the local criterion to already known models, not a claim of sixteen new abelian realizations or of absolute mathematical priority. The earlier source letters refer to the pinned Cremona aggregate, not necessarily a current external database's same-letter curve; the D228 CM/raw label distinction was explicitly discussed in [v79](../v79-D228-excluded-CM/). The source's negative base-change code is computed by finite signed/squared trace tests and an inert-prime squarefree-part heuristic ([newforms.cc, 568–775](https://github.com/JohnCremona/bianchi-progs/blob/db34999c07ab3c380130c4c80e117ebd5a3159c7/code/newforms.cc#L568-L775)); the present match to the full QM10 realizations is independent of that flag. In particular, at p=5, a=0 itself makes the squarefree-part candidate 10, so the flag alone was not independent corroboration.

## Exact local theorem

Let F be a p-adic field, p odd, with residue size q=p². Let R:G_F→GL₂(Z_ℓ) be unramified, ℓ≠p, with Frobenius polynomial X²−aX+p², where a is forbidden for elliptic curves over F_q:

    a=0, p≡1 (mod 4), or a=±p, p≡1 (mod 3).

For n≥1, R mod ℓⁿ is the torsion representation of some elliptic curve over F **if and only if**

    ℓⁿ≤C p   or   ℓⁿ divides (p²+1−a) or (p²+1+a),

where C=2 for a=0 and C=3 for a=±p. The first alternative realizes good reduction. The other alternatives realize a split or nonsplit multiplicative curve by an appropriate Tate curve. Consequently the largest admissible n (zero if no n≥1) is

    max(floor(log_ℓ(Cp)), v_ℓ(p²+1−a), v_ℓ(p²+1+a)).

This criterion concerns the whole local representation, not just its trace.

### Proof

The residual Frobenius matrix S is cyclic modulo every permitted ℓ. If a=0 and ℓ odd, a scalar reduction would have trace zero and thus scalar zero, incompatible with determinant p². If a=±p and ℓ≥5 then its discriminant -3p² is nonzero modulo ℓ. If a=±p and ℓ=3 then the discriminant has valuation one, whereas a scalar reduction S=u I+3B has discriminant divisible by 9. If ℓ=2, a odd forces irreducible characteristic polynomial modulo2; a=0 with scalar mod2 would give S²=I mod4, but Cayley–Hamilton gives S²=−p²I≡−I mod4. These exhaust the possibilities. A vector v whose reduction generates the two-dimensional cyclic module gives an integral companion basis v,Sv by Nakayama. Thus the entire integral Frobenius conjugacy class is the cyclic companion form for its characteristic polynomial.

For good reduction the argument of v264 applies at every ℓ≠p: if ℓⁿ≤Cp choose a'=ℓⁿ when a=0, and a'=sign(a)(p−ℓⁿ) otherwise. It is in the Hasse interval, prime to p, and congruent to a modulo ℓⁿ. By Honda–Tate/Waterhouse there is an ordinary reduction elliptic curve, and the stable companion lattice in its rational Tate module can be realized by isogeny and good lift as in v262. Conversely, outside this numeric bound the Hasse interval has no other integer congruent to a, so good reduction cannot realize the target.

For potential good reduction, if an elliptic representation agrees mod ℓⁿ with the unramified target, its finite image of inertia is in the principal congruence subgroup. This subgroup is torsion-free for ℓ odd (n≥1) or ℓ=2,n≥2; the remaining ℓ=2,n=1 case is already in the affirmative first alternative. Thus a potentially good realization beyond the bound must have good reduction, impossible.

For potentially multiplicative reduction the representation is an at most quadratic twist of a Tate curve, so its Frobenius trace is ±(q+1). This yields the two divisibility alternatives as necessary. For sufficiency, fix a uniformizer π of F, choose a Tate parameter q_T=π^(ℓⁿ) u, u∈O_F^*, and twist unramified quadratically if the desired sign is negative. Its mod-ℓⁿ inertia vanishes: the root of π^(ℓⁿ) is in F and roots of units of prime-to-p order are acquired over an unramified extension. Its Frobenius matrix has diagonal q and 1, up to the common sign. If these entries differ modulo ℓ it is automatically cyclic. If they agree modulo ℓ, choose u whose residue is not an ℓ-th power in F_q^* (possible since q≡1 modℓ); the mod-ℓ Tate Kummer class is then a nontrivial unramified character, by the finite residue-field Kummer calculation, so the Frobenius upper-right entry is nonzero modulo ℓ. This again makes the matrix cyclic. Both target and Tate curve have the same trace and determinant modulo ℓⁿ and cyclic reduction, hence the companion matrices over Z/ℓⁿ are conjugate. Since they are both unramified modulo ℓⁿ this establishes the entire local representation isomorphism. No assumption about unramified quadratic characters at the coefficient prime is used.

## Global arithmetic consequence for the sixteen known QM10 systems

For the specific labels in scope.json, p=5, q=25, a=0 (strict prior comparisons with good-reduction QM10 surfaces). Full QM10 gives a two-dimensional rank-two constituent over Q_ℓ at every ℓ not dividing 10, determinant cyclotomic, with rational traces; a stable integral lattice exists by compactness. At p=5 it is unramified and has Frobenius polynomial X²+25, so the exact local bound is

    n_max = max(floor(log_ℓ(10)), v_ℓ(26)).

In particular, for ℓ=3, local elliptic occurrence is possible at levels 3 and 9 but impossible at 27. For ℓ=7 the level-7 occurrence is locally possible but level49 is impossible. For ℓ=13 level13 is possible through Tate (NOT good reduction) and level169 is impossible. For **all ℓ≥11 other than 13**, already level ℓ is impossible locally at p=5. Thus these known examples supply genuine global rational geometric rank-two mod-ℓ Bianchi systems which cannot be elliptic, without relying on analytic approximations or nonrational trace examples. Their full QM realization is already known, so they fit the abelian-surface branch of generalized Eichler–Shimura, not a counterexample to that conjecture. At ℓ=2 or5 the global rank-two constituent requires a splitting coefficient extension, so one must not use the Z_ℓ formulation as though a split Q_ℓ model existed. Mod9 inversion in v266 is applicable in principle at 3, but a local mod-9 witness at 5 is not a global point on its genus-ten twist.

The classical antecedents include Waterhouse's classification of elliptic traces and Tate uniformization, and [Calegari, Mod p representations on elliptic curves](https://arxiv.org/abs/math/0406244) (nonelliptic mod-p representations over Q). Here the contribution to the project is the exact general local threshold and its application to the already identified rational QM Bianchi systems. threshold.py independently checks the trace alternatives and residual companion constraints for many primes, including the 5/25 table; scope.json is the exact earlier-result crosswalk, not a raw-source coefficient table.
