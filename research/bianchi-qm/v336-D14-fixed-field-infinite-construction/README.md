# A completely certified infinite construction over the fixed field Q(sqrt(-29))

This builds on the fixed-field rank-two description and cofinite reflection theorem of v312–313, the uniform individual residual image theorem v322, the graph mod-three obstruction v327, and the exact universal Mestre matrix v328. The new constructive combination avoids an ineffective list of residual exceptions: every generated parameter is in a certified good residue class, and genus-two models are obtained by direct substitution, not by searching invariant or Hecke tables.

Set s²=−29 and consider the genus-one quartic over Q

    29w²=x⁴−13x²+128,

with rational point (1,2). Its Jacobian is the −29 twist of J14, namely E: v²=u³+754u²−288463u. The point P=(-841,13456) has infinite order: good reductions at 11 and 13 have orders 12 and 18, so torsion order divides 6, but 6P is not zero (independently checked exactly in infinite.gp). The curve and quartic have good reduction at 3. The order of E(F3) is 6. Therefore the rational points obtained by translating the origin (1,2) by arbitrary n(6P), n∈Z, give a sequence of distinct quartic points with x reducing to 1 modulo 3. The explicit formula can be implemented using the standard González–Rotger identification from v312: over Q(s,i), i²=−1, put U=2iY−2x²+13, V=2iUx on J14, with Y=s w. Translate by (u/(−29),v/(−29s)), where (u,v)=n(6P) on E, then invert by x=V/(2iU), Y=(U+2x²−13)/(2i). The i-conjugate identification differs by translation by the rational two-torsion point; this cancels in the group translation. The s-conjugate reflects the curve by w14 and carries the translating point to its negative, so the resulting x,w are rational. infinite.gp independently checks the first two nontrivial parameters and their valuations at 3. Some n may hit a pole of the coordinate formula; the smooth projective model extends it, and finite exceptional singular-covariant parameters can be omitted by exact algebraic tests.

For each x thus constructed with v3(x)=0 use Y=s w in the torsion-translation formulas

    X_+=2(7x+Y)/(x²+4),
    Y_+=14((4−x²)Y+x(44−3x²))/(x²+4)².

The full marked point (X_+,Y_+) yields t=X_+/4 and r=Y_+/4 for the universal Gram certificate of v328, 16t⁴−13t²+8=−r². One fixed norm-conic point suffices throughout this field:

    (-77r/5,3rs/5,1)

on the small diagonal form. The polynomial matrix and the explicit cubic covariant give a genus-two curve over K by substitution. We perform the exact check of nonzero discriminant and invariants; away from finitely many excluded exceptional automorphism or singular parameters the marked descent is preserved. The non-CM full-QM theorem of v322 gives individual projective A5 over K(ζ5) for all nonzero rational x. The graph test mod 3 of v327 then gives joint independence A5² for **every** v3(x)=0. Hence the corresponding marked surface with full quaternion multiplication is genuinely non-twisted-base-change and modular, by the Caraiani–Newton lifting and residual-image argument as in v313. This is an unconditional certified sequence in a fixed K, rather than one depending on knowing an ineffective finite set of exceptions. Infinitely many x remain after the finite exceptional algebraic parameters are discarded; each t has finitely many preimages. The full geometric QM implies non-CM compatible Hom lines, so if two surfaces are in the same geometric isogeny class they become K-isogenous after a quadratic twist. Faltings's isogeny/Shafarevich finiteness for principally polarized varieties then gives finitely many geometric isomorphism classes per such twist-isogeny class; hence infinitely many distinct classes are produced. The previous theorem already established infinitude abstractly: the additional value here is the exact residue-controlled construction and direct equations.

## Three explicit tests

The rational quartic has points above x=1, 152/7, 437/118, with w=2, 4232/49, 30353/118² respectively, all 3-adic units. reconstruct.gp gives the explicit integral sextics in models.txt using H of v328 and the fixed conic witness. It reduces their ideal content using the norm-lattice shortest vector; in a nonprincipal ideal the norm quotient is used to clear denominators, which changes only the chosen scalar quadratic twist. An independent integer-transvectant calculation confirms all three sets of absolute Igusa invariants and nondegenerate covariant determinant. cert.gp checks that the geometric reduced automorphism group is trivial from a good mod-p six-branch-point stabilizer computation, so the marking is preserved up to scalar twist. All three are explicit genus-two models in K with the desired full QM.

As a separate simple arithmetic witness to non-twisted-base-change, the good split-place Morita traces of the displayed models are (2,9) at 31, (3,0) at 11, and (-1,-2) at 31 respectively. Each pair of squares differs. At the common split prime 31 the three unordered square-trace signatures are {4,81}, {4,25}, {1,4}; hence all three are pairwise distinct even up to twist and conjugation. Together with their conjugates this gives six distinct genuine twist classes with explicit models. The script checks squarefree reduction as well as point counts. The displayed models' discriminant support is not a conductor computation, and no Bianchi catalogue label or global novelty claim is made.

Replay from this directory:

    gp -fq reconstruct.gp     # regenerates models.txt (remove old file first)
    node verify-invariants.js
    gp -fq cert.gp
    python trace-witness.py
    python twist-separation.py
    gp -fq infinite.gp
