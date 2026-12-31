# v272 — a proved Hasse-principle failure on the D43 mod-nine inverse
## Complete global exclusion by a 256-class Mordell–Weil certificate

**Theorem (explicit curve).** Let K=Q(a), a²−a+11=0, and let T/K be the quartic étale field defined by

    f(t)=t⁴−(18a+84)t²−(144a+344)t−279a−291.

Write θ for its root. Set

    D = [(527a−4029)+(304a−1431)θ+(17a−60)θ²+(−5a+9)θ³]/4.

Define X⊂P(T)=P³_K by the two homogeneous cubic equations

    D^(-1) u³ ∈ span_K(1,θ).

Then X is a smooth geometrically integral curve of genus 10, X(K_v) has noncuspidal points at every place v of K, and **X(K) is empty**.

This proof concerns the fixed twist explicitly reconstructed from the Bianchi Hecke coefficients of 2.0.43.1-256.1-e in [v268](../v268-D43-Hecke-only-mod9-inversion/README.md). That identification uses the mod-nine Kummer inversion in v266/v268. The above theorem about the displayed curve does **not** depend on the Bianchi form being correctly matched, on the existence of a QM surface, or on any unproved modularity or Tate–Shafarevich finiteness statement.

The earlier v269 result was a finite height-box exclusion, not an emptiness theorem. The proof here has no height restriction and does not use that large search. The direct algebraic and finite-field certificates are included. General Mordell–Weil sieving is classical (Scharaschkin; Bruin–Stoll, [The Mordell–Weil sieve: proving non-existence of rational points on curves](https://arxiv.org/abs/0906.1934)). The specific new-to-this-project calculation is the Hasse failure for this Hecke-derived twist using its lower-dimensional arithmetic factor.

## 1. Explicit input and model

Let F=T regarded as an absolute degree-eight field, with primitive element r satisfying

    r⁸−3r⁷+7r⁶+6r⁵−6r⁴+6r³+7r²−3r+1=0.

The embeddings a,θ, and D are in point-direct.gp (from v270). That script verifies a²−a+11, f(θ)=0, and the original quotient point. The relative formula for D above agrees with the absolute expression recovered in v268. Its inverse in the θ basis is

    [(-566a+2315)+(-305a+722)θ+(-19a+19)θ²+(4a−1)θ³]/8.

equations.py performs exact polynomial reduction, checks D D^(-1)=1, and prints the two primitive integral cubics (8 times the coefficients of θ² and θ³ in D^(-1)(u0+u1 θ+u2 θ²+u3 θ³)³). No raw upstream dataset is required to reproduce the Hasse counterexample. In the field definition the absolute degree, irreducibility, and embeddings can be checked by PARI.

Over an algebraic closure, including the geometric special fiber at any v of residue characteristic not 2 or 3, the four coordinates satisfy

    u_i³/D_i = A+Bθ_i  (i=1,...,4),

where θ_i are the four distinct cusp coordinates. Indeed D is a unit and disc f is supported only over 2,3 (absolute norm from F is 2^128·3^24). A nonzero affine-linear polynomial at four distinct θ_i vanishes at most once, so any point has at least three nonzero u_i. Any two columns of the linear constraint matrix for the span(1,θ_i) are linearly independent (complementary Vandermonde minors). Therefore the Jacobian of the two cubics has rank two at every geometric point, since char≠3. The connectedness theorem for projective complete intersections and smoothness imply geometric integrality. Adjunction gives genus 10.

The induced degree-27 map X→P¹ is a geometric C3³ cover, ramified at the four cusps with index three, so there are exactly 36 geometric cusp points. The same smooth integral model is available at all v of residual characteristic not 2,3 (including the prime over 43).

## 2. Everywhere LOCAL, with an independent elementary proof

For a noncuspidal finite parameter t, a point exists locally if there is λ∈K_v^* such that

    λ D(t−θ) is a cube in F⊗_K K_v.

At infinity one substitutes the homogeneous linear factor 1. At the two wild places, use exactly these known witnesses:

| v | t | λ |
|---|---|---|
| above 2 | 0 | a |
| above 3 | 12a | 108a+36 |

Both power tests in the two F-places over each v return true. Both f(t) values are nonzero. At all remaining places with q=N(v)<500, enumerate all t∈P¹(k_v) and scalar representatives modulo cubes. One exact noncuspidal residue point is found at every such place, and lifts by Hensel (char not 3). There are exactly 100 places here (96 from rational split primes, three inert, one ramified); local-all.gp prints the witnesses. An independent audit-local-all.gp uses the canonical scalar −1/f(t) (norm D=−1, [F:K]=4), and exactly re-verifies all 100 good and both bad places.

For q≥500 the smooth genus-10 reduction has at least q+1−20 sqrt(q)>36 points by Hasse–Weil. It has at most 36 cusp points, so it has a noncuspidal point lifting to K_v. This establishes local solubility at every finite place **without relying on trace tables, Honda–Tate or a modularity theorem**. At the complex archimedean place the assertion is immediate.

## 3. A necessary arithmetic elliptic constraint on a global point

Over F consider the omitted-cusp genus-one curve

    C: W³=g(t,z),  g(t,1)=−f(t)/((t−θ)D).

Then any global K-point of X projects to a point on C(F) whose t∈P¹(K). For example represent it by an element u∈F with u³=λ D(t−θ). Over F the three other factors form the cubic étale algebra H=F[β] with defining polynomial f(x)/(x−θ). Evaluate the same u at β and take W=Norm_(H/F)(u(β))/λ. Then W³=g(t,1), since Norm_(H/F)(D(β))=−1/D. The same construction is homogeneous at infinity. In particular

    Norm_(F/K)(W)³=Norm_(F/K)(g(t,1))=−f(t)³,
    Norm_(F/K)(W)=−f(t),

the last equality since K has no nontrivial cube root of unity. We will use this equality for a stronger five-place certificate; a second proof does not use it.

The binary cubic covariants provide an F-morphism C→E' with

    E': Y²=X³+B,  B=−27·16 disc(g).

For g(t)=g3 t³+g2 t²+g1 t+g0 put

    H=(g2²−3g3g1)t²+(g2g1−9g3g0)t+g1²−3g2g0,
    J=12 H' g−8 H g'.

The polynomial identity is J²=(4H)³+B g², so the map sends (t,W) to (4H/W²,J/W³). It extends at W=0 to the point at infinity; the discriminant of g is a unit at the primes used below, so its simple branch roots have H nonzero. At t=∞ use the homogeneous leading coefficients in degrees 3,2,3,4 for g,H,J,f. No issue of a choice of isogeny generator sign enters the global proof.

## 4. Rank and saturation: precisely 256 global residue classes are sufficient

v270 computed a rigorous 3-isogeny rank upper bound four. The class group of F is certified, the two exact isogeny Selmer dimensions are 2 and 3, and the rank bound is 2+3−1=4. The included data.gp, local.gp, fast.gp and torsor.gp reproduce the certificate. The rank proof is independent of the global point search.

v271 gave explicit independent pairs on the two quartic-field components (plus-rank-two.gp and anti-rank-two.gp), so rank E'(F)=4 exactly. Their combined four free directions over F are independent because the two quadratic-descent eigenspaces are complementary. There is no rational 2-torsion (checked directly), hence the torsion group has odd order. Initially the four generators need not generate modulo 2: the local kernel was [0,5,11,14] for bit masks of the four points. This is crucial, since just taking the first four points modulo 4 would be invalid.

The exact global halving script mw-2enlarge.gp replaces the first generator by the half of Q1+Pminus, and the second by the half of Q3+Pminus+Qminus. Each division is solved in the actual degree-eight F using the x(2P) quartic equation and verified by exact group operations. Therefore the subgroup index improves by exactly 4. With the resulting four generators G1,...,G4, the degree-one F primes over 11 give local-kernel sizes

    16 → 8 → 4 → 2 → 1.

For each prime the reduction is projected by the exponent divided by gcd(exponent,2), which kills twice the local group. The final kernel consisting only of zero proves the four points independent in E'(F)/2E'(F). With rank four and odd torsion, their subgroup (including the torsion) thus has odd index. Consequently the same four points generate modulo 2^n for every n, by Nakayama / the finite-index argument. In particular **every** element of E'(F) is represented modulo 4E'(F) by one of the 4^4=256 vectors c∈{0,1,2,3}⁴; torsion is divisible by 4. We do not assert full saturation at odd primes and do not need it.

## 5. Exact global exclusion

For each of the rational primes 11,23,31, which split in K, take both K-primes k over p. For a fixed k, the same t∈P¹(F_p) must be used at every F-place q above k. Enumerate **all** t including infinity and all W in the residue fields satisfying W³=g(t). To a choice associate local covariant points P_q. If a global C(F) point with t∈K exists, its image in E'(F) lies in a common class c modulo 4. Reduction gives the necessary simultaneous constraints

    P_q − Σ_i c_i reduction(G_i) ∈ 4 E'(k_q)    for every q over k.

With the additional norm equality from §3 we only need the first five K-primes. The exact full-quotient implementation enumerates all points of E'(k_q) and their multiples by four, checks the enumeration against ellcard, and uses exact group equality. Residue field sizes are p and p² only. It starts from all 256 global coefficient vectors, with integer code c1+4c2+16c3+64c4:

| p | a mod p | possible local parameter residues | remaining common classes |
|---|---:|---:|---:|
| 11 | 0 | 5 | 64 |
| 11 | 1 | 5 | 16 |
| 23 | 4 | 9 | 8 |
| 23 | 20 | 9 | 4 |
| 31 | 5 | 16 | 0 |

After the fourth prime the exact four survivors are codes [0,70,190,240]. The next prime eliminates all four. This is not a local point obstruction: each row admits many t values before the global classes are imposed. The program independent-mw4.gp uses the full 4E'(k_q) membership tests, not an approximate height or a selected finite-field point.

A separate implementation mw-2sieve-independent.gp computes the binary cubic covariants with opposite Y sign, translates by the known global point P0, and uses the necessary scalar projection by exponent/gcd(exponent,4) instead of full quotient membership. It independently enumerates each finite field, including all W=0 choices and infinity. With the norm equality it returns exactly the same cardinality sequence 256→64→16→8→4→0. **Even omitting the norm equality entirely**, the larger necessary set reduces 256→64→16→8→4→1→0 when the second prime over 31 (a=27) is also used. Thus the result does not depend on imposing the norm restriction.

A positive control mw4-control.gp feeds the exact degree-eight point of C(F) found in v270, whose parameter is not in K, allowing its actual residues separately at each F-place. The same local covariant map and group quotient membership leave a unique common mod-four class (code 16), rather than an erroneous empty result. This emphasizes that the obstruction lies in descending the parameter to K, not in the genus-one torsor itself.

Every global point of X would give such a parameter and global elliptic class; the empty set therefore contradicts its existence. This completes the proof.

## 6. Scope and priority

This is a complete Hasse-principle failure of the explicit genus-10 twist over the imaginary quadratic field Q(sqrt(−43)). It is a stronger statement than absence below any finite height. Both genus-one stages over the cusp field are themselves soluble (v270/v271). The actual obstruction is the joint global descent condition on their parameter; it appears already at the mod-four Mordell–Weil level on an arithmetic factor of the genus-ten Jacobian. There is no use of a Sha finiteness conjecture in the argument.

The known QM10 Bianchi source is not a counterexample to generalized Eichler–Shimura: nonoccurrence as an elliptic curve is compatible with occurrence as a QM abelian surface. With the v266/v268 representation identification, the result is a finite-level obstruction to elliptic mod-nine realization despite local realization. It does not prove any general occurrence theorem or claim to resolve all level-nine twists. We do not yet identify the precise Brauer–Manin class; the mod-four Mordell–Weil obstruction is enough for the unconditional emptiness theorem.

Foundational explicit X(9) twists are due to Fisher ([On families of 9-congruent elliptic curves](https://arxiv.org/abs/1504.07891)); related global modular-curve computations and descent are established literature. A limited literature scan did not locate this exact Hasse counterexample. No assertion of worldwide priority, nor of a first Hasse failure for a modular twist, is made.

## Reproduction

- Python with SymPy: `python equations.py` prints the two explicit cubics.
- PARI/GP 2.17.2: `gp -fq local-all.gp`, then `gp -fq audit-local-all.gp` verify everywhere local.
- `gp -fq torsor.gp` certifies the rank bound; `gp -fq anti-rank-two.gp` and `gp -fq plus-rank-two.gp` verify the exact rank witnesses.
- `gp -fq mw-2enlarge.gp` verifies the two exact halvings and odd index; `gp -fq independent-mw4.gp` proves global emptiness.
- `gp -fq mw-2sieve-independent.gp` independently proves global emptiness even without the norm constraint; `gp -fq mw4-control.gp` verifies the positive control.

All inputs and exact witnesses for these computations are included. Outputs may differ in harmless basis/sign conventions across PARI releases; the ranks, class counts, and empty intersection are invariant. The upstream Hecke inversion is separately reproducible using v268 if desired.
