# v220 — Bianchi–paramodular occurrence bridge and 166 explicit Weil restrictions

## Scope and status

This is a conditional **positive** implication for genuine rational, weight-two Bianchi systems, plus an unconditional explicit geometric construction for the already strictly identified v217/v219 elliptic models. It is not a proof of the amended paramodular conjecture, nor a proof of general Eichler–Shimura. The theta lift and the forward Weil-restriction construction are classical; no priority claim is made.

Let K be imaginary quadratic, c its nontrivial automorphism, and let pi be tempered cuspidal of GL2(A_K), parallel weight two, trivial central character, rational Hecke traces, with pi != pi^c. Assume its associated two-dimensional compatible system rho has determinant cyclotomic, is strongly absolutely irreducible, and rho and rho^c remain nonisomorphic over every finite extension (the genuine non-Q-curve setting). Take the normalization in which good local polynomial is 1-a_v T+Nv T².

Berger–Dembélé–Pacetti–Şengün, Theorem 4.1, gives a cuspidal GSp4/Q theta lift, weight (2,2), finite generic, holomorphic limit of discrete series at infinity, paramodular level N=|D_K|² Norm(n), with spin local parameter induced from K. Their §3 and §4(d) identify the spin Euler factors and rational Hecke eigenvalues (including local bad-prime signs in the stated setting). The spin Galois system is R=Ind_K^Q rho. It is absolutely irreducible. Restriction to K is rho direct sum rho^c.

## Conditional converse

Assume the amended paramodular occurrence conclusion for this rational theta-lift subclass: an abelian variety B/Q, either a surface with V_l(B) isomorphic to R, or a simple fourfold with End_Q^0(B) an indefinite quaternion division algebra and V_l(B) isomorphic to R direct sum R. Here one may extend coefficient scalars to an algebraic closure of Q_l; equality of good Euler polynomials and semisimplicity imply the claimed representation comparison. Write m=1 or 2 accordingly.

Faltings implies End_K^0(B) after extending coefficients is M_m + M_m; its center Z is an étale Q-algebra of dimension two. We prove Z is split without relying on a comparison across different l. If Z were a quadratic field, take a nonrational integral central endomorphism z. On the two isotypic blocks its eigenvalues are the two distinct conjugates sigma_1(z), sigma_2(z). By Chebotarev choose a prime v of K of good reduction, away from l, with rational a_v != a_cv. The trace of z composed with Frobenius at v is
m(sigma_1(z)a_v + sigma_2(z)a_cv).
It is rational: z extends over the good abelian scheme, and its reduction composed with finite-field Frobenius is an actual endomorphism of an abelian variety, whose characteristic polynomial on the rational Tate module is integral. Taking the nontrivial algebraic conjugation of this rational trace forces (sigma_1(z)-sigma_2(z))(a_v-a_cv)=0, a contradiction.

Thus Z=Q x Q. The two rational idempotents split B_K up to K-isogeny as A x A^c, with V_l(A)=rho^m and dim A=m. They are exchanged by c since rho and rho^c are distinct. For m=1 this is an elliptic realization. For m=2, the division quaternion algebra End_Q^0(B) injects unitally into each factor's four-dimensional endomorphism algebra, so equals it. Strong absolute irreducibility, Faltings over finite extensions and the nonisomorphism assumption give the same geometric endomorphism algebra; A is geometrically simple with full QM defined over K.

Conversely such A/K gives B=Res_K/Q A with V_l(B)=R^m, and End_Q^0(B)=End_K^0(A), as the off-diagonal Hom(A,A^c) vanishes. This is the familiar forward construction. Therefore, under the displayed hypotheses, amended paramodular occurrence on this theta-lift subclass is equivalent to elliptic/full-QM Bianchi occurrence. It remains conditional: proving occurrence for arbitrary such lifts is precisely the missing major step.

## Explicit data (not merely hypothetical)

The strict independent comparisons for v217 and v219 cover 100+232 genuine labels over discriminants -59 and -31. The 332 labels form 166 conjugate pairs, producing 166 Q-simple abelian surfaces B=Res E/Q with End_Q^0(B)=Q. The surfaces are pairwise nonisogenous: within a fixed field restrict the induced system and use distinct source eigenpackets modulo c; between fields the conductors cannot coincide, since 31²*n31=59²*n59 would require 3481|n31, whereas 5001<=n31<=5120. 32 distinct paramodular levels.

For a good split p with primes v,cv, the full spin polynomial is (1-a_v T+pT²)(1-a_cv T+pT²); for an inert p it is 1-a_v T²+p²T⁴. 8,133 good rational-prime spin polynomials are recorded; the underlying signed traces are independently checked for the first 100 ordered K-primes per label (all 332 PASS), along with ideal conductor HNF. The good-prime table is not an all-prime Fourier coefficient table.

Each affine Weil-restriction model consists of two explicit equations in four variables over Q. Substitute x=x0+a*x1, y=y0+a*y1 into the general Weierstrass equation and split into coefficients of 1,a using a²-a+(1+|D_K|)/4=0. These affine charts are dense opens of smooth proper abelian surfaces, not projective equations for the whole surface. The model table gives all 332 E equations, and the Weil model table gives one per conjugate pair.

Inputs: d31.txt, d59.txt and corresponding ordered prime lists, pinned JohnCremona/bianchi-data commit 73d00de01edf963b8ed144f0ac8a9f9460155a96. Reproduce using make-data.py, verify31.gp and verify59.gp (PARI/GP 2.17), lifts.py and weil.py (Python/SymPy). The spin table is split into sequential parts for transport. The global strict original comparisons are in v217 and v219; this independent good trace and conductor check is supplemental, not itself a replacement for their global certificates.

## Primary literature

- T. Berger, L. Dembélé, A. Pacetti, M. H. Şengün, *Theta lifts of Bianchi modular forms and applications to paramodularity*, Theorem 4.1, §3, §4(d), https://arxiv.org/abs/1404.5142 ; published DOI https://doi.org/10.1112/jlms/jdv023.
- Brumer–Kramer, *Paramodular abelian varieties of odd conductor*, revised §8 Definition 8.1, Conjecture 8.2, Remark 8.9, https://arxiv.org/abs/1004.4699. The amended conjecture distinguishes surfaces from QM fourfolds; its full scope is not asserted here.
- P. Schembri, *Examples of genuine QM abelian surfaces which are modular*, pp. 2–3, https://arxiv.org/abs/1804.07225 (v2).
- G. Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*, Invent. Math. 73 (1983), 349–366 (Tate module comparison).
