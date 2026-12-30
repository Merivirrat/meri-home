# v207 — Direct effective inversion in the residual line field for every prime genus-zero modular curve

## Main theorem (line-field-only; no unknown j bound)

Let K be imaginary quadratic, let L/K be given of degree m+1 with m≥2, and let A(X) be a monic integral polynomial of degree m+1 with nonzero constant c and nonzero coefficient b of X^m. There is an effective finite enumeration of all h in L satisfying
- K(h)=L,
- j=A(h)/h belongs to the ring of integers of K.

Here h≠0; A is fixed. There is no need for a priori bounds on j, on the conductor of a possible elliptic curve, or on a larger division field. The proof provides an effective but potentially enormous exponent bound in a rank-m ordinary unit lattice. It does **not** claim practical complete enumeration at those bounds.

### Proof

The minimal polynomial of h over K is A(X)−jX by primitivity and equality of degrees. Thus h is integral and its relative norm is (−1)^(m+1)c; in particular the principal ideal (h) is supported above primes dividing c, and its absolute norm is |c|². All possible integral ideals are a finite effectively enumerated list. On each principal ideal choose a generator h0 and express h=h0 ζ ε_1^(n_1)…ε_m^(n_m) using a certified ordinary unit basis of L and finitely many roots of unity. L is totally imaginary and the m+1 embeddings extending a fixed complex embedding of K form all conjugate pairs; its unit rank is m. Put B=max(2,|n_1|,…,|n_m|).

Write J(z)=A(z)/z=z^m+b z^(m−1)+…+c/z. Put C equal to the sum of absolute values of the lower coefficients of A. Choose R>2C, R>1 and R>2C/(|b| δ_m), where δ_m=min{|1−η^(m−1)|: η^m=1, η≠1}>0. For |z|≥R,
  J(z)/z^m=1+e(z), |e(z)|≤C/|z|≤1/2.
If |j|>2R^m, Rouché on |z|=R applied to A(z)−jz (dominating −jz) shows that it has exactly one root inside. Its other m roots, all among the embeddings of h, have absolute values between (2|j|/3)^(1/m) and (2|j|)^(1/m), by the preceding estimate. The norm fixes the absolute value of the remaining small root between |c|/(2|j|) and 3|c|/(2|j|).

Take any distinct pair z1,z2 of large roots. The multiplicative form Λ=(z1/z2)^m−1 satisfies
  |Λ|≤4C (3/(2|j|))^(1/m).
It is nonzero. Otherwise z1=η z2 for a nontrivial m-th root of unity (equality of roots is impossible by separability). Subtracting J(ηz) and J(z) cancels the leading term, while the magnitude of b(η^(m−1)−1)z^(m−1) exceeds the bound 2C|z|^(m−2) for the remaining terms, by R's choice. This contradicts J(z1)=J(z2).

For every fixed pair of embeddings σ,τ, the expression (σ(h)/τ(h))^m is a product β0 β_1^n_1 … β_m^n_m of fixed algebraic numbers (one finite choice of ideal generator and root of unity). The explicit complex Baker–Wüstholz bound gives
  log|Λ|≥−C1(1+log B)
for all nonzero forms in this finite family, with effective C1. Indeed if |Λ|<1/2, a determination of log(1+Λ) is a nonzero ordinary linear form in the fixed logarithms after adjoining log(−1) and a coefficient of size O(B) to account for 2πi; its absolute value is at most 2|Λ|. If |Λ|≥1/2 the lower bound is immediate by increasing C1.

Combine the upper and lower bounds to obtain log|j|≤m C1(1+log B)+C2. Meanwhile the real logarithmic unit matrix for these m+1 embeddings has rank m, and the large/small root bounds give B≤C3 log|j|+C4 (enlarge constants to positive values). A computable left inverse on the hyperplane of log-unit vectors gives C3,C4 from the certified unit basis and these constants. Thus B≤C5(1+log B) with effective C5. For example B≥8 max(1,C5)^2+8 implies the opposite inequality, using log B≤sqrt B. If |j|≤2R^m instead, Cauchy's polynomial root bound and the fixed norm give upper and lower absolute bounds on every embedding of h, hence a separate effective unit-exponent bound. Enumerate the larger finite box and check j and primitivity exactly. QED.

This is a direct adaptation of classical logarithmic-form methods to the special one-small/m-large-root geometry of the modular Hauptmodul. It is not a claim that effective Shafarevich theory or effective S-unit methods are new.

## Modular application: all prime genus-zero X₀(ell)

In the orientation with pole of order ell at infinity, the classical rational formula is j=A_ell(h)/h. The following five cases satisfy the theorem.

| ell | A_ell(h) | constant | coefficient of h^ell |
|---:|---|---:|---:|
| 2 | (h+16)^3 | 4096 | 48 |
| 3 | (h+27)(h+3)^3 | 729 | 36 |
| 5 | (h²+10h+5)^3 | 125 | 30 |
| 7 | (h²+13h+49)(h²+5h+1)^3 | 49 | 28 |
| 13 | (h²+5h+13)(h⁴+7h³+20h²+19h+1)^3 | 13 | 26 |

For an actual non-CM elliptic curve with full projective residual image, h for a line in E[ell] generates the degree ell+1 line field L (the coarse moduli point is the pair E and cyclic subgroup, with ±1 acting trivially on the lines). For potentially good reduction everywhere, j is integral. In particular, in the all-principal-series Bianchi branch the actual elliptic realization belongs to this finite list, conditional on the local compatibility hypotheses already recorded in v195/v200. The fixed norm of h is forced by A_ell, **not a control-specific hypothesis**: for ell=7 it is 49 over K and 2401 over Q. In general its relative sign is negative only for ell=2.

The semisimple Hecke reconstruction lemma in v206 also covers ell=2,3 under the full residual hypothesis: for ell=3 the nontrivial nonsplit involution in PSL₂(F3)=A4 has no fixed lines, and any smaller orbit quotient has degree m≤2<3, hence kills the subgroup generated by order-three elements; index-four Borel stabilizers are conjugate by the Sylow count. For ell=2 the full projective group is S3 acting on three lines; a nontrivial normal kernel would be transitive and hence have one orbit, contradicting the zero fixed-point average over an order-three coset; index-three stabilizers are conjugate. The same argument works for transitive cyclic order three at ell=2. At all ell the coarse local discriminant and Hermite bounds in v206 apply (assuming finite inertia away ell). Thus one can in principle reconstruct the line field, enumerate j using the small field's own unit lattice, then recover twists and verify the appropriate compatible system. In the mod-seven branch v203 gives the explicit comparison route. The other auxiliary primes here supply candidate enumeration; a full implementation of their signed all-depth comparison and a complete large field search are still pending.

## Additional mod-seven cubic/Kummer route

Set α=(1+√−3)/2, β=(1−√−3)/2, h±=3α,β−8. The diamond map τ(t)=(t−1)/t acts on w=(t−α)/(t−β) by multiplication by a primitive cube root; exact identities are
  h=(t³−8t²+5t+1)/(t(t−1)),  w³=(h−h+)/(h−h−),  (h−h+)(h−h−)=h²+13h+49.
Let F=L(ζ3) and D_F be the cyclic cubic extension from v206 (if it is trivial after base change, handle the trivial class in the same equations). From its cyclic extension obtain the Kummer line generated by d. For an actual h, the ratio of h−h± represents d or d inverse in F*/F*³. The two quantities are integral and coprime away from primes dividing 3 (their difference is 3√−3). Outside a finite set S containing those primes and the chosen support of d, their valuations are multiples of three. Thus each is in one of finitely many classes in F(S,3) (use S-units and the 3-part of the S-class group). Select representatives a,b whose ratio is in the indicated Kummer class. Recover h from
  a X³−b Y³=h−−h+,   h=h++aX³,
in O_(F,S') (enlarge by the supports of a,b). Exclude h=h± separately if needed. This equation is effectively finite: divide by b and, over E=F(cube root(a/b)), write U=(cube root(a/b))X and V=Y. The three factors U−ζ3^i V multiply to the fixed nonzero constant (h−−h+)/b. Enlarge S so they are S-integers and this constant a unit; each factor is then a unit. Their unique linear relation has nonzero fixed coefficients. Divide by one factor and scale by coefficients to give an ordinary two-term S-unit equation. Each solution gives the projective factor ratios, hence U:V, and the cubic product fixes the scale up to three choices. Exact descent to F and L finishes. This is a second effective route incorporating the residual cubic information rather than an unrestricted giant unit box. It operates over F of relative degree at most16 over K, not a claim of faster worst-case computation than the direct L bound.

In the known v206 control, the cubic ratio is noncube at two explicit good primes (37,61); the corresponding Shanks polynomial is irreducible at both. The exact scripts check the formulas and residues but do not pretend to have solved all the Thue equations for that field.

## References and limits

- [Elkies, explicit modular curves and isogenies, genus-zero formulas](https://people.math.harvard.edu/~elkies/xisog.pdf#page=30); see also [Maier, On rationally parametrized modular equations](https://arxiv.org/abs/math/0611041). The chosen variable is the Fricke-related orientation to obtain denominator h.
- [Baker–Wüstholz, Logarithmic forms and group varieties, JRAM 442 (1993), 19–62](https://doi.org/10.1515/crll.1993.442.19).
- [Alvarado et al., A robust implementation for solving the S-unit equation and several applications](https://arxiv.org/abs/1903.00977).
- Prior v203, v206 and v195/v200.

The results are exact theoretical reductions; root independently checked all five numerator expansions, the two prime witnesses and the symbolic diamond identities. No new unseen elliptic realization, general QM occurrence, universal Eichler–Shimura proof, or absolute novelty claim is made. The potential new contribution is this specific line-field-driven effective inversion pipeline; mathematical publication would require independent external review and a more comprehensive priority audit.
