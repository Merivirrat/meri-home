# v255 — Both level-four bases and all four Weil-pairing orientations for the D31 mod-eight target

This release completes the *orientation existence* classification for one previously solved source target, 5050.10-c over Q(sqrt(−31)). It does not list every rational point on the positive genus-five curves, does not prove generalized Eichler–Shimura, and adds no new strict catalogue label.

v253 reconstructed, using the pinned Hecke source only, a distinct mod-four reference E and a relative mod-eight Shapiro class D in the residual cubic T. The two possible symplectic lifts of the fixed mod-four frame differ by the residual discriminant squareclass. One had a global point obtained by a blind search and yielded the exact degree-three isogeny neighbor of the old v219 model. The other was rigorously excluded over K_v=Q₂ at v=(2,a).

## Second level-four base

The discriminant sign-twist E′=Δ⊗E admits the explicit anti-isometry at level four, of multiplier 3 mod4, given in Bruin–Doerksen Cor. 7.4 and Chen Lemma 3.1. Run the identical relative trace-defect computation with this second reference E′. It has the same absolutely irreducible residual module, and remains mod-four congruent to the system as a GL-module. It gives two further possible lifts, covering the remaining Weil-pairing multiplier classes. This construction uses no old target curve when building E′ or its relative lift.

Working in Chen coordinates on the second reference, the search can be normalized by writing t′=Δ·t. For each of its two relative classes, compute the good-prime square/zero tables and enumerate primitive parameters (u+va)/w in the finite box of radius256. Exactly one survivor on the positive class is found:

    t=(239+29a)/36   (normalized),   t′=Δ(239+29a)/36.

The recovered parameter has an explicit verified square root over T; the compact formula of v253 reconstructs a curve with exact conductor HNF [1010,315;0,5], norm5050, and all 100 signed Hecke inputs. The resulting curve is exactly K-isomorphic to the earlier independently strict v219 vertex. The scaling is (−2886725a−87913475)/27. The earlier successful class from v253 gave the *other* degree-three isogeny vertex, so the two constructions genuinely produce two different isomorphism classes. The exact strict characteristic-zero link is from those isomorphisms, not from finite trace matching.

The negative orientation on the second reference is excluded *at all heights*: v=(2,a), K_v≅Q₂, and the nine disks in opp-obstruction.gp cover the entire projective line. The finite subdivision local squareclass test excludes all of them.

Independent root audit opp-norm-audit.gp avoids needing any T-local square test. The relative norm of each radicand is computed by a 3×3 multiplication determinant over K. In the infinity chart u≡0 (mod2), the norm has valuation6 and normalized unit5 mod8. Finite t≡1,3 (mod4) likewise have valuation6 and unit5. Finite t≡2,6 (mod8) have valuation12 and unit5. Remaining finite t≡0,4,8,12 (mod16) have valuation17, hence nonsquare. Expanding the norm polynomial at the respective center plus modulus·x, every nonconstant coefficient has valuation strictly greater than the center valuation+2. Therefore the norm stays nonsquare on the entire disk. The six-disk proof for the first base is in v253. Together the two proofs exclude two of the four orientations without height restrictions.

All four mod8 multiplier possibilities have now been checked for existence for this exact target and the two explicit base identifications: two positive, two impossible. Normalization of the target pairing itself is a choice. Relative to the first positive pairing, the two positive multiplier types are {1,3} because degree-three isogeny induces a multiplier-three isomorphism on 8-torsion; the negative pair is {5,7}. Do not interpret this as a global claim about all rational points of the two surviving curves, or other Bianchi targets.

## Reproduce the source-only computation

Python 3, C++17 and PARI/GP 2.17, no additional packages. Run GP=gp python fetch-source.py to download and verify the pinned source blob e8184ca38685d359c49a0d0cbdd11a3147bdd66e; optionally supply a verified local copy. Then GP=gp python run.py. The program dynamically regenerates the blind mod-four reference parameter, the second reference, the Hecke lift class, local residue tables and the bounded survivor. It calls opp-compare.gp only after completing the inverse, and then runs two independent local obstruction checks. Full upstream trace rows and locally generated tables are not distributed.

Priority: Chen [*Families of elliptic curves with the same mod 8 representations*](https://arxiv.org/abs/1405.6385), Thm 1.1 and Lemma 3.1, and [Bruin–Doerksen](https://arxiv.org/abs/0902.3480) for the known congruence varieties and sign-twist anti-isometry. The contribution is the direct source inverse on both bases, exact global comparison with the two distinct vertices, and the local exclusion certificates. This is not a claim of first construction of these moduli curves.
