# v187 — Uniform non-CM quadratic star-rationality for twenty-two hyperelliptic Shimura discriminants

**Structural obstruction, independent of enumerating Bianchi examples.** For the twenty rank-zero full hyperelliptic level-one Shimura curves below, and also X58 and X93, every non-CM point over an imaginary quadratic field K on the stated full marked curve has rational star parameter. Consequently its conjugate is Atkin–Lehner-related, so the associated geometric QM objects are isogenous. This rules out these full marked geometric realizations for a rational strongly non-dihedral genuinely non-potentially-conjugate-equivalent Bianchi system if the requisite geometric marking exists. It does not prove automorphic nonexistence without a geometric occurrence statement or all generalized ES. No world-first priority claim.

This uses the classical JL identification for Shimura Jacobians, exact central modular symbols, and a finite reduction sieve of effective degree-two divisors. Related methods for **classical modular curves** are developed in Adžaga–Keller–Michaud-Jacobs–Najman–Ozman–Vukorepa [arXiv:2303.12566](https://arxiv.org/abs/2303.12566), §§3.3–3.4, with earlier antecedents. Here is a reproducible adaptation to the quaternionic curves and the non-CM star-rationality question. Padurariu–Saia [arXiv:2401.08829](https://arxiv.org/abs/2401.08829) classifies infinite families of quadratic points; [arXiv:2509.25368](https://arxiv.org/abs/2509.25368) computes low-genus AL quotients. We found no identical all-K-star assertion in targeted review; priority remains open.

## 1. Exact full Jacobian rank-zero scan

Guo–Yang [arXiv:1510.06193](https://arxiv.org/abs/1510.06193), Table1/Theorem C (Ogg), list all24 geometrically hyperelliptic level-one X_D with D>1, and their hyperelliptic involutions are Atkin–Lehner. Classical maximal-order Jacquet–Langlands and Shimura curve cohomological Eichler–Shimura give J(X_D)~_Q J0(D)^new. For each D independently compute the sign+ modular-symbol newspace H (dimension g), the central evaluation functional v on path [0,∞], and the span of v under the transposes of good Hecke operators T_p. Each rational simple newform orbit has multiplicity one; if the span has full dimension, the functional is nonzero on every orbit. Evaluation of the central modular symbol is proportional to L(f,1) after periods, and Galois conjugation propagates nonvanishing. Classical Kolyvagin–Logachev gives rank0 for each such modular factor, hence rank0 of J(X_D)(Q). The exact rational matrix calculation rankscan.gp (native and root independent) gives:
```
D     genus   central orbit rank
26      2        2
35      3        3
38      2        2
39      3        3
51      3        3
55      3        3
57      3        2
58      2        1
62      3        3
69      3        3
74      4        4
82      3        2
86      4        4
87      5        5
93      5        3
94      3        3
95      7        7
111     7        7
119     9        9
134     6        6
146     7        7
159     9        9
194     9        9
206     9        9
```
Exactly20 full rank certificates; no rank claim from the 4 deficient rows alone. This already proves a generic restriction: for a genus≥2 hyperelliptic curve with finite J(Q), Pic²(Q) is finite (empty or torsor under J(Q)). Only the canonical hyperelliptic degree-two class can have more than one effective divisor; every other class has at most one, by uniqueness of the g¹₂ and RR. Thus all but finitely many quadratic fields have no nonhyperelliptic quadratic pair. The stronger all-K non-CM result requires the next finite tests.

## 2. One-good-prime finite divisor sieve

Let X/Q be one of the rank-zero curves with hyperelliptic involution i in W_D and hyperelliptic degree-two class H (in these explicit models, H is a rational class from the double map to the x-line). Compute an integer N annihilating J(Q) from the good reduction orders. For each good p, #J(F_p)=det((p+1)I−T_p) using classical JL; bound every primary torsion separately by reductions of residue characteristic different from that primary. Exact bound table in rankscan.gp/log. Choose p good with p not dividing N, so reduction injects on all rational torsion.

For a quadratic point P over K, D0=P+P^c is a rational effective degree2 divisor. Its class T=[D0−H] is rational N-torsion. If T reduces to zero, injectivity gives T=0, then D0 is hyperelliptic and i exchanges P,P^c (or both fixed special points), so they have the same star parameter. Otherwise D0 and its reduction are each the unique effective divisor of their noncanonical degree-two class. Enumerate **all** noncanonical rational degree2 effective divisors on X/F_p, retaining only those annihilated by N after subtracting H.

Two sufficient checks on each retained finite divisor Dbar:
 - Some nontrivial Atkin–Lehner w fixes Dbar as a divisor. As w(H)=H, the torsion classes wT and T have the same reduction; injection gives equality, and uniqueness of the effective noncanonical divisor gives wD0=D0. Therefore w exchanges P and P^c (same star) or fixes both (CM; nontrivial Atkin–Lehner fixed points are CM).
 - The class [Dbar−Hbar] has order dividing2. Then 2T=0, so i acts as −1 on J and fixes T; uniqueness gives iD0=D0, same conclusion. This works without individually identifying the rational torsion element or rational lifts of the finite divisor.

This is a finite proof even though not every retained finite class need lift. It is not an assumption that every finite point gives a rational point.

## 3. Independent finite arithmetic results for twelve larger cases

Take equations and w maps directly from Guo–Yang Tables2–5. For D95 the printed involution exponent x^6 is incompatible with the degree16 polynomial; the exact reciprocal identity gives x^8 and the two lifts differ by hyperelliptic involution. This is checked symbolically not assumed. For a chosen rational root a of f mod p, L=f'(a)≠0, use monic odd model F(X)=L^(-2) X^(2g+2) f(a+L/X), original x=a+L/X, y=L Y/X^(g+1). Independent Python enumerates all monic u of degree1,2, all v of degree less than u with u|F−v², including repeated roots, irreducible quadratics, and original points at infinity. These are exactly noncanonical reduced Mumford pairs (degree1 gets additional Weierstrass basepoint). Binary Cantor scalar multiplication checks [N]=0, then the actual support multiset over F_p² is evaluated under both lift signs of the other nontrivial AL x map; otherwise doubling checks 2tors. Every polynomial is verified squarefree at p and p∤DN. Root implemented elementary polynomial and quadratic-field arithmetic independently of native implementation. Exact table (canonical class omitted):
```
D    p   N    all divisors   retained   AL-stable   residual 2tors   bad
35  11   48       171           3           3            0           0
39  19  112       410          10           6            4           0
55  23   16       494           8           4            4           0
87  19   40       716          12           4            8           0
95  17  240       240          12           4            8           0
111 13  304       172          12           4            8           0
119 11  144       152          14           2           12           0
134 29   51      1423           6           6            0           0
146 17  444       480           8           2            6           0
159 19   72       536          14           2           12           0
194 17  294       566          16           8            8           0
206 19   78       268          10           2            8           0
```
All twelve full curves pass. Each line is an exhaustive exact proof of non-CM star rationality for ALL imaginary quadratic fields in the specified full marked moduli problem, not only finite examples. See orbit_sieve.py with all source polynomial equations, parameters, Cantor operations, finite checks and independent output. This is especially useful for genus up to9, where explicit global torsion-divisor enumeration would be much harder.

## 4. The other rank-zero cases, and D58

For D26 and38, v181/v183 give the exact rank-zero elliptic quotient whose rational group is trivial; conjugation negates its image, yielding rational star. D51,62,69,94 were proved by the Pic² reflection criterion in v184 (trivial group or a positive determinant reflection/no-real quotient). For D58, despite the full Jacobian having one positive-rank factor, the rank-zero elliptic quotient E2 in v184 forces star rational. These are rigorous all-imaginary-quadratic marked statements.

For D74 and86, use genus-two quotient by (j,y)→(−j,y), with s=j², from Guo–Yang Table3:
 D74: f(s)=−2s⁵+47s⁴−328s³+946s²−4158s−1369,
 D86: f(s)=−16s⁵+245s⁴−756s³−1506s²−740s−43.
By classical JL, the quotient Jacobian is the two-dimensional factor of S2-new(D) identified from exact T3 polynomial t²−3t−1 (74) or t²+t−5 (86); p3 full Euler polynomials X⁴−3X³+5X²−9X+9 and X⁴+X³+X²+3X+9 uniquely identify those Hecke-stable orbits. Exact plus modular symbols central evaluations [2,2] and [−6,−4] prove rank0. Good reduced group orders p3,5,7 respectively (3,39,36) and (15,15,36), torsion order divides3. Explicit nonzero reduced rational Mumford divisors:
 D74: (u=s²+6s+73, v=56s+488),
 D86: (u=s²+30s+17,v=−816s−464).
Check u divides f−v². Their degree-two effective divisors are noncanonical, so classes nonzero, torsion group C3 exactly. Each rational degree-two divisor is canonical, or one of these classes or its negative, the latter with same u. In the first case s rational. In the second cases D74 has s=−3±8i, norm73, impossible s=j² in imaginary K by norm-square; D86 has s=−15±4sqrt(13), outside every imaginary quadratic K. Hence these two all-K results too. See quotient74-86.gp.

For D93, despite the full Jacobian rank-zero scan deficiency, the quotient by w3 has genus3. With Guo–Yang Table3 model x²=−4s²−6s−9, y²=(3s³−7s²−3s−1)(3s³+s²−3s−9) (the printed t in the first cubic is s in this coordinate), the product Z=xy yields C:Z²=−(4s²+6s+9)(3s³−7s²−3s−1)(3s³+s²−3s−9). This is Hecke-stable, classical JL factor of dim3 at level93 with T5 polynomial t³+2t²−5t−2, as identified by exact p5 Euler polynomial X⁶+2X⁵+10X⁴+18X³+50X²+50X+125. Exact plus modular symbol central evaluation [1,1,0] nonzero on the simple factor, rank0. Good Jacobian orders at p5,7,11,13,17,19,23,29: [256,256,1792,1792,6016,5696,17152,32128], hence bound64. At p19 the independent same Mumford enumeration on C (no extra AL map required) gives 293 noncanonical degree2 divisors, only one retained, of order2. Thus every rational conjugate pair on C is a hyperell fiber or two Weierstrass points, the latter lifting to CM points on X93 (branch roots x=0 or y=0). This proves non-CM rational s also in this deficient case. Scripts quotient93.gp and orbit_sieve.py last row.

Combining all twenty rank-zero discriminants with D58 and D93 yields the stated 22 discriminants:
 26,35,38,39,51,55,58,62,69,74,86,87,93,94,95,111,119,134,146,159,194,206.
D57 and82 remain outside this assertion. This is a restriction on full marked geometry for non-CM, not on all imaginary-quadratic rational points (special CM points may survive), not a universal no-go for all D, and not an unconditional automorphic nonexistence theorem. The v186 D6 genuine geometric family is a contrasting positive construction.

Reproduction: `gp -q rankscan.gp`, `python orbit_sieve.py`, `gp -q quotient74-86.gp`, `gp -q quotient93.gp`. Native 6.2 and independent root exact arithmetic, literature adaptation explicitly credited.