# An explicit descended genuine QM10 genus-two model over Q(√−3)

We complement the marked-point construction in README.md with an actual genus-two equation over K=Q(s), s²=−3. The model has geometric and K-defined quaternion multiplication by the maximal order of discriminant 10, and the associated rational Bianchi form is genuinely non-twisted-base-change by the earlier independent three-line argument or directly by its squared traces at the two places over 13. Its exact conductor is not yet computed. It is distinct even up to conjugacy and quadratic twists from the two explicitly published Schembri QM10 curves C2 and C3, not a worldwide first-discovery assertion.

One relatively small integral short equation obtained by the explicit descent is Y²=G(X) with

    G(X) = (2825s−31385)X⁶ −(16110s+3210)X⁵
          +(10500s−15060)X⁴ −(13240s+13640)X³
          +(2880s+4800)X² −(1920s+5760)X −480s+1440.

Its geometric star is t_star=(232+24s)/9 (Baba–Granath j=t_star/8); the marked parameters are A=(4+3s)/3, B=(2−12s)/3 with A²=t_star−27 and B²=4−2t_star.

## An explicit family descent, not a height search for the Mestre conic

The following construction works for the non-CM fully marked points over **any** imaginary quadratic K splitting B₁₀, with the free-automorphism and denominator conditions given in README.md. It is an explicit alternative to solving the Mestre conic by a black-box reconstruction.

Use Baba–Granath, [Genus 2 curves with quaternionic multiplication, Theorem 4.8](https://doi.org/10.4153/CJM-2008-033-7), which gives a sextic f_s0(x) in variables s0=√(−10(1−4j))/5 and t0=(8j−27)/5. In the marked coordinates these are s0=Bδ/10 and t0=A²/5, δ²=−10. If δ lies in K the formula already has coefficients in K. Otherwise write L=K(δ), let σ send δ to −δ, and choose b∈L with N(b)=5. Such b exists because the rational quaternion (−10,5) is B₁₀, split over K; equivalently 5 is a norm from L. Choose b with b²≠±5, adjusting by norm-one elements if necessary. For our seed we take the explicit small

    b=(10+5s+(5−s)δ)/7,    b σ(b)=5.

The Baba–Granath six coefficients satisfy the reciprocal identity

    f_{−s0}(x)=−t0³ x⁶ f_{s0}(1/(t0 x)).

Set

    r=A/b,  c=5b/A³,  h=c r³,  w=−t0³ c²,
    e=1+1/w,   k=1+h.

These elements satisfy N(r)=t0, N(c)=t0^(−3), N(h)=N(w)=1, σ(e)/e=w and σ(k)/k=h^(−1); in particular they are exact Hilbert-90 descent scalars. First twist the Baba–Granath equation to y²=e f_{s0}(x). Its semilinear descent isomorphism is given by

    x ↦ 1/(t0 x),    y ↦ c y/x³.

The displayed reciprocal identity and c²=−w/t0³ show that this is an actual isomorphism to the conjugate equation. The cocycle is strict because cσ(c)t0³=1. Define X0=r x, U=δ(X0−1)/(X0+1), V=k y/(X0+1)³. The combined Galois action sends X0 to 1/X0 and acts trivially on U,V; this is direct substitution from the norm and Hilbert-90 identities. Their equation is

    V² = [k² e/(2δ)^6] (δ−U)^6 f_{s0}((δ+U)/(r(δ−U))).

The expression on the right is a sextic whose coefficients are in K exactly. The program explicit.gp checks the reciprocal identity, norm equations, both Hilbert-90 identities, the invariance of every coefficient and nonsingularity. It clears denominators by an actual square, divides by the largest common ideal-square factor (principal in our field) and then small.gp makes the square scaling x=5X and y=125Y. This gives the displayed equation, without changing its K-isomorphism class.

## Why the explicit model carries the full marking over K

The marked geometric QM object corresponding to our star has a K-model by Jordan (see README.md). Our explicit curve has precisely that geometry by the Baba–Granath reconstruction and the strict descent just given. One must also exclude additional automorphisms of the underlying polarized object rather than assume that a rational marked point makes every arbitrary underlying model good.

There are two independent arguments. First, a finite-order element of a degree-two rational division algebra which is not scalar has cyclotomic degree at most two; in B₁₀ order four is excluded since Q(i) does not embed (5 splits in Q(i)). A possible order three or six would yield an order-three automorphism of a genus-two curve. On the hyperelliptic quotient it then has the six branch points in two length-three orbits. Over an algebraic closure their configuration can be written (x³−a)(x³−a⁻¹), giving the additional nonhyperelliptic reciprocal involution; its elliptic quotient contradicts geometric simplicity of the QM Jacobian. So only ±1 occur. Second, on this particular model reduction at the place s=7 over 13 has no nontrivial PGL₂ automorphism of its six branch points: small-aut.gp enumerates all 120 ordered target triples of three distinct branch points in the finite splitting field F_(13³), exactly one induced Möbius symmetry passes. A good-reduction branch permutation specializes injectively since the six branch points are distinct, proving the same characteristic-zero assertion. Strong Torelli identifies polarized Jacobian automorphisms with these curve automorphisms in genus two.

Any natural Galois isomorphism of our K-model and the O-linear one supplied by the rational marking therefore differ only by central ±1. They induce the same conjugation on the maximal order. This establishes the K-defined full endomorphism structure for this explicit model without choosing a numerical root of a Mestre invariant.

## Direct point-count check

Independent counts on the displayed K-equation over F_p and F_(p²) at its good split primes produce exact degree-four Euler factors (X²−aX+p)²; the first two nonmatching traces already certify genuineness by their unequal squares. The following rows are checked directly, using only square tests and enumeration of all elements of the two finite fields, including both points at infinity when present.

| p | s mod p | #C(F_p) | #C(F_(p²)) | reduced a |
|---:|---:|---:|---:|---:|
| 13 | 6 | 4 | 172 | 5 |
| 13 | 7 | 20 | 204 | −3 |
| 19 | 4 | 14 | 420 | 3 |
| 19 | 15 | 24 | 430 | −2 |
| 37 | 16 | 20 | 1356 | 9 |
| 37 | 21 | 16 | 1276 | 11 |
| 43 | 13 | 44 | 2022 | 0 |
| 43 | 30 | 30 | 1924 | 7 |

At 13 the squared traces are 25 and 9, so no conjugacy quadratic twist is possible; their mod-three trace types agree with the actual independently computed marked three-line action. The model discriminant norm of the displayed small equation has support 2,3,5,7,31 (its valuations are not assertions of the minimal conductor). Potentially good reduction and the rational modular eigenpacket follow from the general proof in README.md.

Replay PARI/GP 2.17.2 with explicit.gp, small-counts.gp and small-aut.gp. No search for an unknown classical eigenform or known target coefficients is involved in this equation; it is obtained directly from the chosen nonrational marked point. The earlier source v290 is used only to identify the correct residual level cover, not to assume modularity.
