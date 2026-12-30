# v202 — Full mod-seven obstruction to the rank-zero torsion-fiber strategy

This records the sixth high-intelligence theory round, independently red-teamed by a native reviewer and the root. It gives a precise obstacle to one attempted proof of occurrence (v199), not an impossibility of occurrence itself. Even already-realized genuine elliptic systems satisfy the obstruction. We also isolate a non-torsion version of the finite-fiber construction and a uniqueness property of the canonical divisor map. No W_ss, conjectural geometric appearance or unverified new result is used in the theorem.

## 1. Statement

Let K be a number field and rho:G_K→GL₂(Q7) strongly absolutely irreducible with determinant cyclotomic. Fix a stable Z7 lattice and assume the residual projective image contains G=PSL₂(F7). Let P be a geometric noncuspidal point of a symplectic full-seven-level modular curve (any twist with its modular j-map), corresponding to an elliptic curve E. Suppose V7(E) is isomorphic to rho on the Galois group of some finite extension.

Write X for the full-level modular curve, geometrically the Klein quartic of genus three, and
```
δ(P) = [4P−K_X] ∈ Jac(X)(overline K).
```
Then its cyclic subgroup has geometrically Zariski-dense closure in Jac(X). In particular, for any finite extension L/K, any such X/L and nonconstant morphism f:X→A with A(L) rank zero, f(P) cannot be torsion. This statement does not require P rational over L, or E initially defined over K. More generally the latter conclusion holds if the sum of f-images of any actual L-rational canonical divisor is torsion.

Consequently, for a Bianchi compatible system satisfying the hypotheses, the fixed torsion-fiber construction of v199 cannot give matching finite-field local models at positive upper density on X(7) via such a rank-zero abelian image. This pertains to the elliptic full-level mod7 branch, and not to arbitrary QM level covers or arbitrary positive-rank images.

## 2. Keeping a large projective subgroup after changing to any potential realization

Set F=K(sqrt(−7)), k=F(j(E)). The elliptic curve E is non-CM and geometrically isogenous to each K-Galois conjugate, by potential equivalence, strong irreducibility and Faltings. The primitive generator of Hom(E^sigma,E) is unique up to sign. As in the classical [Ellenberg, Q-curves and Galois representations](https://people.math.wisc.edu/~ellenberg/MCAV.pdf), it defines at every prime l a continuous projective rational representation r_l(sigma)=[V_l(mu_sigma) sigma]. At 7 this agrees with the projectivization of rho on G_K: it agrees on a finite normal extension, and the centralizer of the strongly irreducible project's Zariski dense PGL2 restriction is trivial. If the conjugation initially occurs over the algebraic closure, uniqueness of the projective conjugator and Galois descent put the conjugator in PGL2(Q7). Identify the target lattice in this rational 7-adic space.

Claim: on G_F the kernel of the product of the r_l for l≠7 has 7-adic image equal to PSL₂(Z7).
- Its full 7-adic image is contained in PSL₂(Z7), since χ7 on G_F is a square of a 7-adic unit. The residual projective image is all PSL₂(F7) (the quadratic field F corresponds to the determinant square class; the intersection still contains the simple group).
- At l≠7 a compact projective subgroup fixes a vertex or an edge of the Bruhat–Tits tree. Up to an index-two subgroup and pro-l reduction kernel, its finite simple subquotients must come from subgroups of PGL₂(F_l). A 7-Sylow subgroup of the latter is cyclic and its normalizer acts on it by at most inversion, since it can only preserve or interchange the two semisimple eigenlines. If some subgroup yielded a quotient PSL₂(F7), lifting the order-three action of its 7-Sylow normalizer (Frattini adjustment in the preimage of the Sylow normalizer) contradicts that bound. Thus this simple group is absent even as a subquotient. The exclusion passes to closed subgroups of the product of away-from-seven compact groups: any finite continuous quotient of such a subgroup factors through finitely many finite reduction quotients, and filtering by coordinate projections shows its simple factors are subquotients of the individual groups.
- The residual image of the away-from-seven kernel is normal in PSL₂(F7); if trivial, PSL₂(F7) would be a finite simple quotient of the away product image, impossible. Thus the residual kernel image is full. A closed subgroup of PSL₂(Z7) with full reduction is the full group: lift U=1+e12, so any lift Ũ satisfies Ũ^7=1+7e12 modulo 49 (expand; sums of 1,i,i² over i=0,...,6 vanish mod7). Its conjugates span sl₂(F7); successive seventh powers generate each higher principal congruence layer. Closedness proves the claim. Work in the inverse image in SL₂ when interpreting matrix lifts; the center ±1 is harmless.

The field K(j(E)) is the stabilizer of the tuple of all Tate lattice homothety classes under these projective representations. To see the nontrivial direction, if a primitive conjugate isogeny mu_sigma stabilizes the homothety class at l, its two l-adic elementary divisors are equal. If both are positive it kills the full E^sigma[l] and factors through multiplication by l, contradicting primitivity. If all lattice classes are fixed, all those divisors are zero at every prime, so its degree is one, and sigma fixes j(E). Conversely an isomorphism preserves every class.

Choose a basis of the target lattice so the lattice of E is homothetic to diag(1,7^n)Z7² for some n≥0. The independent kernel image above contains
```
[a,0;7^n c,a^(-1)],  a∈Z7^*, c∈Z7.
```
These matrices preserve both 7-adic lattices and are realized by elements acting projectively trivially on every other lattice, hence fixing j(E). On the lattice of E, reduction yields the nontrivial projective Borel C7⋊C3 inside the image of G_k. Choosing a k-model of E from its non-CM j only changes scalar twists, so this group property is independent of that choice.

## 3. Klein Jacobian and the divisor obstruction

Let Y=X_{E[7]}(7) over k, the symplectic twist with the full marking of E[7]. The identity marking defines a noncuspidal k-point P_E. The geometry and full-level twist interpretation are classical, e.g. [Poonen–Schaefer–Stoll, Twists of X(7), §4](https://arxiv.org/abs/math/0508174).

Geometrically the curve is the Klein plane quartic x³y+y³z+z³x=0. An order-seven deck element u has three fixed points (coordinate vertices in the diagonal representation), hence its quotient has genus zero. Its characteristic polynomial on the six-dimensional rational Tate vector space of J_Y is the cyclotomic Φ7. The linear centralizer of u is therefore commutative at every coefficient prime. In particular Φ7 is irreducible over Q3 (ord_7(3)=6).

Because k contains F, the Galois action on the deck group is inner by h(sigma), the projectivization of the E[7] representation in G. For each rational Tate module of J one can write T(sigma)=h(sigma)B(sigma), where B(sigma) centralizes all deck transformations. Since this centralizer is contained in the commutative centralizer of u, the homomorphism B is abelian. Hence on the Galois derived group T=h. This implies equality of actions on all finite torsion subgroups (pass from rational to integral Tate lattices), **not on arbitrary non-torsion points**. The derived image of h contains an order-seven element, because h(G_k) contains the Borel C7⋊C3. This same element acts on V3(J_Y) with irreducible polynomial Φ7, proving that J_Y is k-simple. The conclusion is not geometric simplicity: the Klein Jacobian is geometrically isogenous to a product of CM elliptic curves.

Suppose D=[4P_E−K_Y] were torsion. It is k-rational and the derived-group Tate action on torsion gives uD=D. Thus the seven effective divisors 4u^i P_E for i=0,...,6 are linearly equivalent. The points are distinct, because E has no CM and a full level marking's overlying deck action has trivial stabilizer at such points (the only elliptic automorphisms ±1 have already been divided out).

If 4P_E is canonical, P_E is a hyperflex on the smooth plane quartic. Its orbit contains all 168 deck translates (even the weaker bound 24 from cyclic stabilizers of order at most 7 suffices). Each hyperflex has Weierstrass weight at least 2, but total Weierstrass weight of genus three is 24. Thus this case is impossible. If 4P_E is not canonical, Riemann–Roch gives h⁰(4P_E)=2. The linearly equivalent divisors include two disjoint members, so this is a basepoint-free degree-four pencil with seven totally ramified points. Riemann–Hurwitz gives total ramification degree 12, while these seven points alone require at least 21, contradiction.

Hence D is nontorsion. The identity component of the Zariski closure of the cyclic group it generates is a nonzero abelian subvariety defined over k (the generator is k-rational); k-simplicity forces it to equal J_Y, giving geometric Zariski density. Transfer along the geometric same-level modular isomorphism preserving the j-map from any marking/twist to this identity marking; the canonical divisor class is preserved. This proves the density statement for the original P.

## 4. Consequence for finite torsion fibers

For f:X→A over L, the Albanese-induced homomorphism f_*:J_X→A is nonzero if f is nonconstant. Use an actual Galois-invariant canonical divisor C=sum n_i Q_i on X, obtained from any L-rational meromorphic differential. Then f_*(δ(P))=4f(P)−sum n_i f(Q_i), where the sum is an A(L)-point. If A(L) rank zero it is torsion. If f(P) were torsion then the entire cyclic group δ(P) would have finite image under f_*, contradicting geometric density and f_*≠0. This remains true for L different from k and P only defined after a larger extension.

Now fixed b>0 and [b]f(x_u)=0 plus equality of the target's weight-two trace up to sign at positive upper-density good places would give a fixed geometric candidate P by the finite-fiber theorem v199. Algebraic Chebotarev and the same trace-matrix coefficient argument give potential matching over a finite extension (or use the special two-dimensional result of [Kulkarni–Patankar–Rajan, Theorem 1.5](https://arxiv.org/abs/1403.5635)). This contradicts the proved no-go. The sufficient condition in v199 is therefore not a necessary condition; a rank-zero image of this particular full-level curve cannot capture even already-realized systems of the specified type.

## 5. Uniqueness of the canonical divisor fiber and a non-torsion bridge

If Q is another geometric point of X with δ(Q)=δ(P) for a potential-match P, transfer both through the same geometric **modular** isomorphism to the scalar-marked twist X0 over F. Here a scalar matrix χ7² I has determinant χ7 on G_F since its values are squares of order dividing 3. Thus all geometric PSL₂(F7) deck transformations are F-defined. The Galois action on each Tate module of its Jac centralizes u of order7, so is in a commutative algebra and the derived group G_F' fixes all torsion.

For the transferred P0,Q0, 4[P0−Q0]=0. Therefore for sigma∈G_F',
```
sigma(P0)+Q0 ~ P0+sigma(Q0).
```
The Klein curve is nonhyperelliptic, hence two distinct effective degree-two divisors cannot be linearly equivalent. If P0≠Q0, the equality of these unordered effective divisors gives sigma(P0)=P0 and sigma(Q0)=Q0. In particular P0 is fixed by G_k'⊂G_F', with k=F(j(E)). A fixed scalar-marked moduli point over that group would require the projective E[7] action to be trivial, since its elliptic automorphisms are ±1 and the scalar projective mark is trivial. But h(G_k') contains the nontrivial order-seven subgroup proved in §2. Contradiction. Hence the geometric fiber of δ at such a P is a singleton.

This gives a sharper, non-torsion conditional route: if an L-rational point R of J_X is known and positive-upper-density local marked models satisfy δ(x_u)=R mod u with the matching traces, the finite-fiber argument produces a potential-match P in that fiber. Its uniqueness forces P∈X(L). The elliptic curve with its non-CM j then has an L-model and potential projective equivalence extends globally by strong irreducibility/centralizer triviality; equal cyclotomic determinants make the character difference quadratic. With L=K this yields an actual E/K after a quadratic twist. Constructing such R from automorphic data is a remaining open step; it cannot be torsion in the full-mod7 situation.

## 6. Explicit genuine modular control and a Hecke-only sufficient full-image test

For split Q7 coefficient realization with a stable lattice, if some good Frobenius has v7(Δ_v)=1, its mod7 matrix has repeated eigenvalue but is nonscalar (scalar reduction forces Δ divisible by 49), hence projective order seven with unique fixed line. Another good Frobenius with Δ nonsquare mod7 moves that line; conjugating supplies two distinct 7-unipotent root groups. In a basis of their two fixed lines the full upper and lower unipotent groups generate SL₂(F7) projectively. A nonzero mod7 square discriminant at another good prime independently certifies that Q7 trace algebra splits via nontrivial eigenvalues.

An explicit E/Q(i): let t=−13−6i, j=t³, c=j/(1728−j); E:y²=x³+3cx+2c. Direct finite field counts (mod7.py) give
```
p=13, i=5:  c=6, a=6, Δ=−16 nonsquare mod7
p=29, i=12: c=17,a=−1,Δ=−115 nonzero square mod7
p=29, i=17: c=20,a=−5,Δ=−91 (v7=1).
```
The two ordinary 29-reductions have distinct imaginary quadratic endomorphism fields, ruling out geometric CM and geometric conjugate isogeny. Caraiani–Newton [arXiv:2301.10509, Thm 7.1(1)](https://arxiv.org/abs/2301.10509) proves modularity over imaginary quadratic fields whenever E[5] is irreducible; in particular independent p17,i13 count a=−4 gives Δ=−52 nonsquare mod5, meeting residual irreducibility. Thus there is a genuine Bianchi compatible system which already has a geometric elliptic realization yet cannot satisfy the torsion-fiber condition on full X(7) with rank-zero abelian image.

The modular curve, Q-curve projective construction, finite simple group theory, and algebraic Chebotarev are standard inputs. The combined obstruction and uniqueness statements were derived and independently reviewed within this project, not asserted to be globally first or peer reviewed. This is a precise limitation of one inverse strategy, not a counterexample to ES.
