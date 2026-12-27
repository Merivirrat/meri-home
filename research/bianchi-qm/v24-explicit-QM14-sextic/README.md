# v24 — Exact genus-two equation and good-reduction certificate for the genuine QM14 example

2026-12-28 (UTC+8), continuing v23. GPT-6.2 Astra Ultra derived the equation by Mestre reconstruction; its equations, absolute invariants, non-degeneracy, conic transformation, and local computations have been independently replayed using exact BigInt arithmetic. This is a geometric construction and local Frobenius certificate, not yet a global modularity proof or reverse Eichler–Shimura result.

## Explicit curve

Let K=Q(w), w²=−107, and set F(X)=Σ_{k=0}^6(a_k+b_k w)X^k with the coefficients below. Define
**C : Y²=(w−5) F(X).**

| k | a_k | b_k |
|---:|---:|---:|
|0|-102012096801151049548|14902521062822072820|
|1|-62811927080468404272|-1336696855274898600|
|2|-48376057129087691220|2034903648076796700|
|3|-11403620050706234190|-1701170300501135450|
|4|-3136486247967397920|-145885373913213900|
|5|59586451577572563|-165782992744793445|
|6|153427381798798337|0|

The untwisted sextic F was obtained by Mestre conic/cubic reconstruction from the Lin–Yang invariants at j=(35−2w)/58 (v23). The large coefficients are exact, not claimed minimal. The final scalar twist is intentional: it gives good reduction of the Jacobian at **both** primes above 11.

## 1. Reconstruction and independent exact invariant check

The attached verifier is standalone Node.js. It computes the Igusa–Clebsch invariants of the binary sextic using normalized transvectants, and then checks each of the three absolute invariants, in the van Wamelen convention, against Lin–Yang Eq. (17):
I2⁵/I10, I2³ I4/I10, I2² I6/I10.
In particular it verifies I2 and I10 are nonzero and the determinant of the three quadratic covariants is nonzero. This proves smoothness and the exact moduli match of the genus-two curve (the scalar twist preserves those invariants).

For reproducibility the verifier contains the explicit 3×3 change-of-basis matrix M from the actual Mestre Gram matrix L (using the normalized x,y,z of the corrected Lauter–Yang formulas). It independently checks
Mᵀ L M = s diag(1,14,−70), s≠0,
and the rational point P=(-70−14w,-70+w,27) on that diagonal conic. With t an indeterminate and v=(t,1,0), the usual parametrization is
Z(t)=(t²+14)P−2(P₀t+14P₁)v.
Substitute F₁,F₂,F₃=MZ(t) into the normalized Mestre cubic (the formulas in Sage's mestre.py derive from Lauter–Yang/Mestre). Dividing the resulting sextic by its leading coefficient and clearing rational denominators yields the displayed primitive coefficient vector. The invariant equality is checked separately from this reconstruction. The M matrix was obtained by polynomial Gram reduction over Q(j), then specialization; we do not rely on an unproved ability to find a rational point by random search.

## 2. Full quaternion multiplication is defined over K

The v23 point on the *full* maximal-order Shimura curve is non-CM and Jordan's criterion gives an actual pair (A,iota:O_14→End_K(A)); geometrically End^0(A)=B14. Hence End(A) is the maximal order and all endomorphisms are K-defined.

The compatible principal polarization defining the map to the Lin–Yang quaternionic locus is K-defined as a homomorphism: given any K-polarization λ0, every geometric polarization λ differs by the rational endomorphism λ0⁻¹λ, which is K-defined. This is sufficient to regard (A,λ) as a principally polarized abelian variety over K.

The compatible Rosati involution on B14 is α↦μ⁻¹ bar(α) μ with μ²=−14, by the construction of the moduli map. Its polarized automorphism group is finite. A polarized automorphism is an element of O14^× and has reduced norm ±1. Norm −1 would be a finite-order real 2×2 matrix of determinant −1, hence would have eigenvalues +1,−1 and square 1; this is impossible in a division algebra unless α=±1, each of norm +1. Norm +1 and the unitary condition imply α commutes with μ, hence α belongs to Q(sqrt(−14)) and as a finite-order unit equals ±1. Alternatively the nonzero I2 and independence of the quadratic covariants in the verifier rule out additional automorphisms through the Mestre method.

The Jacobian of our reconstructed curve is geometrically isomorphic to this polarized surface. The descent cocycle between two K-forms of a principally polarized abelian variety with automorphism group {±1} is a quadratic character. Thus Jac(C) differs from A/K by at most a quadratic twist. Such a twist preserves all K-defined endomorphisms. In particular the displayed genus-two curve is not merely a geometric model of a potentially QM surface: its Jacobian carries full maximal-order B14 quaternion multiplication over K itself.

## 3. Two primes over 11, exact good-reduction Frobenius polynomials

The two primes have w≡+5 and w≡−5 modulo 11.

### Ordinary prime (w≡−5)
The twist multiplier w−5 reduces to 1 and the sextic reduces in F11[X] to
−X⁶+X⁵+3X³+X+2.
The polynomial is squarefree. Count exactly:
#C(F11)=6, #C(F121)=148.
For a genus-two curve the first two counts determine the degree-four reciprocal Frobenius polynomial:
P(T)=1−6T+31T²−66T³+121T⁴=(1−3T+11T²)².
The Hasse–Witt matrix is diag(3,3) (equivalently the elliptic quadratic factor is ordinary). This is good ordinary reduction.

### Supersingular prime (w≡+5)
The untwisted F reduces to −(X²−3)³=−(X−5)³(X+5)³ mod 11. The naive curve equation here is singular, and we never use point counts of the singular model to infer Frobenius.

Hensel lifting w gives w≡16 mod121, so v11(w−5)=1 and (w−5)/11≡1 mod11. Expand the twisted polynomial in each chart X=±5+11Z and rescale Y=11²U. Computation modulo 11⁵ proves the normalized integral equations reduce respectively to
U²=Z³+5Z²+5,
U²=10Z³+5Z²+5.
They are both smooth cubic curves each with 12 F11 points, so both elliptic traces are zero. All six roots are obtained over an unramified extension by Hensel lifting the simple roots of these two cubics. There are exactly two proper nonsingleton clusters, each of size 3 and depth 1. The top cluster has depth 0. The twist makes the leading coefficient valuation 1, hence the cluster valuations ν for the two principal clusters equal 1+3=4, even. The semistability criterion of Dokchitser–Dokchitser–Maistret–Morgan (Theorem 7.1) applies over the original local field. By their stable-component theorem (Theorem 5.24), the stable fiber is the two genus-one components, with a tree dual graph; no toric part (see also Theorem 9.3).

Thus the Jacobian has good reduction by compact type, and its special fiber is a product of these trace-zero elliptic curves. The reciprocal Frobenius polynomial is
P(T)=(1+11T²)².
In particular the Jacobian is supersingular. Good reduction on both sides is stronger than v23's earlier potential-good-reduction certificate. Since the Newton polygons differ, Jac(C) and its conjugate cannot be geometrically isogenous. This provides a direct independent check of genuineness from the explicit equation.

## 4. Next target: a modular identification, not just more examples

A weight-two rational Bianchi newform realizing this curve must have exact Hecke traces a_{p+}=0 and a_{p−}=3 at the split primes above 11. Reconstruct the conductor at every prime using local minimal models and potential-good reduction; the enormous polynomial discriminant of this nonminimal sextic is not the conductor. Compute more good-place traces by the squared Euler-polynomial condition. Locate a Bianchi newform or compute its Hecke eigenspace, then certify equality of compatible systems using a suitable Faltings–Serre comparison or a proved modularity-lifting criterion. Even matching many Frobenius polynomials does not prove modularity. The current theorem constructs and certifies an actual genuine geometric QM object, without claiming that its predicted Bianchi form has been found.

## References

- Lin–Yang: https://arxiv.org/abs/1807.00466 (Example 30–31, Eq. 17).
- Mestre reconstruction (corrected Lauter–Yang formulas and implementation): https://github.com/sagemath/sage/blob/develop/src/sage/schemes/hyperelliptic_curves/mestre.py
- Igusa–Clebsch and transvectant convention: https://github.com/sagemath/sage/blob/develop/src/sage/schemes/hyperelliptic_curves/invariants.py
- Dokchitser–Dokchitser–Maistret–Morgan, *Arithmetic of hyperelliptic curves over local fields*: https://arxiv.org/abs/1808.02936, Thms 5.24,7.1,9.3.
- Full Shimura-curve moduli identification and Newton-stratum certificate: v23 (commit 46ed1c05bc4c2386ef70baaebf4e3a598bc712b8).
- Schembri's earlier genuine modular QM instances: https://arxiv.org/abs/1804.07225. The class of this explicit curve, its possible occurrence elsewhere, and subsequent proof of modularity remain to be checked. No first-in-literature claim.
