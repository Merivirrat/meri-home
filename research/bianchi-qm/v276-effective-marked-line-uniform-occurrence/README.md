# v276 — conditional uniform finite-level detection of the elliptic branch via an effective marked-line height inequality

## Main result (conditional on the specified height input)

Fix a number field K, a finite set S of finite places containing all primes over 2,3 and ℓ, and a coefficient prime ℓ. Assume the **rational-point effective marked-line height inequality** stated below. There is a computable integer m=m(K,S,ℓ) with the following property.

Let ρ:G_K→GL₂(Z_ℓ) be a continuous representation unramified outside S, with cyclotomic determinant, semisimple after tensoring with Q_ℓ, and at all good places v having integer trace a_v in the Hasse interval |a_v|≤2√Nv. Then:

    ρ is an elliptic Tate-module representation over K
      if and only if ρ mod ℓ^m is the torsion representation of an elliptic curve over K.

There is also a terminating decision-and-construction algorithm **up to K-isogeny** for the elliptic branch from an oracle for the actual good-prime traces in this class. Such abstract decidability is already available by classical effective Shafarevich for elliptic curves; the new conditional point is the single uniform finite torsion level and exclusion of hidden multiplicative primes. Absence of a prescribed Weil-pairing multiplier component is not enough: the condition uses all GL₂ multipliers. No uniform residual-image assumption is needed.

This strengthens the non-effective all-level compactness observation of v254 in this project. It does not prove that the elliptic branch occurs or that every nonelliptic target has a higher-dimensional abelian realization. It is conditional on a recently claimed effective Vojta result, not an assertion that the preprint has been independently accepted. The point is to turn that specific new tool into an explicit finite-level criterion, even when hidden multiplicative primes are invisible at finite level.

## 1. Exact required input and status

For P¹/K marked at D={0,1728,∞}, suppose an algorithm on S and a rational ε>0 returns an effectively described finite exceptional set Z⊂P¹_K containing D and a computable C such that for every j∈P¹(K)\Z,

    h(j) ≤ d_K + N_S^(1)(D,j) + ε h(j) + C.

Here h is the absolute logarithmic Weil height, d_K=log|disc K|/[K:Q], and N^(1) counts each place of contact outside S once, with weight log Nv/[K:Q]. We may use the standard homogeneous model, since 0,1728,∞ have distinct reductions outside S. The canonical-plus-boundary line bundle on this marked line is O(1), so standard height presentations realize precisely this inequality up to computable fixed constants.

This is the r=1 case of Theorem A in OpenAI, [Vojta's conjecture and strong Bombieri–Lang (December 11, 2026)](https://github.com/openai/math/tree/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026), whose statement was checked in the authors' [TeX source](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex). It claims an effective height bound and a proper exceptional set on general marked varieties and does not claim a useful runtime bound. We use only the one-dimensional three-marked rational-point statement, not the general-dimensional theorem or any unexamined claimed proof. That height input is the sole nonclassical hypothesis. The remaining implication is proved below, not assumed from the preprint.

## 2. Uniform height for elliptic torsion unramified outside S

Let N=ℓ^n≥7 and let E/K satisfy that E[N] is unramified at every finite place v outside S. This does NOT in itself imply good reduction outside S: a Tate curve with large multiplicative valuation could have invisible inertia modulo N.

At v outside S, its residual characteristic is different from 2,3,ℓ. If E has potentially good reduction, the inertia image on its ℓ-adic Tate module is finite and is contained in the principal congruence kernel mod N. This kernel is torsion-free for ℓ odd (n≥1) or ℓ=2,n≥2. Since N≥7, Néron–Ogg–Shafarevich implies good reduction. In a good integral short Weierstrass model the minimal discriminant is a unit, and

    j=c4³/Δ,   j−1728=c6²/Δ.

Thus at such a place any positive contact multiplicity with 0 is a multiple of 3, and with 1728 a multiple of 2.

In the potentially multiplicative case E is a quadratic twist of a Tate curve. Since E[N] is unramified and the Tate module has unramified diagonal inertia away from ℓ, the quadratic twisting character must be unramified (−1≠1 modulo N). E therefore has split or nonsplit multiplicative reduction. The Tate parameter q_E has v(q_E)>0 and j has pole order v(q_E). Its N-th Kummer class is unramified: a root exists over the maximal unramified extension because E[N] is unramified, and that extension does not change the integral valuation group. Hence N divides v(q_E)=−v(j).

These arguments work with the full representation, not just trace residues. We consequently have contact multiplicities at least 3,2,N with the three marks at all nonexcluded places. For finite nonmarked j the product formula then gives, absolutely normalized,

    N_S^(1)(D,j)
      ≤ (1/3)h(j)+(1/2)h(j−1728)+(1/N)h(j)
      ≤ (1/3+1/2+1/N) h(j) + (1/2) log 1729.

The first inequality uses standard estimates: the weighted positive valuation sum of a nonzero element x is bounded by h(1/x)=h(x), and the weighted pole sum by h(x). The next inequality is the standard effective height bound h(j−1728)≤h(j)+log 1729. All estimates are uniform in E, N and bad primes hidden by reduction modulo N.

Because N≥7, the coefficient is at most 41/42. Choose ε=1/84 in the height hypothesis. For j outside Z,

    h(j) ≤ 84 [d_K + C + (1/2)log 1729].

The exceptional finite Z is computed by the input; all of its K-rational points can be enumerated and their heights bounded effectively by ordinary algebraic-number computation. Include the marked special j values separately. This yields a computable uniform bound H(K,S) for every such j, **independent of N**. Choosing a smaller epsilon adapted to N0 (the first ℓ-power ≥7) gives the improved factor 2/(1/6−1/N0), but the universal 84 suffices.

No effective rational-point enumeration on a high-genus modular curve has been used.

## 3. Hidden bad primes disappear at one uniform level

For any finite v with v(j)<0,

    −v(j) log Nv ≤ [K:Q] h(j) ≤ [K:Q] H(K,S).

At an outside-S multiplicative prime, the left-hand valuation is a positive multiple of N. Hence if

    N > [K:Q] H(K,S)/log 2,

no outside-S bad prime is possible, by the preceding reduction argument. The exceptional j=0,1728 have no poles and satisfy the same conclusion from the potentially-good case. Thus any elliptic curve E/K with E[N] unramified outside S at sufficiently large **one fixed** level has good reduction outside S.

This is the specific improvement over merely using a Shafarevich height bound for curves already known to have prescribed good reduction support: here the supports of the candidate elliptic curves were not initially bounded, and large multiplicative valuations could have hidden extra primes from the finite torsion representation. We have removed them by the marked-line estimate.

## 4. A uniform comparison modulus

We record the classical effective trace comparison argument, so there is no implicit use of an arbitrary finite sample of Hecke eigenvalues. For two rank-two integral ℓ-adic representations ρ_1,ρ_2 unramified outside S, let R be the Z_ℓ-linear span of their paired image inside M₂(Z_ℓ)×M₂(Z_ℓ). Products of image elements stay in the image, so R is an order in the sense of a finite-rank unital Z_ℓ-algebra of rank at most eight. If τ=tr ρ_1−tr ρ_2 is not identically zero, divide its extension as a linear functional on R by the greatest common ℓ-power of its values. The resulting nonzero functional on R/ℓR is nonzero on some image element, since these elements span R/ℓR. It is invariant under conjugation on the image. The group homomorphism to (R/ℓR)^× factors through a Galois extension L/K of degree at most ℓ^8 unramified outside S.

There are effectively finitely many such extensions by the discriminant bound in bounded degree and Hermite–Minkowski enumeration. Choose a finite set T=T(K,S,ℓ) of good primes containing a Frobenius representative of every conjugacy class in each such extension. It can be computed by exact finite field/number field calculations and enumeration of primes, terminating by Chebotarev. If two actual representations agree in trace at T, the preceding nonzero functional cannot exist. Their semisimplifications are therefore isomorphic. This is the classical Faltings–Serre order argument, not a new trace theorem; see e.g. Kedlaya, [Comparing Galois representations: the Faltings–Serre method](https://kskedlaya.org/weil-cohom/chapter-10.html), and Alpöge–Lawrence, [Conditional algorithmic Mordell](https://alpo.ge/papers/conditional%20algorithmic%20mordell.pdf), Section 6. Our application needs no small practical T.

Now choose N=ℓ^m obeying all three strict inequalities

    N ≥ 7,
    N > [K:Q] H(K,S)/log 2,
    N > max_{v∈T} 4√Nv.

This m depends only on K,S,ℓ and the computable height input. If E[N] ≅ρ mod N, then E[N] is unramified outside S. Sections 2–3 give good reduction outside S. At every v∈T, the distinct integer traces of E and ρ would differ by at most 4√Nv<N, while their congruence forces difference divisible by N. They therefore coincide exactly. Section 4 implies the Q_ℓ-representations are isomorphic, using semisimplicity (the elliptic representation is semisimple by Faltings).

There is no residual-irreducibility issue about the integral lattice. Transfer the target stable lattice into V_ℓ(E), and rescale by a power of ℓ so that T_ℓ(E)⊂L⊂ℓ^(−s)T_ℓ(E). The G_K-stable subgroup L/T_ℓ(E) of E[ℓ^s] is defined over K. Quotienting E by it realizes the lattice up to the chosen homothety. This gives an elliptic E'/K with actual Tate module ρ. The converse is immediate, proving the stated conditional uniform finite-level equivalence for *all* residual images.

## 5. A different practical conceptual route: enumerate j, not high-level moduli points

The same proof gives an alternative terminating algorithm for the elliptic branch up to K-isogeny, conditional on the effective height input, without constructing or enumerating rational points on an astronomically high modular level. The existential lattice adjustment in §4 realizes a specified integral representation if that lattice is supplied; a trace oracle identifies only the rational semisimplification/isogeny class, not a particular stable lattice.

1. Compute H and enumerate all j∈K of bounded height, including Z(K) and exceptional j=0,1728 (effective Northcott enumeration in fixed degree).
2. For each j choose a model E_j over K. For j≠0,1728, every curve with this j is a quadratic twist; for j=1728,0 use respectively quartic and sextic Kummer twists. Enlarge S_j by the known bad primes of E_j and primes dividing 6. A candidate good outside S has twisting class unramified outside S_j: both Tate modules have trivial inertia there, and automorphisms act faithfully on sufficiently large prime-to-residual-characteristic torsion. Thus its valuations away from S_j are divisible by 2,4,6 respectively. The relevant S-powerclass spaces are finite and effectively computable from unit and class groups.
3. Enumerate all these twists and retain those with good reduction outside S. This finite list is exhaustive for elliptic occurrence of such ρ, independently of the target data.
4. Compare the actual source traces at the uniform set T. Equality for one curve certifies its rational Tate-module occurrence and provides its equation; no equality means no elliptic realization. If a precise integral marking is needed, the ℓ-isogeny lattice step above applies.

The bare decision/construction up to isogeny is not novel or contingent on Vojta: the classical effective elliptic Shafarevich theorem already enumerates good-outside-S elliptic curves via certified S-unit equations in their finitely many degree≤6 2-division fields, followed by uniform trace comparison. See Koutsianas, [Computing all elliptic curves over an arbitrary number field with prescribed primes of bad reduction](https://arxiv.org/abs/1511.05108). The improvement in this note is specifically the conditional computable uniform torsion threshold and the fact that finite-level candidates need not be assumed to have good reduction outside S at the outset. The alternative height algorithm works even for targets whose finite-level modular inverse is locally soluble at all places or whose modular curve has an arithmetic obstruction like v272. It is not a practical bound (the height input and field enumeration could be enormous), and is not a positive theorem of abelian occurrence in the general case. It leaves the higher-dimensional QM branch genuinely open. In particular a negative elliptic answer for a known full-QM example is expected, not a counterexample to generalized Eichler–Shimura.

## 6. Scope relative to the current calculations

The proof uses the effective three-marked height hypothesis and classical local reduction, Kummer theory, Hermite–Minkowski, Chebotarev and Faltings–Serre. It avoids the stronger general claims of the new preprint. It supplies a precise way in which the claimed new arithmetic tensor geometry technique, **if the claimed effective Vojta consequence is correct**, would materially help the positive/negative inverse problem. No worldwide novelty is asserted for abc-derived heights or effective comparison theory; this is a uniform finite-level synthesis for the present Bianchi setting. The recent exact Hasse and Brauer–Manin certificates v272–v275 do not depend on this conditional argument.
