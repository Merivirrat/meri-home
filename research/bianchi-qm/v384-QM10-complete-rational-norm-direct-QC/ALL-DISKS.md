# Stronger, standalone proof: no three-descent or high-genus cover is needed

This removes a premise of the original direct height note. Keep only the independently certified cubic-field elliptic rank and the two genuine Mordell–Weil points from v346. There is NO dependence on the genus-3, 4, 9 or 17 curves, on the full four-line cubeclass sieve, or on its label involution.

If ord₅(z)<0, multiplying the equation by z⁻⁶ gives unit residue −243=2 mod 5, a nonsquare. Thus z is integral. The five affine residues give possible z only 1,2,4, with respective Y residues ±1,±2,±2, all nonzero. At each of these disks and at all three embeddings h_i, 1−h_i z is a unit: the only rational residue with h_i z=1 is z=3, which is not attained. Therefore e(P) is a finite integral point and has nonzero reduction. ψ₂ is a unit automatically since the residue groups have odd orders. The unit tests on F and G in the division-polynomial formula hold at all the centers, as the independent finite computation explicitly checks. The paragraph proving restricted integrality and a degree≤2 reduction for Φ/5 on z=1+5u applies verbatim on the disks z=j+5u (use any lift of Y guaranteed by Hensel). The formula is independent of the square-root sign since Y↦−Y negates the elliptic point, the Néron functions and the quadratic global form are even, and the elementary correction depends only on z. For direct verification, the order-two coefficient denominator [d(P)] is needed only at the three global calibration points, not at any z in a disk.

Every true rational point must have Φ/5 ≡2 mod 5 (the unique non-p local constant computed using the mod-32 dyadic condition; equivalently the known point z=1). The following exact evaluations give Φ(j+5u)/5 mod5, in order u=0,1,2,3,4:
 
* j=1: 2,4,1,3,0.
* j=2: 0,3,4,3,0.
* j=4: 1,1,0,3,0.

The values in the last two rows never equal 2. Because Φ/5 is a restricted integral power series, its value modulo 5 only depends on u mod5, so this excludes EVERY rational point reducing to those two z residues, independently of degree bounds. On the first row the reduction of (Φ−Φ(1))/5 is 2u as a polynomial by the proven degree bound. Strassmann excludes all but its known zero. This proves the exact rational-point and t classifications without using any prior specialization sieve.

Exact computational replay: all5.py (self-contained Python, Z/25[ω] and elliptic ψ recurrence); independently, gp -fq -s 500M logs.gp height.gp eval.gp all5.gp (PARI's division polynomials, extra precision). Both output the same three rows. The supplemental dyad2.py independently checks all odds mod32 with arithmetic in the other unramified quadratic ring: precisely the classes 3 mod4 are excluded there, and all classes 1 mod4 give the order-two component. No file in the first frozen package changed.
