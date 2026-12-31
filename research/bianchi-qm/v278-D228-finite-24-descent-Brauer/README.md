# v278 — the D228 reverse Hasse failure is a finite 24-descent / Brauer[24] obstruction

This strengthens the unconditional Hasse-principle failure in [v277](../v277-D228-both-mod9-orientations-obstructed/README.md). We show that the failure in the *reverse* orientation is explained by a finite abelian torsor of exponent 24 and hence by algebraic Brauer classes killed by 24. No finiteness of Sha, actual Mordell–Weil generators, or analytic rank assumption is used. This is not a claim that 24 is optimal or that we have explicit central simple algebra representatives.

## Selmer-level proof

Use the notation of v277. The reverse genus-ten curve X/K maps, by the second cusp and its genus-one quotient, to B=Res_(T/K) E_b. The morphism is defined over K by adjunction. Consider the pullback to X of the finite étale commutative torsor [24]:B→B.

If an adelic point (x_v) survives this torsor after some global twist, its local image points on E_b have Kummer classes matching one global class in Sel_24(E_b/T), using Weil restriction / Shapiro. Thus the classes modulo 3 and modulo 8 likewise agree with global Selmer classes. The 3-part maps through the dual isogeny Kummer sequence: [3]=hat φ∘φ on E_b, so a [3]-preimage yields a hat φ-preimage by applying φ. The induced global class lies in the exact nine-element dual-ray Selmer group of v277; its components at 11 and 29 force the same unique character (0,2). The independent finite checks of v277 therefore apply to the local points at 5 and 7 just as they do to a genuine global E_b point.

Apply φ:E_b→E' to the 8-part; since φ is odd of degree 3 it induces an isomorphism of the 8-torsion modules. We obtain c∈Sel_8(E'/T) whose local classes match the actual local image P'_w. The model descends to E_+/F0, with T/F0=F0(i)/F0, and the quadratic twist E_- and isomorphism ι:E_-→E_+ over T are as in v277. Form the corestrictions c_+ and c_- (the latter after transporting to the minus twist), in Sel_8(E_±/F0). Corestriction commutes with local Kummer maps, so these locally come from the equivariant traces α=P'+σP' and β=ι^(-1)(P'−σP').

The certified coarse p=5 test in v277 forces both global classes mod 2 of c_+,c_- to vanish: every local configuration compatible with the forced 3-ray character has both of these quartic Kummer bits zero. No assertion about the Mordell–Weil group itself is required. From 0→E[4]→E[8]→E[2]→0, each global c_± therefore lifts to some u,v in H¹(F0,E_±[4]). They are in Sel_4: locally α,β are divisible by 2 because their mod-two Kummer classes vanish, so choose halves U_w,V_w. The image in H¹(E[8]) of κ₄(U_w) is κ₈(α), and the kernel of H¹(E[4])→H¹(E[8]) consists of the boundary from rational E[2], which is precisely κ₄ of rational 2-torsion by the same short exact sequence. Thus the localized lift is represented by a half, shifting it by that local 2-torsion if necessary. The mod-two reductions of u,v are the globally consistent bits on the two exact Sel₂ lines of v277.

Over T, E'[2](T)=0, so on H¹(T,−) the map induced by E'[4]→E'[8] is injective. The sum of restrictions of the two corestrictions (one transported via ι) is (1+σ)c+(1−σ)c=2c. The composition E'[8]→E'[4]→E'[8] is multiplication by 2. Hence

    res u + ι res v = red₄ c   in H¹(T,E'[4]).

Locally, this implies P'−U−ιV=R belongs to 4E'(T_w). Since the halves satisfy 2U=α and 2ιV=ιβ, 2R=0. At every good finite place used in the sieve its residue thus belongs to

    E'(k_w)[2] ∩ 4E'(k_w).

This is the exact weakened local equality appropriate for a Selmer lift, in contrast with R=0 in the proof for actual rational points. Its finite possibilities are easily enumerated by multiplying all finite-group points by four and retaining those killed by two.

## Exact relaxed 5/7 contradiction

The program brauer-check.gp modifies the independently checked actual projective-fiber algorithm of v277 only at this final equality: it enumerates every allowed residual discrepancy, and every corresponding half, checking both quartic Sel₂ bits. The finite residue groups at rational p=5 each have order 576 and 2-primary exponent 8; at p=7 the four orders are 39,63,48,63 and 2-primary exponents 1,1,4,1 (see brauer-groups.gp/log). The intersections E'[2]∩4E' have size 4 at both places over 5 and size 1 at every place over 7.

| p | allowed pair of half-Sel₂ bits after allowing all residual discrepancies in E'[2]∩4E' |
|---|---|
| 5 | (0,1), (1,0) |
| 7 | (0,0) |

The sets are disjoint, proving no adelic point survives the [24] pullback. With [12] the same proof would allow discrepancies in E'[2]∩2E'; the exact relaxed enumeration returns both p5 bits and all four p7 bits, so **this test does not settle [12]**. It does not prove that some other [12] descent could not obstruct.

By finite-module Poitou–Tate exactness (the same cup-product argument as v273), the failure to survive the finite commutative [24] torsor is equivalent to a nonzero evaluation against some cup product with a global class in the Cartier-dual H¹. Since the torsor is killed by 24, these are algebraic Brauer classes killed by 24. We conclude

    X(A_K) ≠ ∅,     X(A_K)^(Br_1(X)[24]) = ∅.

The algebraic obstruction follows also from Stoll's Theorem 7.1 in [Finite descent obstructions and rational points on curves](https://arxiv.org/abs/math/0606465). This makes the obstruction independent of any conjectural Sha finiteness, just as the full mod-nine nonoccurrence of v277 was unconditional. It applies to the four quadratic-twist labels by the same moduli isomorphism.

## Reproduce

Use the v277 working directory (restore.py regenerates the pinned source input as before), copy these two GP scripts alongside inert-base.gp and execute gp -s 512M -fq brauer-groups.gp and brauer-check.gp. The full root replays are included. All computations enumerate finite residue groups and do not find or assume global points. All other prerequisites and the two independent v277 global-elimination algorithms are in v277.
