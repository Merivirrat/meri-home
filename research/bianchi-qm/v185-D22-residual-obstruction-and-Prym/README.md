# v185 — D22 full marked inverse, residual V4/fixed-root obstruction, and elliptic Prym

This extends arithmetic level-two inversion to the genus-zero full Shimura curve X22, where broad rationality of all marked quadratic points is false. In this particular full marked moduli problem, every nonspecial non-CM point over an imaginary quadratic field with residual image contained in V4 or with a quartic fixed root has rational star parameter. The remaining full A4 branch has a concrete elliptic Prym rank criterion. No new D22 Bianchi surface or general ES theorem; no worldwide priority claim.

## 1. Arithmetic full marked curve and level-two polynomial

Use Nualart Riera's thesis (Uniformization of Shimura curves, §4.2, Prop6.17) and Genao et al, *Counting points on some genus zero Shimura curves*, DOI [10.1017/S0305004126102187](https://doi.org/10.1017/S0305004126102187), §5.5, Table5 and Lemma5.8. The star coordinate T=t22+ has CM−3,−4,−11,−88 values 27/16,1,∞,0 and Lin–Yang j=11/[16(T−1)]. Thus CM−3,−4,−11,−88 correspond to j=1,∞,0,−11/16. Full X22 genus0, two elliptic points order2 and four order3, Atkin–Lehner w2 fixes CM−4, w11 fixes CM−11, w22 fixes CM−88.

The canonical ring relations provide the exact arithmetic square marks without guessing a constant twist. Write r=f6,1/f6,4 and v=f6,5/f6,4 in the notation of §5.5. Relations r17+r19 give v²=−11(1+r²); Eq(5.9) gives j=−11r²/[16(1+r²)]. Thus
  A=11r/(4v), B=11/v satisfy A²=j, B²=−11−16j.
These two distinct rational squareclasses are independent over Q(j), giving the full degree-four marked field Q(A,B) and full conic 16A²+B²=−11. This uses the ring relations and not the potentially inconsistent individual action labels of modular forms in that table.

Apply positive normalizer S4 conjugation argument as v145/v181. At j0 w11 representative sqrt(−11) lies in unramified quadratic subfield of dyadic division algebra and (1+sqrt(−11))/2 integral; hence scalar mod2 and no S4 inertia. At ∞ order4 above CM−4 maps to 4-cycle because square is nontrivial order2 in norm-one quotient (same as v183). At j1 norm-one elliptic order3 gives 3-cycle. At j=−11/16 w22 odd dyadic valuation gives transposition. The four-point quotient ramification contributions 3+2+1=6 yield genus0. Rational total pole and unique triple/simple roots above j1 normalize to x=0 triple, x=4 simple. The remaining critical point x=3 must have j=−11/16. This determines
 **Q_j(x)=x⁴−4x³+16(1−j)**,
 discriminant −2^16(j−1)²(16j+11), matching the arithmetic sign field B²=−11−16j. The constant level-two splitting formula for nonspecial full maximal-order marked objects follows as in v145. Full level genus11 by degree12 over X22 orbifold; partition cover genus2, edge cover genus5. As usual, coarse moduli point alone need not provide a K-defined object.

## 2. Partition curve and V4 residual branch

Shift x=z+1, giving z⁴−6z²−8z+13−16j. Put paired sum square =4v. The cubic partition resolvent is
 v³−3v²+(4j−1)v−1=0,
 discr=−16(j−1)²(16j+11).
Using A²=j set X=1/v,Y=2AX, then E44:Y²=X³+X²+3X−1. Using B²=(v−4)(2v+1)²/v set U=B/(2v+1), so U²=1−4X. Substitution V=8Y gives the marked partition curve
 **V²=−U⁶+7U⁴−59U²−11**.
Its other elliptic quotient is (q,w)=(1/U²,V/U³) with w²=−11q³−59q²+7q−1, scaled monic E44b:y²=x³−59x²−77x−121. GP exact rank0 and trivial torsion over Q. A point over an imaginary quadratic K traces to O on E44b, hence q is rational. It follows U², X, v, and j=Y²/(4X²) are rational on the nonspecial locus. Exceptional denominators correspond to rational parameters or excluded fibers.

In particular a full marked point whose residual cubic partition field is trivial (mod2 image contained in V4) has all three v_i in K, so the above argument applies separately to all three: all v_i rational. The discriminant of their rational split cubic is positive at nonspecial j, forcing −11−16j>0, B rational, j<−11/16, A imaginary, K=Q(sqrt(j)). The 2-division splitting field is K(sqrt(v1),sqrt(v2),sqrt(v3)) by the paired sums of the depressed quartic; hence it is **multiquadratic over Q**. This yields a field-only obstruction as well as geometric conjugate isogeny in the V4 residual branch. It does not state a general automorphic twist-base-change theorem.

## 3. Fixed-root branch (residual C3 or trivial), using a genus-two modular factor

Let a root r of Q_j be K-rational. From j=1+(r⁴−4r³)/16 the marks give
 A'²=r⁴−4r³+16, B'²=−r²−2r−3,
 with A'=4A, B'=B/(r−3) since r⁴−4r³+27=(r²+2r+3)(r−3)². The degree-four quotient of the level curve is genus3, a biquadratic fiber product over r. Its Jacobian is isogenous over Q to the genus1 quotient from A'² (Jac E88:y²=x³−4x+4, rank1) and the genus2 quotient
  D: y²=−(r²+2r+3)(r⁴−4r³+16)
     =−(r−2)(r²+2r+3)(r³−2r²−4r−8).
A point on the full marked fixed-root branch gives a point on D/K. We prove its Jacobian rational rank0 and torsion C2, rather than infer this from finite Euler factors.

**Classical Jacquet–Langlands identification.** The genus3 root quotient is the canonical Shimura curve with level at 2 equal to the inverse image of C3 in O_2^*/(1+2O_2)=A4; this is the point stabilizer in the standard four-point action. The group contains central units and has full norm image Z_2^* (already Nrd(1+2O_2)=1+2Z_2=Z_2^*; Corbett [arXiv:1706.04988](https://arxiv.org/abs/1706.04988), Lemma3.1), so no extra connected-component or central-character factor. At 11 level is maximal units, at other finite primes maximal hyperspecial, with weight2 at infinity. The local JL conductor formula a=l+1 for a degree2 division algebra (Corbett Lemma3.2 and JL preservation) gives at 2 exponent≤3, at11 exactly1. A representation restricting trivially to V4=U_D(1)/U_D(2) has local exponent≤2; a nontrivial character of C3 has no C3 invariants, and the trivial representation corresponds to the maximal-unit level22. Thus the only nontrivial local type in the root quotient is the standard 3-dimensional A4 representation (nontrivial on V4), with C3-invariant multiplicity one. More precisely D_2^× is generated by O_2^× and one uniformizer; the standard A4 representation is preserved up to isomorphism by its outer conjugation, and an irreducible representation has at most one copy on restriction (Clifford theory, cyclic quotient). Classical JL with the Shimura curve cohomological Eichler–Shimura correspondence identifies its Jacobian factors over Q with the weight-two newform factors of conductor88, each at most once. Exact GP dimensions S2-new(22)=0, S2-new(44)=1 (nontrivial C3 character excluded), S2-new(88)=3. The root quotient genus is3, so all the latter dimension occurs. This is the classical JL theorem for Shimura curve Jacobians, not the conjectured Bianchi reverse ES.

The unique rational level88 factor E88 has a3=−3. The genus2 quotient D has exact good p3 characteristic polynomial X⁴−X³+2X²−3X+9, not divisible by the E88 polynomial X²+3X+3. Therefore J_D is the other, quadratic coefficient field level88 newform factor, with T3 polynomial X²−X−4. Exact modular symbol on its two-dimensional plus subspace over Q:
 M=msinit(88,2,1); H=msnew(M); C=H[1]*msfromhecke(M,[[3,x^2-x-4]],H);
 vector(matsize(C)[2],i,mseval(M,C[,i],[0,oo])) = [−2,−4].
This certificate proves that the rational central evaluation functional on this simple Hecke orbit is nonzero; hence the newform has nonzero central L-value (each conjugate, by algebraicity) and the modular abelian factor has rank zero by classical Kolyvagin–Logachev. This is not a numerical approximation to L or a finite Euler-factor comparison alone.

**Exact torsion.** Good reductions at p3,5,13 have Jacobian orders8,16,208, hence torsion order divides8 (verify prime-primary using a different residue prime). Rational 2-torsion dimension1 from the factorization of the hyperelliptic polynomial into linear, quadratic and cubic factors (include infinity appropriately via an odd model). The nonzero class is the pair of branch roots of r²+2r+3 minus the canonical divisor. Transform r=2+176/x, Y=x³y/176 to monic odd-degree
 Y²=x⁵+96x⁴−28·176x³−35·176²x²−10·176³x−176⁴.
The unique rational 2-torsion reduces at3 to Mumford (x²−1,0). Mod3 f=x⁵+x³+x²+x−1; exhaust all eight reduced Mumford pairs. The four 2-torsion pairs (1,0),(x+1,0),(x−1,0),(x²−1,0) double to identity and other four (x²+x−1,±(x+1)),(x²−x−1,±1) all double to (x+1,0), not (x²−1,0). Independent exact polynomial Hensel doubling and Cantor reduction in torsion.py proves that the unique rational 2-torsion is not twice a rational torsion element (good reduction injects 2-primary). Thus no order4 and J_D(Q)=C2.

For every quadratic P on D, its trace divisor P+P^c has degree2 and rational class either canonical or the unique noncanonical class represented by the pair of r²+2r+3 branch roots. In genus2 every noncanonical effective degree2 class contains exactly one divisor, by Riemann–Roch, while the canonical series is the hyperelliptic one. In canonical case r is rational. In noncanonical case r²+2r+3=0 implies j=−11/16, the excluded special CM fiber. Consequently every nonspecial non-CM imaginary quadratic full marked X22 point with a quartic root in K has j rational. Together with the V4 result this leaves **only full A4 mod2 image** as a possibility for geometrically non-isogenous conjugates in the stated moduli problem. This is conditional only on being in the full marked object class, not on generalized ES itself. No assertion that all such automorphic systems already have geometry, or that rational j by itself proves automorphic descent.

## 4. Elliptic factor criterion in the remaining A4 inverse

Over the cyclic cubic residual field L, prescribe an anti-squareclass d with square norm. v=d h² is equivalent on the partition model to W²=d(1−U²). The bidouble cover yields the character quotient genus3
 Z²=d(1−U²)(−U⁶+7U⁴−59U²−11)
   =d(U⁸−8U⁶+66U⁴−48U²−11).
Its even coordinate S=U² yields genus-one quotient Z²=d(S⁴−8S³+66S²−48S−11), binary invariants I=3072d²,J=−442368d³, Jac is E88^d:y²=x³−4d²x+4d³ after rational scaling. The other quotient of the even octic has genus2. Over L the three conjugate elliptic maps pull back nonzero differentials in the three distinct nontrivial V4 characters, exactly as in v184, so no identically-zero trace annihilator. Thus rank E88^d(L)<3 provides a genuine ordinary factor Chabauty criterion (with explicit local work still needed). If the genus-one quotient has no L-point, use the degree-two divisor and P→[2P−D] into its Jacobian. This isolates a fixed elliptic factor in the genus11 inverse and does not require a known target j.

Reproducible scripts: `python identities.py`; `gp -q modularity.gp`; `python torsion.py`. Independent native best 6.2 and root checks of classical local-global level argument, exact modular symbols, group sizes, complete torsion doubling, and formulas. Primary sources above; no worldwide priority claim.