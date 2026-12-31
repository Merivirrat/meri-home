# v236 — Integral Asai formal group and a denominator-growth occurrence equivalence

## Scope and conclusion

This note develops the formal-group direction from the independently checked v235 single-trace theorem. For a genuine rational parallel-weight-two Bianchi system with independent projective conjugates, we construct an integral one-dimensional formal group entirely from its Asai Euler factors. A precise denominator-growth criterion for a fixed double-plane K3 family is then **equivalent** to the desired elliptic/QM occurrence, using the existing potential K3 and rational Hodge-isometry transfer of v87/v130 for the necessity direction. The sufficiency direction is independent of those existence results. This is an arithmetic power-series reformulation of the remaining problem; it does not prove that a suitable sextic exists for an arbitrary input. No global novelty is asserted.

## 1. The integral formal group from a Hecke system

Keep v235's assumptions and W=Asai⁻ρ. For good rational p write P_p(T)=det(1−T Frob_p | W). Set bad Euler factors to 1. At split p=v cv, with A=a_v, B=a_cv, the eigenvalues are products of the two pairs of weight-one roots, giving

    P_p(T)=1−ABT+p(A²+B²−2p)T²−p²ABT³+p⁴T⁴.

At inert p, in arithmetic Frobenius normalization with a=a_v at norm p², the signed tensor induction has

    P_p(T)=(1+aT+p²T²)(1−p²T²).

These are explicit formal consequences of Asai/tensor induction, not assumed K3 Euler factors. In both cases p P_p(T/p) is in p+T Z[T]: this is immediate by inspecting the four coefficients. Define the formal Euler coefficients b_n∈Z by ∏_p P_p(p^-s)^-1=Σ b_n n^-s (b₁=1), and put

    fπ(t)=Σ_{n≥1} (b_n/n)t^n,
    Fπ(X,Y)=fπ^{-1}(fπ(X)+fπ(Y)).

By M. Vlasenko, *Formal groups and congruences*, Proposition 3, §4.1 (https://arxiv.org/abs/1509.06002), the displayed polynomial divisibility condition implies Fπ∈Z[[X,Y]]. For completeness the Euler recurrence gives, at each p with P_p(T)=1+Σ c_i T^i, the functional equation

    P_p(S/p) fπ ∈ Z_p[[t]],         S f(t)=f(t^p),

since the coefficients of t^n with p|n in this expression vanish, and those with p∤n are integral. Here c_i/p^(i−1)∈Z; this is precisely a Hazewinkel functional-equation type.

Vlasenko Proposition 3 also gives height equal to the least nonzero T-degree of pP_p(T/p) modulo p (infinite if the polynomial vanishes). At split primes height is 1 if both traces are nonzero mod p, 2 if exactly one is zero, and infinite if both vanish. At inert primes height is 1 if a is nonzero mod p and infinite otherwise. This arithmetic formal group exists without a geometric model.

## 2. Candidate geometric series and the exact local lower bound

For a number field F and a fixed regular double-plane K3 branch sextic H(x,y,z) of degree six, consider the resolution X_H of w²=H (smooth sextic or the v129 regular arrangement of two smooth conics and two lines, with transverse intersections and no triple points). Stienstra's formula, *Formal Group Laws Arising from Algebraic Varieties*, Theorem 2, Amer. J. Math.109 (1987), 907–925, and the author's 1985 congruence paper §5–6 give its one-dimensional formal Brauer logarithm in this coordinate:

    A_n(H) = [(xyz)^(n−1)] H^((n−1)/2)  for n odd,
             0                         for n even;
    f_H(t)=Σ_{n≥1} A_n(H)t^n/n.

For an ordinary-node resolution, the formal group is unchanged: the resolution has f_*O=O and R^i f_*O=0 for i>0. These conditions are satisfied also after reduction at all sufficiently large good primes because the regular branch pattern, simultaneous resolution and rational singularities spread out. This is the setting of Stienstra's 1985 §6.3. Fix the normalized coordinate A₁=1. Define the unique strict coordinate map

    U_H = fπ^{-1} ◦ f_H = t + Σ_{n≥2} u_n t^n ∈ F[[t]].

For good places where H has integral coefficients, this can be computed by ordinary formal series operations. No integrality of U_H is presumed.

**Local lemma.** Suppose f(t)=Σ a_n t^n/n and g(t)=Σ b_n t^n/n with a_n,b_n∈Z_p and a₁=b₁=1. If a_p≠0 mod p and a_p≠b_p mod p, then with u=f^{-1}∘g,

    ord_p [t^(p^r)]u = −(p^r−1)/(p−1)     for every r≥1.

Proof: put π^(p−1)=p and scale series by π⁻¹ f(πz). The inequality n−1≥(p−1)v_p(n) has equality just for n=1,p; thus the scaled series and its strict compositional inverse are integral over Z_p[π]. Modulo π they become z+ā_p z^p and z+b̄_p z^p, respectively. The scaled u consequently satisfies

    ū + ā_p ū^p = z + b̄_p z^p,

so its coefficient of z^(p^r) is (−ā_p)^(r−1)(b̄_p−ā_p), nonzero by hypothesis. Undoing the scale proves the asserted exact valuation. The logic works for each fixed p and arbitrary r; it is not an asymptotic guess from the first p terms.

## 3. Unconditional sufficient denominator criterion

Exclude a fixed finite S_F containing bad/ramified places, nonintegral branch coefficients and places above bad rational Euler primes. For absolute degree-one places w∤S_F with rational residue prime p, let

    D_H(N)=Σ_w max_{1≤n≤N}{0,−v_w(u_n)} log p.

At these places F_w=Q_p and v_w(p)=1. The sum is finite for each N. If there is an H as in §2 with

    liminf_{N→∞} D_H(N)/N < ∞,                         (D)

then ρ has the desired elliptic/QM realization over K.

Proof by contrapositive. The candidate X_H meets the non-isotrivial whole-H² hypothesis of v235: smooth double-plane K3s admit a nonconstant period family; the regular v129 branch family has a nonconstant period map (indeed local full rank on its six-dimensional period stratum). If ρ is not realized, the set of degree-one primes w with A_p(H)≡u_p mod p, where u_p=Tr(W(Frob_p)) is the Asai trace, has upper natural density zero. Otherwise the v235 single-trace criterion (using the weaker squared congruence) gives occurrence. The congruence A_p(H)≡Tr H²(X_H) mod p follows directly from the projective quadratic-character count of v235. The density-zero conclusion applies over F as well as Q; the argument uses algebraic Chebotarev on the connected monodromy components over F. More explicitly, a proper closed condition on each compact algebraic component has Haar measure 0, is approximated from above by finite-quotient conditions, and finite Chebotarev gives zero upper natural density. This stronger natural-density statement is used in the prime sums below.

The primes with u_p≡0 mod p likewise have upper natural density zero. At split p both traces are rational integers of absolute value ≤2√p; for p>4 they are nonzero mod p outside the trace-zero loci, which have density zero. At inert p, divide the rational integral a_v by p: p|a_v and |a_v|≤2p imply a_v/p lies in the five-element set {−2,−1,0,1,2}. On every algebraic component of the joint Galois image over Q (or finite restriction to F), the function Tr W0 is nonconstant: W0|G^0 is irreducible nontrivial, and the matrix coefficient of an invertible W0(g₀) cannot be constant by matrix coefficient independence. Thus the finite trace set is a proper condition on each component and has density zero. Absolute degree-one primes themselves have density one among prime ideals of F; no reliance is placed on density of inert rational primes as primes of K.

It follows that at a density-one set of degree-one places w of F the local lemma applies to a=fπ coefficients and b=f_H coefficients (b_p of the former is exactly u_p, the Asai trace). In particular the valuation of u_{p^r} is −(p^r−1)/(p−1) for every r. For an arbitrary fixed positive integer R, take disjoint rational p ranges

    N^(1/(r+1)) < p ≤ N^(1/r),     r=1,...,R.

Then p^r≤N. Using p^{r-1} ≤ (p^r−1)/(p−1), D_H(N) is bounded below by the sum over these ranges of p^{r-1} log p, counting each good degree-one prime ideal of F in the specified density-one set. By the prime ideal theorem and partial summation, for each fixed r this is (1+o(1))N/r: the degree>1 primes and the upper-natural-density-zero exceptional primes contribute o(N) to the weighted sum, and the lower endpoint is of smaller order. Therefore liminf D_H(N)/N≥Σ_{r=1}^R 1/r for every R, and must be infinite. This contradicts (D). QED.

In particular, an ordinary exponentially bounded common denominator for the first N coefficients of U_H suffices, as does a G-function's denominator property or algebraicity of U_H over F(t) by the classical Eisenstein denominator theorem for algebraic functions. These are sufficient conditions, not assertions that an arbitrary coordinate map is algebraic or a G-function.

The growing lower bound uses all fixed prime-power levels, not just p or p². No finite list of coefficient congruences on its own proves (D).

## 4. Necessity under the established project K3 transfer theorems

This direction was independently strengthened using Stienstra's original 1985 double-cover Atkin–Swinnerton-Dyer comparison. It avoids deriving strict isomorphism from equality of heights, or treating equality of finite-field reduction as enough without a specific functional equation.

Suppose the target has elliptic or full-QM realization. The existing v87 potential rank-four Asai K3 construction and v130 transport of its square-determinant rational Hodge motive into the regular two-conic/two-line family give one fixed regular sextic H over some finite F containing K, after further finite enlargement to define the comparisons and all algebraic divisor classes. In this precise scope the full H² compatible system is W|G_F ⊕ Q_ℓ(-1)^18 (use dual conventions consistently). No bare conjecture of arithmetic occurrence is used in this direction: we start from existing E or QM and use the previously audited actual K3 existence and transfer. Consequently at good absolute-degree-one places w over p the full weight-two Euler polynomial of X_H is

    P_{X,w}(T)=(1−pT)^18 P_p(T).

The choice of Asai sign is immaterial after restriction to F containing K.

Here use J. Stienstra, *Les groupes formels d'Artin–Mazur et les congruences d'Atkin–Swinnerton-Dyer*, Groupe de travail d'analyse ultramétrique 12 (1984–85), exp.18, Théorème 2.3 and §§4.4,6.3–6.5, original https://www.numdam.org/item/GAU_1984-1985__12_2_A1_0.pdf. The double-cover theorem applies when the smooth resolution has vanishing higher direct images of the structure sheaf (satisfied by ordinary double points at our good primes), and its crystalline proof identifies the full Euler polynomial relation with the formal group congruences. In the notation P_X=1+Σ C_i T^i it gives

    A_n(H)+ Σ_i C_i A_{n/p^i}(H) ≡ 0 mod p^s   whenever p^s|n,

with terms at noninteger index zero. It is local over Z_p, since Théorème 2.3 works over a torsion-free base and comparison at our degree-one places has residue F_p. §6.5 actually cancels the analogous (1−pT)^20 factor in an example. The congruences just say P_X(S/p) f_H ∈ Z_p[[t]]. Because

    P_X(S/p)=(1−S)^18 P_p(S/p),

and (1−S)^−1=Σ_{j≥0} S^j preserves integral series of zero constant term (each coefficient receives finitely many terms), we can cancel the algebraic factor. Thus P_p(S/p) f_H ∈ Z_p[[t]], the same functional equation type as fπ. Hazewinkel's functional equation lemma, *Three lectures on formal groups*, Theorem 6.6(ii) (https://ir.cwi.nl/pub/2517/2517D.pdf), with A=Z_p, K=Q_p, Frobenius lift the identity on coefficients, q=p, and type coefficients −c_i/p^i, shows fπ^-1∘f_H ∈ Z_p[[t]] (both linear coefficients are 1). This directly handles finite and infinite heights without a separate unstated Frobenius-minimal-polynomial convention.

After including the finitely many excluded bad primes in S_F, the degree-one denominator sum D_H(N) is zero for every N. This proves necessity of (D) for the specified regular branch family, within the previously established project results v87/v130. It does NOT show integral composition at all higher-residue-degree places, nor global G-function regularity; our criterion deliberately uses absolute-degree-one places.

Combining with §3 gives a two-way *existential* reformulation of the genuine rational Bianchi geometric occurrence question: it is equivalent to existence of a single regular two-conic/two-line sextic over a finite extension and a normalized coordinate map with (D). The open problem is to find such an H and prove the bound from the input automorphic data alone; the equivalence does not manufacture H.

## 5. Independent exact coefficient check

series.gp constructs P_p for all p≤343 from the exact known D31 5050.10-c E/K Weierstrass coefficients of v230 (not from upstream trace arrays), removes the finite bad primes, recovers b_n multiplicatively, and takes the geometric test sextic H=x^6+y^6+z^6. For this smooth sextic A_{6m+1}=(3m)!/(m!)³ and all other A_n vanish. This is an intentionally unrelated smooth K3 example, useful to test the mismatch identity rather than an inverse occurrence candidate. Exact rational formal series inversion and composition in PARI/GP give:

- p=3: r=1,...,5, valuations −1,−4,−13,−40,−121;
- p=7: r=1,2,3, valuations −1,−8,−57;
- p=11: r=1,2, valuations −1,−12.

All ten coincide with −(p^r−1)/(p−1). At p=13 the target and geometric traces happen to match modulo p, so the local lemma is not applied. The whole driver ran without errors. The check is supplemental to the local mathematical proof, and of course does not prove a density statement by samples.

## 6. What remains

The new work does not imply that the candidate coordinate map is algebraic, a G-function, or that a suitable sextic can be found for an arbitrary rational Bianchi form. The useful constructive challenge is now stated in terms of explicit Asai coefficients, coefficient extractions of a degree-six polynomial, and a denominator-growth condition. Seeking a Picard–Fuchs period or Fourier–Jacobi-derived geometric series with these properties is a natural next step.

The classical formal-group construction from an Euler product is due to Honda/Hazewinkel and is not new, nor are the K3 formal log or ASD relations due to Stienstra. The contribution of this project round is the specific weight-two Asai formal group combined with the exact mismatch-valuation argument across all prime-power layers and v235's single-trace occurrence criterion, including the reverse via the prior audited v87/v130 K3 transfer. This is independently checked internal research, not external peer review or an assertion of global priority.
