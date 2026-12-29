# v134 — A residual field obstruction for the universal two-conic/two-line family

30 December 2026. This is an arithmetic restriction on the *field of definition of a regular branch model realizing a given rank-four system*. It is compatible with the potential realization theorem in v130, which allows a finite extension. For the known v36 QM6 pair, the residual image excludes a regular model of this branch type over its original imaginary quadratic field and identifies the admissible cubic subfields in the smallest possible extension. A regular characteristic-zero model meeting the residual quartet condition is constructed below; its Picard rank and target Galois representation are **not** asserted to match. A subsequent bounded trace sieve is negative. The lattice input is classical; we make no comprehensive priority claim for its arithmetic application.

## 1. Integral lattice and node action

Let $X/k$ be the resolved double cover of a projective plane in characteristic zero, with branch the union of two smooth conics $Q_1,Q_2$ and two distinct lines $L_1,L_2$. All intersections are transverse and no three components meet. Only their union need be defined over $k$; the components may be permuted by Galois. A scalar twist of the cover is allowed. Geometrically there are thirteen ordinary double points: four $Q_1\cap Q_2$, eight $Q_i\cap L_j$, and one $L_1\cap L_2$.

Use the Tate-normalized integral cohomology lattice at 2,

$$H=H^2_{\mathrm{et}}(X_{\bar k},\mathbf Z_2(1)).$$

Write $h$ for the line pullback class and $E_p$ for each exceptional divisor class. They span a lattice $N_0=\langle 2\rangle\oplus\langle -2\rangle^{13}$. Let $N=(N_0\otimes\mathbf Q_2)\cap H$ be its primitive saturation, $M=N^\perp$ the basic rank-eight lattice, and $T=\operatorname{NS}(X_{\bar k})^\perp$ in $H$ the actual transcendental lattice. The generic integral complementary lattice is

$$M\simeq U(2)^2\oplus\langle-2\rangle^4.$$

This is the integral (not just rational) lattice in Garbagnati–Sarti, *Kummer surfaces and K3 surfaces with* $(\mathbf Z/2\mathbf Z)^4$ *symplectic action*, §5.2, printed p.27, citing the work of Koike–Shiga–Takayama–Tsutsui. It applies to the primitive basic lattice on **every** regular configuration, including Picard-jump specializations: the ordered regular configuration space is a connected open of $(\mathbf P^5)^2\times(\mathbf P^2)^2$; locally over its complex analytification resolve the node sections by blowing up the plane and taking the double cover branched along the separated proper transforms. Parallel transport preserves $h$ and the thirteen exceptional classes up to relabeling, hence also their primitive saturation. On a generic member the saturation is its full geometric Néron–Severi lattice. Comparison supplies the same integral lattice at 2. No claim is made that the full geometric Néron–Severi group stays constant.

Since $H$ is unimodular and $N,M$ are primitive mutually orthogonal complements, unimodular lattice gluing gives a Galois-equivariant identification of their discriminant groups $N^*/N\simeq M^*/M$ (with opposite discriminant pairings). As the displayed $M$ is twice a unimodular lattice, $M^*=\tfrac12 M$; multiplication by 2 gives the **equivariant** identification

$$M^*/M\simeq M/2M.$$

Every Galois element fixing the thirteen nodes fixes $N_0$ and then $N$ pointwise, so acts trivially on $M/2M$. Because $T\subseteq M$ is primitive (it is an orthogonal complement in the unimodular $H$), its reduction $T/2T$ injects into $M/2M$. Thus the residual action on the actual transcendental lattice factors through the permutation group $G_{\rm nodes}$ of the thirteen nodes, even at a Picard jump.

The covering scalar twist does not affect this conclusion; the reduced action of a quadratic sign at 2 is trivial. The argument concerns a branch presentation defined over the field at issue, not an arbitrary unpolarized form of the geometric K3 surface which may lack that branch map over the field.

### The 3-part of the permutation group

The four conic–conic nodes form a Galois-invariant set. The kernel $P$ of $G_{\rm nodes}\to S_4$ acting on this set is a 2-group: the conic and line pairs can each be interchanged (group at most $C_2^2$), the four pairs of conic–line nodes can each be interchanged independently, and the final line–line point is fixed. More formally the permutation group of the eight conic–line nodes maps into the group preserving their grid of four unordered pairs, with grid action a subgroup of $C_2^2$ and kernel a subgroup of $C_2^4$. Allowing the two conics to be exchanged therefore creates no extra odd-order image. In particular

$$v_3(|G_{\rm nodes}|)\leq 1.$$

If a quotient $C_3$ is prescribed, it factors through the quartet permutation group $G_4\leq S_4$. The only subgroups of $S_4$ with a quotient $C_3$ are $C_3$ and $A_4$: their orders must divide 24 and be divisible by 3; neither a subgroup of order 6 (necessarily $S_3$) nor $S_4$ has such a quotient, while the order-12 subgroup is $A_4$. Thus the quartet has square discriminant, and the cubic resolvent, i.e. its action on the three partitions into two unordered pairs, has cyclic cubic splitting field precisely the prescribed quotient field. This formulation also covers the reducible quartet (one fixed point and a cubic orbit).

### Multiplicity of the nontrivial cubic eigenspaces

There is a further restriction beyond group order. Over $\mathbf F_2$, the discriminant group of $N_0$ has coordinates $(h;E_p)$ with its associated bilinear form equal, after multiplication by 2, to the ordinary coordinate dot product. The four ramification components have divisor classes

$$2R_i=d_i h-\sum_{p\in B_i}E_p,\quad (d_1,d_2,d_3,d_4)=(2,2,1,1).$$

The sum ranges over the nodes on component $i$. Consequently their four vectors in the discriminant group form the binary star-code $C$, generated by the degree parity in the $h$ coordinate and the incidence vector of the nodes. They span a totally isotropic subspace of dimension three for the discriminant quadratic form, with the sole relation the sum of all four. They give an index-eight overlattice of $N_0$. Since the known determinant of $M$ is $2^8$ and that of $N_0$ is $2^{14}$, the actual saturated $N$ has exactly this index. Therefore

$$M/2M\simeq N^*/N\simeq C^\perp/C,\qquad \dim C^\perp/C=8.$$

An element of order three in $G_{\rm nodes}$ acts trivially on the other nine nodes, and is a 3-cycle on three of the quartet. On the 14-coordinate space it has one nontrivial irreducible degree-two module and twelve fixed dimensions. Because all four star generators are fixed, passing first to $C^\perp$ and then to its quotient by $C$ preserves this nontrivial module: invariants and semisimple multiplicities are exact for an odd-order group in characteristic 2. Hence on $M/2M$ every nontrivial order-three node permutation acts with six trivial dimensions and **only one** copy of the nontrivial irreducible $C_3$-module of dimension two. `node_code.py` verifies this quotient and the rank-two value of $g-1$ by exact binary elimination. The same multiplicity bound holds for every invariant subspace, notably $T/2T$.

## 2. Applying the obstruction to the v36 independent quaternionic pair

Let $K=\mathbf Q(\sqrt{-19})$, and let $A/K$ be the geometrically simple QM6 surface from v36 (with its conjugate $A^c$). Use the two independent rank-two compatible systems $\rho,\rho^c$ over coefficient extensions of $\mathbf Q_2$. Their normalized tensor product

$$W=(\rho\otimes\rho^c)\otimes\chi_2^{-1}$$

is the strongly absolutely irreducible rank-four orthogonal system considered in v87 and explicitly compared in v121. The quaternion algebra is division at 2. There each rank-two residual semisimplification has character pair $\eta,\eta^{-1}$ or $\eta^c,(\eta^c)^{-1}$ over $\mathbf F_4$ (via residue units of the maximal quaternion order). The associated two distinct cyclic cubic fields are $L,L^c$, and the compositum $E=LL^c$ has $\operatorname{Gal}(E/K)=C_3^2$. Their exact field computations and direct splitting-parity certificates appear in v36, v103 and v105. Thus the residual semisimplification of $W$ has the four characters

$$\bar W^{\rm ss}=\bigoplus_{\epsilon,\delta=\pm1}\eta^{\epsilon}(\eta^c)^{\delta}.$$

These characters are jointly faithful on $C_3^2$; indeed the equations $u+v=u-v=0$ in $\mathbf F_3$ imply $u=v=0$. The cyclotomic normalization disappears modulo 2.

Suppose a regular two-conic/two-line branch model over a number field $k$ has geometric Picard number 18 and its normalized transcendental representation is potentially isomorphic to the target. Put $F=Kk$. Over a finite Galois extension of $F$ suppose we have the isomorphism. Strong absolute irreducibility of $W$ makes the intertwiner space one-dimensional there, and Clifford's elementary argument over $F$ shows that the two characteristic-zero representations differ by a finite scalar character. Both are orthogonal, with normalized nondegenerate symmetric invariant pairings; by irreducibility their invariant pairing is unique up to scalar on this finite restriction. Hence the scalar character has square 1. (Equivalently, compare the two invariant pairings under each Galois element.) Reduction modulo the uniformizer of any common finite coefficient field kills this quadratic character. By independence of semisimplified reduction from stable lattices, $T/2T$ and $\bar W^{\rm ss}|_{G_F}$ have the same semisimplification after extending residue coefficients.

It follows that the Galois action on the thirteen nodes admits a quotient $\operatorname{Gal}(EF/F)$, since this group acts faithfully on the indicated residual semisimplification. In particular:

1. $[E:E\cap F]\leq3$, so $3\mid [E\cap F:K]$ and $3\mid[F:K]$. There is **no** such model over $K$ itself, or over $\mathbf Q$ (whose base change to $K$ would give one over $K$).
2. If $[E\cap F:K]=3$, the image on the conic quartet is $C_3$ or $A_4$, its discriminant is square over $F$, and its cubic resolvent field is exactly $EF$ over $F$. If $k$ does not contain $K$, these conclusions are asserted over $F=Kk$, not necessarily over $k$ before base change.
3. **A sharper line restriction:** in the preceding order-three case, neither $\eta|_{G_F}$ nor $\eta^c|_{G_F}$ can be trivial. Otherwise the four displayed characters, restricted to the nontrivial quotient $C_3$, have two copies of its degree-two irreducible module (none fixed). An element of order three in the finite node group mapping onto this quotient exists by the Sylow theorem, and §1 allows at most one such copy on $T/2T$. Contradiction. Therefore the line $\operatorname{Gal}(EF/F)$ in $C_3^2$ must be one of the two noncoordinate lines, on which $\eta^c=\eta$ or $\eta^c=\eta^{-1}$ (after choosing the orientations of the two cubic characters). The corresponding intermediate cubic $E\cap F$ is one of the two balanced cubics, **not** $L$ or $L^c$. If $[F:K]=3$, this classifies all fields of the smallest permissible degree for this branch family. It does not prove that either balanced cubic suffices.

The proof uses only the actual target residual semisimplification and the primitive basic lattice; no bound on unknown integral embeddings or Picard-complement discriminants is assumed. This explains why the unrestricted number-field existence statement of v130 cannot in general keep the original base field. The obstruction is specific to this branch family and this residual type (or another target satisfying the same hypotheses), not to arbitrary K3 models or generalized Eichler–Shimura in general.

## 3. An explicit admissible conic quartet

The exact cubic field from v105/v112 gives one balanced choice. Put

$$b^3+172b-516=0,\quad F_0=\mathbf Q(b),\quad F=KF_0,\quad H_0=(181+3b+b^2)/9.$$

Use the quartic already certified in v112,

$$Z(t)=t^4-(4H_0+2)t^2+\frac{40H_0}{3}t+1-4H_0.$$

Its discriminant is square in $F_0$, with exact square root

$$(815104b^2+2334720b+146870272)/729.$$

The prior `v112/zfield.py` factors both the quartic and its discriminant square-root polynomial over $F_0$, and its cubic resolvent over $E_0=F_0(\alpha)$ with $\alpha^3+\alpha^2-14\alpha+8=0$: the quartic is irreducible, the resolvent is irreducible over $F_0$ and splits over $E_0$, so the quartet action is $A_4$. In v112 `E0_embedding.json` gives the two generators inside $E$ in the v105 exact $a,t,u$ presentation. The degree-nine compositum $E_0$ is contained in $E$; adjoining the disjoint quadratic $K$ gives $KE_0=E$ (degrees 18). Hence over $F$ this is exactly the required cubic resolvent extension and $E\cap F=F$ is balanced.

One simple family with this quartet is

$$C=yz-x^2,\quad D_\lambda=y^2-(4H_0+2)x^2+(40H_0/3)xz+(1-4H_0)z^2+\lambda C,$$

with branch $CD_\lambda L_1L_2=0$. The conic restriction at $(x,y,z)=(t,t^2,1)$ is exactly $Z(t)$, independently of $\lambda$. For example $\lambda=0$, $L_1=x+y+z$, $L_2=x+2y+3z$ gives a regular characteristic-zero member of the family. `conic_model.py` checks over $\mathbf Q[b]/(b^3+172b-516)$ both conic determinants, the squarefree intersection quartic, the four line–conic tangency tests, the two resultants excluding a line through a conic–conic node, and the two conic evaluations at the line–line node. The affine quartet covers all intersections since the coefficient of $t^4$ is nonzero and $D_0(0,1,0)=1$. Every tested quantity is nonzero. This is a regular **residual-field template only**; it does not assert Picard rank 18, let alone that the rank-four system occurs.

## 4. A restricted negative trace search

To test this template, `trace_sieve.py` enumerates 21 integers $-10\le\lambda\le10$ and the 145 primitive integer line directions of coefficient absolute values at most 3 (first nonzero coefficient positive), taking distinct unordered line pairs: 219,240 triples in total. At the following degree-one places of $F_0$, the target unnormalized Asai+ traces are already explicit in v112/v113 `inert_prime_scan.log` (obtained from the v36 genus-two point counts at the inert quadratic primes):

| $p$ | $b$ mod $p$ | target trace | input triples | not regular at this place | trace mismatches | surviving |
|---:|---:|---:|---:|---:|---:|---:|
|13|12|11|219240|106114|96201|16925|
|29|10|-43|16925|1868|14045|1012|
|31|29|-7|1012|175|788|49|
|37|15|-5|49|15|30|4|
|41|2|-20|4|0|4|0|

For a regular reduction of this branch model, the exact sum $S_1=\sum_{P\in\mathbf P^2(\mathbf F_p)}\left(\frac{CD_\lambda L_1L_2(P)}p\right)$ equals the unnormalized trace on the basic rank-eight complement; the rational-node resolution contributions cancel those of the thirteen exceptional classes and the remaining projective-plane trace cancels that of $h$. For a Picard-18 member the additional algebraic four-dimensional trace is an integer multiple of $p$ (finite Galois action on divisor classes, whose unnormalized eigenvalues are roots of unity multiplied by $p$). Therefore a potential target match necessarily gives

$$S_1\equiv\pm t_{\rm target}\pmod p.$$

The sign accommodates a quadratic scalar twist; over $F_0$ this follows too by the strong irreducibility and invariant-pairing argument with the target Asai+ system. All arithmetic in the sum uses exact integer operations. The code first excludes candidates that fail regularity at the test place; then rejects those with neither target sign. No candidate in this *restricted regular-at-every-test* set survives. This does not exclude a candidate with bad/nonregular displayed reduction at some place, a larger coefficient range, a nonintegral or $F_0$-dependent parameter, or any different quartet. In particular it is not a proof of impossibility over the admissible cubic field.

## References and scope

- A. Garbagnati and A. Sarti, [*Kummer surfaces and K3 surfaces with* $(\mathbf Z/2\mathbf Z)^4$ *symplectic action*](https://sarti.pages.math.cnrs.fr/home/GarbagnatiSarti_RMJ.pdf), §5.2, printed p.27: generic integral lattice.
- K. Koike, H. Shiga, N. Takayama and T. Tsutsui, [*Study on the family of K3 surfaces induced from the lattice* $(D_4)^3\oplus\langle-2\rangle\oplus\langle2\rangle$](https://arxiv.org/abs/math/0003145): classical six-parameter family via four curves of bidegree $(1,1)$ on $\mathbf P^1\times\mathbf P^1$, period lattice and related arithmetic geometry.
- Project notes v36 (exact QM6 model and residual cubic), v103/v105 (full mod-2 cubic compositum and balanced fields), v112 (quartic/resolvent identities and exact arithmetic), v121–v123 (finite comparison for the known six-line realization), v129/v130 (universal family and potential geometric realization), v131 (Clifford specialization).

The present result is a necessary residual-field criterion plus an explicit admissible branch-field template. Neither the regular example nor the finite negative sieve establishes a new automorphic realization. No blanket obstruction to a regular two-conic/two-line model over an admissible balanced cubic is proved.

## 5. Local enumeration at p=13 and the classical four-bilinear-curve chart

The restricted global search above is negative. It is not a local
obstruction at p=13. For b=12 mod13, enumerate all thirteen lambda
values and all distinct projective pairs of lines over F13. There
are 114,965 regular configurations. A four-dimensional algebraic
remainder has a rational characteristic polynomial whose roots
are roots of unity after dividing by p. Enumerate every product
of cyclotomic polynomials of degree four, then compute the possible
normalized power sums (k1,k2,k3) through the third power. If the
target t=11 at this inert prime, its unnormalized power sums
are t1=11,t2=121,t3=−4246 from
(X²−13²)(X²−11X+13²); a quadratic twist changes the signs of
odd powers simultaneously. Thus the necessary equalities are
S_f=sign^f t_f+13^f k_f.

The exact F13 and F169 character-sum screen in local_p13.py
leaves 17,045 and 1,716 candidates respectively. The F2197 bitset
count in local_p13_s3.cpp, using theta³=2 and the norm
x³+2y³+4z³−6xyz, checks all 1,716 survivors, and
filter_p13_s3.py leaves 233 possible profiles after the third
power. The input and output files and logs are archived. No
fourth-power certificate, Picard-18 arithmetic example or
global target identification is asserted. This distinguishes
the bounded global-negative search from the substantial local
room still available to the inverse problem.

For comparison with the KSTT chart, over a field splitting
two chosen distinct conic-conic nodes A,B blow up those points
and contract the strict transform of AB. The two pencils give
P¹×P¹. A degree-d plane curve of multiplicities m_A,m_B at
these points becomes of bidegree (d−m_A,d−m_B), up to
ordering. Both conics have d=2 and m_A=m_B=1, both lines d=1
and m_A=m_B=0, hence all four become (1,1) curves. On the
regular open with line-pair intersection off AB, the branch data
is the classical four bilinear curve chart; the blowups at A,B
have even branch multiplicity and AB is not itself branch,
so the double covers agree birationally with the transported
squareclass. Conversely one can blow up a chosen pairwise
intersection in the four-curve chart and contract its two
ruling fibers, making the two incident curves lines and the
others conics. This is the geometric setting studied by
KSTT arXiv:math/0003145 (period domain, modular group,
rank-eight hypergeometric differential system, and Hamilton
quaternion Kuga–Satake factors). This classical prior family
provides tools for numerical periods but not by itself a
prescribed arithmetic inverse.

A4 and C3 actions on four points have no invariant pair: the
six pairs have respectively orbit size six, or two orbits of
size three. Thus choosing A,B cannot be done over the required
original field merely from the existence of the quartet. Even
a stable unordered pair over an extension could descend to
a nonsplit quadric. The coordinate change does not evade the
residual descent obstruction.

The cubic-extension summation was independently replayed with
a different irreducible polynomial (t³+4t²+1) at three rows:
S3=−190,−3528,−2852, agreeing exactly with the bitset counts.
Reproduction commands: run local_p13.py (creates the S1/S2
survivor list), compile local_p13_s3.cpp with
`g++ -O3 -march=native -fopenmp`, pipe the survivor list to it
to create local_p13_s3_counts.txt, then run filter_p13_s3.py
and independent_s3.py.
