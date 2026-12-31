# Complete rational-parameter residual triple classification for Shimura discriminant 14

## Consolidated result

Let F(x)=−x⁴+13x²−128, K_x=Q(sqrt(F(x))), k=Q(zeta_5). Consider the Shimura curve X14: Y²=F(X) and the three points (X,Y)=(x,sqrt(F(x))), together with its translations by a rational three-torsion point and its inverse. Say x is eligible if the indefinite quaternion algebra B14 splits over K_x, equivalently v2(x)≠1 and x is not a 2-adic unit congruent to ±3 modulo 16 (v313). Exclude the degenerate x=0 unless stated separately. All finite rational x are taken in lowest terms.

**Theorem.**
1. Each of the translated pair has full residual projective image A5 over K_x k. The joint image equals A5² except at exactly x=±24/5, where it is a diagonal graph up to automorphism. For eligible x these are precisely the twisted-base-change cases among the translated surfaces; the others are genuine modular QM surfaces. (v322, v335, v338–339, v326.)
2. Away from ±24/5, the full triple has image A5³ over K_x k exactly when the unshifted mark has full A5 image. The complete exceptional set among eligible finite nonzero rational x is consequently the union of ±24/5 and the images of the two explicit rank-one elliptic curves below (restricted to eligible parameters). At ±24/5 the unshifted mark is also full A5 and independent of the common translated residual field: the triple there is A5².
3. Among eligible integers the only full-triple failures are 0, ±4, where the unshifted mark is degenerate/deficient (v322). Over all eligible rationals the exceptional parameter count of naive height at most B is Theta(sqrt(log B)); the two new graph exceptions contribute only a constant number. The discrepancy between integer and rational parameters is thus exact, not merely a cofinite statement.

The first theorem is much stronger than checking infinitely many specializations or proving an unspecified finite exception set. It does not solve generalized Eichler–Shimura for all rational Bianchi forms, nor show that every surface of arbitrary quaternion discriminant can be represented by this triple.

## Unshifted exceptional curves

The two curves and maps from v315 are

    C5:  V²=−5z(z³+24z²+692z−5488),
         x=V(z+8)/(250z).
    C10: V²=5(m−32)(m³−16m²−448m+100352),
         x=V(m³+64m²+2432m+28672)/(2000m²(m+32)).

Their minimal elliptic models have coefficients [1,1,0,−45,−185] and [1,1,0,5,5], both conductor 350, rank one and trivial torsion. The maps extend to the smooth complete curves; only finite eligible x are kept. The proof in v315 obtains the actual five-letter and two-subset quotient maps, rather than merely matching a local branch signature, and excludes the third maximal subgroup F20 by a dyadic obstruction. For a nonzero finite rational x the unshifted quintic is monic and separable. The singleton root z cannot be zero (nonzero constant) or −8 (x would be zero). In the unordered-pair parameter recovery the factor s²+22s+296 has no rational zero. The apparent exceptional case s=−20 in its quadratic remainder gives v=686/15, represented by m=28 rather than the pole m=−32. The conic parameter m cannot be zero by its defining equation. Thus the two displayed rational-image loci cover the singleton and pair stabilizers at every nondegenerate rational x; there is no additional finite affine omission. For x=0 the CM analysis in v315 applies separately.

When the two translated fields have joint A5² and the unshifted field is also A5, any proper subdirect subgroup of A5³ would identify one pair of simple quotient fields. The unshifted field is invariant under conjugation over Q, while conjugation interchanges the translated fields (up to a prime-to-five Atkin–Lehner identification). Identifying it with one translated field would identify both, already excluded. This proves the triple conclusion.

At x=±24/5, the reduced quintic for the unshifted field is x⁵+45x³−50x²+480x−688, S5, discriminant 2⁴·5⁷·29². The common translated quintic by v326 is x⁵+25x³−30x²−16, S5, discriminant 2⁴·5⁵·7²·29². Both restrictions to K_x k contain A5 because that base field is abelian over Q and the sign becomes trivial. The first splitting field is unramified at 7, the second ramified; K_x k is unramified at 7, so they remain different over the base. Simplicity gives independent A5², with the two translated factors linked diagonally. cert.gp verifies the unshifted polynomial and the exact discriminants and groups.

## Proof roadmap, including the difficult rational classification

* [v312–313] Explicit marked genus-one geometry, translations and uniform residual-monodromy argument; correct five higher-genus exception mechanisms.
* [v322] Every nonzero rational parameter has full individual A5 on both translated marks; S4/Pryms, F20 at 7, pair quotient obstruction modulo 167.
* [v324] Exact degree-60 plane equations for the two graph quotient curves, whose sign quotients have genus 3. Interpolation is certified by exact root separation, and independent finite-field checks.
* [v327/v329/v331/v333] Good reduction and normalized counts, geometrically simple nonisogenous Jacobians, explicit canonical plane quartics, exact full symplectic mod-two modules via bitangent fields; non-torsion point differences.
* [v335] Positive quotient: all points lift to a unique explicit double cover, genus-five with rank-one Prym. True/fake Selmer comparison and exact unit calculations certify the rank; transverse first-order Abel–Prym test at 3 proves only one rational point downstairs, x=±24/5.
* [v338] Negative quotient: generalized bitangent descent through a twelve-point permutation module determines the true 2-Selmer dimension three. Rank is two, torsion C2. The one-dimensional global cohomology kernel is rigorously excluded locally, not ignored.
* [v339] Negative quotient: exact Picard arithmetic over Z/9 yields rank-two formal plane, eliminates one residue disk and gives uniqueness at two others; two independent tame Hensel proofs give nonsquare h in remaining disks, hence no finite nonzero rational x. This does not require a full rational-point list on the negative curve.
* [v326] At the sole exception the shift pair is an actual cyclic Morita 3-isogeny, not just projective congruence. Non-CM building-block descent gives twisted classical origin. For other parameters joint residual independence precludes such descent. This argument uses absolute irreducibility of the residual representation to identify stable lattices under a hypothetical characteristic-zero twist.

## Constructive arithmetic and scope

v328 explicitly reduces the Mestre conic over the full marked D14 function field to the fixed quaternion norm conic; v336 gives a direct fixed-field infinite construction over Q(sqrt(-29)) and compact models for three parameters with six distinct genuine conjugate twist classes. v337 determines their minimal odd-part conductor norms. v330–332 compute the exceptional example's exact conductors including the wild dyadic part, using an explicit 3-torsion divisor; v334 identifies the Hecke field Q(zeta_8,sqrt(21)) of degree eight and the corresponding classical modular eightfold over Q, becoming isogenous to the fourth power of the QM surface after the order-eight untwist is killed.

Related primary literature: González–Rotger's X14 model and automorphisms ([2006](https://arxiv.org/abs/math/0612732)), Tu's explicit Shimura coverings and Hecke maps ([2014](https://msp.org/pjm/2014/269-2/pjm-v269-n2-p14-s.pdf)), Lin–Yang's Igusa invariants ([2018](https://arxiv.org/abs/1807.00466)), Schembri's genuine QM modular examples ([2019](https://arxiv.org/abs/1804.07225)), Cremona–Dembélé–Pacetti–Schembri–Voight's rational Bianchi and classical twisted-base-change classification ([2021](https://jvoight.github.io/articles/Example.pdf)), Bruin's genus-three Prym arithmetic and Bruin–Poonen–Stoll generalized descent. Classical results and modular lifting are prior ingredients. A targeted search on 31 December 2026 for the exact D14 rational graph exception and 24/5 found these related works, not the exact family classification, but this is not a complete priority audit; no global first-discovery claim. All precise calculations and dependencies are frozen as above.
