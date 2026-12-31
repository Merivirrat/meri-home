# A rank-controlled depth bound removes the unknown orbit-lattice saturation index

The orbit-lattice theorem v369 left an uncontrolled index c between the orbit span and its saturation in the ambient matrix algebra. We replace it by an explicit loss depending only on the local inertia rank, using the same triple-product word and Cayley–Hamilton. This holds without an alternating form.

Fix p>=7. Let T be a finite free Z_p Galois module and rho:G_K->GL2(Z_p) a residually absolutely irreducible target. Suppose a chosen element tau gives tau_T=1+N and rho(tau)=1+e, with square-zero N,e, e primitive. Write r=rank_{Q_p}N>=1. Suppose the projective target mod p^k factors through the full p-adic source image. By v369 there is an equivariant map

    F:L=span_{Z_p}{N_i=g_i N g_i^{-1}} -> sl2(Z/p^k),
    F(N_i)=e_i=rho(g_i)e rho(g_i)^{-1}.

**Theorem.** For every integer j>=0,

    F(L intersect p^j End(T)) subset p^min(j,ceil(k/r)) sl2(Z/p^k).

Consequently at a=ceil(k/r) the adjoint target mod p^a is a quotient of the actual orbit submodule inside End(T/p^a T), rather than merely of the orbit lattice reduction. In particular its projective splitting field L_a is contained in the source p^a torsion field. This loses only a rank-controlled proportion of depth, regardless of the ambient dimension and the lattice-saturation index.

## Proof

Fix X in L intersect p^j End(T) and one orbit element N_i. For each orbit element N_i,N_s, the group word of v369 applies simultaneously to source and target at every finite precision. Passing to the compact limit and using powers of a common-center square-zero root yields the pair

    1+N_i X N_i  ->  P(1+e_i F(X)e_i).

Because e_i is primitive rank one, e_i F(X)e_i=b_i e_i for b_i=tr(e_i F(X)). We claim for each s>=0 there is the corresponding pair

    1+Y_s = 1+N_i(XN_i)^s  ->  P(1+b_i^s e_i).

For s=0 this is the original root, and s=1 was just proved. All Y_s share their initial and final N_i, so Y_sY_t=0. Polarize the triple product of Y_s,Y_t against N_j: applying it to Y_s+Y_t and subtracting the two diagonal terms gives Y_s N_j Y_t+Y_t N_j Y_s, which is again a common-center square-zero root. Summing with the coefficients of X and dividing the root parameter by two yields Y_{s+t+1}. The same identity in the target gives b_i^(s+t+1)e_i. This proves the claim by induction using t=0. Continuous integral powers and compactness justify Z_p coefficients, exactly as in v369.

Let U_i=(im N_i tensor Q_p) intersect T, a saturated rank-r direct-summand lattice. D_i=N_i X acts on U_i and is divisible by p^j there: its image is in U_i, and U_i is saturated in T. Its characteristic polynomial is

    P_i(Z)=Z^r+c_1 Z^(r−1)+...+c_r,

with ord_p c_s >= s j by the determinant expansion. Cayley–Hamilton gives the exact matrix relation

    N_i(XN_i)^r+c_1 N_i(XN_i)^(r−1)+...+c_r N_i=0,

since (N_i X)^r acts on the image of N_i. Using the proved pairs and addition in the root group, this relation forces P_i(b_i)e_i=0 mod p^k. The rank-one e_i is primitive, so P_i(b_i)=0 mod p^k. If ord_p b_i<j, then b_i^r has uniquely minimal valuation among the terms of P_i(b_i); the congruence forces r ord_p b_i>=k. Therefore in all cases ord_p b_i>=min(j,ceil(k/r)), with the obvious interpretation for zero modulo p^k.

The conjugate e_i span sl2(Z/p^k) by their irreducible residual adjoint action and Nakayama, with perfect trace pairing for odd p. The valuation bounds on all b_i give the claimed divisibility of F(X).

Now take j=a=ceil(k/r) and reduce F modulo p^a. Relations in the ambient matrix lattice mod p^a map to zero, so the surjection factors through the orbit submodule of End(T/p^aT). Any Galois element trivial on T/p^aT acts trivially on this submodule and thus on the adjoint target; the adjoint projective representation is faithful over this local ring (an element commuting by conjugation with all trace-zero elementary matrices is scalar). This proves the finite-depth containment.

## Scope

The estimate is not the claimed no-loss same-depth containment in arbitrary rank that was withdrawn in v369. It is unconditional under the common primitive square-zero direction and prior field containment, and supplies a replacement for the unknown saturation constant. Unlike v364 it does not require the source inertia rank to be one or the lattice to admit a symplectic form. The proof, including the polarized products and the unique minimum valuation argument, was independently audited. It asserts no general geometric carrier existence or worldwide priority.
