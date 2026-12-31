# v242 — Every residue characteristic: automatic-sequence obstruction for Asai coordinates

## Main theorem

The characteristic-zero obstruction v241 can be substantially strengthened using a 2020 theorem on multiplicative automatic sequences. Let (b_n) be the multiplicative integral coefficients of the incomplete Asai Euler product from v236, b_1=1. For **every rational prime ℓ** for which the compatible representation is defined, the ordinary series

    B̄_ℓ(t)=Σ_{n≥1} (b_n mod ℓ)t^n

is transcendental over F_ℓ(t). This includes ℓ=2 and 3. No projective-independence or purity hypothesis is required for this residual assertion. Indeed, the proof works for the integral Euler coefficients of any rank r≥2 compatible Galois representation over Q, with finitely many omitted factors, provided its mod ℓ residual representation exists and has the specified good-prime characteristic polynomials.

Now fix any homogeneous sextic H over a number field F and the v236 strict coordinate U_H=fπ^(-1)∘f_H. For any finite place w with H integral and U_H integral coefficientwise, its reduction Ū_H is **transcendental over k_w(t)**, where k_w is the residue field. In particular U_H cannot be the complete diagonal of a rational function over any number field, regular at the origin. This eliminates algebraic reductions in every characteristic at integral places, not merely characteristic-zero algebraic coordinates (v241). The formal-group integrality/bounded denominator occurrence criterion itself remains open and is not contradicted.

## 1. Automatic multiplicative Euler coefficients

Fix a residual characteristic ℓ. Choose an invariant lattice in the ℓ-adic Galois representation; its reduction has finite image over a finite field. Let L/Q be the finite Galois field cut out by this residual representation. All except finitely many primes p splitting completely in L have

    Σ_{j≥0} (b_{p^j} mod ℓ) T^j = (1−T)^(-r).

For the Asai representation r=4; its good local factors are integral by v236, and the same equality follows directly from the characteristic polynomial of identity. This remains true even in small characteristics and even if the residual representation is reducible or trivial.

Suppose B̄_ℓ were algebraic. Christol's theorem implies that (b_n mod ℓ) is an ℓ-automatic sequence. Embed the multiplicative monoid F_ℓ in the complex numbers by sending 0 to 0 and the multiplicative group to the complex (ℓ−1)-st roots of unity through any fixed isomorphism. Relabel the outputs of the automaton by this map. The resulting complex sequence c(n) is automatic and multiplicative, since the monoid map preserves products.

Konieczny, *On multiplicative automatic sequences*, Theorem A, Bull. Lond. Math. Soc. 52 (2020), https://arxiv.org/pdf/1905.11981, proves that outside integers divisible by sufficiently small primes, a multiplicative automatic sequence is a Dirichlet character or vanishes identically. An independent related result is due to Klurman and Kurlberg. Choose a rational prime p outside all exceptions, larger than the threshold and splitting completely in the compositum of L and the cyclotomic field of the Dirichlet character's modulus if that case occurs. Such primes exist by Chebotarev. All p^j for j≥1 avoid the small primes. The automatic-sequence classification would then force either c(p^j)=1 for every j≥1 or c(p^j)=0 for every j≥1, respectively. Returning along the monoid embedding, the local coefficient series would be 1/(1−T) or 1. But (1−T)^(-r) is neither for any field and any integer r≥2: equality would require a polynomial identity of different degrees. This is true also in characteristics dividing r or r−1. Contradiction.

In rank four the obstruction can be witnessed at the identity conjugacy class by b_p=4 when ℓ≥5, by b_{p^3}=20≡2 at ℓ=3, and by b_p=0 and b_{p^4}=35≡1 at ℓ=2. These are not assumptions on actual finite sample data; they are the exact coefficients of (1−T)^(-4).

The same argument works for an Euler system with coefficients in any finite residue field, using its multiplicative group instead of F_ℓ^×. It depends on rational prime indexing over Q; no blanket use of this result for arbitrary number-field prime-ideal coefficient sequences is intended.

## 2. The geometric derivative is algebraic in every residual characteristic

At a place w where H is integral, the integral derivative f_H' is the complete diagonal of the rational function 1/(1−s²H(x,y,z)), as proved in v241. Reduce this multivariate rational function over the finite residue field k, |k|=q. Its diagonal is algebraic over k(t).

Here is a finite-state proof of this standard diagonal fact. For R=P/Q, Q(0)≠0, use the q-section operators Λ_j extracting monomials whose multi-exponents are coordinatewise congruent to a fixed vector j modulo q, then divide their exponent differences by q. One has

    Λ_j(P/Q) = Λ_j(P Q^(q−1))/Q

because Q(X)^q=Q(X^q) over k. If the coordinatewise degree of P is bounded by max(deg_i P,deg_i Q), this bound is preserved by all the section operators. There are only finitely many possible numerators over k. Complete-diagonal q-sections are obtained by applying multi-section vectors (j,...,j), so the diagonal has a finite q-kernel, is q-automatic and hence is algebraic by Christol. See also Adamczewski–Yassawi, *A note on Christol's theorem*, https://arxiv.org/abs/1906.08703, and the classical rational-diagonal approach of Furstenberg.

## 3. Strict coordinate reductions are never algebraic

At w where both H and U_H are integral, differentiate the characteristic-zero formal equation fπ(U_H(t))=f_H(t). Although the two logarithms themselves may have denominators, the differentiated identity is integral:

    f_H'(t) = [B(U_H(t))/U_H(t)] U_H'(t).

The quotient is a formal series (B has zero constant term and linear coefficient 1), and U_H' has constant term 1. We may therefore reduce the differentiated identity modulo w, without ever reducing the logarithms with denominators. If Ū_H were algebraic, then so would be its derivative and its strict inverse V̄. For the derivative this follows, for example, from the automatic coefficient characterization (shift and multiplication by n mod ℓ preserve automaticity); the inverse is obtained by interchanging variables in an algebraic relation since the linear coefficient is 1. Algebraic series are also closed under composition at zero and division by a unit. Thus

    B̄(t) = t · ( f̄_H'/Ū_H' )( V̄(t) )

would be algebraic over k(t). Algebraicity over a finite constant-field extension k of F_ℓ entails algebraicity over F_ℓ(t), by transitivity. This contradicts §1.

Consequently all integral reductions of U_H, including reductions at all good absolute-degree-one places in an actual realization as in v236, have infinite automatic complexity. No proposed coordinate obtained by a diagonal of a rational function regular at the origin in characteristic zero can work, because its reduction at all but finitely many places necessarily has the algebraicity of §2. This also excludes ordinary algebraic series. It is stronger than v241's characteristic-zero conclusion and applies even where W is not strongly irreducible.

## 4. Two qualifications and one consequence

* If the Euler coefficients also have polynomial growth and are integral, the ordinary Euler series has radius 1 (the reciprocal nonconstant good Euler polynomial has infinitely many nonzero integral coefficients). It cannot even be rational over C: a rational recurrence descends to Q, and a rational function over Q has rational reduction at all but finitely many primes. Thus Pólya–Carlson supplies the natural boundary of v241 **without** the strong-irreducibility hypothesis in that broader setting.
* Christol's conjecture about characteristic-zero globally bounded D-finite series predicting rational diagonals would give a further no-go for coordinates of that kind (in the precise coefficient-field scope where that conjecture is assumed). We do not use or claim that conjecture. In particular v236's degree-one denominator bound is weaker than globally boundedness, and no conclusion about general D-finite or G-function U_H follows at present.
* The key advance is a direct finite-field automata-theory obstruction for the specific formal group comparison, not a universal occurrence proof. Similar mod-ℓ transcendence arguments for modular-form coefficients exist (e.g. *Automatic sequences and parity of partition functions*); the multiplicative automatic-sequence theorem is due to the cited authors. We make no global-priority claim. It is important to redirect the constructive search to genuinely nonautomatic transcendental coordinates, or dispense with coordinates and use a different geometric construction.
