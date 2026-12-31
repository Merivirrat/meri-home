# Residual descent of marked QM star points using only very small primes

We sharpen the descent portion of v282 without any characteristic-zero trace comparison. The final occurrence of a prescribed compatible system still needs a full trace comparison or equivalent positive witness. This result concerns the descent of an existing non-CM geometric QM object represented by a star point, not the existence of that star point. The standard degree/sign obstruction theory is classical; see the references below. No first-discovery claim is made.

## 1. Determinants at a few primes remove the Atkin–Lehner obstruction

Use exactly the level-one maximal-order O-marked quaternionic PEL and free Atkin–Lehner action described in v282 and Guitart–Molina 2009; assume the geometric surface is non-CM with End_O^0(A)=Q. Let D=∏_{j=1}^d p_j be the squarefree discriminant of the indefinite division algebra, and x a K-rational point of X_D^*=X_D/W_D represented by such a geometric marked object P. As before there is a homomorphism m:G_K→W_D, identified with the squareclasses of positive divisors m_g of D, and for each odd prime r∤D a projective integral representation P T_{x,r}, whose lifts arising from the O-linear isogenies f_g satisfy
```
det T_{x,r}(g) = m_g χ_r(g).
```
Hence for the projective reduction mod r the determinant squareclass is well-defined:
```
detbar : PGL₂(F_r) → F_r*/F_r*²,
detbar(P T_{x,r}(g)) / [χ̄_r(g)] = [m_g mod r].
```
This statement depends on no characteristic-zero trace rationality or irreducibility assumption.

Choose d odd primes r_i∤D for which the d×d matrix of Legendre symbols (p_j/r_i), written as bits, has rank d. Such primes exist from Chebotarev in the multiquadratic extension Q(√p_1,...,√p_d)/Q, whose degree is 2^d by independence of prime squareclasses. Alternatively use quadratic reciprocity and Dirichlet's theorem to find the rows directly. They are selected once from D and do not depend on x, K or the target compatible system.

**The determinant criterion.** The following are equivalent:

* The point x lifts to an O-marked K-rational coarse point of X_D, i.e. every m_g=1.
* For every i, the determinant squareclass of the projective residual representation P T_{x,r_i} equals the cyclotomic squareclass as a character on G_K.

Indeed, the vector of relative determinant bits equals the invertible Legendre matrix times the exponent vector of m_g. It is zero precisely when m_g=1. Thus even without knowing any residual representation of a Bianchi target at those primes, checking just these small quadratic characters suffices. If the projective mod-r_i realizations match any actual determinant-cyclotomic linear Bianchi representations, the determinant conditions are automatic. For exactly this determinant-only mechanism on the entire W_D, d tests are optimal: fewer than d maps to F₂ cannot have trivial joint kernel on F₂^d. For a particular smaller known Galois image in W_D fewer may suffice.

## 2. A *single* linear residual lift removes the remaining gerbe

Once the determinant conditions hold, choose one odd s∤D (it may be one of the r_i). Suppose there is a continuous linear residual representation ρ₀:G_K→GL₂(F_s) with det ρ₀=χ̄_s, and a projective identification
```
P T_{x,s} mod s ≅ Pρ₀
```
over F_s. Then the coarse marked point is actually represented by a principally polarized, fully O-marked A'/K, with eA'[s]≅ρ₀.

Proof: all m_g=1, so choose polarization-preserving O-linear isomorphisms f_g:^gA→A with scalar ambiguities ±1. The failure of the isomorphisms to be a descent datum is the continuous μ₂ cocycle d(g,h)=f_g ^gf_h f_{gh}^{−1} in Aut_O(A,λ)={±1}. In the residual two-dimensional Morita module choose a projective conjugacy with the specified linear target and take a lift of that conjugacy in GL₂(F_s). For each g the induced matrices satisfy
```
T̄_g = c_g ρ₀(g),   c_g∈F_s*,   c_g²=1.
```
Both determinants are χ̄_s, so c_g is literally ±1. The cocycle identity on the residual module gives d(g,h)=c_g c_h/c_{gh} in F_s*. Because s is odd, {±1}→F_s* is injective, so the identity holds in the actual automorphism group. Modify f_g by c_g^{-1}; this yields a genuine descent datum over a finite Galois extension (the continuous signs are locally constant and can be killed on a subgroup of definition). Effective Weil descent gives A', its O marking and λ over K. The adjusted residual action is exactly ρ₀. The same proof also works over an algebraic closure of F_s for geometric residual conjugacy, but for the claimed integral residual marking we explicitly require conjugacy over F_s. Conversely an actual K-object with the stated marking has trivial relative determinant characters and supplies the linear lift.

So the geometric descent obstruction is gone at these *small prime-level* tests; no large exponent r^m, strong projective monodromy, Hasse trace bound or Vojta input is needed for that narrower conclusion. In particular the descent datum succeeds even if the residual representation is reducible, provided its projectivization has the assumed exact identification and its determinant is cyclotomic. A projective match to an abstract projective representation without a specified linear lift of determinant χ̄_s is not sufficient for this argument. Nor do we assert the statement for CM points with larger automorphism groups.

## 3. Geometric interpretation and constructive use

On the free rigid locus of the marked PEL problem the projective frame covering at r (projectivizing the eA[r]-frame kills ±1) carries an associated double cover via detbar:PGL₂(F_r)→F₂. Its cyclotomic twist has fibers representing the relative determinant characters in §1. Over the marked cover an isomorphism of the determinant line with μ_r from the compatible alternating pairing trivializes the relative determinant character. Under the O-linear w_m isogeny the determinant changes by m modulo r. Thus these cyclotomic-twisted double covers over the free star locus are the W_D-torsor X_D→X_D^* pushed out along the Legendre characters (with the compatible determinant convention fixed on the marked PEL). Their joint pullback/fiber product along a full-rank set of characters reconstructs the original marking torsor. One can read this directly as descent of the quotient of the marking torsor by the kernel of each character. The identification holds on the free moduli locus, and no statement about extension at orbifold points is needed.

The new algorithmic point is a separation of tasks: small projective determinant tests recover the marking, a single actual det-cyclotomic residual lift kills the sign gerbe, and only thereafter use the uniform trace-comparison set of v282 to compare the *actual* resulting surface to a prescribed rational strongly irreducible Bianchi system. If the exact projective representations agree in characteristic zero, the two genuine linear representations with cyclotomic determinant differ only by a quadratic character after projective conjugacy; twisting the actual surface by that character preserves its O marking and polarization. Actual linear trace matching or a suitable sign twist finishes the intended realization. This extra trace step is essential. No argument here forces there to be a star point satisfying even the low-level tests.

## 4. Exact small-prime computations

legendre.py enumerates all 304 squarefree D≤1000 with positive even number of distinct ramified primes (288 with two primes, 16 with four). It chooses odd r∤D greedily by increasing r, keeping a row whenever it increases F₂ rank. This minimizes both the number of required tests (=d) and the largest prime used (the first prefix of all eligible primes having rank d). The program confirms injectivity independently by evaluating the Euler criterion on *every actual divisor* m|D, checks the rank of the earlier prime prefix, and outputs legendre-separators.csv. The largest needed prime anywhere in this range is 31. For our principal controls D=6,10,14,15,22,26,38,58 the prime sets are respectively {5,7}, {3,7}, {3,5}, {7,13}, {3,5}, {3,5}, {3,7}, {3,5}. For D=10 (the D43 and D228 QM algebras) r=3,7 distinguish all four degree squareclasses 1,2,5,10. The computations certify determinant separators, not the existence or coordinates of an object satisfying the determinant conditions.

References for the existing geometry and cocycles: Guitart–Molina, [Parametrization of abelian K-surfaces with quaternionic multiplication](https://arxiv.org/abs/0906.2559), §§2–3; Molina, [Galois action on isogeny classes of abelian L-surfaces with QM](https://arxiv.org/abs/1304.6207), Thm 6.4; Guitart, [Fields of definition of building blocks with quaternionic multiplication](https://arxiv.org/abs/0905.4348); Guitart–Quer, [Modular abelian varieties over number fields](https://arxiv.org/abs/0905.2550), cohomological degree/sign framework. The proof here is a concrete application of this framework and finite coefficient squareclasses, not new general QM descent theory or a universal positive Eichler–Shimura theorem.

## 5. Dyadic refinement when 2 does not divide D

When B splits at 2, the same Morita determinant calculation at modulus 8 yields *two* independent determinant squareclasses: (Z/8)* ≅ F₂² and every odd square is 1. Thus one projective mod-8 determinant packet detects m_g modulo 8. Supplement its image rank (0,1,2) with odd Legendre rows if necessary. For example D=15,21,35 already have rank two from the mod-8 packet alone. The actual marked sign descent also works with a **mod-4** cyclotomic-determinant linear reference and exact projective mod-4 match: every scalar unit that squares to 1 modulo 4 is ±1, and the two signs inject. In particular for a D whose mod-8 character separates all W_D, a single projective mod-8 comparison to a linear cyclotomic-determinant reference suffices for actual geometric marked descent and realization modulo 4 after reduction. Unlike at an odd prime, this argument does not claim realization of the specified mod-8 linear representation: residual scalars in {1,5} after sign adjustment can persist modulo 8. This refinement does not apply if 2|D.

dyadic.py verifies this from actual divisors for the 194 odd D≤1000 among the previous 304: 101 have rank two (one mod-8 determinant packet completely separates), 92 have rank one and 1 rank zero. These are exact determinant tests rather than candidate geometric occurrence statements.
