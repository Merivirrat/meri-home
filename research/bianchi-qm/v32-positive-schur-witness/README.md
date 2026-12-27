# v32 — Positive Schur-division certificates from the local p-adic Weil action

2026-12-28 (UTC+8). A positive witness, complementary to the exclusion filters in v15/v29/v30 and the effective classification in v31. This is not a new abelian realization; the explicit example is a control from our already modular v25–26 curve. Developed with GPT-6.2 Astra Ultra with independent finite-field checks. For applications to arbitrary Bianchi forms at p we use the July 2026 A'Campo et al. local-global compatibility preprint, not an assumed generalized Eichler–Shimura theorem.

## 1. Positive division criterion

Let ρ_p be an absolutely irreducible rank-two Galois representation with rational traces (in Q_p), potentially semistable over K_v, with both normalized Newton slopes 1/2 in the cohomological convention. Let C_p be its degree-two Schur image algebra. Let τ be the semisimplified underlying potentially semistable Weil action. If there exists w in the local Weil group such that τ(w) has two distinct eigenvalues belonging to Q_p, then **C_p is division**.

Proof: assume C_p split. Then ρ_p has a two-dimensional Q_p-model. Its potentially semistable isocrystal M over Qp-breve has rank two and slope 1/2. By Dieudonné–Manin, End_φ(M) is the division quaternion algebra over Q_p. Fontaine's linear Weil action, obtained before completion by r(w)=g(w)φ^{−α(w)} as in v30, is Qp-breve-linear and commutes with φ. It thus lies in this division algebra. If the two Weil eigenvalues are distinct and in Q_p, then (r(w)−α)(r(w)−β)=0 with both factors nonzero by Cayley–Hamilton. Semisimplification of the underlying Weil action does not change these eigenvalues. This contradicts the absence of zero divisors. Hence C_p is nonsplit, so division. QED.

Unlike observing only nonsquare good-Frobenius discriminants at coefficient primes away from the residue characteristic, this test positively certifies division. It combines a genuinely local p-adic slope constraint with the Weil action. Distinct eigenvalues may come from an inertia element, not just Frobenius. The method uses the same Frobenius-commutant framework as v29–30 and related Xu arXiv:2611.33116 Appendix B.

## 2. Inert good-place criterion from one Hecke value

Let K be imaginary quadratic, p inert, v=(p), q=p². Let π_v be unramified, and let a_v be its rational integral Hecke trace. The July 2026 p-adic local-global theorem gives crystallinity and identifies φ^f (f=2) eigenvalues, in the cohomological normalization here, with the roots of X²−a_v X+p². If a_v∈{0,±p} they have Newton valuations one and normalized slopes 1/2.

- a_v=0 and p≡1 mod4: the roots ±pi are distinct elements of Q_p;
- a_v=±p and p≡1 mod3: roots are p times primitive third or sixth roots, distinct in Q_p.

In either case the criterion proves C_p division without assuming an abelian realization. Equivalently, for an unramified local extension of degree f, if a Q_p-model exists, a simple eigenvalue α∈Q_p of the linear operator φ^f gives a φ-stable one-dimensional K_v-eigenspace; on it φ is uσ-semilinear and φ^f=N_{K_v/Q_p}(u), whose valuation is divisible by f. For inert v with both slopes 1/2 and α∈Q_p the valuation one is not divisible by two, another proof of contradiction. Both arguments require actual distinct rational local eigenvalues, not merely a congruence or approximate numerical zero. No converse is asserted if these tests fail.

At a bad place the first criterion is applicable directly to the potential Newton slopes and an inertia or Frobenius element of the local WD parameter. One need not assume good reduction or unramified K_v there.

## 3. Exact control at the inert prime 7 in our modular QM14 family seed

For the v24–26 seed K=Q(w), w²=−107, the explicit twisted sextic is modular by v26. At the inert prime 7 the v25 change of variables uses π³=7, x=π²z, y=7²Y; after the global twist d'=3(10865283455+308915901w)/2≡4 mod7, the normalized residue equation is
Y²=4+3z³+3z⁶
over F49=F7(w), w²=5. This polynomial is smooth: its derivative is 2z²(1+2z³), and at z=0 (respectively z³=3) the polynomial is 4 (respectively 5). Its leading coefficient 3 is a square in F49, giving two points at infinity. Independent point counting yields 6 zeros, 7 nonzero-square values and 36 nonsquare values, hence #C(F49)=22. The genus-two Frobenius trace is 28, the maximum 4√49. By the Weil bound each of the four eigenvalues has absolute value 7; equality of their real sum with 28 forces every eigenvalue to be 7. Thus all normalized slopes are 1/2. This conclusion uses exact point count, not an assumed QM endomorphism algebra.

The cubic extension is totally ramified and μ3 is contained in K_v. Its inertia generator acts on the smooth model by z↦ζ3 z, fixing Y up to a convention of inverse action. The quotient is Y²=4+3V+3V² (V=z³), genus zero; hence there are no inertia invariant classes in H¹. The two-dimensional Bianchi WD constituent is specified by v26 modularity; its inertia determinant is trivial, so its inertia generator has both primitive cube-root eigenvalues. In Q7 these are distinct, since 7≡1 mod3.

Applying §1 at p=7 forces **C_7 to be division** from the potential Newton slopes and the local inertia action. The known QM14 geometry is used only to supply and certify the automorphic WD data through the prior modularity result, not as the reason the algebra is division. At p=2 for this seed the inertia order-four roots ±i do not belong to Q2, so this particular test does not certify that remaining Schur prime. A pair of local examples over Q(sqrt(−3)) of known discriminant 10 (Schembri C2,C3) similarly have good-place Hecke traces −5,+5 at inert 5, respectively; the square root needed is sqrt(−3) not in Q5, so the good-place positive test does not decide them. This demonstrates that the criterion is sufficient but not complete.

[verify.js](verify.js) replays the finite-field counting, the derivative gcd test, and the primitive cube roots mod7.

## 4. A scalar-inertia twisting obstruction

A related inference from the residual-character step of v31: if a rational form has scalar quadratic inertia at every bad place and a good inert division prime l>3 (Fontaine–Laffaille range), then the FL residual character θ_l has exactly one of the two embedding weights equal to one, so its unit value at −1 at l is −1. At the other ramified local places its restriction to local units is the scalar quadratic inertia character μ_v mod l. The global unit relation of class field theory forces ∏_{v bad} μ_v(−1)=−1. Consequently in that situation no global quadratic twist unramified outside the bad places can remove all the finite scalar ramification: such a character would have to be trivial on the diagonal global unit −1. In particular a level-one form has no such division prime l>3 inert and unramified in K. Combining this with v15 excludes all good l>3 outside disc K. This does not exclude small primes, and does not assert that local scalar characters always extend to a global twist when the unit condition holds. Exact extension of a prescribed quadratic character from the kernel of Cl_M→Cl_K further requires triviality on its intersection with 2Cl_M.

## References

Kedlaya, https://arxiv.org/abs/1606.01321 §3.1 (isocrystal endomorphism algebras); A'Campo–Hevesi–Thorne–Whitmore, https://arxiv.org/abs/2607.11763v1 Thm. 1.2.1/Cor. 1.2.2 (p-adic local-global compatibility, preprint); Xu, https://arxiv.org/abs/2611.33116 Appendix B (related Frobenius-commutant mechanism for local Schur classes); Calegari–Gee, https://math.uchicago.edu/~fcale/papers/Irr.pdf Lemma 5.1 (residual character method); Schembri, https://arxiv.org/abs/1804.07225 (comparison examples); our v24–26 and v29–31. No comprehensive external priority determination yet. The next goal is to apply the positive test to Hecke systems for which no geometric model is known and to use it with the finite support classifier.
