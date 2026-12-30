# v229 — two explicit genus-three plane quartics, rigorously reconstructed by vector-valued Siegel modular forms

The exact existence certificates v227 and v228 for 2.0.31.1-5058.1-a and 2.0.59.1-1044.1-a (a 3-isogenous neighbor) are now upgraded to **explicit smooth plane quartic equations over Q**. These are reconstructed by the canonical quartic vector-valued form chi_(4,0,8), not inferred solely from numerical curve periods or finite Euler factors. Independent MPFI/MPFR interval arithmetic and arithmetic integrality of the vector form certify every coefficient. Classical reconstruction and modular-form theorems are attributed; the concrete two specializations are project results, no worldwide novelty claim.

The earlier minimum-genus theorem continues to give 191/192 exact classification (65 at genus 2, 59 at genus 3, 67 at genus 4). This version supplies the actual explicit lower-genus curves for the latest two cases; it does not resolve the last genus 3 versus 4 label.

## The equations

Coordinates X,Y,Z in the scaled rational canonical differential basis. D31:

3512 X⁴ + 8928 X³Y - 13248 X³Z + 15376 X²Y² - 142352 X²YZ - 119714 X²Z² + 92256 XY³ - 276768 XY²Z + 126108 XYZ² + 243084 XZ³ + 238328 Y⁴ - 261392 Y³Z + 651558 Y²Z² + 2511868 YZ³ + 1195163 Z⁴ = 0.

D59:

36200 X⁴ - 66080 X³Y + 102890 X³Z + 668352 X²Y² - 3002982 X²YZ - 2492547 X²Z² - 1113920 XY³ + 4281630 XY²Z - 2269140 XYZ² - 3586960 XZ³ + 8215160 Y⁴ - 29414450 Y³Z + 33469815 Y²Z² + 105815320 YZ³ + 44164445 Z⁴ = 0.

A separate interval computation using mpmath.iv obtained the same D31 equation and the D59 equation after replacing Z by -Z (the alternate sign of the F-period basis). The latter coordinate change is defined over Q.

## 1. Canonical form from the Schottky modular form

The v227/v228 principally polarized threefolds are actual Q-Jacobians, not their Serre twists. Their chi18 values are nonzero, so the curves are non-hyperelliptic. Cléry–Faber–van der Geer, Prop. 10.1, identifies the meromorphic Teichmüller form chi_(4,0,-1)=chi_(4,0,8)/chi9 with the universal ternary quartic, up to a nonzero scalar. Thus evaluating chi_(4,0,8) in the rational Hodge basis gives the canonical plane quartic up to a scalar.

Take the raw genus-four Schottky form
J8 = 16 sum theta_even^16 - (sum theta_even^8)^2.
Its first nonzero Taylor term on H3 x H1 in the off-diagonal vector z has degree four; it is the vector-valued cusp form chi_(4,0,8) times the elliptic discriminant Delta (up to choice of normalization). We use the normalization in which the fourth coefficient in the direction z=t w is multiplied by 4!/(2*pi*i)^4 and divided by Delta of the elliptic factor. This normalization is chosen to make its Fourier coefficients integral, and any scalar normalization does not change the quartic.

Indeed the Fourier coefficients of the raw Schottky form are integers: its theta powers expand with integral signs (the characteristic constant phase disappears in eighth and sixteenth powers), and full Siegel translation invariance gives the standard half-integral symmetric Fourier support. On a Fourier term, the normalized fourth directional derivative in the off-diagonal variables multiplies the coefficient by (sum_{i=1}^3 k_i w_i)^4, k_i=2T_{i4} integers. Taking the leading elliptic Fourier coefficient (Delta=q+...) yields integral vector Fourier coefficients. There is no division by small primes from the differentiation because the 4! factor is included. This supplies a rational integral Fourier normalization of the vector form.

For arithmetic integrality use Ichikawa, *Vector-valued p-adic Siegel modular forms*, Theorem 2 (also stated verbatim as the q-expansion module test in his 2017 exposition §2.5). It applies to the polynomial representation Sym^4 standard tensor det^8, with full level N>=3 over Z[1/N,zeta_N]. For every p choose N prime to p and pass to a finite extension with level structure. The integral Fourier coefficients force the form to be an integral section of the Hodge tensor bundle on the integral model. It extends to a section of the canonical Hodge tensor bundle on a smooth toroidal compactification: over characteristic zero this is Koecher's principle; in the integral normal toroidal model the boundary is horizontal (relative normal crossings), so no vertical divisor is hidden wholly in the boundary. Regularity on the open and on the generic-fiber boundary, tested in codimension one, yields the canonical extension. Equivalently this follows from the arithmetic q-expansion principle on the canonical extension. Pullback by the extended Torelli map of stable curves identifies the Hodge lattices of the Jacobians. These standard theorems are the integral foundation for the ensuing rounding, not an assumption that the rounded coefficients look rational.

## 2. A containing rational Hodge lattice

Let theta=sqrt(-D), M=843 (D31) or 783 (D59), and use the q-pullback basis

Omega+ = (omega1+omega2)/2, Omega- = (omega1-omega2)/(2 theta), OmegaF = omegaF/M.

It is rational and contains the integral model differential lattice at every finite place after splitting K: omega1=Omega+ + theta Omega-, omega2=Omega+ - theta Omega-, and the third differential is that of the integral scaled Tate F model. Over any finite semistable extension the minimal invariant differentials of the elliptic factors are integral multiples of the respective model differentials. Therefore their Néron Hodge lattice is contained in the span of the chosen basis over the local valuation ring. Pullback q^* sends the Néron differential lattice of the quotient threefold integrally into the product lattice, by the Néron mapping property. Hence the chosen rational basis contains the Néron Hodge lattice of the quotient; this stronger containment (not merely a determinant inequality) implies every coordinate of an integral Sym^4 Hodge tensor det^8 section is integral in the chosen basis. The canonical vector form therefore has **integer coefficients** in this rational coordinate system.

The normalization in the analytic period basis is (2*pi*i)^(4+3*8) times det(Aperiod)^(-8) and polynomial argument Aperiod^-1(X,Y,Z), as dictated by Sym^4 and determinant weights. Since 28 is divisible by 4, this scalar uses (2*pi)^28. For our quotient lattices the scaled det(Aperiod) is -A1 A2 A3/(18 theta M), from the same U determinant 1/9 as v227.

## 3. Independent 900-bit interval evaluation

quartic-mpfi.py computes the normalized fourth Taylor coefficient without finite differences. It uses the same certified primitive periods and marked 3-lines as v227/v228. For the genus-four theta sum at tau3 x i, the off-diagonal direction contributes powers of the quantity m3 dot w times m4. Expand the exponential through order 4, using exact multinomial coefficients and the factorial divisors; combine theta powers by convolution to obtain the fourth coefficient of J8.

As in v227, the special quotient-period matrix decomposes the 3-dimensional moment sums into three one-dimensional sums by splitting the third integer index modulo 3. Each moment of order k<=4 has a certified Gaussian tail: the ratio of successive absolute tail majorants is bounded above by (1+1/L)^k exp(-c(2L+1)) <1, L=N+1-|shift|. Thus the first-term majorant divided by one minus this ratio bounds each tail, for both signs of the summation index. The code checks the bound and adds it as a rectangle to the complex interval. Delta(i)=q product(1-q^n)^24 is evaluated with a certified logarithmic product tail bound. All operations on intervals are native MPFI 1.5.4 / MPFR 4.2.2 at 900 bits, as in the independently checked v227 wrapper. The first-period AGM error and Weierstrass wp line identification checks are the same as v227.

Evaluate in 15 integer directions (i,j,4-i-j) for i,j>=0, i+j<=4. In this interpolation grid the quartic monomial evaluation matrix is invertible (checked exactly using SymPy). Each directional value is a priori an integer by §2. The interval encloses exactly one integer, with imaginary part enclosing zero. Exact integer recovery then exact rational matrix inversion reconstruct all 15 integer coefficients, and removal of common integer gcd gives the two primitive plane quartics printed above. All enclosures and gcds are in quartic-mpfi.log and quartic31/59.json. The result is rigorous because of the arithmetic vector-form theorem and the integer-lattice argument, not merely because two numerical implementations agree.

## 4. Independent curve checks

The projective equations are smooth over Q by exact Gröbner checks of the quartic and its derivatives on all three affine charts. At smooth good rational primes, independently count plane projective points directly in finite fields (not using a Jacobian routine). The predicted degree-six polynomial is the product of the spin quartic of the strict old elliptic model and the quadratic Frobenius polynomial of the exact F complement. The C++ finite field implementation uses explicit irreducible polynomials of degree 2 and 3; Newton's identities give predicted counts.

The checks include 81 F_p counts through 199, 20 F_{p²} counts through 47 and 9 F_{p³} counts through 19. All 110 counts match, including all coefficients of the nine full degree-six Euler polynomials (by three traces and the functional equation). These are independent sanity checks of the explicit equations. The global identity of the Jacobians follows from the Serre and canonical-vector-form proof, not from the finite checks alone.

Reproduce: Python / MPFI / MPFR as in v227: python quartic-mpfi.py; python prep-check.py; gp -q euler.gp > euler.log; python counts-input.py > counts-input.txt; g++ -O3 count-plane.cpp -o count-plane; ./count-plane < counts-input.txt > counts.log.

## Primary references

- Cléry, Faber, van der Geer, *Concomitants of Ternary Quartics and Vector-valued Siegel and Teichmüller Modular Forms of Genus Three*, §4, Proposition 10.1 and §7, https://arxiv.org/abs/1908.04248.
- Ichikawa, *Vector-valued p-adic Siegel modular forms*, J. Reine Angew. Math. 690 (2014), Theorem 2, https://doi.org/10.1515/crelle-2012-0066; the author's explicit q-expansion principle exposition §2.5, https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/2036-04.pdf.
- Faltings–Chai, *Degeneration of Abelian Varieties*, canonical Hodge extensions on toroidal compactification.
- Lachaud–Ritzenthaler–Zykin, https://arxiv.org/abs/0802.4017, and the separately verified v227/v228 Serre obstruction certificates.
