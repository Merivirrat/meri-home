# Effective one-level Tate-tower occurrence at a fixed coefficient prime

This strengthens v359: fixed-dimensional abelian carriers with fixed good-reduction support can be **decided by one finite Tate-tower level**, without either Mumford–Tate or an effective Shafarevich theorem. GPT-6.3 proposed the depth-doubling argument, independently red-teamed by GPT-6.2. The constants are extremely large, but the distinction between a finite theorem and a practical search is explicit.

Fix K, a rational-trace rank-two target as in v359, its actual continuous adjoint W in a fixed stable integral lattice L of rank 3 at l, the dimension g of A/K, and a finite set S containing l and the target's ramified primes. Require A good outside S; set m=2g and d=m². The conclusion is a computable N=N(K,S,l,g,W) such that every such A satisfies:
    ρ occurs potentially in V_l(A) iff [K(W mod l^N): K(W mod l^N)∩K(A[l^N])] ≤ l^(3a),
for a computable constant a depending only on the fixed target.

## 1. Integral target and uniform trace comparison

Write q for the invariant symmetric form on W. In matrix coordinates on L let Λ=so(q)∩End(L), a saturated rank-three Z_l lattice, and U_j=exp(l^jΛ) for j≥2. The logarithm and exponential are inverse between the full SO(q) principal congruence subgroups and l^jΛ, at this depth also for l=2; powers lift each layer by l and [U_i:U_j]=l^(3(j−i)). W and the conjugation representation on Λ_Q_l are absolutely irreducible, so by Burnside find a≥0 with
    l^a End(L) ⊂ Z_l-span Γ_W,
    l^a End(Λ) ⊂ Z_l-span Ad Γ_W.
Compute them by selecting nine independent group matrices for each action using sufficiently deep finite target quotients; the valuation of their nonzero determinant bounds the index. (For Ad use the actual lattice Λ; rational representation equivalence and trace pairings also provide a bound.) Openness of Γ_W allows computation of b with U_b⊂Γ_W: check that its intersection with depth b surjects onto U_b/U_{b+1}, then use l-powers and completeness. This works for every sufficiently large b.

At a good prime v, let f_v(X) be the characteristic polynomial of conjugation by A(Frob_v) on End(V_l(A)), of degree d, and Q_v(X)=X²−(tr W(Frob_v)−1)X+1. This is intentionally the nontrivial quadratic factor of the W-characteristic polynomial: using the full polynomial would introduce a shared (X−1). Define Δ_v=Res(Q_v,f_v). It is an integral l-adic number at primes away from S. At good v of norm q_v, multiplying by q_v^(2d) gives the rational integer
    D_v=∏_{λ∈{α_v²,β_v²}} ∏_{i,j}(λ−γ_iγ_j),
where α_v,β_v are the target's quadratic eigenvalues and the γ_i are those of H¹(A). This uses invariance of the abelian eigenvalues under γ↦q_v/γ. Hence |D_v|≤(2q_v)^(2d).

We detail an effective, uniform T without assuming a Lefschetz or Tate conjecture. On the joint algebraic monodromy group, Δ is a polynomial in traces of tensor representations: the resultant is homogeneous of degree 2 in coefficients of f and degree d in coefficients of Q. Thus it is an integral linear combination of traces on ∧^i End(V)⊗∧^j End(V)⊗W^(⊗k), with 0≤i,j≤d, 0≤k≤d (allow trivial factors). The sum of squares of these representation dimensions is
    D0=binom(2d,d)^2 (9^(d+1)−1)/8.
Use stable integral lattices and the product of their matrix algebras. The Z_l-span O of the joint group image is an order of rank ≤D0 (not assumed full). The polynomial Δ is a trace-linear functional on O. If it is nonzero, scale by the least l-adic valuation of its values on O, giving an integral functional nonzero modulo lO. The image on (O/lO)^× has order ≤l^D0. This is a finite quotient of G_K unramified outside S. The associated Galois fields, over all possible A, belong to the effective finite list of global fields of degree at most l^D0 unramified outside S, by local discriminant bounds and Hermite–Minkowski. Enumerate all such extensions (no computability bound on the resulting time is needed) and choose one prime outside S for every conjugacy class of each Galois group by an exhaustive Chebotarev search. The resulting finite union T is uniform. The normalized functional is conjugacy-invariant, so if Δ is nonzero on the joint group, some v∈T has Δ_v≠0. This elementary finite comparison is the same principle as [Alpöge–Lawrence, arXiv:2408.11653, §6](https://arxiv.org/abs/2408.11653).

When ρ does **not** occur, v359 implies the joint kernel image C is open; the joint algebraic group contains 1×SO(q). On this factor f=(X−1)^d but Q generically does not vanish at 1, so Δ is nonzero. Consequently one of the finitely many v∈T is a distinguishing Frobenius g₀. Set
    s=max_{v∈T} ceil(d log_l(2Nv)).
Since Δ_v and D_v have the same l-valuation away from l, their nonzero valuation is ≤2s. Write M=Ad W(g₀) on Λ. The characteristic polynomial f=f_{g₀} satisfies
    f(M) ∉ l^(s+1) End(Λ),
because otherwise both eigenvalues of f(M) belonging to the roots of Q_{g₀} would have valuation ≥s+1, contradicting the bound on their nonzero product Δ_{g₀}. Thus there is a primitive or integral X∈Λ with v_l(f(M)X)≤s. This s is available **before** determining the carrier's occurrence status.

## 2. Normal-subgroup congruence bounds

Choose b≥max(2,2a+s+2) with U_b⊂Γ_W. For j≥2 define in the joint compact Galois image
    P_j={g: W(g)∈U_b, A(g)≡1 mod l^j},
    H_j=W(P_j), B_j=A(P_j).
These are normal compact groups in their respective images. If the target does not occur, C∩U_b⊂H_j so H_j is open and each has an element of minimal log depth e_j≥b.

We claim U_{e_j+a}⊂H_j⊂U_{e_j}. Upper containment follows from minimality. Choose log w=l^{e_j} X with primitive X∈Λ. The integral Ad-span condition gives l^aΛ as integral combinations of its conjugates after removing l^{e_j}. Realize the combinations by finite products of conjugates of powers w^c (c∈Z_l, defined continuously in the pro-l subgroup). All lie in H_j. Modulo l^{e_j+a+1}, BCH error has depth ≥2e_j−1≥e_j+a+1, also at l=2 (b≥2a+s+2). Thus H_j∩U_{e_j+a} surjects onto U_{e_j+a}/U_{e_j+a+1}. Powers and closedness imply it contains the whole U_{e_j+a}.

Take a lift h∈P_j with W(h)=exp(l^{e_j+a}X) chosen to witness v_l(f(M)X)≤s. Let f(T)=∑_{i=0}^d c_i T^i with c_i∈Z_l. Form the finite product
    h'=∏_{i=0}^d g₀^i h^{c_i} g₀^(−i).
Both components of h are in deep pro-l principal congruence groups, so its l-adic integer powers exist in the joint group. On A, modulo l^{2j} the product equals 1+f(Ad A(g₀))(A(h)−1)=1 by matrix Cayley–Hamilton. This calculation uses the integral binomial expansion of powers (no logarithm division at l=2). On W the logarithm has leading term l^{e_j+a} f(M)X and BCH error of depth at least 2(e_j+a)−1 > e_j+a+s. Hence h'∈P_{2j}, and e_{2j}≤e_j+a+s. Combining two applications of the depth sandwich yields
    [H_j:H_{2j}] ≤ l^B0,   B0=3(2a+s).
The distinction of the two nontrivial projective eigenvalues is the only use of the Frobenius g₀ in the word construction.

## 3. Eliminate repeated depth-doubling losses

B_j is the intersection of one fixed compact subgroup A({g:W(g)∈U_b}) with the A-coordinate congruence layer j. Hence r_j=dim_F_l B_j/B_{j+1} is nondecreasing and at most m²: the l-power map injects a congruence quotient into its next layer for j≥2. Partition the indices into at most m²+1 constant-r intervals. When r_j=r_{j+1}, the power map surjects onto the next quotient. Given a joint lift in P_{j+1}, compare to the l-th power of a suitable lift in P_j; their A-coordinates agree mod l^{j+2}, and both W images are in U_b. Thus
    H_{j+1} = closure(<H_j^l>) H_{j+2}.
If H_j=H_{j+1}, the pro-l quotient H_{j+1}/H_{j+2} equals its own power-generated subgroup; a nontrivial pro-l quotient has a nontrivial finite elementary abelian quotient. So H_{j+1}=H_{j+2}. Equality propagates forward within each constant-r interval (including the edge to its final next layer where the equal-r assertion applies).

Take j0=max(2,B0+1). In any constant-r interval from j0 onwards, strict drops of H occur only in one consecutive initial block. If the block has more than B0 strict steps, the first doubling window [j,2j] already violates the bound of §2 (each strict step costs at least l). Therefore the whole strict block is contained in that window and its **total index**, not only its length, is at most l^B0. Summing across at most m²+1 intervals gives
    [H_j0: ⋂_{j≥j0} H_j] ≤ l^(B0(m²+1)).
The intersection is exactly C∩U_b: one inclusion clear, the other follows by compactness of nested joint fibers with fixed W-coordinate and A deeper and deeper.

Let e0=v_l(|GL_m(Z/l^j0)|). For any w∈U_b choose any joint lift, and raise it to the finite group order |GL_m(Z/l^j0)|. This kills the A-residue; w powers range exactly over U_{b+e0} by logarithm, so U_{b+e0}⊂H_j0. Every such element raised to l^{B0(m²+1)} belongs to the intersection (normal quotient of that order dividing the bound), and these powers range over a whole next depth subgroup. Thus
    U_κ⊂C,  κ=b+e0+B0(m²+1).
Consequently d_n=[W({g:A(g)≡1 mod l^n}): its intersection with W congruence kernel n] ≥ l^(3(n−κ)) for n≥κ.

## 4. Bounded branch

If ρ does occur, v359's proof gives W as a G_K-subquotient of End(V_l(A)), not merely after a finite extension. Take the induced saturated integral subquotient lattice L' from End(T_l A), transported to W. Scaling L' changes no congruence kernel; arrange L'⊂L and L' not contained in lL. From the integral Burnside span and a primitive vector get l^a L⊂L'⊂L. Congruence A(g)=1 mod l^n implies its conjugation action is congruent to 1 mod l^n on the ambient End lattice and on the saturated subquotient; therefore W(g)−1 takes L' into l^n L'. Using the two inclusions gives W(g)−1 carrying L into l^(n−a)L. For n−a≥2 it follows
    d_n≤[U_{n−a}:U_n]=l^(3a).
Notice this bound uses the full congruence group SO(q), not an unproved exact index for the image Γ_W.

Taking N=κ+a+2 makes the two estimates incompatible and proves the finite-layer criterion.

## Scope and implementation

All constants depend on the fixed target and specified carrier dimension/ramification. Computing T by Hermite enumeration and finding sufficiently deep finite target quotients may be infeasibly expensive, but is effective provided the target's finite quotients are given/effectively computable. No claim that arbitrary input Hecke data already give all these quotients, or that A exists, is made. If a distinguishing Frobenius is already known for an individual nonoccurrence case, it gives a much smaller s directly. Conversely without the uniform finite T step this would only be a negative semidecision; that step is explicit above. The odd and even coefficient primes are both handled by taking all logarithm depths and congruence indices at least 2. No global-priority assertion.

Independent review checked the BCH span, Cayley–Hamilton word, exact compact intersection, monotone congruence dimensions and Frattini propagation. The uniform comparison proof uses the same finite algebra method as the project's earlier v136 and v238, not an assumed new effective Shafarevich theorem.
