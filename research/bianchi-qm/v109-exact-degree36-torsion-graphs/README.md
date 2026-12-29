# v109 — Exact spin isogeny degree 36 and at most 96 torsion graphs

30 December 2026. Independent GPT-6.2 Astra Ultra and root audit.
This dramatically sharpens v108's conservative 192-power bound
for the *same unshifted integral period model of the known v36
QM6 pair*. The algebraic inverse construction now requires at
most 96 graph kernels on two fixed small torsion groups (or 288
without using the Gaussian action). Actual quotient polarizations,
theta constants and six-line coefficients have not yet been
computed. In particular this is not a new global Bianchi
realization or a proof of general Eichler–Shimura.

## 1. Sharper integral Gaussian calculation

Keep all notation of v108. Put pi=1+i, D_m=pi K(Q^-1 m) J
(the integral matrix of pi C_m before conjugation).
In coordinates b=m13,e=m24 one has
    z13=(b-i e)/pi, z24=(e-i b)/pi.
Consequently D_m has Gaussian integer entries for integral m.
Since C_m is antilinear, its product with C_n has denominator
dividing pi conjugate(pi)=2, not 4. Thus
    I_B=2 C1 C2 = D1 conjugate(D2),
    J_B=2 C1 C3 = D1 conjugate(D3),
    Omega=4 C1 C2 C3 C4
         = D1 conjugate(D2) D3 conjugate(D4)
are all integral Gaussian matrices.

Each t_i has odd H-norm, so its two distinguished coordinates
sum to 1 modulo2. Inspect K(z_i)J: the only potentially
nonintegral entries are the diagonal z13,z24 (up to sign);
both numerator residues are 1 modulo pi, so
    D_i = I_4 modulo pi.
Hence I_B,J_B,Omega all equal I_4 modulo pi. Therefore the
maximal-order generator (1+I_B+J_B+I_B J_B)/2
is integral, since it is (1+I_B)(1+J_B)/2 and pi²=2i.
This proves O acts integrally on Lambda. Also
    e±=(3±Omega)/6,
    (3 pi) e± is integral,
    Lambda' = e+ Lambda ⊕ e- Lambda.
In particular Lambda'/Lambda is killed by 3 pi, and generated
as a Gaussian module by the image of e+ Lambda, which has
Gaussian rank two (the other image is its opposite modulo
Lambda). The previous 192^8 bound can already be reduced to
Norm(3pi)^2=324, but the next calculation gives equality
of the index with 36.

## 2. Exact index at 3 and 2

At 3 the scaled lattice T' is primitively included in M',
so the reductions of t3,t4 are linearly independent. In the
six-dimensional real-form bivector space over F9, they
give two independent isotropic orthogonal bivectors w,z.
They are decomposable, and w wedge z=0; thus their two
planes meet in exactly one line. In these conventions
    J conjugate(K(z)) J = -K(*z),
where * is complementary bivector index with signs (+,-,+).
This identity follows by entry comparison on the six
basis vectors. Under GL4 the rank of K(w)K(*z) is invariant
by conjugation and a nonzero scalar determinant factor.
For w=e1 wedge e2, z=e1 wedge e3 it is visibly rank one
(K(e12)K(-e24)). Since t1,t2 have unit norm at 3, their
Clifford maps are invertible there. It follows that
Omega modulo 3 has rank one over F9. The image of e+ Lambda
modulo Lambda at 3 then has order 9.

At 2 write D_i=I+pi N_i modulo pi². Conjugation on the
first-order term does not change its reduction since
conjugate(pi)/pi=-i=1 modulo pi. Therefore
    Omega = I+pi sum_i N_i modulo pi².
Put c=t1+t2+t3+t4. By linearity D_c=sum_i D_i,
so (3+Omega)/pi modulo pi equals K(Q^-1 c)J modulo pi.
Equivalently this is the reduction of (3pi)e+ up to
a Gaussian unit. Here c is nonzero modulo2 by the
primitive saturated inclusion and H(c,c)=4. Thus c13,c24
have the same parity, and Q^-1 c has integral Gaussian
coordinates. Its reduction is nonzero: if any of the
other four coordinates is odd this is immediate; otherwise
both c13,c24 are odd (c is nonzero modulo2), and
(b-i e)/pi reduces to 1. Its Pfaffian is
-H(c,c)/2=-2, hence zero modulo pi. A nonzero alternating
4×4 matrix of zero Pfaffian over F2 has rank two.
Consequently (3pi)e+ modulo pi has rank two; the image of
e+ Lambda modulo Lambda at 2 has order 4.

No other prime divides the denominator. We have proved
    [Lambda':Lambda] = 4*9 = 36,
    Lambda'/Lambda killed by 6.
This applies to any actual integral T' embedding in the
six-line lattice with the specified normalized basis and
does not assume the auxiliary sample embedding of v108.
As a numerical check the added exact Gaussian script
computes the indicated ranks 1 over F9 and 2 over F2
in that sample. The general proof above is independent
of this finite sample.

## 3. Graph structure of the small reverse isogeny

Use the precise Hodge identification of v108:
    f: P_tau -> A × A^c
is the isogeny from Lambda subset Lambda', degree exactly
36. Both abelian varieties are principally polarized
(the isogeny need not preserve their principal polarizations).
The dual, conjugated by the two principal identifications,
gives a reverse isogeny of the same degree and kernel
killed by 6. Denote its kernel by H.

The projections f→A and f→A^c have connected kernel:
on the integral homology lattice they are exactly
Lambda→e±Lambda, surjective by definition.
Thus their duals individually inject into P_tau^vee,
so H intersects either factor trivially. In particular
H is a graph of an isomorphism between its two projected
order-36 subgroups.

The projected subgroups are not arbitrary. Let S_± be
the abelian subvarieties from the two rational spin
subspaces. Their lattices are Lambda_±=Lambda∩V_±,
and the restrictions g_±:S_±→A or A^c have lattice
inclusions Lambda_± subset e±Lambda. Their quotients
identify with Lambda'/Lambda, because projection onto
one eigenspace identifies the gluing quotient, so both
indices are exactly 36. Both sublattices are stable for
the synchronized *left* maximal O action just proved
integral. Identify e±Lambda with the principal left
O-module O; locally at each ramified prime p=2,3
the unique left ideal of index p² in a division maximal
order is its two-sided prime radical P_p. Elsewhere
the inclusion is equality. Thus Lambda_± is also
stable under the full *right* maximal order, i.e. the
geometric QM endomorphisms of the known target surface.
Consequently the restriction isogeny's p-kernel is
annihilated by P_p. The same is true for its dual:
for alpha in P_p in the p-primary completion the
target endomorphism maps the larger lattice into the
smaller one, so factors through g_± there; its dual
annihilates the p-primary kernel of g_±^vee. The principal
Rosati involution preserves the unique two-sided radical
of the local division order. Therefore the projected
dual kernels are precisely
    A[P2] ⊕ A[P3],
    A^c[P2] ⊕ A^c[P3],
of orders 4*9=36.
More formally, composing f^vee with the dual of
S_±↪P_tau shows that the projection of H is contained
in ker g_±^vee; equal orders give equality.

Each of A[P_p] is two-dimensional over F_p as an
additive group, and one-dimensional over O_p/P_p=F_(p²).
It follows that the set of candidate kernels is at most
    |GL2(F2)| · |GL2(F3)| = 6*48 = 288
graphs of isomorphisms between these **fixed** small
torsion groups. No arbitrary subgroups of the full
6-torsion need be enumerated.

The Gaussian scalar i acts on Lambda and Lambda' and
commutes with f. Its transported endomorphism on the
product is block-diagonal (A and A^c are geometrically
nonisogenous). On the dual quotient graph the respective
adjoints act as Gaussian order-four endomorphisms of
the two known surfaces. At p=2 their residue is 1 in
F4^×. At p=3 the residue action, relative to either
fixed F9 structure, is one of the two roots ±i of
X²+1. Thus the isomorphism between the F9 lines must
be linear or conjugate-linear; the two possible relative
signs must both be considered. There are 8+8 such
nonzero maps at 3, and still 6 maps at 2. This gives
the sharper upper bound
    6*(8+8)=96
explicit graph kernels. We use this bound conservatively;
the 288-list avoids any Gaussian action conventions
and remains a fully adequate fallback. We make no
claim of fewer graphs by simultaneously fixing signs
or orientations.

## 4. Concrete route to the first exact fourfold

For the known sextic of v36 the P2-subgroup is already
explicit in v103: the three irreducible quadratic
factors over residual cubic L define the three
nonzero size-two Weierstrass subset classes, with sum
zero. Pure V4 fixes exactly this plane in A[2];
it is the radical P2 torsion of the full QM representation.
Conjugation gives the same data for A^c. In an even
degree model, the divisor class is the two branch
points minus the canonical infinity-pair divisor,
rather than twice a chosen infinity point.

The immediate remaining calculation is P3 torsion.
It is the kernel of a full geometric QM endomorphism
with reduced norm ±3 (e.g. the order generator j),
and has eight nonzero elements. One algebraic route
is to solve the standard genus-two 3-division
decomposition f(x)=g(x)^2+c u(x)^3 for monic u of
degree 2 and g of degree ≤3, retaining the relevant
order-9 subgroup. This follows from the divisor of
y-g, whose zeros are three times the two effective
points. One can change the affine coordinate if
a relevant divisor contains an infinity point.
The direct algebraic 3-division method is described
in [Calegari–Chidambaram–Roberts, Abelian surfaces
with fixed 3-torsion](https://www.math.auckland.ac.nz/~sgal018/ANTS/papers/Calegari-Chidambaram-Roberts.pdf).
Computing the exact P3 subgroup or actual quotient
is not claimed in this note.

There is an even more useful polarization refinement. Let
eta:A×A^c→P_tau be the reverse degree-36 quotient with
kernel H. Pull back its principal polarization. Since
Hom(A,(A^c)^vee)=0, the pullback splits as lambda1⊕lambda2.
Each projected order-36 subgroup of H is contained in
the corresponding kernel. The total degree is 36²,
so both lambda_i have degree exactly36 and kernels
exactly A[P2]⊕A[P3] (respectively its conjugate).
Their polarization type is (1,6).
One can therefore enumerate dimension-two (1,6)
polarizations on the two known surfaces, up to geometric
automorphism, rather than all principal polarizations
of each fourfold quotient. Apply Alpöge–Lawrence Thm7.8
as in v108 and discard polarizations of wrong kernels.
For each pair, enumerate anti-isometries between the
finite kernel Weil pairings; their graph is maximal
isotropic for the product polarization, and that
polarization descends to a principal polarization
on the quotient by the usual Mumford descent. At most
6*24=144 graph anti-isometries per pair (symplectic
determinant condition at 3), or at most 48 with the
Gaussian linear or semilinear condition. Conjugating
by surface automorphisms does not omit the actual pair
because the projected prime torsion subgroups are
characteristic for full O. Compute the level-two theta
structures and line inverse as in v108 §5.
This is a small finite *graph* list, although algebraic
quotient/number-field operations may be difficult.
The height bound of v108 remains valid (the isogeny
degree is now much smaller). The rank-four spin Hodge
comparisons and arithmetic occurrence checks are still
required to select the actual target configuration.

No new OpenAI preprint is assumed in this proof.
This is a specific constructive consequence of the
published MT period model, the known full QM pair,
and the integral spin lattice. No worldwide priority
or external peer review is asserted.
