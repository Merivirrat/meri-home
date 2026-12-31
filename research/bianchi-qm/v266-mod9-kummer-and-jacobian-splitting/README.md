# v266 — a cubic-étale mod-9 inverse, and splitting every genus-ten level-nine twist

This continues the level-eight inverse framework in v253–v265 with coefficient prime 3. Explicit level-nine congruence curves are classical: [Tom Fisher, On families of 9-congruent elliptic curves](https://www.dpmms.cam.ac.uk/~taf1000/papers/congr9.pdf), especially §4 generalized Fermat descriptions and §5, already constructs the two level-nine covers from a reference elliptic curve. [Lario–Rio, On elliptic Galois representations and genus-zero modular units](https://numdam.org/articles/10.5802/jtnb.578/) explains the mod-three geometry. We claim no worldwide priority for the generalized Fermat/quotient constructions. The useful form for inverse Bianchi input is the explicit Kummer twist of an arbitrary **given mod-nine lift**, the signed Frobenius-defect formula in the quartic cusp algebra, and the descended genus-ten splitting.

## 1. The relative representation space

Let K be a characteristic-zero number field, and rho_9:G_K→GL₂(Z/9) have cyclotomic determinant. Suppose a reference elliptic curve E0/K has a specified mod-three isomorphism with rho_3 (we do not assume a reference mod-nine realization of rho_9). Put rho0=E0[9]. After matching bases modulo 3,

    rho_9(g) rho0(g)^(-1) = 1+3 X(g),    X(g) in sl₂(F₃).

The equal determinants imply trace zero; the homomorphism rule makes X a cocycle for conjugation by rho_3. Changing the lift of a matching basis adds a coboundary. Thus the relative lifts modulo conjugacy fixing the mod-3 identification form the usual H¹(G_K,sl₂(F₃)) torsor.

Let T be the degree-four étale algebra of the four projective lines of F₃² with residual Galois action (the cusps of the level-three twist). For a nonzero v on a line, put N_v(w)=det(v,w)v. Since the only nonzero scalars in F₃ are ±1, N_v depends only on the line. The four matrices have sum zero, and any three span sl₂. For g∈GL₂(F₃), g N_v g^-1=det(g)^-1 N_(gv). Since det(g)^-1=det(g), and 4≡1 mod3, this identifies sl₂ with the augmentation of the permutation module on the four lines, tensored by the mod-three cyclotomic character. Equivalently the Galois module is

    M = ker(Res_(T/K) μ₃ -> μ₃),

with the norm map. The sequence is split by the scalar diagonal (degree 4 prime to 3). Kummer theory then gives the exact cohomology identification

    H¹(K,M) = ker(N: T*/T*³ -> K*/K*³).

Equivalently one can use T*/(K* T*³), choosing the unique norm-one squareclass analogue (cubeclass here) by scalar normalization. We use the oriented isomorphism sending a normalized tuple (x_i) to -Σ x_i N_i. Indeed an analytic loop around the first cusp of X(3) sends τ to τ+3, hence transports the marking on 9-torsion by right multiplication with 1+3N_i; our left deck action on markings α:M→E[9] is α→α g^-1. Thus the corresponding positive cube-root monodromy is the deck element 1−3N_i. Conjugation transports the convention to the other cusps. This sign is checked against independently point-counted 3-congruent elliptic controls below. This is valid for all residual images, including nonsurjective ones and products of étale fields. In practice, if both representations are unramified outside S, candidate D classes are in the corresponding S-unit/S-class cubic Kummer space; one must certify that finite space rather than assume unit generation.

## 2. Trace defect is a sum of line-field cubic residues

Let g be a good Frobenius, q its residual matrix, d=det(q)∈{±1}, and write X(g)=−Σ x_i N_i in normalized augmentation coordinates. Then

    (tr rho_9(g)−tr rho0(g))/3 = tr(X(g)q)
        = −Σ_i x_i λ_i,     λ_i=det(v_i,q v_i),

in F₃. Under the permutation π of the four lines, λ_(π i)=d λ_i. For each orbit O of length k, only orbits with d^k=1 can contribute: otherwise λ_i=−λ_i forces zero. For d^k=1, the contribution equals −λ_i times the i-coordinate of the cocycle at g^k. This follows by summing X(g^k)=Σ_r q^r X(g)q^-r: the coordinate is Σ_r d^r x_(π^-r i). Under Kummer/Shapiro this is exactly the cubic residue evaluation of D at the degree-k place of the line algebra over the good prime, where the residue field contains μ₃. The starting-line and primitive-root convention must be aligned, as in the earlier residual comparison; changing it simultaneously changes both signed factors, not the result.

This is a linear equation in the finite cubic Kummer class space, using the actual signed trace defect, not just trace cubes or Frobenius permutations. It provides a direct Hecke-to-relative-9-lift reconstruction mechanism. The exact 1296 cases (all 48 residual matrices × all 27 trace-zero vectors) are checked by check.py. Full rank is not automatic: when trace-only constraints leave a kernel, extra Frobenius or appropriate local conditions are needed. There is no claim that every Bianchi target already has a computed D class.

## 3. Explicit projective cubic cover over the mod-three base

The mod-three reference twist X0(3) is a projective line over K, with a K-rational noncuspidal reference point t0 corresponding to E0. Choose a K coordinate t so that infinity and t0 are distinct from the four cusps; let θ∈T be their finite-coordinate tuple. The level-nine covering over an algebraic closure is a C3³ cover of this line, ramified at the four cusps with index 3. The group is precisely the determinant-one kernel mod 9 to mod 3. The four oriented cusp inertia generators correspond under our left deck action to 1−3N_i (inverse of the transported marking, as fixed above). Their sum relation is zero. Thus the covering is the maximal exponent-three abelian Kummer cover of a projective line punctured in four points, as in Fisher's equations; over the closure it is given by cube roots of ratios of the four linear factors.

The twists of this fixed base cover are classified by H¹(K,(Res_T μ₃)/μ₃)=H¹(K,M). To make the reference explicit, write homogeneous projective coordinates u∈P(T)=P³ and t∈P¹. The reference cover has a K-point over t0, so its Kummer constants can be normalized to make that fiber [u_i]=[1,1,1,1]. Concretely the reference model is

    u³ = scalar · (t−θ)/(t0−θ)  (in T),

where the equality is projective; work homogenously at infinity. Any Kummer twist of this cover with a K-point at t0 has trivial projective constant class on that fiber, proving the normalization. For D representing the relative difference computed in §2, the required cover is

    u³ = scalar · D (t−θ)/(t0−θ).

Eliminate t and the scalar: the element D^-1(t0−θ)u³ must lie in the two-dimensional K-subspace generated by 1 and θ. This gives exactly two cubics in P³, i.e. a genus-ten curve (over the closure a smooth intersection of two diagonal cubics). The sign of D follows the usual cocycle convention: multiplying the reference coordinates by a tuple of cube roots of D gives the twist whose conjugated descent action is multiplication by g(D^(1/3))/D^(1/3); identify the geometric action of a deck element with right precomposition by its inverse on the marking. Choosing the opposite orientation in the monodromy convention replaces every D consistently by D^-1; it is not a free per-place sign. The explicit Tate transport and the independently point-counted controls fix the convention in this note.

This explicit construction works equally for all residual projective orbits; it uses no unknown actual mod-nine point. A noncuspidal K-point of this particular twist gives elliptic level-nine realization with the specified congruence marking. The difficulty is now the point search/occurrence on this curve, not writing a large linear representation as an unspecified twist.

## 4. Jacobian splitting over the original number field

Over an algebraic closure the 13 nonzero character lines of C3³ are the exponent vectors (m1,m2,m3,m4) in F₃⁴ with sum zero modulo simultaneous negation. The corresponding degree-three quotient cover has branch support exactly the nonzero mi; its genus is support size minus 2 by Riemann–Hurwitz. There are six lines with two nonzero entries (genus zero), four with three entries (genus one), and three with four entries (genus two; two plus, two minus). The nonzero eigenspaces of the deck group on differentials group into these character pairs, and pullbacks from the corresponding quotient Jacobians span disjoint eigenspaces of total dimension 4+6=10. Their sum is an isogeny.

The genus-one lines are canonically identified with the omitted cusp, hence form the degree-four cusp algebra T. The genus-two lines are the three unordered partitions into two pairs, giving the cubic resolvent algebra R of T. The quotient curves are defined over their stabilizer fields (take the quotient by the descended subgroup), so the sum descends over K via Weil-restriction adjunction. For every such level-nine twist X we obtain the arithmetic decomposition

    J(X) ~_K Res_(T/K) J(C_1) × Res_(R/K) J(C_2).

Here C_1/T is genus one and C_2/R genus two, componentwise if T or R splits; each is the actual arithmetic quotient of the constructed cover, not an arbitrarily chosen geometric model. Over a field splitting the cusp algebra and μ₃, their explicit cyclic equations are w³=Π_i [D_i (t−θ_i)/(t0−θ_i)]^{m_i} with mi lifted to 0,1,2. Hence the method can be implemented by direct descent of these low-dimensional factors. This does not require a K-point on X.

## 5. Geometric elliptic factors, including a non-CM branch

Each genus-one factor is a three-branch cyclic cubic cover, with j=0. For genus two, the four cusps of X(3) can be moved to ∞,1,ζ₃,ζ₃² by the classical Hesse pencil. The tetrahedral A4 action is transitive on the three pair partitions, so all three genus-two quotients are geometrically isomorphic. Take the representative

    w³=(t−1)/(t²+t+1).

The quadratic equation for t gives the genus-two hyperelliptic model Y²=1−6w³−3w⁶. By a scaling over the algebraic closure this is C:Y²=x⁶+2√(-3)x³+1. The involution (x,Y)→(1/x,Y/x³) and its product with the hyperelliptic involution give two degree-two elliptic quotient maps, with u=x+1/x and v=Y(x±1)/x². Their quartics are

    v²=(u±2)(u³−3u+2√(-3)).

The disjoint differential eigenspaces give an isogeny J(C) to the product. The two j-invariants are (7317±18981√(-3))/2. Their Φ₃ vanishes (exact PARI check), hence these two elliptic curves are geometrically 3-isogenous. They are not CM: their j's are degree-two **nonreal** algebraic integers, whereas the singular moduli of degree two have imaginary-quadratic order class number two, so every ideal class is its inverse and complex conjugation fixes all singular moduli. Thus the geometric result is

    J(X) ~ E_(j=0)^4 × E_nonCM^6,

where E_nonCM has one of the displayed j-invariants. Unlike X(8), the level-nine Jacobian is not of CM type. This does not assert that the six non-CM elliptic factors descend individually to K.

The decomposition, trace identity and model give a new-to-this-project path along the coefficient prime 3, particularly useful when a quaternionic Schur algebra is nonsplit at 2 but split at 3. A split coefficient-place assumption is necessary to speak of the original two-dimensional integral rho_9; we do not apply it at a division coefficient place. Full geometric occurrence and higher-level compatibility remain open. Tests: `python check.py` gives 1296 exact finite group comparisons, the 6/4/3 quotient character count, and direct point-count additivity on 42 finite split-field covers (three differing D tuples at 14 primes). `python symbolic.py` verifies the explicit genus-two quotient coordinate identities and j's; `gp -fq jcheck.gp` verifies Φ₃. `gp -fq control.gp` additionally uses two actual directly 3-congruent curves over Q from Fisher Theorem 1.1 (reference y²=x³−x+1, parameters (r:s)=(1:1),(2:1)). The homogeneous cusp quartic has affine roots θ=x(P)/3 for P the four mod-three lines; this follows by expanding the discriminant of the displayed Hesse polynomials. The reference point is infinity, and the relative cubeclass for a finite parameter t is (t−θ)^−1. At each good tested prime we independently construct a full mod-three basis over a finite field, compute its Weil pairing, Frobenius matrix, cusp orbits, cubic residues, and the genuine point-count trace defect. All informative cases require exactly the negative sign predicted by the marking transport. These finite tests supplement, not replace, the character decomposition and descent proof.
