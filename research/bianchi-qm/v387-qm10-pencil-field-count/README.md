# Distinct quadratic fields of the rational QM10 pencil, by discriminant

Let F(t)=-2(51t²-2t+26). Count distinct fields K=Q(√F(t)) (not parameters, curves or automorphic forms) for t in P¹(Q); at infinity use the leading coefficient. Write K=Q(√−n) with n positive and **squarefree**, uniquely. A field is called eligible here if the indefinite rational quaternion algebra of discriminant 10 splits over K, i.e. neither 2 nor 5 splits in K.

**Result.** For X tending to infinity, the numbers of represented fields and eligible represented fields with absolute fundamental discriminant at most X are respectively asymptotic to
$$
 (81/424) C X/\sqrt{\log X},\qquad (81/848) C X/\sqrt{\log X}.
$$
In particular, the relative proportion is exactly one half in the limit. These fields have density zero among *all* imaginary quadratic fields. The statement concerns this particular one-parameter pencil only: no claim that other QM10 families occur just over these fields or that half of all fields are QM eligible.

**Exact local characterization.** Set n=2^a 53^b m, a,b in {0,1}, (m,106)=1. Representation is equivalent to both:
1. every prime factor of m splits in L=Q(√−53);
2. m is 1 mod 4 if a=0, and 3 mod 4 if a=1.

For represented fields, eligibility is equivalent to (m/5)=(-1)^(a+b+1); all represented fields ramify at 2, and none ramify at 5. In particular |disc K|=4n.

To prove this, completing the square transforms -F(t)=ny² into
$$
(51t-1)^2-102n(y/2)^2=-1325.
$$
Solubility of the smooth projective conic is equivalent to all Hilbert symbols (102n,−53)_v being +1, since 1325=25·53. If 102n is square this also holds by split factorization. A soluble projective conic has infinitely many rational points; discarding the finitely many at infinity leaves infinitely many different finite t (fibers in y have size at most two). Its real points create no obstruction and a finite rational point necessarily has y≠0. For odd primes other than 53 the condition is (−53/p)^{v_p(102n)}=1. At 3 and 17 the unit −53 is a square, independently of n. At all the other odd primes except 53 this is exactly condition 1. At 2 put U=51·53^b·m and use −53≡3 mod 8. The sign exponent is (U−1)/2+(1+a) mod 2, giving condition 2. The 53-symbol then equals +1 by Hilbert reciprocity. Since (−53/5)=−1, 5 never divides m. Checking (−n/5)=-1 now gives the displayed sign (2 and 53 are nonsquares modulo 5). Example n=13 is eligible, with t=0, y=2; t=∞ gives n=102 and introduces no additional field that lacks finite parameters. Removing finitely many rational parameters such as 0,1,∞ does not change the count, even exactly.

**Euler product and constant.** Let χ be the primitive Kronecker character of conductor 212 attached to L and f(m)=1 on squarefree integers composed entirely of split primes, zero otherwise. Thus f(1)=1; there are NO prime powers of exponent ≥2. For Re(s)>1,
$$
 D(s)=\sum_m f(m)m^{-s}=\prod_{\chi(p)=1}(1+p^{-s}),\qquad
 H(s)=D(s)/\zeta(s)^{1/2}.
$$
Cancellation with L(s,χ) yields the positive constant
$$
 C=H(1)/\sqrt{\pi}=\sqrt{L(1,\chi)/\pi}\!
 \prod_{\chi(p)=1}(1-p^{-2})
 \prod_{\chi(p)=-1}(1-p^{-2})^{1/2}
 \prod_{p=2,53}(1-p^{-1})^{1/2}.
$$
The imaginary quadratic class number formula gives L(1,χ)=6π/√212 (h=6, w=2). Delange's Tauberian theorem, or the Frobenian Selberg–Delange mean value theorem, gives sum_{m≤Y} f(m) ∼ C Y/√log Y. The gamma factor is Γ(1/2)^{-1}. To impose the two independent conditions, use the characters χ_{−4}, χ_5 on m. On primes with χ=1 all three nontrivial products of them have average zero: Q(i,√5,√−53) has degree 8 and χ is independent of the other two (53 ramifies). Multiplying f by any of the three sign characters thus gives mean zero on primes and partial sums o(Y/√log Y) by the Frobenian mean value theorem. Equivalently the first-degree prime terms of the twisted series factor through L(s,ψ)^{1/2} L(s,ψχ)^{1/2}, with both characters nonprincipal and an Euler correction absolutely convergent for Re(s)>1/2. By character orthogonality each sign pair has asymptotic share 1/4.

For fixed (a,b) take Y=X/(4·2^a·53^b). Representation prescribes the first sign (share 1/2); eligibility prescribes both (share 1/4). Finally sum_{a,b}1/(4·2^a·53^b)=81/212. This proves both constants without any assumption of independent squarefree values of a polynomial.

**Primary analytic sources:** [H. Delange, Généralisation du théorème de Ikehara, Ann. Sci. ENS 71 (1954), 213–242](https://www.numdam.org/articles/10.24033/asens.1023/); [D. Loughran and L. Matthiesen, Frobenian multiplicative functions and rational points in fibrations, JEMS 26 (2024), 4779–4830, Lemma 2.8](https://ems.press/journals/jems/articles/12404765). The analytic method is classical; the pencil, local conditions and evaluated constants are the specific calculation.

**Replay.** Run PARI/GP with `gp -fq verify.gp`; stderr must be empty. All squarefree n≤50000 pass independent Hilbert-symbol vs formula tests; the certified counts for |disc K|≤50000 are 1181 and 599. The absolute constants (eligible about 0.0361192) are numerical Euler-product approximations only; truncating after one million gives relative error less than 0.000002 by summing k^{-2} over all larger integers.

Independent root review: replayed the finite Hilbert-symbol calculation, checked the four (a,b) weights and sign orthogonality, and verified the Frobenian mean-value statement in the primary paper, Lemma 2.8 (mean zero gives a lower logarithmic order). The field count does not establish a universal realization theorem or a priority claim.
