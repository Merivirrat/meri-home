# Quadratic points on two genus-two norm curves of the QM10 level-three inverse

Let d be a nonzero rational number. Write H_d for the smooth projective double cover
y²=−F(d u³), F(h)=27h²+46h+27, and p:H_d→P¹ for its u-coordinate. The sextic is separable since F has two nonzero distinct roots. A pencil point here means a closed point above P¹(Q). Each rational base point has exactly one closed point of degree two, including infinity (residue field Q(√−3)): F is strictly positive on R, and the leading coefficient −27d² is negative. H_d(R) is empty.

**Theorem.**
1. If d is a noncube, let θ be its real cube root and F₀=Q(θ). Take E₊: y²=x(x²−234x−135) and E₋: y²=x(x²−18x−3375). If either E₊(F₀) or E₋(F₀) consists solely of O and (0,0), every quadratic point of H_d is a pencil point. In particular this holds for d in 2·Q*³ or 4·Q*³ (including the D43 norm curve d=2).
2. For d=k³ (k∈Q*) the quadratic points not in the pencil form precisely **one closed point**, with two conjugate geometric points (u,y)=((1±2√−2)/(3k),0). In particular the D228 norm curve d=1 has a genuine exception over Q(√−2); it has none over Q(√−57). These statements classify the norm curves, not all genus-five lifts.
3. For comparison, d=3 from the D408 inverse allows the weaker uniform conclusion over quadratic fields ramified at 17 by the independent local argument of v295. The theorem does not classify all quadratic points for d=3.

**Proof.** Put t=θu, X=t+1/t, Y₊=y(t+1)/t² and Y₋=y(t−1)/t². On finite nonzero u we obtain Y²=(X−r)f(X), r=−2,+2 respectively and f(X)=−27X³+81X−46, with roots e=2/3 and e₂,e₃=(−1±2√6)/3. Origin is the branch X=r, T the branch X=e. The coordinate x=f(r)/(X−r)−x₀ with x₀=3,75 and y'=f(r)Y/(X−r)² gives E₊,E₋. Translation by T acts on the negation quotient by x↦B/x, where B=−135,−3375. In terms of X these involutions are

    M₊(X)=−(33X+68)/(18X+33),       M₋(X)=(21X−32)/(18X−21).

Each exchanges r and e and interchanges e₂ and e₃. These assertions are identities of projective curves, so there is no loss at the branch X=r. Parameters u=0,∞ are in the pencil, and may be set aside.

For (1), let K be the quadratic residue field, and let σ generate Gal(KF₀/F₀). A curve point gives R in either elliptic quotient. For the rank/torsion hypothesis quotient, R+σR is O or T; hence σX=X or M(X), since negation fixes the quotient abscissa. Put n=uσu∈Q*, v=u+σu∈Q. On the nonfixed alternative, M has no pole (σX is finite), so
αXσX+β(X+σX)+γ=0 with (α,β,γ)=(18,33,68) or (18,−21,32). Expanding in the Q-basis 1,θ,θ² gives

    XσX=θ²n+v²/n−2+θ/(dn),     X+σX=θv+θ²v/(dn).

The θ and θ² coefficients force α/(dn)+βv=0 and αn+βv/(dn)=0. Thus d²n³=1, contrary to the noncube hypothesis by rational prime valuations. Hence σX=X. Since the roots of T²−XT+1 are t and 1/t, either t=σt or θ²n=1, the latter again impossible. Thus u∈Q. The field F₀ is Q(∛2) for both indicated classes d.

For (2), scale u by k. For K imaginary quadratic apply both quotients with F₀=Q, where E₊(Q)=E₋(Q)={O,T} as established below. If σX≠X, both involutions agree at X. Their only coincidence points are the distinct real irrationals e₂,e₃ (the two maps are distinct), not in K. Thus X∈Q. If t is nonrational, then σt=1/t. If y≠0, then t≠±1 and both Y's are nonzero with rational squares. Each is either rational or on the trace-zero line. Their quotient (t−1)/(t+1) changes sign under σ, so exactly one of them belongs to Q. This would give a rational point of one quotient with Y nonzero, whereas both rational points are branches. If instead y=0 then f(X)=0 and X=e. Solving t²−(2/3)t+1=0 gives exactly the stated conjugates. They do lie on H_d since t³+t⁻³=e³−3e=−46/27. There are no other real-quadratic points or exceptional projective points.

**Rank inputs and replay.** The classifications of the two rational Mordell–Weil groups need no database assumption: in v292 the rational two-isogeny descents both have Kummer images {−15,1} and {1,6}; all four classes are attained. Reduction at 7 gives order six and no rational three-torsion. Over Q(∛2), v293 shows exact two-isogeny Selmer dimensions 1,1 for E₊ by S-units and local Kummer witnesses; a good degree-one prime over 11 bounds torsion by six, and no three-torsion exists. The referenced verified rank scripts are in [v292](https://github.com/Merivirrat/meri-home/commit/607ef2ddeba2e10c5ab811d30d2a6a1c91f2971b) (finite.py) and [v293](https://github.com/Merivirrat/meri-home/commit/638363eef699b00778285beaf5e0fa39882b6a6a) (ranks43.gp and dependencies). (ranks43 additionally audits the independent rank-two Chabauty curve.) Run python3 identities.py for the algebra specific to this statement.

**Scope and literature.** The two elliptic quotients, the role of Jacobian ranks, and arithmetic of D₁₂-type genus-two curves are classical: see G. Cardona and J. Quer, [Curves of genus 2 with group of automorphisms isomorphic to D8 or D12](https://arxiv.org/abs/math/0203165); S. Siksek, [Chabauty for symmetric powers of curves](https://doi.org/10.2140/ant.2009.3.209), gives much broader methods for separating pencils from their exceptional low-degree points. The rational elliptic quotient data are also compatible with [Cremona's original tables](https://johncremona.github.io/book/fulltext/table1.pdf). We prove these point descriptions directly and do not claim that this is their first appearance. Classification of the three specific marked inverse fibers requires the separate v292, v293 and v295 arguments.
