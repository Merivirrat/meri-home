# A single finite positive certificate on the three-punctured line

1 January 2027. In contrast to the general relative-filling criterion, rigidity makes one sufficiently deep projective level a **positive**, finite geometric occurrence certificate, with an explicit finite family of cyclic-cover Jacobians. It does not require a compatible inverse-limit branch, trace-field alphabets, geometric boundary unipotence, or any unreviewed motivic theorem. It is a special-purpose forward mechanism for a given pointed three-punctured line, not a claim that every Bianchi tower fills that line.

## 1. Input and threshold

Let U=P1_K minus {0,1,infinity}, u in K minus {0,1}, and an odd l. Let R=O_M for a finite extension M/Q_l with uniformizer pi and residue field k. Fix a target rho:G_K->GL_2(R) as in v359 (pure, integral, rational Frobenius traces, cyclotomic determinant, strongly absolutely irreducible on finite restrictions and dense projective monodromy). Assume access to its prescribed finite projective reductions. A finite filling at depth n is any representation
      P_n:pi_1(U,u_bar)->PGL_2(R/pi^n)
restricting along u exactly to P rho mod pi^n. Choose the two geometric topological generators around 0 and 1 with their product inverse the generator around infinity. Lift their matrices to GL_2(R), and normalize determinant to 1 after a fixed unramified quadratic extension M_2/M: all units of R are squares in M_2 (residue-field squares and Hensel, since l is odd). Call the normalized matrices A_0,A_1 and A_infty=(A_0 A_1)^-1. Put x_i=tr A_i. Require that

- the Fricke determinant Delta=x_0^2+x_1^2+x_infty^2-x_0*x_1*x_infty-4 is a unit;
- at least two of x_0,x_1,x_infty are units.

These conditions are independent of the scalar sign choices with product one. They are finite residual tests. For example they hold automatically if the geometric residual projective image is large PSL_2(k) or PGL_2(k) (|k|>=5): absolute irreducibility gives the determinant condition; any two trace-zero generators would be projective involutions, generating a dihedral, hence not that group. Any two chosen puncture loops generate the geometric fundamental group. The geometric group need not be known to arise from a geometric family.

**Theorem.** There is a computable integer n_0, depending only upon K,u,l,M and a finite good-support set for the target (and the chosen coordinate conventions), such that any filling at n>=n_0 passing the two residual tests implies actual elliptic or full division-QM occurrence over K. We extract an explicit cyclic-cover Jacobian over one fixed cyclotomic extension K'/K from that single finite filling. No compatible lifts at higher levels are assumed.

## 2. Arithmetic inertia forces proximity to a finite set of rigid triples

Let P be the finite set of rational prime divisors of |PGL_2(k)| together with l. All orders of all groups PGL_2(R/pi^n) have prime divisors in P. The adelic cyclotomic image of G_K is an open subgroup of Zhat^*. Choose an integer Q>1 congruent to 1 modulo the product of P and a conductor of the finite cyclotomic intersection K cap Q^cyc. This is effective (one may take a much larger integer from a containing cyclotomic conductor). Then there is g in G_K whose cyclotomic character equals Q on each prime component indexed by P, and 1 on the other components: this adelic unit belongs to the cyclotomic image by the congruence just chosen. For a smaller Q it suffices to verify the existence of any allowed other components. The punctures are rational; the arithmetic action of g on a geometric tame inertia generator is conjugate to its cyclotomic-character power. Therefore, in the finite projective image of each puncture, the Q-th power is conjugate to the original element, for **every n**, since its order is supported on P.

Write T_Q(X) for the monic Chebyshev polynomial characterized by T_Q(z+z^-1)=z^Q+z^-Q (T_0=2,T_1=X,T_{r+1}=XT_r-T_{r-1}). For a projective matrix with ratio of eigenvalues z, its invariant (tr A)^2/det A-2 is z+z^-1. This identity and the Chebyshev recursion hold over arbitrary integral coefficient rings by characteristic polynomial identities, not just for distinct eigenvalues. Consequently
      F(x_i^2-2) == 0 mod pi^n,      F(X)=T_Q(X)-X.
The roots of F are precisely the numbers z+z^-1 with z^{Q-1}=1 or z^{Q+1}=1: multiplying T_Q(z+z^-1)-(z+z^-1)=0 through by z^Q factors as (z^{Q-1}-1)(z^{Q+1}-1). Thus each root of the monic degree-2Q polynomial G(X)=F(X^2-2) is s+s^-1 where s^2 has order dividing Q-1 or Q+1. Put N_* = lcm(2(Q-1),2(Q+1)), and fix once
      K'=K(mu_{N_*}),    M_*=M_2(mu_{N_*}),    R_*=O_{M_*}.
All roots are integral in R_*. Since G(x_i) has pi-valuation at least n and G is monic, at least one linear factor has valuation at least n/(2Q), with repetition allowed. Thus for each i choose s_i in mu_{N_*} with
      x_i == s_i+s_i^-1 mod pi^m R_*,       m=floor(n/(2Q)).
This includes the possibility that G(x_i)=0 exactly. No Hensel nonsingularity is needed; no arbitrary finite-level lifting hypothesis has been used. If m>=1, the chosen exact triple has unit Fricke determinant and the same two unit traces.

## 3. Explicit geometric model for the rigid triple

Define four roots of unity
      A=s_0/(s_1*s_infty), B=s_1/(s_0*s_infty),
      C=s_0*s_1*s_infty, D=s_infty/(s_0*s_1).
Their product is one, and none equals one. In fact if any is one then some choice of signs of the s_i has product one, and the corresponding diagonal SL_2 triples have precisely the chosen traces; the Fricke determinant would be zero, contradicting its being a unit. Let N be the least common multiple of the orders of A,B,C,D and choose primitive zeta_N so that A=zeta_N^a,B=zeta_N^b,C=zeta_N^c,D=zeta_N^d, exponents in {1,...,N-1}. We have a+b+c+d==0 mod N and gcd(N,a,b,c,d)=1, by minimality. The smooth projective normalization of
       Y_t : y^N = z^a (z-1)^b (z-t)^c
is a connected cyclic cover of P1 over each t in U, giving a smooth proper family in characteristic zero. Its primitive character H^1 summand, defined over K' with coefficient field contained in M_*, has dimension two. Riemann-Hurwitz gives
       g(Y_t)=1+N-(gcd(N,a)+gcd(N,b)+gcd(N,c)+gcd(N,d))/2.
In particular the genus is <=1+N_*.

The linear geometric boundary eigenvalues of one of this summand and its dual are
      {1,AC} at 0;  {1,BC} at 1;  {D,C^-1} at infinity.
For a precise source, see [Hoffman–Tu, QM abelian varieties, hypergeometric character sums and modular forms, Prop 4.1 and §5.1 Eq (3)](https://arxiv.org/abs/2408.06562): the primitive eigenspace of this equation has Gauss-Manin hypergeometric parameters c/N,(a+b+c)/N-1,(a+c)/N. The local exponents of its period solution system give the *inverse* eigenvalues of the displayed triples if using the dual Gauss-Manin convention. Taking the dual or inverse character as appropriate restores the displayed convention. In projective dimension two duality makes no difference (A^-t is projectively conjugate to A via the standard alternating matrix). One can also see the infinity pair by z=t v, w=1/t: the scalar Kummer factor w^{-(a+b+c)/N} contributes D and the colliding a,b pair contributes AB, giving {D,DAB}={D,C^-1}. This fixes the infinity scalar, not only the eigenvalue ratio.

Twist the geometric local system by the finite scalar character having values s_0^-1,s_1^-1,s_0*s_1 at the three loops. Product one makes it a character of the free punctured-line geometric group. It can be realized by Kummer characters of t and 1-t over K', but the projective comparison does not require twisting the actual Jacobian. The resulting determinant-one geometric representation has local eigenvalues {s_i,s_i^-1} and traces y_i=s_i+s_i^-1. In the dual convention invert all scalar values, giving the same normalized traces. Thus its loop matrices have exactly the traces of the approximating triple.

## 4. Finite-ring rigidity, including arithmetic descent

Let S_m=R_*/pi^m R_*, a local ring (pi need not be its uniformizer). For any SL_2 pair A,B with traces x,y,z=tr A B, the trace Gram of I,A,B,AB is
    [[2,x,y,z],
     [x,x^2-2,z,xz-y],
     [y,z,y^2-2,yz-x],
     [z,xz-y,yz-x,z^2-2]].
Its determinant is -Delta^2. Hence unit Delta makes I,A,B,AB a basis of M_2(S_m), by the perfect matrix trace pairing. The multiplication table is determined by traces, using the exact identities
      A^2=x A-I, B^2=y B-I,
      BA=-AB+y A+x B+(z-xy)I.
Thus two pairs with the same three traces and unit Delta define an automorphism of M_2(S_m) sending one basis to the other. Every algebra automorphism here is inner: transport the two standard rank-one idempotents and matrix units, whose images decompose the free rank-two module into free rank-one direct summands over the local ring, then choose compatible bases. So the two linear pairs are conjugate modulo pi^m. In particular their **projective** geometric representations are conjugate.

Choose a stable R_*-lattice in the cyclic-cover H^1 eigensummand (after the harmless finite scalar character on geometric monodromy or using its inverse and dual). The exact trace identities are independent of lattice. Reduction has unit Delta, so the comparison just proved applies to this actual integral representation. Conjugate its projective representation modulo pi^m to match P_n on the geometric loops.

Its projective centralizer over S_m is trivial: use two puncture generators with unit traces. If a projective matrix commutes with them, its GL_2 representative sends either normalized SL_2 matrix to its scalar multiple. The scalar squares to 1 by determinant, thus is +1 or -1 over this odd-residue-characteristic local ring. Since the traces are units, comparison of traces forces +1. Those two matrices generate the full matrix algebra (changing the two puncture generators preserves the generated algebra, as the third is their product inverse), so the representative is scalar. Both projective representations extend to pi_1(U_{K'}). For every arithmetic element, their actions by conjugation on the now-identical geometric image agree, since the geometric subgroup is normal. Their quotient lies in its projective centralizer, so is the identity. It follows that the projective representations agree on all of pi_1(U_{K'}) modulo pi^m.

At u this gives congruence between P rho|G_{K'} and a rank-two eigensummand of the Tate-module representation of the **explicit abelian variety J(Y_u)**, or its dual (projective dual isomorphic), modulo pi^m. The only field extension K' used here was fixed in §2. In particular no descent of a hypothetical full filling across all levels is being assumed.

## 5. Effective finite positive comparison

For clarity give an independent short comparison bound rather than use the large-depth tower threshold. There are only finitely many possible models Y_u from §3 (all a,b,c,d mod divisors of N_*), whose smooth good reduction is automatic outside a fixed support S' in K': include the target ramified places, primes above l and N_*, and places where u or 1-u is not a unit. The primitive eigenspaces and their duals at good places have algebraic Weil eigenvalues of weight one in the Tate convention. On the chosen eigenspace L form W_L=Ad^0 L, and W_rho=Ad^0 rho. They are rank-three integral representations on the natural trace-zero lattices in End of the rank-two stable lattices, since l is odd. The section comparison gives equality mod pi^m of the traces of these adjoints at every good Frobenius of K'.

The traces of W_L lie in E_*=Q(mu_{N_*}) at all good primes: action of the deck-group cyclotomic field is defined over K', and trace duality of e times Frobenius^r on the primitive abelian isotypic subspace gives trace and (via the r=2 identity) determinant on each rank-two eigenspace in E_*. Equivalently apply the idempotent of the character to the rational endomorphism traces. If the target's good eigenvalues at v are alpha,beta with alpha beta=q_v, then tr W_rho=alpha/beta+beta/alpha+1. For eigenvalues gamma,delta of L, tr W_L=gamma/delta+delta/gamma+1. The difference times q_v is an algebraic integer in E_*: q_v/gamma and q_v/delta are algebraic integers (complex conjugates of Weil eigenvalues). Each archimedean absolute value of this difference is <=6 q_v. Thus if nonzero its pi-valuation is at most
       e(M/Q_l) [E_*:Q] log_l(6 q_v),
by the absolute norm and the relation v_pi=e(M/Q_l)v_l. All statements concern good primes away from l.

Here is an effective finite set T of separating good primes, uniform for this comparison. In the product of the two matrix algebras M_3(R_*), take the R_*-span O of the joint adjoint image; this is an order, a free module of rank <=18. Trace difference is a linear functional on O. If nonzero, divide by its minimal uniformizer valuation to obtain a nonzero reduction on O/m_* O. The group image in (O/m_* O)^* has order at most |k_*|^18, where k_* is the residue field of R_*. It defines a Galois extension of K' unramified away from S', from an effective finite list by Hermite-Minkowski and bounded local different exponents. Select one Frobenius prime outside S' for each conjugacy class in all these extensions by exact field calculations and exhaustive Chebotarev. Their union T is effective and independent of the filling. The normalized trace difference is conjugacy-invariant, so any nonzero trace functional is detected at some v in T. (This is the elementary trace-order comparison also used in [Alpöge–Lawrence, §6](https://arxiv.org/abs/2408.11653) and our v360.)

Put
       m_0=1+ceil(e(M/Q_l)[E_*:Q] max_{v in T} log_l(6 Nv)),
       n_0=2 Q m_0.
If n>=n_0, congruence from §4 holds at depth m>=m_0. The above algebraic integer bound forces equality at all v in T; by the trace-order argument equality then holds on the entire joint image. Brauer-Nesbitt and Faltings semisimplicity show that W_rho occurs in End(V_l J(Y_u)) after coefficient extension. The previously audited v359 §3 ordinary-factor argument recovers rho in H^1 after finite extension, and §4 Weil restriction plus rational-center/quaternion descent gives the elliptic or full-QM occurrence over K. This completes the proof of the finite positive theorem.

The threshold is deliberately explicit but enormous; practical comparisons can use sharper source-specific finite trace algorithms. If u is varied, the support S' changes, so this is not one uniform practical scan over all u; the finite hypergeometric equation catalogue is independent of u. One may instead enumerate the finite catalogue and directly test its fibers.

## 6. Scope, priority, and simple check

Three-puncture rank-two geometric rigidity and its hypergeometric models are classical. See also [Deines–Fuselier–Long–Swisher–Tu, Generalized Legendre curves and quaternionic multiplication](https://doi.org/10.1016/j.jnt.2015.04.019); they construct QM primitive factors, and Hoffman–Tu §7 specifically discusses the D=6 family. The Q=5 or Q=7 cases afford small cyclic orders when the adelic cyclotomic character allows these integer powers. Our contribution here is the **arithmetic finite-level** criterion: cyclotomic inertia conjugacy forces approximation by a finite root-of-unity triple set, exact finite-ring trace rigidity identifies the corresponding explicit geometric fibers, and a computable positive threshold completes the forward Bianchi occurrence without an inverse-limit extension or trace-field assumptions. No world-priority claim is made.

As a normalization/control, take s_0=s_1=1,s_infty=-1 (normalized local traces 2,2,-2): then A=B=C=D=-1, Delta=16, and the catalogue model is exactly the Legendre elliptic family y^2=z(z-1)(z-t). This passes the two residual tests at every odd l. It is a control of formulas, not a newly realized Bianchi form. The known D=6 cyclic cover y^6=z^4(z-1)^3(z-t) has ratios AC=zeta_6^5, BC=zeta_6^4, DC=zeta_6^5; all ratios are finite and fit the same explicit catalogue when N_* is divisible by 12, illustrating the QM branch without relying on a guessed equation.

The theorem assumes the existence of an arithmetic filling on this fixed punctured line with nondegenerate residual geometric monodromy. It does not show such a filling exists for a given target. It does not prove that every realized target comes from the fixed three-puncture family. The general relative equivalence in bianchi-relative-finite-level-fill has no such rigidity restriction but requires the larger filling data and trace-field conditions.
