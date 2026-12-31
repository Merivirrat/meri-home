# A two-case reciprocal descent, without auxiliary Hilbert-90 choices

Let K=Q(s), s²=−n with n positive squarefree. For d∈{6,10} write m=2 or 5, respectively, and δ²=−d. Assume the finite primes of d do not split in K and take a generic full marked K-point. In d=6 use [4:3A:B] on x²+3y²+z²=0, so A²=j and B²=−27j−16. In d=10 use A²=8j−27, B²=4(1−4j). The two source sextics f are those of [Baba–Granath, Theorems 3.14 and 4.8](https://doi.org/10.4153/CJM-2008-033-7). Use s_BG=δ A and t=2 B² for d=6, or s_BG=δ B/10 and t=A²/5 for d=10. When n=d the corresponding source f is already over K. Otherwise write σ for δ↦−δ.

As in MODEL.md the quaternion (−d,m) has finite discriminant d, and in K(δ) there is an explicit norm-m element b. Use the single rational quadric R²+dS²−dmL²+mnZ²=0 and set T=dL²−nZ² and
\[
 b=[-dLS+sRZ+(LR+sSZ)\delta]/T.
\]
The proof of equivalence, impossibility of Z=0, and polynomial height bound are exactly those in MODEL.md, replacing 10,5 by d,m. In particular dm cannot be a Q(δ)/Q norm since d is a norm and m is not. No further conditions on b are required.

In case 6 set r=Bb and η=1; in case 10 set r=b/A and η=δ. If R0=Nr and e=+1 (case 6) or −1 (case 10), then the source formula gives
\[
 f^\sigma(x)=e\,x^6R_0^{-3} f(R_0/x).
\]
Here R0=t or 1/t respectively. The sextic over K is simply
\[
 G(X)={\eta\over r^3}\sum_{i=0}^6 f_i r^i(\delta+X)^i(\delta-X)^{6-i}.
\]
Indeed σ inverts (δ+X)/(δ−X); the sum transforms by e(r^σ/r)^3, while the prefactor transforms by the reciprocal. This is a geometric twist of the stated source equation, and in d=10 may be a *different K-quadratic twist* from MODEL.md or its explicit K=sqrt(−5) control. In both cases the marked field k_O⊂K already, so once G is defined over K its non-CM Jacobian carries full quaternionic endomorphisms over K by Baba–Granath Prop.3.18 and its discriminant-ten analogue following Thm 4.10. Under the hypotheses of the earlier independent-residual construction it yields a genuine modular packet; smoothness alone is not such a certificate. The homogeneous degree-six convention allows affine degree five.

Run reciprocal.gp and compare reciprocal.log. It verifies three smooth d=6 models (n=1,3,6), one d=10 model at n=5, and all eligible norm witnesses n≤2000 other than n=d: 631,590,542 for (d,m)=(6,2),(10,5),(22,11). The third norm-only column is used in the separate, explicit QM22 Mestre construction; it is not a claim that Baba–Granath's reciprocal formula covers d=22.

Independent root review rederived the reciprocal substitution (Nr=t or 1/t), and verified that multiplying the homogeneous source sextic by eta/r^3 descends without an exceptional norm-witness chart. The older norm/curve construction and newer reciprocal code were separately replayed, both matching their complete logs with empty stderr. The local independence tests of v390/v392 remain required for genuine modularity; no conductor or new catalogue identity is inferred from smoothness alone.
