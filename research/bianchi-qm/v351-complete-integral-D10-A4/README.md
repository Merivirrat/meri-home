# Complete fixed-root exclusion for the D10 mod-3 pencil, and all integral joint images

**Result.** At every finite rational parameter t of v316, neither conjugate four-line quartic has a root in K_t(zeta_3), where K_t=Q(s), s²=−2(51t²−2t+26). This concerns the mod-*3* projective line quartic of v343, not the earlier two-division quartic of v177. Together with the independent cubic norm and ratio calculations v346/v348, it gives a complete joint residual classification for all integer t: the projective restrictions over K_t(zeta_3) are both A4, with joint group A4×A4 unless t=0 or 1. At 0 and 1 the two quartics coincide and the joint group is a diagonal A4. In the descent-eligible integral parameters only 0 is exceptional (1 is excluded by the local-at-five criterion). Thus all other eligible integers yield the genuine modular full-QM10 packets by v316. This does not determine the nonintegral rational common-quotient exceptions.

## 1. A rational secant on an explicit intersection of quadrics

The pencil parameter is t=(A'−1)/(B'−1) for affine marked coordinates A'=(u+t)/u, B'=(u+1)/u, with u=(-2t−1+s)/53. In particular u is neither zero nor rational, so A' and B' are nonzero, T=(A')²+27=(4−(B')²)/2 is finite and not 0,2,27, and B'−1≠0 (T=0 would imply s-field Q(zeta_3), excluded in v316). The four-line quartic is

    x⁴+30x²−16 y x+225+48y = 0,   y=108/T−4.

A root x would force y=(x²+15)²/(16(x−3)). The values x=3,−1,5 and x²+15=0 are impossible under these nonspecial conditions. Factoring gives

    T = 1728(x−3)/((x+1)²(x²−2x+33)),
    (A')²= −27(x²+15)² / ((x+1)²(x²−2x+33)),
    (B')²=4(x−5)²(x²+10x+105) / ((x+1)²(x²−2x+33)).

Consequently U=9(x²+15)/((x+1)A') and V=B'(x+1)U/(2(x−5)) lie in K_t and satisfy the smooth intersection of quadrics in projective (x,h,U,V):

    Q1 = U²+3(x²−2xh+33h²)=0,
    Q2 = V²+3(x²+10xh+105h²)=0.

The original point lifts with h=1, and t=N/D where

    N=9(x²+15h²)−(x+h)U,
    D=2(x−5h)V−(x+h)U.

Q1,Q2 have no simultaneous real point, including at h=0. Hence P=(x,1,U,V)∈C(K_t) is nonrational and has a distinct conjugate P^c; their joining line L is defined over Q. Each restriction Q_i|L is a binary quadratic vanishing at both points, hence they are proportional; Q1|L is not identically zero since real zero locus of Q1 is only its vertex. Therefore L lies on a nonzero pencil quadric λQ1+μQ2 for some rational [λ:μ]. Since the marked t is rational, N−tD vanishes at both conjugate points of L and is proportional to Q1|L. Thus the coefficient rows of Q1,N,D restricted to that rational line are linearly dependent. We will exclude this for every possible L.

## 2. All possible rational pencil quadrics

A nonsingular rational four-variable quadratic form containing a rational projective line is hyperbolic, so its determinant is a square. Singular pencil forms have determinant zero and are included. Here the determinant is 36 λμ(8λ+5μ)(λ+4μ). If μ≠0, after X=8λ/μ this is a square precisely when X(X+5)(X+32) is a square. Thus just the rational points of E:Y²=X(X+5)(X+32) are needed, rather than a general quadratic-point search.

We give an elementary exact rank/torsion certificate: for 2-isogeny descent with x-kernel, E has a=37,b=160; the dual has a'=−74,b'=729. The possible squareclasses on E have support {−1,2,5}; its three nonzero rational 2-torsion points give the four-element subgroup {1,−5,−2,10}. Any extra class forces class 2, which would solve n²=2m⁴+37m²e²+80e⁴ with coprime integers m,e. Its right side is 2 mod 3 for all primitive local pairs, impossible. On the dual, negative x gives negative cubic, hence the possible classes are 1,3. Class3 would solve n²=3m⁴−74m²e²+243e⁴. If exactly one of m,e is odd its residue is 3 mod 8; if both odd its residue is 12 mod16. Thus it is impossible. The rank formula 2^r=4·1/4 proves r=0. At good 7,11,13 direct point counts are all 12, giving torsion order dividing12. Adding the verified torsion points (−8,24) and (0,0) generates all 12, and exact rational x coordinates are 0,−8,−20,4,40,−32,−5 together with infinity. (torsion.gp verifies all additions; the order-six point has triple (−32,0).)

So λ/μ is 0,−1,−5/2,1/2,5,−4,−5/8,infinity. At 0 and infinity the real zero set is just a vertex, at 1/2 and 5 the form is positive definite, so none carries a rational line.

At −5/2 the equation is 5U²+9(x−5h)²=2V²+360h². Mod5 first forces V,x−5h divisible by5 (since 2/9 is a nonsquare), and mod25 then U²≡72h²≡2h² mod5, forcing U,h divisible by5. This contradicts primitivity. At −5/8 the singular quadric 5U²=8V²+9(x+15h)² has no rational point off its vertex, since mod5 both V,x+15h are divisible by5, forcing U divisible by5 as well and hence impossibility of a primitive nonzero triple. Consequently no rational projective line lies on it.

Only the split quadric λ/μ=−1 and the rank-three split cone λ/μ=−4 remain.

## 3. All projective rulings, then finite congruence obstructions

At −1, use p=V−U,q=V+U,r=6h,s=6(x+6h), so pq+rs=0. All rational lines on a smooth split quadric are rank-one matrix rulings of [[p,r],[-s,q]]: write

    (p,r,−s,q)=(ac,ad,bc,bd).

Fix [a:b] or [c:d] in P¹(Q), letting the other vary. Substitution into the coefficient matrix of Q1,N,D restricted to the line gives determinant respectively

    (17a²+3b²)(243a⁴+32a³b−18a²b²−b⁴)/576,
    (3c²+17d²)(3c⁴+54c²d²+32cd³−153d⁴)/576.

The positive quadratic factors cannot vanish. The first quartic has no projective root mod 5, the second none mod11. This includes each infinity chart, since primitive integer projective coordinates always reduce to a projective point.

At −4 the cone is V²=4U²+9(x−3h)², and every line on a rank-three cone over a nonsingular plane conic joins its vertex to a point of that conic. The entire conic is parameterized by

    V=(a²+b²)c, 2U=(a²−b²)c, 3(x−3h)=2abc, h=d,

with [a:b] fixed, [c:d] varying. The determinant is

    108(a²+b²)(3a⁴+4a³b−36a²b²−4ab³+b⁴).

Again its quartic has no projective root mod5. The symbolic substitutions, all coefficient matrices, rank-descent congruences and full projective finite tests are reproduced in pencil.py, pencil.log. No missing affine chart or bounded-height assumption.

Thus no K_t-root is possible. If the quartic has a point fixed by the image H over M=K_t(zeta_3), then H≤A4 has that root fixed. If H has a nontrivial order-three element it fixes exactly one root, and normality of H in the image over K_t forces that unique root to be K_t-rational. If H is trivial or contained in a subgroup V4, its cyclic cubic quotient is trivial; the Kummer class r of v343 is a cube in M. For rational t this would imply both norm and ratio cube conditions; for integral t this is already impossible by v348. The unconditional fixed-root statement over K_t itself holds for *all* rational t. To conclude the stronger no-fixed-root statement over M for all rational t, a trivial H case must be excluded independently: if H=1, the full group over K_t has order at most two and acts by a transposition or trivial (since its determinant-sign quotient must be nontrivial when K_t excludes zeta_3). It then has a K_t-rational fixed root. The same applies to H containing no order-three element and having a fixed root, since nonidentity double transpositions in V4 fix no root. This proves the asserted M-root exclusion, while allowing V4 without fixed roots for nonintegral t.

## 4. Integer parameters: complete joint group

For integers t the class r cannot be a cube in M: cubicity would descend to K_t (degree divides two), and the quotient of its two conjugate cubes would be a cube in K_t, ruled out by v348. Thus each H has nontrivial C3 quotient, and by the no-root result it is A4 and not C3. With both projections A4, v343's Goursat/Kummer criterion and v346/v348 prove joint image A4² except t=0,1. The marked T is rational at t=0,1, as follows either directly or from u_++u_−=−2(2t+1)/53 and u_+u_−=(2t²+1)/53: equality of (1+t/u_+)² and (1+t/u_−)² is equivalent to t=0 or t=1. Their quartics therefore coincide; the joint image is the graph of an isomorphism A4. No other exception is asserted for nonintegral rational parameters.

This completes the integer residual problem for the specified pencil but does not claim universal forward Eichler–Shimura or historical priority. Reproduce using Python 3/SymPy and PARI/GP 2.17.

The independent affine elimination in independent/ reproduces the four determinant-pencil possibilities and excludes the remaining three coordinate charts with different quartic equations. It agrees with the projective proof above; its exact rank and modular checks were replayed. The projective approach independently covers every rational line without omitting infinity.
