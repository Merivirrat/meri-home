# Quantitative mod-5 exact Hecke interpolation with uniformly bounded number of extra bad primes

Use the semistable local hypotheses and prescribed paired mod-5 target of bianchi-global-mod5-occurrence over a fixed imaginary quadratic K. That theorem supplies a rational parameter on the connected full-level-5 twist, local exact-trace weak approximation, and a fixed two-place certificate making all its selected elliptic witnesses non-CM, genuine, and modular by Caraiani–Newton.

There are two separate improvements proved here.

1. Fix a finite exceptional set S (depending on the target and parameter), containing a finite open which enforces the genuine modularity certificate. For any finite list P of good places outside S, one can construct an actual genuine rational Bianchi elliptic packet congruent to the paired target globally modulo 5, with *exact* target good traces at P and conductor norm

       N(cond E) ≤ C_target (product_{v in P} Nv)^12.

   Fixed additional local conditions, including selected Steinberg types, may be included in the constant.

2. There is an **absolute** integer R with the following property: for every such finite list, infinitely many distinct genuine elliptic Bianchi packets can be obtained with the same congruence and trace conditions and **at most R extra bad rational primes outside the fixed S**, independently of the length of the list. Equivalently at most 2R extra prime ideals of K. In this assertion we also prescribe good reduction at every place outside S lying over any rational prime of the finite list. Their norms and the new conductor can grow; this is a bound on cardinality, not fixed support or a bounded-conductor result.

The proofs use the degree-twelve cusp divisor of X(5), elementary lattice approximation and the standard lower-bound beta sieve. They do not assume abc, BSD, generalized Eichler–Shimura or any new AI result. No worldwide priority claim is made for these concrete interpolation bounds.

## 1. Exact extra reduction type from the cusp divisor

Fix a rational parameter t=(a:b) on the oriented target twist X=P¹_K, and its noncuspidal locus U. The universal elliptic scheme on U and the level structure spread out over O_(K,S) after adjoining finitely many exceptional places. Enlarge S to contain all target residual ramification, the primes over 2,3,5, all primes of bad spread-out data, of bad cusp divisor reduction, and of problematic change of coordinates or denominators, as follows. The twelve geometric cusps are a rational reduced divisor of degree twelve on X, represented by a homogeneous form Phi(a,b) of degree twelve, with coefficients in O_K after clearing denominators. The j-map has degree 60 and pole multiplicity exactly five at each cusp, so

    j(a:b)=A(a,b)/(c Phi(a,b)^5)

for a homogeneous A of degree sixty and a nonzero constant c in K, with coprime numerator and denominator. Include the primes dividing c, the relevant contents and resultant, and all primes where the cusp divisor is not étale/reduced. These are finite and independent of subsequent requested finite traces. Thus for v not in S the equation works with unit c, A and Phi have no common projective zero in the residue field, and Phi is a nonzero reduced homogeneous form there.

Write each parameter locally with primitive coordinates (at least one coordinate a unit). If Phi is a unit at v not in S, its reduction is noncuspidal; pulling back the spread-out universal elliptic scheme gives good reduction. Equivalently, j is integral, hence potentially good, and because E[5] at this place is unramified, the finite inertial image in the 5-adic representation is in the torsion-free principal congruence subgroup 1+5M2(Z_5), so it is trivial and NOS gives good reduction. Conversely if Phi is divisible at v then the numerator is a unit and

    m_v := −v(j)=5 v(Phi)>0.

The elliptic curve is potentially multiplicative and is a local Tate curve up to a quadratic character. That character must be unramified, since a ramified quadratic character contributes nontrivial scalar −1 to the residual inertia eigenvalues modulo 5, contradicting the fixed unramified mod-5 representation. Consequently E has actual split or nonsplit multiplicative reduction, conductor exponent one, and Tate parameter valuation m_v. In particular the extra bad places are precisely the cusp reductions, and each has minimal discriminant exponent a positive multiple of five.

The possible local conductor exponent at a fixed finite place is uniformly bounded for all elliptic curves: at primes away from 2,3 by two, and at 2,3 by 2+6v(2), 2+3v(3) respectively (Brumer–Kramer; see [The conductor of an abelian variety, Compositio Math. 92 (1994), 227–248](https://www.numdam.org/item/CM_1994__92_2_227_0.pdf) and Silverman Advanced Topics IV.10). Thus the contribution of S to conductor norm is uniformly bounded. For any integral homogeneous representative a,b (not necessarily globally primitive), a bad prime outside S divides Phi(a,b): reducing local coordinates to primitive ones can only remove a nonnegative multiple of twelve from the valuation of Phi, not create a divisor of zero valuation in the original pair. Therefore for H≥1,

    |a|,|b|≤H, Phi(a,b)≠0  ⇒
    N(cond E_t) ≤ C_S |Norm_(K/Q) Phi(a,b)| ≤ C_target H^24.       (1)

Here the last exponent is exactly twice the homogeneous degree twelve because K has one complex place. This is a bound by radical support, not by the usual degree-sixty j-height bound.

## 2. Explicit finite interpolation cost

For every good v in P outside S, the local symplectic occurrence theorem supplies an actual good elliptical witness with the target Weil polynomial. Its level-5 frame extends over O_v (5 is invertible), so it supplies a noncuspidal point of the reduction of X modulo v. Over the spread-out model every parameter with the same residue point in P¹(k_v) has an elliptic special fiber isomorphic to that witness. Thus just one projective residue congruence modulo v gives good reduction and the exact integral target trace, not only a mod-5 restriction.

Prescribe in addition, once and for all, the finite local opens at the two auxiliary split places that ensure genuine modularity, as constructed in bianchi-global-mod5-occurrence. These may be put inside S with fixed precisions. Any other fixed finite local opens can also be encoded by fixed finite residue congruences in the projective parameter. CRT gives residues of homogeneous a,b modulo an integral ideal

    I = I_fixed product_{v in P} v,

chosen primitive at each factor (if a local point is infinity, take the appropriate homogeneous unit coordinate rather than requiring affine b invertible). The lattice I in C has covering radius ≤ C_K sqrt(N I). One elementary proof uses the finite ideal class group: choose one fixed fractional ideal for each class, every I is a complex scalar times one of these ideals, and its covolume scales by the squared absolute value of that scalar. Fundamental parallelograms then give the stated bound uniformly. Thus the prescribed two residue classes have representatives a,b with

    |a|,|b| ≤ C_K sqrt(N I).

If a zero denominator or a particular forbidden projective point must be avoided, use a bounded finite number of distinct translates by short generators of I; there are only finitely many exact cusps, and in fact a noncuspidal prescribed residue already excludes them. This changes only the constant. These homogeneous representatives need not be globally primitive for (1). With the fixed genuine auxiliary conditions the resulting elliptic curve is non-CM, genuine, and actually modular by the proof in the companion note. Equation (1) now gives

    N(cond E) ≤ C_target (N I)^12
              ≤ C'_target (product_{v in P} Nv)^12.

This proves the first assertion. In particular if P includes all good finite places of norm ≤Y outside the fixed S then log N(cond E)=O_target(Y): use the ordinary Chebyshev bound on the sum of log rational primes, also bounding inert prime ideals by the corresponding squared norms. This is a quantitative finite-coordinate interpolation, not an eventual equality criterion.

## 3. Uniformly bounded number of extra bad primes

We use an almost-prime sieve on an integral one-dimensional progression of the parameter. Here it is essential not to silently discard arbitrarily many progression-dependent content primes.

Enlarge the fixed set S to be saturated over rational primes, and include primes of small residue characteristic with rational p≤48, and all primes over rational primes dividing the discriminant of K or the bad model coefficients. For every requested rational prime outside S, prescribe good reductions at **both** places if it splits and at its unique place if it is inert. If a trace was not originally specified at one of the conjugate places, use its actual target good local witness too, since all target bad primes were put in S. At the auxiliary genuine places retain the fixed local opens.

First choose a nonzero integral a satisfying its prescribed CRT residue classes modulo the finite ideal I. Then choose b satisfying its prescribed classes modulo I **and** required to be a unit at every prime ideal dividing (a) outside I. This is another finite CRT problem. At primes dividing I where a is divisible, local primitivity already requires a unit b. Hence (a,b) is a unimodular pair over O_K: the ideal they generate is O_K. Complete it to a matrix

    M = [[a,c0],[b,d0]] in SL2(O_K).

Choose a nonzero rational integer B in I whose rational prime support is contained in the rational primes under I; use sufficiently large powers of those primes. Now the integral integer progression

    (a_n,b_n) = (a+B n c0, b+B n d0),    n in Z,

keeps every prescribed local residue condition, is primitive at every prime ideal (it is M times (1,Bn)), and gives distinct projective parameters.

Define the integer polynomial

    G(n)=Norm_(K/Q) Phi(a_n,b_n) in Z[n],    nonzero, deg≤24.

For p dividing B but outside fixed S, all places over p have a prescribed good noncuspidal residue point. Thus G(n) is never divisible by p. For p outside S and not dividing B, the reduced homogeneous cusp form is nonzero and M reduces to an invertible matrix at all places over p; its specialization at (1,Bn) is therefore a nonzero polynomial on the affine coordinate n. After taking the norm, G mod p is a nonzero polynomial over F_p: for split p it is the product of two nonzero polynomials; for inert p it is the product of the nonzero polynomial over F_(p²) with its conjugate. Ramified p was included in fixed S. Hence for every rational p outside fixed S the number rho(p) of n modulo p with p dividing G(n) is at most 24; this also holds for p|B where rho(p)=0. As p>48, no such prime is a fixed divisor. We have controlled *all* rational primes outside S, not declared additional content primes exceptional.

Use the standard fundamental lemma of the lower-bound beta sieve, in its general fixed-dimension form; see [Friedlander–Iwaniec, Opera de Cribro, Lemma 6.11 / Theorem 11.13](https://bookstore.ams.org/coll-57), or the precise restatement in [Superscars for arithmetic point scatters II, Theorems 2.1 and 2.2](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/superscars-for-arithmetic-point-scatters-ii/3CCB969E058792C1803466AE0EF29136).

Here all its hypotheses are elementary. For n≤X and squarefree d supported on p outside S,

    #{n≤X: d divides G(n)} = X rho(d)/d + O(rho(d)),
    rho(d)=product_{p|d}rho(p) ≤ 24^omega(d).

CRT proves the formula. The sieve dimension is at most 24: by rho(p)≤24 and Mertens' theorem the product over w≤p<z of (1−rho(p)/p)^(-1) is at most (log z/log w)^24 (1+O(1/log w)), with an absolute constant. Indeed compare termwise with (1−1/p)^(-24)(1+O(1/p²)) for p>48. Also V(z)=product_{p<z,p outside S}(1−rho(p)/p) >> (log z)^(-24). Excluding additional primes where rho(p)=0 can only improve these bounds. Choose a sufficiently large **absolute** s (for dimension 24, so the fundamental lemma's lower main coefficient is positive), put D=X^(1/2), z=D^(1/s). The total remainder through level D is

    O(sum_{d≤D}24^omega(d)) = O(D(1+log D)^23)

when restricted to squarefree d, by bounding by the divisor function tau_24 and its elementary sum. This is o(X V(z)). Hence there are >>_{progression} X/(log X)^24 integers n≤X for which G(n) has **no** prime factor outside the fixed S below z. Any zeros of G are finite and are discarded.

For those n remaining, |G(n)|≤C_progression X^24. Every distinct prime factor outside S is at least z=X^(1/(2s)), so their number is at most 48s+o(1). For instance some absolute R=ceil(50s) suffices once X is large for the chosen progression. By Section 1 these contain all additional bad rational primes of E_(a_n:b_n) outside fixed S. There are at most two K-places above each. Since the parameters are distinct and the j-map finite, infinitely many have distinct j. Each K-isogeny class contains only finitely many K-isomorphism classes by Faltings, so we obtain infinitely many different genuine Bianchi packets as asserted. The convergence threshold and count constant may depend on the progression and finite constraints; the bound R does not.

This almost-prime argument does **not** select the additional primes in advance. In fact one can impose target good reduction at all rational primes up to any desired cutoff before starting the progression; the bounded number of remaining extra bad primes is then beyond that cutoff.

## 4. Scope, and why the cost does not force full occurrence

The exact first-layer congruence and all finite exact traces in Sections 2 and 3 can therefore be imposed with only a uniformly bounded number of new multiplicative primes, all of whose Tate lengths are multiples of five. Their individual norms and exponent lengths are not uniformly bounded. These results concern mod-5 occurrence and the finite-coordinate Hecke topology; they do not put the witnesses in a single fixed Shafarevich family.

In particular the estimate log conductor=O(Y) for interpolation up to norm Y does not close an effective comparison bootstrap. Typical effective Chebotarev upper bounds for a distinguishing prime are polynomial in a discriminant; even a GRH-type O((log discriminant)^2) estimate when applicable gives a scale of order Y², not below the matched interval. More importantly new support still varies. The almost-prime argument controls its cardinality, not its radical or its local 5-adic valuations beyond the first layer. The stronger congruence condition that the 25-torsion remain unramified outside fixed S imposes fifth-power conditions on cusp reductions; it is treated separately by the superelliptic support reduction, rather than by assuming those conditions follow from almost-primality.
