# Partial tower intersection is sufficient in the Steinberg variable-carrier criterion

Here we strengthen v364 by removing the requirement of complete containment at the input depth. If a varying geometric carrier captures only a positive proportion of the logarithmic projective tower, then a shorter *complete* target tower is automatically captured. The only new ingredient is the elementary normal-subgroup filtration of the prime-power projective group. This is not a method constructing the carrier.

Assume the hypotheses of v364: p>=5, rho:G_K->GL2(Z_p) with cyclotomic determinant, residual absolutely irreducible, and a primitive unipotent inertia element at one place v not above p. Let L_n be its projective mod-p^n splitting field. Let A/K be any abelian carrier, M=K(A[p^infty]), and put d_n=[L_n:L_n intersect M]. For v364 also assume A semistable at v of toric rank one.

The target projective image G_n sits between PSL2(Z/p^n) and PGL2(Z/p^n): modulo p its image contains PSL2(F_p) because two primitive conjugate unipotents with transverse residual lines generate SL2(F_p). The closed commutator image has trivial determinant and reduces to all SL2(F_p) by perfectness. The integral lifting argument of v365 (a lift of a primitive unipotent, raised to the p-th power, gives a nonzero first congruence vector, with conjugates spanning the three-dimensional simple adjoint module; p powers propagate) proves the claimed inclusion at every depth.

## Exact shape of a nonabelian intersection

Write U_i=ker(PSL2(Z/p^n)->PSL2(Z/p^i)), 1<=i<=n, and U_n=1. The analogous projective PGL principal congruence subgroup is the same U_i for i>=1, because 1+pZ/p^n consists of squares. Each layer U_i/U_{i+1} is the three-dimensional trace-zero F_p module, under conjugation by PSL2(F_p), which is irreducible for p>=5.

Let N be any normal subgroup of G_n. If its reduction mod p is nontrivial, that normal image contains PSL2(F_p): the only proper normal subgroups of the two residual projective groups are the socle or identity. The commutator [N,PSL2(Z/p^n)] is in N intersect PSL2(Z/p^n) and has full simple residual projective image, since PSL2(F_p) is perfect. Any subgroup of PSL2(Z/p^n) with full residual image is all of it: the finite-depth version of the same integral lifting proof applies (a lift to SL2, including both central signs, is surjective modulo p, then the transvection computation and successive p-power layers apply until depth n). Therefore the quotient G_n/N is abelian.

Otherwise N lies in U_1. If N is nontrivial choose its minimum congruence depth k, so N subset U_k but N not subset U_{k+1}; if N=1 set k=n. When k<n the image of N in U_k/U_{k+1} is nonzero and is stable under the full residual PSL2, so is the entire three-dimensional module. For j>=1 the p-th power map on U_j/U_{j+1} identifies it with U_{j+1}/U_{j+2} (when the latter exists), by expansion of (1+p^j X)^p. This lifts the full image to every deeper layer. The resulting subgroup N has the full order of U_k, hence N=U_k.

Apply this to N=Gal(L_n/L_n intersect M), which is normal because both fields are Galois. We obtain the exact dichotomy

* If the intersection is abelian then N contains PSL2(Z/p^n).
* If the intersection is nonabelian, then there is a unique k in {1,...,n} such that

      L_n intersect M = L_k,
      d_n = p^(3(n−k)).

In particular the intersection cannot be a strange mixture of congruence levels. Its relative degree directly gives the captured complete depth k=n−(log_p d_n)/3. The statement remains true if M is any Galois extension of K, finite or infinite; no assumptions on the carrier image besides its Galois nature are needed.

## Apply to varying carriers

For the weight-one rational integral target in v364, let B_A be the explicit threshold from that theorem (including the Gaudron–Rémond dimension/height term and the fixed comparison prime set). If the intersection is nonabelian and

    p^(n−(log_p d_n)/3) > B_A,

then v364 applied at k gives an actual elliptic curve realizing rho. Equivalently d_n < (p^n/B_A)^3 suffices, with the nonabelian intersection condition. This is an effective **partial-overlap** recognition criterion. In a sequence of carriers A_n, let k_n=n−(log_p d_n)/3 at each nonabelian intersection. It suffices to have k_n tending to infinity together with

    g_n^5 log(2g_n) + g_n^3 log max{2,h_F(A_n)} = o(k_n).

For example, if the captured intersection has logarithmic size at least epsilon times n at a fixed epsilon>0, the original subcritical-in-n growth condition of v364 still suffices. Full containment at depth n is not required; the unrelated places of bad reduction remain unrestricted. This avoids treating incomplete tower overlap as a computational failure when it actually captures many full layers.

No universal existence or priority claim is made. The missing step is still to prove such a partial tower intersection for geometrically produced carriers. The normal-group argument is independent of the geometric height bound and can also be used as a group-theoretic preprocessing step in other inverse constructions.
