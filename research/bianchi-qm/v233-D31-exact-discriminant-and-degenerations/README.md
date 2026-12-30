# v233 — exact discriminant and geometric degeneration locus of the generic D31 quartic

This is a purely algebraic independent check on v231 and v230. Let f_u(X,Y,Z) be the primitive 15-coefficient quartic of v231. Directly computing the homogeneous resultant of its three partial derivatives gives

 Res(f_X,f_Y,f_Z) = -2^122 3^39 5^24 31^36 101 (10u³-1) P9(u)^14

where

 P9(u) = 10077696000000 u⁹ - 80705548800000 u⁸ + 156399543360000 u⁷
         - 96960150738000 u⁶ - 32349474144000 u⁵ + 69265755212400 u⁴
         - 28534081960800 u³ - 13464936180 u² + 2659075544880 u - 489014528231.

This is exactly the primitive degree-nine polynomial in the original vertex Serre curves of v230. Both P9 and 10u³-1 are irreducible over Q. Consequently **every finite rational parameter u gives a smooth plane quartic over Q**. This is not a proof that the rational Serre twist is trivial, nor that the target Weil restriction is a factor for a rational parameter.

## Exact resultant method

Use the Macaulay resultant formula for three cubic forms at homogeneous degree 3+3+3−2=7 (Macaulay, see the exposition in Giovanni Staglianò, A package for computations with classical resultants, Thm.1.8). There are 36 monomials. For each monomial select its first variable divisible by the third power and multiply the corresponding partial derivative by the quotient monomial. The rows of the 36×36 matrix are their coefficients; the 9×9 extraneous matrix is the principal submatrix indexed by monomials divisible by two distinct variable cubes. Its determinant is not identically zero. The homogeneous resultant is the quotient of determinants.

Each matrix entry is a polynomial in u of degree ≤7, so the numerator determinant has degree ≤252 and the denominator degree ≤63. Evaluate the numerator at all 253 distinct integers from -126 to 126, with exact integer determinants, and interpolate exactly by the a priori degree bound. Direct denominator determinant has degree 35; the numerator interpolated degree is 164. Exact polynomial division and factorization yield the displayed degree-129 identity. No modular approximate factorization, probabilistic sampling, or analytic rounding is used in this calculation. A second exact implementation with reversed monomial order and the *last* possible variable cube, and different arithmetic in SymPy, verifies the resultant at u=1/7,-5/13,159. The polynomial identity follows from the certified degree bound and the 253 exact samples, not from these three spot checks.

## Actual singular fiber types

Over Q[u]/P9, the leading X⁴ coefficient is invertible. Divide the quartic by it; solve for a possible square of a ternary quadratic with leading X² coefficient 1, by matching X³Y,X³Z,X²Y²,X²YZ,X²Z². Reducing all 15 coefficients modulo P9 rigorously proves that the entire quartic is this conic squared. Its symmetric matrix determinant is nonzero in the degree-nine field. Thus these nine parameters yield doubled smooth conics, precisely the expected canonical degenerations at the hyperelliptic locus. The doubled conic itself is not the hyperelliptic smooth genus-three model.

Over Q[u]/(10u³−1), the coefficients of Z⁴,YZ³,XZ³ vanish and [0:0:1] is a singular point. The binary quadratic tangent form in X,Y has nonzero Hessian determinant (its exact residue in the cubic field is in fibers.log), so it is an ordinary node. This analyzes all finite exceptional parameters by the exact resultant; the fiber at infinity is not treated here.

The agreement between the arithmetic Serre degree-nine polynomial and the purely algebraic resultant factor is an additional independent consistency test for the generic χ_(4,0,8) computation. The exponent 14 agrees with the classical weight relation between the canonical quartic discriminant and χ18 after removing the common cubic factor. The resultant by itself does **not** recover the Serre squareclass (the P9 exponent is even). In particular the two rank≤1 rational-point problems of v230 remain open. No claim of worldwide priority.

Reproduce from this folder:
    cp ../v231-D31-generic-canonical-quartic-family/family.json .
    python build.py
    gp -q disc-interp.gp
    gp -q constant.gp
    python verify.py
    python fibers.py

Macaulay formula reference (primary computational exposition, Theorem 1.8): https://msp.org/jsag/2018/8-1/jsag-v8-n1-p03-s.pdf .
