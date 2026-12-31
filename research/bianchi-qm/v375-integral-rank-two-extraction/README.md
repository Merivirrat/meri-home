# Fixed-prime integral extraction for square-zero inertia of rank at most two

This strengthens the residual rank equality of v370. The input is a full projective target layer k (possibly recovered from partial overlap via v368). If the source is a rationally polarized integral Galois module with a square-zero direction of rank <=2, one can capture a free two- or four-dimensional *linear* stable subquotient at a depth proportional to k, independently of the ambient dimension and without a saturation hypothesis. The safe constant is 1/12, not the initially proposed 1/8.

Let p>=7, T a finite free Z_p Galois module whose rational space has a nondegenerate alternating pairing of cyclotomic multiplier. The pairing need not be integral on T or perfect on the chosen lattice. Let rho:G_K->GL2(Z_p) have determinant cyclotomic and absolutely irreducible residual representation. Fix a common inertia element tau_T=1+N and rho(tau)=1+e with N²=e²=0, e primitive, r=rank_Qp N<=2. Suppose the projective target mod p^k factors through the source p-adic image Gamma. Put m=floor(k/12), m>=1.

**Theorem.** There is a G_K-stable free subquotient of T/p^mT with representation

    D_m = (rho mod p^m) tensor M_m,   rank M_m = 1 or 2.

A rank-one multiplicity representation is only asserted to be a linear character, not necessarily quadratic. The proof uses the audited group-word theorem v369; no characteristic-zero occurrence is asserted yet.

## 1. An actual standard SL2 subgroup

Choose two conjugate source rank-r roots X,Y with target centers transverse mod p; by independent unit parameter powers and a target basis change, their target matrices are 1+E12 and 1+E21 at level k. Put z=XY+YX. Its projection on the target two-dimensional linear space is 1. Using triple products and their powers, the joint group contains 1+z^s X, 1+z^sY for all nonnegative s with the corresponding same primitive target roots. To see the induction, for example replace X by z^a X and use (z^a X)Y(z^a X)=z^{2a+1}X; mixed exponents follow by polarization and division by 2, since all same-center products vanish.

The integral Fitting decomposition of z on T has a direct-summand invertible part U and topologically nilpotent complement Z; its projector P is a limit of positive z-powers chosen to converge to 1 on U and 0 on Z. Similarly Pz^{-1} on U, zero on Z, is a limit of positive z-powers. Compactness in the joint source and target shows that the roots 1+PX and 1+Pz^{-1}Y occur simultaneously with the original target roots. The two resulting nilpotents have anti-commutator P, so form matrix units on U. Thus

    T = (Z_p² tensor W) direct-sum Z,   rank W=h<=2,

and the actual standard group embeds as (s tensor I_W) direct-sum I_Z, s∈SL2(Z_p), mapping to its standard target projectivization.

Since X,Y are unipotent symplectic directions, N²=0 and the symplectic multiplier of the chosen inertia is one, X,Y are skew-adjoint with respect to the rational alternating pairing. In fact from (1+X)^* (1+X)=1 one gets X^*=-X since X²=0. Therefore z,P are self-adjoint; U and Z are orthogonal, the pairing on U is nondegenerate, and its invariance under the standard SL2 gives J_2 tensor S where S is a rational nondegenerate symmetric form on W.

If h=1, the new rank-one root 1+PX (not necessarily the original inertia root, which may have rank two) satisfies the general-linear rank-one criterion of v374, retaining at least ceil(k/2) levels. This implies the desired conclusion at m. Hence assume h=2 below.

## 2. A rank-two Jordan parameter and its compression identities

Let R be the additive Z_p-module of S-self-adjoint integral matrices Y on W such that 1+E12 tensor Y, identity on Z, belongs to Gamma. The target of each such root centralizes the standard upper root, and hence itself lies in the upper root group, by the primitive unipotent centralizer calculation of v364. This defines a continuous Z_p-linear scalar parameter lambda:R->Z/p^k, with lambda(I)=1. Triple products against the standard lower root show Y²∈R and lambda(Y²)=lambda(Y)². Put J=ker lambda. The 2x2 Cayley–Hamilton identity gives

    det Y = 0 mod p^k for every Y∈J.

For g in G_K compress its action to U by C_g=P g|_U, a 2x2 block matrix on W. Let

    A=(x^t tensor I) C_g (y tensor I),
    a=x^t rho(g) y,

for integral two-vectors x,y, and use † for S-adjoint. The following hold:

    A† integral,
    AA†−a² I and A†A−a² I belong to J,
    A J A† subset J.

For integrality the full alternating adjoint compression is C_g^*=chi(g) C_{g^{-1}}, since P is self-adjoint. Its blocks, with the signs and coordinate exchanges from J_2, are exactly the S-adjoints of the blocks of C_g. Thus A† is integral too. The same conditions will hold for A† because it is a block combination for g^{-1} up to the common cyclotomic unit.

Here is the explicit root computation for the other identities. For primitive y and primitive s chosen so x^t=s^t J_2, the standard roots based on y or s are obtained by completing these vectors to integral SL2 bases. Denote the rank-one nilpotent y y^t J_2 by E_y and likewise E_s. Triple multiplication of E_s tensor I with the g-conjugate of E_y tensor Y produces on U

    −chi(g)^(-1) E_s tensor (A Y A†)

and vanishes on Z. This follows using the full adjoint C_g^*=(J_2 tensor S)^(-1) C_g^t (J_2 tensor S) and J_2 s=−x. On the target the corresponding parameter is −chi(g)^(-1) a² lambda(Y). Rotate the s-root back to the standard upper root; by the word lemma both sides are actual group elements. Hence AYA†∈R with lambda(AYA†)=a²lambda(Y), first for primitive x,y and then for all integral x,y by scaling. Taking Y=I and Y∈J, and repeating for A†, proves the identities. The common unit multipliers on the source and target are essential; they are the cyclotomic multiplier here.

In particular the identities hold also for A+B if A,B involve a common fixed row vector x or column vector y. This is the exact polarization flexibility needed below, not arbitrary matrices outside that class.

## 3. Control of the kernel J in dimension two

By an integral basis change and common rational rescaling of S, write S=diag(1,d) with t=ord_p(d)>=0. This uses diagonalization of a symmetric form over Z_p for p odd after rescaling to a primitive integral form.

We claim that under k>=12m either there is a common flag W_1⊂W_0⊂W/p^{2m}W with W_0/W_1 free rank one, both A and A† preserve the flag and J acts trivially on its quotient; or

    Y S^{-1} belongs to p^{2m} M2(Z_p) for every Y in J.

### Large degeneracy t>=4m

An integral A with integral A† is lower triangular modulo p^{4m}: if A=[[a,b],[c,f]] then p^t divides b. This applies also to every Y in J. Consequently its diagonal product is zero mod p^{4m} by det Y=0 mod p^k. If neither diagonal position vanishes on all J mod p^{2m}, choose Y_1,Y_2 with first, respectively second, entry of valuation <2m. The other entry of each must have valuation >2m, and their sum then has both valuations <2m, a contradiction. The common lower line and its quotient are both preserved, and one of them is killed by J modulo p^{2m} as required.

### t<4m and weighted smallness fails

Let w=min_{Y in J} ord_p(Y S^-1)<2m, which may be negative since S^-1 is rational. Put D=p^{-w} J S^-1, a lattice of symmetric integral matrices containing a primitive matrix. Then det D is divisible by p^b for every element, where b=k−2w−t>=4m because k>=12m, w<2m, t<4m. The compression relation gives A D A^t subset D (multiply AYA† by S^-1 on the right).

Choose a primitive D_0 and make an integral congruence transformation so it is diag(u,0) mod p^b with u a unit. This is possible by choosing a vector with unit value of the primitive symmetric form (p odd) and diagonalizing. For any D=[[a,c],[c,f]] in this transformed lattice, compare det D and det(D+D_0). The difference shows f=0 mod p^b, and then c=0 mod p^{ceil(b/2)}. Apply this to A D_0 A^t: the lower entry of the first column of A is zero mod p^{ceil(b/2)}. Thus all A preserve the same primitive upper line modulo p^{2m}; the same holds for A† by the earlier compression argument.

Under this integral congruence the symmetric S transforms by inverse transpose and remains integral. Recover J=p^w D S in the new coordinates. Its entire lower row is divisible by p^{w+ceil(b/2)}=p^{ceil((k−t)/2)}, hence by p^{2m}. Thus J vanishes on the quotient of this common line. Both the flag stability and the J annihilation bounds hold at the stated precision. This is the place where k>=12m is used; k>=8m would not guarantee the required flag precision.

### Weighted smallness

If the smallness condition does hold, take the entire W for the second alternative; no flag is required.

## 4. Recovery of the tensor compression at precision m

Normalize C_g by left multiplication by rho(g)^-1 on its two-dimensional coordinate. For any off-diagonal block B whose target scalar is zero choose the diagonal block A in the same row or column with target scalar one. The previous identities applied to A+B, A and B give

    BA†+AB† in J,   BB† in J.

Put C=BA†. Then C+C†∈J and CC†=B(A†A)B†∈J by A†A−I∈J and B J B† subset J.

In the flag case descend A,B,A†,B† to W_0/W_1 modulo p^{2m}. On this free rank-one module the two induced parameters c,c' of C,C† satisfy c+c'=cc'=0 mod p^{2m}. Hence c²=0 mod p^{2m} and c=0 mod p^m. Because A A†=1 there, A† is invertible, so B vanishes mod p^m.

In the weighted-smallness case keep the full W and write C=[[u,b],[a,z]]. Since C+C† in J and every J S^-1 is divisible by p^{2m},

    u=0 mod p^{2m}, z=0 mod p^{2m+t}, b+d a=0 mod p^{2m+t}.

The lower-right entry of CC† is d a²+z², divisible by p^{2m+t}. Thus a=0 mod p^m and all entries of C vanish mod p^m. Here A† is also invertible modulo p^m because AA†−I∈J is zero at this precision. Again B=0 mod p^m.

To compare the normalized diagonal blocks after this argument, take B with row (1,1) and column (1,−1), so its target scalar zero and its reduction is the difference of the two diagonals. Take A with the same row and first standard column, target scalar one; the same calculation applies. This yields, on the selected module W'=W_0/W_1 of rank one or W'=W of rank two,

    C_g |_(Z/p^m)^2 tensor W' = rho(g) tensor M_g.

The blocks of C_g and C_g† preserve the flag at the necessary higher precision when there is a flag.

Finally prove multiplication and actual quotient. Choose a lift tilde s of the standard s=I+E12 acting as s on U and identity on Z; the linear target equals s up to scalar, which can be absorbed (or choose the lift by simultaneous linear-source/target group words). The exact identity

    P g tilde s h P = PghP + PgP(s−I)PhP

implies, after canceling rho(g),rho(h), and absorbing the scalar on the left if necessary,

    I tensor(M_{gh}−M_g M_h) = s tensor(M_{g tilde s h}'−M_g M_h).

Comparison of the off-diagonal and diagonal blocks gives M_{gh}=M_g M_h. Thus M is a continuous multiplicity representation; the identity gives M_1=I so its elements are invertible.

For clarity lift the selected flag to its free coordinate lattices at mod p^m; use W_0=W,W_1=0 in the full case. Let D be the submodule generated by all g applied to (Z/p^m)^2 tensor W_0 inside T/p^mT. Project by P and then quotient by (Z/p^m)^2 tensor W_1. The projection is defined on D since all compressed blocks preserve the flag. For a sum of orbit generators, the multiplicativity just proved makes this projection equivariant with the representation rho tensor M. It is surjective from the original U part. Its kernel is stable, so the resulting quotient is the actual sought free stable subquotient.

## Audit and limitations

The common-center group words, explicit compression sign, both determinant-lattice cases, correction from 1/8 to the safe constant 1/12, diagonal comparison, and last stable-quotient construction have been independently red-teamed. The rank-one alternative is supplied by v374. The conclusion does not assert that a multiplicity character is quadratic, that M is trivial, or that rank-two primitive inertia in arbitrary source geometry is automatically realized. A geometrically defined carrier is still an input. This is a fixed-prime, integral proportional-depth extraction theorem rather than a proof of generalized Eichler–Shimura or a claim of worldwide priority.
