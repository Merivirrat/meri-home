# v203 — Constructive mod-49 Kummer inversion and compressed all-depth trace comparison

Assume K imaginary quadratic, rational parallel-weight-two trivial-central-character Bianchi system with absolutely irreducible rho:G_K→GL₂(Q7), determinant cyclotomic, a stable Z7 lattice, and residual projective image containing PSL₂(F7). The signed residual representation M and its Weil-pairing identification det M=μ7 must be known; these can in principle be obtained by finite residual extension enumeration and trace/determinant comparison (v165). No actual elliptic curve or mod49 matrix representation is assumed. This is a concrete **decision/construction criterion for the elliptic branch**, not a proof that every input has a solution.

## 1. Intrinsic nonzero Kummer class

The residual image contains SL₂(F7) (its commutator projects onto perfect PSL₂; the central extension inside SL₂ does not split, since lifts of projective involutions have order4). Fix e≠0 in M and define D and L as the fixed fields of the stabilizer of {±e} and the line F7e, respectively. Transitivity and the diagonal action give [D:K]=24, [L:K]=8, D/L=C3. Choose tau corresponding to e↦±2e.

For g∈G_D write barρ(g)e=epsilon(g)e and choose an integral lift ẽ. Define
```
κ(g) = epsilon(g)^(-1) (ẽ ∧ ρ(g)ẽ)/7 mod7 ∈ μ7 .
```
The numerator is divisible by 7. In an oriented basis with first vector ẽ, the lower-left coefficient is 7c_g; multiplication gives κ(gh)=κ(g)+χ7(g)κ(h). Changing the lift adds a coboundary (χ7−1)v2, and a quadratic scalar twist cancels. Scaling e by a multiplies the class by a²; conjugation by a lift of tau gives precisely tau κ=4κ (the determinant factor in the μ7 target supplies the wedge orientation). The residual SL₂ lifts its full principal congruence layers by the order-seven argument in v202; the residual kernel contains an element I+7e21 modulo49, on which the cocycle is nonzero and all coboundaries vanish. Hence κρ is nonzero. If S includes the finite ramification set and primes above7, the class belongs to
```
H=(D*/D*^7)_unram_outside_S ^(tau=4).
```
This construction from the first congruence layer is independent of geometric occurrence.

## 2. Universal Kummer formula and absolute calibration

For the classical Tate normal form with point P=(0,0) of order 7, 
```
y²+(1−c)xy−by=x³−bx², b=t²(t−1), c=t(t−1)
Δ=t^7(t−1)^7(t³−8t²+5t+1)
c4=(t²−t+1)(t⁶−11t⁵+30t⁴−15t³−10t²+5t+1).
```
See [Brunault et al., Table 4.16](https://arxiv.org/pdf/2401.04510#page=21). Re-marking by 2P=(b,bc) gives tangent t²−1 and coordinate change x=t⁴X+b, y=t⁶Y+(t²−1)t⁴X+bc. The new parameters are b'=−(t−1)²/t³, c'=−(t−1)/t², so t'=(t−1)/t (exact SymPy identities in tate7.py).

The universal mod49 lift class on Q(t) is unramified away from the cusps. At the three width-one cusps given by the cubic factor of Δ, the marked order-seven point is in the invariant toric direction and lifts to that line modulo49, so the class is unramified. At t=0 the curve has minimal I7 model (c4 unit), P specializes to the node, hence has nonzero component class; the Tate inertial unipotent exponent7 then produces nonzero κ in the first lower-root lifting direction. The rational diamond map cycles 0,1,infinity, preserving nonzero ramification. Therefore the class is C t^a(t−1)^b modulo seventh powers, a≠0. The diamond transformation sends exponents to (−a−b,a); since it also scales κ by4, b=2a mod7, and C³ is a seventh power (the sign −1 is already a seventh power). Thus C is a seventh power and the line is exactly [t(t−1)²].

This is the **classical Klein quartic cover**: the subgroup Γ1(7)^±∩Γ0(49) is conjugate to Γ(7)^± by diag(7,1). On X³Y+Y³Z+Z³X=0, t=−X²Y/Z³ gives t−1=Y³/(XZ²), so t(t−1)²=(−Y/Z)^7. See [Elkies, The Klein Quartic in Number Theory (1998), §§4.24–4.25](https://dash.harvard.edu/entities/publication/73120378-7d3e-6bd4-e053-0100007fdf3b). We do **not** claim a new Klein equation; the target-specific arithmetic class and comparison are the point here.

With det identified by the Weil pairing e7(P,Q), exact finite calibration gives a=3: at p29,t2, the reduction is smooth, a_p=2, Δ_p=−112, normalized unipotent B=5, e7(P,Q)=23; κ=Δ_p/7/(4B)=2 mod7, while the discrete logarithm of (t(t−1)^2)^4 base23 is3. Thus 2/3=3 mod7. The generic Kummer identity extends as an equality of finite étale torsors over the smooth normal arithmetic open inverting7 and the discriminant (restriction to the generic point is injective); it can therefore be specialized at this good point. This establishes exact scalar 3 in that convention, or its opposite if the pairing is reversed. Independent GP calibration over F_{p^7} gives all 41 nontrivial tests ratio3. The broader Python test checked 756 nonsingular t at seven primes, 96 scalar residual Frobenius and 660 nontrivial unipotent: 576 nonseventh Kummer residues precisely at Δ not divisible49, 84 seventh residues at Δ divisible49. Exact agreement, not a substitute for the geometric argument.

## 3. Necessary ordinary-unit equation if E/K exists

For actual E/K, strong irreducibility implies nonCM, Aut=±1; the stabilizer of the marked nonzero point modulo sign is exactly the field of t, so K(t)=D. The D-model with a rational marked point may differ from E_D by a quadratic twist; κ is twist invariant. Up to orientation and allowed rescaling, with α representing the target κρ,
```
t(t−1)^2=α^i y^7, i=1,...,6;  tau(t)=(t−1)/t;  j(t)∈K.
```
If all local components are principal series, actual E has potentially good reduction everywhere (potentially multiplicative would give special/Steinberg; published local compatibility/temperedness as in v195/v200). Then j is integral. At t=0 or1 c4 has value1, so positive valuation of t or 1−t makes j nonintegral; if v(t)<0 the monic degrees 8 and17 give v(j)=7v(t)<0. Thus t and 1−t are ordinary units everywhere, including above7. In particular κρ must lie in the image of O_D^*/O_D^{*7}, not merely have valuations divisible by7.

Effective unit-equation algorithms over the fixed field D (e.g. [Alvarado et al. arXiv:1903.00977](https://arxiv.org/abs/1903.00977)) give finitely many possibilities for t+(1−t)=1; factor and filter these against the field, diamond, Kummer and j constraints. Absolute degree48, unit rank23 means this is a termination assertion, not a practical speed bound. The diamond descent itself is linear algebra over the degree-eight L: M_d=−[[1,−1],[1,0]] has order3 and projective action diamond. B(v)=v+M_d^{-1}tau(v)+M_d^{-2}tau²(v) satisfies tau B=M_d B; take two independent columns by matrix Hilbert90/descent (enumerate a basis). All projective solutions are B(u:1) for u∈P¹(L). The conjugates t,(t−1)/t,−1/(t−1) give norm t=−1, norm(t−1)=1 and polynomial T³−sT²+(s−3)T+1 with s=Tr_D/L(t), discriminant (s²−3s+9)² (classical simplest cubic relation).

## 4. All-depth comparison in the same Kummer space

Set V=Ad⁰ M. The map z↦lambda_e(z|G_D) with lambda_e(A)=e∧Ae sends H¹(G_{K,S},V) into H. Indeed for g∈G_D, lambda_e(Ad g A)=det(g)lambda_e(A), and the conjugation action of tau scales by4 up to coboundary, as above.

**Injectivity:** If a class maps to zero, its restriction to N=ker barρ has lambda_e z(n)=0 since coboundaries vanish there. The restriction on N is equivariant under conjugation, so all projective lines (residual transitivity) are preserved by z(n): it is scalar, and trace zero implies zero. Thus the class descends to H¹(barρ(G_K),V). This vanishes by restriction/corestriction to SL₂ (prime-to7 index) and U=<1+e12> order7 (prime-to7 index). On V the adjoint action of U is one unipotent Jordan3 block; the group norm (u−1)^6 vanishes, so H¹(U,V)=V/(u−1)V is one-dimensional lower-root direction. Its diagonal normalizer diag(a,a⁻¹) acts by a^(-4) (root action a^-2 and conjugation of U by inverse a^-2). This is nontrivial, so the invariants vanish. Hence H¹(G_{K,S},V)→H injects.

The Kummer exact sequence and semisimplicity of the C3 action yield dim H=8+s_split+dim Cl(O_{D,S})[7]^(tau=4), where s_split counts primes of L in S splitting completely in D/L. The 24 complex places of D are eight regular C3 orbits, and removal of one trivial archimedean relation does not affect the nontrivial unit eigenspace. Any 7-primary root of unity contribution is fixed by the determinant-one diamond. Only fully split finite primes supply a nontrivial permutation eigenspace. All these groups are finitely computable.

Choose comparison primes with residual Frobenius epsilon[[1,B],[0,1]], B≠0 in the marked basis. Kummer evaluations at such primes span H^dual: restrict to D'=D(μ7) and if needed kill the sign by a degree-two extension (prime-to-seven, hence cohomology restriction injective and residual U-character survives). A nonzero Kummer class and the residual U-character are two nonzero additive maps to F7, so some element is nonzero under both; two proper hyperplanes do not cover their finite joint quotient. Chebotarev in a finite compositum gives a prime of D' mapping with residue degree one to K; higher degree primes have density zero. Increasing evaluation rank chooses at most dim H tests. Frobenius representatives and e orientation are fixed consistently using the identified residual representation.

For a lift [[epsilon+7a,epsilon B+7b],[7c,epsilon+7d]],
```
Δ_v ≡28 epsilon Bc mod49,   ev_w(κρ)=(Δ_v/7)/(4B) mod7 .
```
This is (A−D)^2+4BC, not a heuristic discriminant test; the code cohomology.py exhaustively checks 28,812 lifts and all 28,812 adjoint equivariance identities. The evaluation uses the Kummer residue symbol with the same oriented μ7 identification.

For candidate and target with *the same signed* residual representation, equal determinant, and unramified outside S, after agreement modulo7^n the first discrepancy z=(ρ1−ρ2)ρ2^-1/7^n mod7 is a V-valued cocycle. The trace difference divided by 7^n at the selected unipotent primes is epsilon B lambda_e(z(g)). Exact trace equality at these tests forces the projected H class zero, hence the cocycle class zero. Conjugate by 1+7^n X with the appropriate sign, lift agreement one more level and converge. This is standard Faltings–Serre first-discrepancy comparison (e.g. Brumer et al., *On the paramodularity of typical abelian surfaces*, §2); the new selection of tests uses the same fixed degree24 Kummer field controlling candidate parameters.

## 6. Resulting effective elliptic-branch decision

Compute residual representation, D,L,tau and H, then selected spanning evaluations and κ from the mod49 Hecke discriminants. Test ordinary unit Kummer image; solve unit equation, filter by diamond and Kummer/j constraints, construct K-models from the remaining j values. Match the projective residual representation including its marking; if equal, the scalar discrepancy of the signed representations is a finite quadratic character because both determinants agree. Determine and apply it, check good reduction outside S (necessary for a genuine match by Néron–Ogg–Shafarevich), then use the selected finite exact trace tests for actual 7-adic equivalence. If all candidates fail, there is no actual elliptic realization in this branch; if one passes, actual realization follows without W_ss. It is NOT a complete decision of the division QM branch unless that branch has been independently excluded. Neither the unit condition nor Kummer compatibility is known to force existence for every target.

## 7. Concrete global degree-24 positive control

Take the actual Bianchi elliptic target from v202 over K=Q(i) with j=(−13−6i)³=−793−2826i. The polynomial (h²+13h+49)(h²+5h+1)³−jh is irreducible of degree8 over K. The monic P_t=c4(t)^3−jΔ(t) is irreducible of degree24 over K and P_t(0)=P_t(1)=1, making t and 1−t global units. Exact PARI nffactor replay is in global7.gp/log. Over p29 at i=17, j=1, the three roots of P_t in F29 are t=4,8,19 with (t(t−1)^2)^4=23,20,7 respectively and trace a=−5 in all three cases. Thus [t(t−1)^2] is a nonseventh ordinary unit class in the specified degree24 field, not merely in an arbitrary extension. The t=4 exact finite Weil calibration gives ζ=20, B=5, κ=6, Kummer log2 and ratio3. This is a concrete valid Kummer class for a known actual modular curve with full mod7 image, not a Hecke-only reconstruction of a previously unrealized curve.

## Verification and limitations

All core arguments independently reviewed in this project: exact point doubling and c4/Δ identities, classical universal cyclic cover and arithmetic constant, nonzero mod49 class, cohomology injection/Sylow weight, unipotent evaluation spanning and trace first-difference formula. Root tested 41 full finite-field Weil pairing calibrations (calibrate.gp/log), 660 nontrivial unipotent vanishing tests (kappa_test.py/log), symbolic normal form and exhaustive finite matrix signs (tate7.py, cohomology.py). Recent arithmetic tensor/synthetic cohomology results may help validate Mordell–Weil spanning certificates once points are found, but no unverified theorem is used here. In particular κρ∈H¹(D,μ7) is NOT a class in H¹(K,J_X[7]) and must not be identified with the non-torsion Abel–Jacobi point of v202. The reverse occurrence difficulty is now focused on existence of a solution to the explicitly constrained unit/Kummer problem or another moduli descent route. Classical prior tools and the Klein equation are credited; no worldwide priority or universal ES proof claimed.
