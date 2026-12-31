# A constant Mestre class on the actual full-marked QM22 conic

This is a direct algebraic simplification on the **coarse fully marked conic**, not a claim about all Atkin–Lehner quotient parameters. It also clarifies a possible interpretation issue in a recent published point-counting paper. No contact with the authors or global priority claim is made.

Use the rational conic coordinates of v317 (see the explicit canonical-ring relations in [Genao–Phillips–Saia–Santens–Yin, Counting points on some genus zero Shimura curves, §5.5](https://doi.org/10.1017/S0305004126102187)):

    X=11 f_{4,2}, Y=11 f_{4,3}, Z=f_{4,1},  C: X²+Y²+11 Z²=0.

By their relation r4, f_{6,4}/f_{6,1}=Y/X. The full quotient's Nualart parameter is T=−Y²/X²; Lemma 5.8 identifies the Lin–Yang parameter j=11/[16(T−1)]. Hence on this coarse conic, as a rational function,

    j = X²/(16 Z²),    16j+11 = −Y²/Z².

These identities match the three CM landmarks: T=1 and j=infinity at Z=0; T=27/16 and j=1 at X²=16Z²; T=infinity and j=0 at X=0. By [Lin–Yang, Quaternionic loci in Siegel's modular threefold, Appendix C, Table 7](https://arxiv.org/abs/1807.00466), the generic star Mestre obstruction is (−22j,−11(16j+11)). Its pullback to Q(C) is therefore simply

    (−22,11)

on removing square factors X²/(16Z²) and Y²/Z². The constant quaternion algebra has discriminant 22: the real place is split, the Hilbert symbol at 11 is −1 and all odd primes other than 11 are split; reciprocity gives the remaining ramification at 2. Equivalently (−22,11)=(2,11).

There is also a direct check taking the published Table 7 **top** row at face value. It gives (−22, f_{6,1}(f_{6,2}−11 f_{6,1})). After removing f_{6,1}², the second entry is f_{6,2}/f_{6,1}−11. Relations r2 and r3 give f_{6,2}/f_{6,1}=(11Z/X)². Thus the entry has squareclass 11(11Z²−X²). But

    11Z²−X² = Y²+22Z² = Norm_{Q(C)(sqrt(−22))/Q(C)}(Y+Z sqrt(−22)).

A norm factor is trivial in the second quaternion slot. This independently gives the same constant class. All formulas are identities on a dense open; finite exceptional automorphism and coordinate loci are not covered by this calculation.

For any field K of characteristic zero and any generic K-rational *full-marked* point, the Mestre obstruction consequently vanishes exactly when (−22,11) splits over K. For imaginary quadratic K this is precisely nonsplitting at 2 and 11. This agrees with the existence criterion used in the uniform constructive v392 theorem and does not require Q(sqrt(−11))⊂K. The unmarked star obstruction, of course, is variable on the star parameter line, and the other Atkin–Lehner quotients should not be conflated with C.

**Published-text clarification.** Genao et al., immediately after Proposition 5.10 and Table 7, describe the obstruction on the top curve as nonconstant over a fixed field. The explicit norm identity above shows that the Table 7 top symbol is in fact constant as a Brauer class on the actual coarse fully marked conic. This can coexist with non-split fibers of a chosen model over the star parameter line or a weighted parameter space; the coarse pullback and that conic bundle need not have the same rational-point count. We record the exact algebraic clarification, rather than claiming that their upper bounds or their treatment of other quotients are false. To assess counting consequences one must separately match their precise stack/image and height conventions.

Independent arithmetic review confirmed the two symbol reductions, the explicit norm factor and the special CM parameter normalization. No interpretation of the published height-counting statements is asserted beyond the coarse-curve Brauer identity.
