# Finitely many useful bounded-degree parameters in a fixed Lefschetz pencil

We extend the fixed-prime finite-exception theorem v371 from K-rational fibers to fibers defined over a varying extension of bounded degree. The extension discriminants need not be bounded. The extra input is a simple gonality lower bound from primitive monodromy and Castelnuovo–Severi.

Let C->P¹_K and U,g,delta,p,G be as in v371, with full geometric Sp_{2g}(F_p), g>=2, p>=7, and delta nonseparating simple nodes. Let D be a positive integer and impose

    p>2D,    delta(p−2)/p >= 4D.

Fix a strongly absolutely irreducible rational weight-two Bianchi target as in v359 with residual projective image containing PSL2(F_p).

**Theorem.** The set of algebraic t in U(Qbar) of degree <=D over K for which the target projective residual field over K(t) has nonabelian intersection with the specialized p-power torsion field over K(t) is finite. The same conclusion holds if the nonabelian intersection is asserted over any auxiliary F/K of degree <=D containing t.

Furthermore, suppose for arbitrarily large n one can find F_n/K of degree <=D and t_n in U(F_n) such that

    F_n L_n subset F_n(Jac(C_{t_n})[p^infty]),

where L_n is the target projective mod-p^n field over K. Then the target actually occurs in an abelian carrier over a finite extension and hence over K, in the sense of v359. No uniform height bound or discriminant bound is required. Finite-level containment in randomly chosen fibers is not itself guaranteed.

## Gonality of the maximal-subgroup covers

In the notation of v371, over K'=K(mu_p) each maximal proper subgroup H of Sp defines a connected cover Y_H of P¹ of degree d=[G:H] with

    genus(Y_H) >= 1−d + d delta(p−2)/(2p).

We first show d>=p. The kernel of the transitive coset action is a proper normal subgroup of Sp; since Sp is perfect with simple projective quotient, this kernel lies in its center of order two. An element of order p therefore acts nontrivially, and any nontrivial order-p permutation has a p-cycle. Thus d>=p>2D.

The extension of geometric function fields Kbar(Y_H)/Kbar(P¹) has no proper intermediate field, since H is maximal in its geometric Galois closure G. Suppose a second map f:Y_H->P¹ over Kbar has degree m<=2D. Its rational function cannot lie in the base field of the cover because then its degree would be a multiple of d>2D. The two maps therefore generate the full function field jointly. Castelnuovo–Severi gives

    genus(Y_H) <= (d−1)(m−1) <= (d−1)(2D−1).

But the above lower bound and delta(p−2)/p >=4D give

    genus(Y_H) >= 1−d+2Dd > (d−1)(2D−1),

a contradiction (difference at least 2D). Hence the geometric gonality is greater than 2D. The classical Frey bounded-degree criterion, as discussed in [Ellenberg–Hall–Kowalski, Theorem 9](https://arxiv.org/abs/1008.3675), implies that each Y_H has only finitely many geometric points of degree <=D over K'. Indeed infinitely many bounded-degree points would give a nontrivial abelian translate in a symmetric power by Faltings' theorem, forcing a map of degree <=2D.

## Specialization and the projective target

For F/K of degree <=D, the extension F K'/K' has degree <=D<p. The residual projective target still has full image PSL2(F_p) over F K': the image over K' is simple PSL2(F_p), and a proper subgroup of index less than p would yield a faithful action on fewer than p letters, impossible for an element of order p. Thus intersecting the target residual field nonabelianly over F forces the full target group over F K' as a quotient of the specialized image. As in v371, it cannot be a quotient of a full Sp specialization, including deeper pro-p congruence kernels.

Hence t has proper specialized image in G over F K' and lifts to some Y_H over F K'. This is a point of degree <=D over K', and there are only finitely many such points by the gonality argument. The images of the finitely many maximal subgroup covers give a finite set of t in Qbar, independent of the possibly infinitely many fields F. The same proof takes F=K(t) for the minimal-field assertion.

Now suppose the displayed full target layers are captured for arbitrarily large n. The corresponding t_n belong to the finite set just obtained. Some fixed t_0 occurs on an unbounded subsequence n_j. Write K_0=K(t_0), J=Jac(C_{t_0}), M=K_0(J[p^infty]). Each F_{n_j} contains K_0 and satisfies [F_{n_j}:K_0]<=D, and

    K_0 L_{n_j} subset F_{n_j} M.

Consequently [K_0 L_{n_j} : K_0 L_{n_j} intersect M] <= D for an unbounded sequence of depths, by base change. The fixed-carrier criterion v359 over K_0 distinguishes bounded relative degrees from growth on the order of p^{3n}; this subsequence already forces occurrence over a finite extension of K_0. Weil restriction and the rational trace/end-algebra argument return to K. One can instead take the product of the Weil restrictions of the finitely many eligible Jacobians over their minimal fields.

## Remarks

The numerical inequality is sufficient, not claimed optimal. For D=1 it is stronger than the genus-only condition of v371, which is why the two results are stated separately. The bounded-degree argument concerns a *single* fixed pencil with its specified mod-p geometric monodromy and fixed delta; it does not cover arbitrary varying families, large D with p fixed and small delta, or a special Hecke subfamily with smaller geometric image. It is a quantitative geometric rigidity restriction and an occurrence implication, but does not produce the intersections. Unlike a height-based extension-field argument, its finiteness does not require bounding the heights of the parameters or the discriminants of their fields. Related general bounded-degree specialization results in the cited literature are not claimed as new here.
