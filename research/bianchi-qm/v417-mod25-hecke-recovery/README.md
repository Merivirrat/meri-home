# Recovering the relative mod-25 Kummer class directly from Hecke traces

This improves the explicit single-equation inverse construction in bianchi-mod25-kummer-inversion. Its finite field input can be recovered **without constructing any full mod-25 division field, any degree-480 residual splitting field, or any higher-depth Galois matrices**. The proof works at every next depth once an actual previous-depth witness and its paired lower-depth identification are available.

## 1. Exact trace-to-Kummer formula

Let r:G_K→GL2(F5) be a prescribed known full residual representation with cyclotomic determinant. Assume an actual reference E0 with identified paired residual module. Let R be the target mod-25 lift, determinant cyclotomic, and R0 the reference lift. We do not require an explicit matrix oracle for R or R0 at this level. As in the preceding note the theoretical relative cocycle is

    R(g) R0(g)^(-1)=1+5 delta(g) mod25,    delta(g) in M=sl2(F5).

Fix v≠0 in the standard residual plane and choose a symplectic frame with v=e1. Put F=K(x(P)) where P is the corresponding nonzero reference 5-torsion point: x(P) has exactly the stabilizer r(g)v=±v, so [F:K]=12. This field can be computed using just the degree-twelve 5-division polynomial of the reference, rather than its full splitting field. Put F'=F(mu5); it has degree four over F in the full residual case. On G_F the character h_v(X)=<v,Xv> is equivariant into mu5, so its pushout of delta is the desired Kummer class D in F^*/F^{*5}.

Over F', the residual image is exactly

    H0 = { epsilon [[1,a],[0,1]] : epsilon=±1, a in F5 },

an abelian group of order ten. For g in G_F' with a≠0, we have the **trace formula**

    (tr R(g) − tr R0(g))/5 = tr(delta(g) r(g))
                           = epsilon a · h_v(delta(g))      (mod5).   (1)

Indeed tr(delta)=0 and, in the chosen basis, multiplying by the upper root transvection gives trace equal to the lower-left entry of delta times epsilon a. The division by 5 is in the known residue mod25; the numerator is already zero modulo 5.

For an unramified prime q of F' over a good prime p of K with residue degree f, the traces of Frobenius_q are obtained from the supplied underlying Hecke coefficients at p by the usual two-root power recurrence:

    s_0=2, s_1=a_p, s_{i+1}=a_p s_i−Np s_{i−1}.

Thus modulo25 all terms on the left of (1) are available from the source Hecke coefficient and the reference's Frobenius polynomial, without evaluating any mod25 matrix. The residual a and epsilon can be computed in either of two ways:
- Frobenius in the abelian residual extension K(V)/F', when that field is known;
- using the actual reference reduced curve: lift the labeled x(P) into a finite field where the full 5-torsion splits, choose P above it and an independent Q, adjust Q to use the desired primitive fifth root as Weil pairing, and compute the two Frobenius images. They satisfy Frob(P)=epsilon P and Frob(Q)=epsilon Q+epsilon a P. This determines a and epsilon by finite group operations, with no full characteristic-zero residual splitting field. If the chosen pairing zeta is changed, both the Kummer exponent and the unipotent parameter change consistently. The two possible signs of P do not change its character h_v or its Kummer class.

## 2. Finite linear Kummer inversion and proof of termination

Let S_F contain all places over the target's known ramification support, the reference's bad primes, and 5. The pushout h_v(delta) is unramified outside S_F, since both lifts are. Thus D is in the finite group

    F(S_F,5)={d in F*: v_q(d)=0 mod5 at q outside S_F}/F^{*5}.

This group is computable from the S-unit group and five-torsion in the S-class group by ordinary Kummer arithmetic. Fix a basis of representatives D_i. Restriction of Kummer classes to F' is injective, since [F':F] divides four and is prime to five. At good primes q of F' outside the supports of the chosen representatives, local fifth-power residue symbols of D_i give their exact Kummer Frobenius values: with primitive zeta in the residue field, compute d^((Nq−1)/5)=zeta^e. Excluding the finitely many supports of basis representatives does not lose any Chebotarev separation. This gives one linear equation on the unknown F5 exponents of D for every marked Frobenius (a≠0); the right side is (1) divided by epsilon a.

These equations determine D uniquely, and adaptive enumeration terminates once the full rank of the candidate group is reached. Here is the exact separation argument. If two candidate classes have the same values for all good q of F' with a≠0, their difference restricts to a homomorphism eta:G_F'→F5, since mu5 is constant there. Chebotarev applied to the finite joint quotient by the residual extension and the Kummer character implies eta is zero on every element whose residual image has a≠0: both residual H0 and the character are abelian, so these tests are conjugacy-invariant for G_F'. Fix one such element g0. For any h in the residual kernel, g0h has the same nonzero unipotent parameter and hence eta(g0h)=eta(g0)=0, so eta(h)=0. Thus eta factors through H0. It vanishes on all nontrivial unipotents and on its sign factor automatically (order two), so it is zero. Restriction-corestriction then proves equality already over F. Since the class group of candidates is finite-dimensional, finitely many of the equations have full rank. Enumerating the unramified primes and adding equations until this occurs is a terminating exact procedure (assuming the source Hecke coefficients are computable). One may even restrict to absolute-degree-one primes of F' by the same Chebotarev argument, since higher residue degrees have prime-counting order o(x/log x).

A basis computation must include all S-ideal-class five-torsion, or prove it is trivial, and not just sample a convenient list of units. Failure to obtain full rank from a chosen finite initial trace list is not a contradiction. A consistent full-rank system on the certified finite candidate basis is the exact recovery; no numerical guesses about division fields are needed.

Combining with the single Kummer equation theorem (and its H¹(GL2(F5),sl2)=0 sufficiency), this determines the entire relative mod25 condition over the level-5 parameter with only the lower field/Hecke inputs. It does not solve that cyclic-cover rational-point equation automatically.

The identical argument holds for level ell^n, n≥2, with full GL2(Fell), ell≥5, when an actual reference with identified paired module at level ell^(n−1) is already available: replace 5 in (1) by ell^(n−1), take the same residual nilpotent character into mu_ell and the vector-stabilizer field of degree (ell²−1)/2, and use ell-th Kummer classes. This is only recovery of the relative lift class. For n>2 the relative geometric base has nontrivial Picard ell-torsion in general, so cusp branching plus a normalization point alone does not specify the Kummer function/cover; one needs the actual geometric relative torsor computation. No higher-level rational-point or effective genus assertion is inferred here.

## 3. Reproducible blinded control over Q

This is a control of the arithmetic method, not a claimed new Bianchi form. The reference is

    E0: y²=x³−x+1,     conductor 92.

Its mod-5 projective image is full PGL2(F5): at p=11 the trace is 2, the determinant is 11 and its discriminant has 5-adic valuation one, giving a nonscalar unipotent projective element of order 5. At p=19 the trace is −2 and trace²/det=1 modulo5, giving projective order 3 (distinct eigenvalues with eigenratio a primitive cube root). The projective determinant has nontrivial squareclass image, as the cyclotomic determinant over Q is onto. In S5 a subgroup containing orders 5 and 3 has order divisible by 15, hence order 15,30,60 or120. Order 15 is impossible (its normal Sylow5 group would put it in a normalizer of order20); order 30 would have index four, and the transitive action on four cosets would give a nontrivial homomorphism S5→S4, impossible since A5 is simple and the only possible proper nontrivial quotient of S5 has order two. The order60 subgroup is A5, excluded by the determinant. Thus the projective image is full. The linear image contains SL2(F5) (commutator projects onto PSL2, and no subgroup section exists since SL2(F5) has only its central involution), and determinant surjectivity implies GL2.

For the target control use the direct symplectic 5-congruence family in [Fisher, Explicit moduli spaces for congruences of elliptic curves, Theorem 3.1 proof, N=5 case, equations (5)](https://api.repository.cam.ac.uk/server/api/core/bitstreams/42d8a40d-9732-4b9e-9aaa-3e35f6faae9e/content). Its Klein form D(lambda,mu) and Hessian/Jacobian determinant formulas for A,B are implemented in family.py. The script verifies the full homogeneous discriminant identity and reference point:

    4 A³+27 B² = (4(-1)³+27) D^5,
    (A(1,0),B(1,0))=(-1,1).

The source target is the parameter (0:1), giving

    E1: y²=x³+(1733432/3)x+38132726659/27,
    conductor 435436=92·4733.

By the cited direct family theorem this is the prescribed paired 5-congruence, including its linear central character, not a match inferred from finitely many trace samples.

The replay is deliberately separated into three stages:
- family.py and make-input.gp construct this known mathematical control and write **only** its conductor and 664 integer Hecke traces at good rational primes ≤5000 into trace-data.gp.
- field.gp and recover.gp read the reference equation, its degree-twelve residual x-field, the support and that finite trace packet. They do **not** read the target equation, its parameter, the Klein form, or its factorization. The only occurrence of target values in the blind inverse stage is the source trace array and support.
- validate.gp is the independent posthoc check against the known target parameter: factor the Klein cusp polynomial over the x-field, compare the quotient of its quintic factors at the target point with the recovered Kummer class, and verify an actual global fifth root of the ratio. This stage is deliberately after freezing the result of the trace-only stage.

### Exact arithmetic and results

The reduced degree-twelve x-coordinate field polynomial is

    y^12−6y^11−6y^10+85y^9−45y^8−396y^7+161y^6+1326y^5
        −105y^4−2665y^3−1171y²+2821y+1801.

The original x(P) is recovered by the exact polredabs change-of-coordinates and checked in the original 5-division polynomial. Field signature [4,4], discriminant factors 2^8 5^11 23^8. PARI bnfcertify gives 1 and class number is exactly one. The numbers of primes over 2,5,23,4733 are respectively 1,2,3,5. Hence the complete Kummer candidate space has dimension 7+11=18, from the seven fundamental units and eleven S-unit generators (roots of unity add no fifth-power class, since this field has real embeddings, and the S-class group is trivial).

Use degree-one primes of F and rational p≡1 mod5 with reference trace 2 mod5 and discriminant nonzero modulo25 divisible by5. At each such prime choose the root x(P) in F_p, compute the full 5-torsion of E0 over F_(p^5), choose an independent Q, compute the actual finite-field Weil pairing zeta=e(P,Q), then recover a by comparing Frob(Q) to Q+aP. The script verifies both torsion orders, pairing order, Frobenius of P, and the nonzero unipotent parameter. Evaluating the S-unit residues with this same zeta gives exactly the linear test (1).

The first full-rank 18 system occurs by p=2161 after 23 prime-ideal tests. Its unique class vector in the computed basis is

    [4,4,1,0,0,1,0,0,0,0,0,0,0,1,4,0,1,4].

All 44 tests through p≤5000 pass, including the additional held-out rows after the first complete rank. The exact representative, not only the coordinate vector, is saved in recovered.gp.

**Posthoc independent validation:** the cusp polynomial over F factors with degrees [2,5,5], exactly the zero/positive/negative divisor groups. At (1:0) the monic quintic quotient has value 1, and at (0:1) its ratio (in the arbitrary factor order output by PARI) is the inverse of the recovered D modulo fifth powers. An exact global fifth root is computed and checked. The ratio inversion just chooses which of the two unlabeled quintics is the positive versus negative exponent divisor for this fixed reference frame; the factorization alone has an arbitrary order. This is orientation calibration of those unlabeled factors at an independently known point, not a sign discrepancy and not a separate proof of the cusp labeling convention already fixed geometrically in the general theorem.

There was no use of a full residual splitting field or any 25-division field in the replay. The degree-twelve field and ordinary finite-field elliptic arithmetic suffice. The control is over Q to keep the exact class-group computation small; the proof in Sections 1–2 applies to imaginary quadratic K with the stated full residual image and paired reference.

To replay from the common workspace root execute

    bash bianchi-mod25-hecke-recovery/run.sh

Requires Python/SymPy and GP (the script defaults to the shared installed GP path; change GP to the system executable when running elsewhere). The wrapper stops if any GP error marker appears and requires both explicit blind-inverse and posthoc validation PASS markers. Logs and the target trace packet are included.
