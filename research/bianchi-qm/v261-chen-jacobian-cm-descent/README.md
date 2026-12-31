# v261 — arithmetic Jacobian splitting of the Chen level-eight inverse curve

This is a structural reduction of the genus-five mod-8 occurrence problem, not a proof that all mod-8 representations are elliptic. It uses the explicit level-eight twists of [Zexiang Chen, 2018](https://arxiv.org/abs/1405.6385), and standard character decompositions of abelian covers. The untwisted modular curve X(8) is classically bielliptic; see [Bars–Kontogeorgis–Xarles, Section 5](https://mat.uab.cat/~francesc/xenemodular2.pdf), including the three bielliptic quotients with j=1728. We do not claim first discovery of geometric splitting. The useful refinement for inverse Bianchi data is the explicit **arithmetic** factors, in the residual cubic algebra, with their twists retained, and actual rank certificates for the two D31 inverse curves from v253–v257.

## 1. General splitting, with descent

Let K have characteristic zero, and f(X)=X³+AX+B be separable. Write T=K[theta]/f, with roots e_i in a separable closure, discriminant Delta=-4A³-27B². Let D be any unit of T; write D_i for its three embeddings. Set P_i(k)=k²-2e_i k-A-2e_i², P6=product P_i, ND=Norm(D). The projective smooth model X of the cover given by v_i²=D_i P_i(k), with Galois permuting the three factors, is the rescaled Chen form used in the earlier inverse algorithm (k=3t). The six branch points are distinct: each P_i has discriminant 4 f'(e_i); a common zero of P_i,P_j would be the remaining root e_l, but P_i(e_l)=(e_l-e_i)(e_l-e_j) is nonzero. There is no ramification at infinity. Over the algebraic closure the three independent squareclasses therefore give a connected C2³ cover of the line, genus five by Riemann–Hurwitz.

The seven nontrivial characters of C2³ give intermediate double covers. Three singleton covers have genus zero. Three pair-product covers have genus one; the triple-product cover C has genus two. In characteristic zero, pullback on differentials identifies their spaces with their distinct character eigenspaces, and the dimensions 1+1+1+2 exhaust genus five. Thus the sum of the pullback morphisms of Jacobians is an isogeny. The pair-product cover indexed by the omitted root e_i has equation w²=(ND/D_i) P6/P_i. The Galois identification of these three covers is precisely their restriction of scalars; the sum morphism descends (equivalently, by the trace adjunction for Weil restriction); the norm cover is defined over K. Consequently our isogeny over K, including the arithmetic twists, is

    J(X) ~ Res_(T/K) J(C_theta) × J(C),
    C_theta: w²=(ND/D_theta) P6/P_theta,
    C: y²=ND P6.

T can be any cubic étale algebra, with the formula interpreted componentwise. This does not require a choice of rational point on X or on the genus-one quotient.

## 2. Elliptic factors and the Bolza norm curve

For a root e, the complementary quartic R=P6/P_e is

    k⁴+2 e k³+6(A+e²)k²-(6Ae+4e³)k+A²+6Ae²+4e⁴.

Its binary-quartic invariants are I=12(A+3e²)(4A+3e²) and J=0. Multiplication by h=ND/D_e multiplies I by h² and J by h³. Since Delta=-(3e²+A)²(4A+3e²), the classical quartic Jacobian y²=x³-27 I x-27 J yields the explicit E_theta:

    Y²=X³+324 (ND/D_theta)² Delta/f'(theta) X.

Hence the elliptic factors all have j=1728 and their two-torsion fields over T are entirely determined by -f'(theta)/Delta modulo squares (independent of D). In particular, over T the field previously recovered from the mod-4 Kummer input is reused in full 2-descent. The fourth-power twist itself DOES depend on D.

The norm sextic is P6=k⁶+5Ak⁴+20Bk³-5A²k²-4ABk-A³-8B². Put s²=A+3e² and z=(k-e-s)/(k-e+s). Direct expansion gives

    (1-z)^6 P6(k)=16 s^5 z ((3e+2s)-(3e-2s) z^4).

Both coefficients in parentheses are nonzero since f is separable. Over the algebraic closure, after rescaling z and y, the norm curve is the Bolza curve y²=x⁵-x. It has the involution (x,y)->((x+1)/(x-1),2 sqrt(2)y/(x-1)^3), independent of the hyperelliptic involution. Using z=(x-1-sqrt(2))/(x-1+sqrt(2)), the equation becomes an even sextic in z. Quotients by the resulting sign involutions give a cubic and a quartic in z², each with j=8000, as checked directly in symbolic.py. Their differential eigenspaces give an isogeny of the genus-two Jacobian to their product. Thus geometrically J(X) ~ E_1728³ × E_8000². This is not an assertion that all five elliptic factors descend to K individually.

## 3. Concrete D31 controls and rigorous rank bounds

For a²-a+8=0, the cubic T of v253-v257 is given over Q by y⁶-2y⁵+y⁴+7y³+24y²+31y+20. The K embedding, both reference orientations, D and its exact relative norm are specified in input.gp. The first orientation's arithmetic splitting is independently tested by direct finite-field character sums in decomposition.gp at 22 finite-field choices (including cubic residue extensions and all three residual splitting types); this is a check, not the proof.

Both positive orientations give elliptic E_theta over T with independently certified rank between 1 and 4. For the upper bound, isog-desc.gp certifies the class group of T (order 3), generates the S-unit squareclass group (S includes all places above 2 and all primes dividing the coefficients), and computes all local images of the two 2-isogeny Kummer maps of y²=x³+c x / y²=x³-4c x. No real places occur. Each local Hilbert pairing basis is certified by its nonsingular Gram matrix. The image is spanned by actual local-point x squareclasses, including the 2-torsion class; sampling is used solely to FIND witnesses, never to assert an unproved upper bound. The dimension of the image is independently fixed by the local isogeny cokernel formula:

    #coker(dual phi) = 2 (c_E/c_E') q_v^{v(2 u_E/u_E')},

where c denotes Tamagawa number, u the minimal-model differential scaling from elllocalred, and the normalized dual isogeny has differential 2. Matching this dimension proves completeness of the witnessed local image. Outside S odd good reduction the image is unramified. Intersecting the local linear conditions, for both orientations the two Selmer dimensions are 3 and 3. The standard two-isogeny descent index formula gives rank ≤3+3-2=4. isog-desc-certified.log includes all witnesses, basis vectors, Hilbert columns, and the final ranks. compare.gp independently checks that the two upper-bound models coincide with the two input models up to fourth-power scaling.

For the lower bound, the known positive mod-8 parameters are mapped by the explicit quartic Hessian map:

    x(P)=9 f'(k)^2/(4 f(k))-3 f''(k),
    y(P)=3 w (dx/dk)/2,    w²=f(k).

Here f(k) is the complementary quartic, not the initial cubic. The universal identity for this map is checked symbolically. points.gp verifies exact square roots and curve membership, certifies torsion order 2 by good reduction point-count gcds (including dropping all places over each single possible residue characteristic), and verifies 2P≠O. Thus both rank lower bounds are unconditional. Neither rank is asserted exactly 4, and we have not completed the rational-point enumeration.

## 4. Implication for computation

The inverse curve previously required solving a genus-five problem directly. We now have explicit CM elliptic quotients over a degree-six field and a genus-two norm quotient. Since [T:Q]=6 and [K:Q]=2, the bound r≤4 is the dimension threshold for a relative elliptic Chabauty strategy for finding points whose original parameter k belongs to K. It does not ensure a nondegenerate p-adic linear rank condition, saturation, or a finite list in every residue disk. The next tasks are Mordell–Weil generators and/or coset Selmer localization, a transverse Chabauty calculation, and lifting candidates through the original three square conditions. The global generalized Eichler–Shimura conjecture remains open in this project.

Replay (Python 3 + SymPy, PARI/GP): `python symbolic.py`; `gp -fq decomposition.gp`; `gp -fq -s 256M isog-desc.gp`; `gp -fq compare.gp`; `gp -fq points.gp`. All calculations are exact. The certificates enumerate local images, not all rational points.
