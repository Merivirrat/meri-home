# v231 — an exact one-parameter canonical plane-quartic family for the last D31 class

For the remaining 2.0.31.1-5050.10-c class (v230), we have reconstructed the entire generic canonical quartic of the original 3-gluing family, not just individual experimental specializations. Its 15 coefficients are explicit polynomials of degree at most 7, recorded in family.json. This is a geometric construction over Q(u); the Serre quadratic twist still matters. It neither decides the final minimum genus nor proves generalized Eichler–Shimura.

## Family and normalization

Let θ²=-31, a=(1+θ)/2 and E: y²=x³+(81648a-2083104)x-70462224a+1134930960. Use its conjugate, and the 93-twist of the Tate order-three-point curve with parameters (u,b), b=(u³-1/10)/27. The short Weierstrass coefficients of the third factor F are

 A_F=-93² (u⁴-24ub)/48, B_F=-93³ (-u⁶+36u³b-216b²)/864.

The v230 canonical degree-three Lagrangian H defines an indecomposable generic principally polarized quotient of E × E^c × F. As there, the sign and twist choices must not be conflated. The algebraic Kummer classes defining the torsion gluing satisfy the constant norm cancellation identically over Q(u). Choose the pullback of the rational differential basis from v229 with M=60: ((ω1+ω2)/2,(ω1−ω2)/(2θ),ωF/60). The first and second period bases are conjugate with the symplectic sign reversal; the third line generator is anchored by the short-point y-coordinate 93 sqrt(93) b /2.

## Why finite interpolation proves the generic identity

The normalized fourth Taylor coefficient Φ of the genus-four Schottky form divided by the elliptic Δ is an integral-Fourier-normalized rational section of Sym⁴ E_Hodge ⊗ det⁸ E_Hodge, proportional to χ_(4,0,8). See v229 for the Fourier and integral q-expansion argument (Cléry–Faber–van der Geer §4 and Prop.10.1; Ichikawa Thm.2). The off-diagonal normalized fourth derivative multiplies a Fourier coefficient by the fourth power of an integral linear form. Dividing by the elliptic Δ, whose first coefficient is 1, preserves integrality. In particular the algebraic tensor extends on the canonical Hodge bundle after semistable reduction; rational coefficients and integrality follow from that q-expansion principle and the normal integral toroidal extension. The nonhyperelliptic canonical curve is the zero locus of this tensor up to scalar, since division by χ9 only changes its scalar.

At any finite place of the function field Q(u), make a finite DVR extension giving semistable models for all elliptic factors and the quotient. All short coefficients are regular in u (over characteristic zero). Minimal invariant differentials are integral multiples of the displayed Weierstrass differentials in this DVR; isogeny pullback on Néron models is integral. The chosen rational basis contains these differential lattices. Thus each rational coefficient c_ijk(u) of the pullback tensor is regular at all finite places.

At infinity put v=1/u and scale x'=v²x,y'=v³y on F. The resulting coefficients are regular since deg A_F≤4, deg B_F≤6. Its differential ω'_F=ω_F/v. In the basis using ω'_F/60, the coefficient of X^iY^jZ^k is v^(8+k)c_ijk(u), since the determinant weight is 8 and the third symmetric-power degree is k. Semistable extension and the same lattice containment imply this coefficient is regular at v=0. Therefore c_ijk is a polynomial of degree at most 8+k≤12. This proves that 13 exact samples determine the family; it is not an extrapolation hypothesis.

For each integral sampled u the rational basis also contains the semistable integral differential lattice at every arithmetic prime: θ is integral and scaling the short F model by M=60 yields integral coefficients. Hence all normalized directional values at integer directions are integers. The integral argument applies to the exact algebraic tensor, rather than rounding values merely because they look integral.

## Independent exact computation

Two separately implemented interval computations (mpmath.iv and native MPFI/MPFR) evaluate 15 integer directions at each of u=-1,-2,...,-13. Every one of the 195 real-value intervals from the MPFI calculation isolates one integer and has imaginary interval containing zero; maximum absolute real rounding enclosure bound (reported to six significant digits) is <1.452×10^-100. The sign of the third generator is checked with a certified wp' series, preserving a coherent rational coordinate system across u. Exact SymPy inversion recovers integral tensors. Interpolating each raw coefficient separately and checking the degree bound gives common factor

 486839016631907582242654761322241167120901219518985011200000000000*(10*u³-1).

The independent mpmath.iv computation gives precisely the same primitive polynomials coefficient-for-coefficient. The 15 primitive coefficient polynomials and all 13 independent certificates are in family.json. The polynomial F_u(X,Y,Z) formed by summing them times the indicated monomials is a smooth quartic over Q(u), as its u=-1 specialization has smooth reduction at 103 (three affine Gröbner checks, smooth.py). For example its Z⁴ coefficient is -3844000(10u³-1)(5400u⁴-11160u²+8649u-1922).

The generic curve has Jacobian geometrically isomorphic to the glued threefold, with the rational Serre twist from v230 determined by the corresponding scalar modular invariant. Smoothness of the generic canonical quartic does not imply that this twist is trivial at any rational u. No rational point on either remaining raw Serre curve has been found.

## Reproduce

Python with mpmath, SymPy, MPFI and MPFR as in v229:
- python generic-worker.py -1 -2 ... -13 (replace ellipsis by all integers)
- python interpolation.py
- python smooth.py

sample-certificates.log is the combined independent replay. The input data are the previously derived E model and constant Tate parameters, not bulk upstream tables.

References: Cléry–Faber–van der Geer, https://arxiv.org/abs/1908.04248; Ichikawa, https://doi.org/10.1515/crelle-2012-0066; Faltings–Chai, Degeneration of Abelian Varieties; Lachaud–Ritzenthaler–Zykin, https://arxiv.org/abs/0802.4017. This is an explicit project construction using established theorems, not a worldwide priority claim.
