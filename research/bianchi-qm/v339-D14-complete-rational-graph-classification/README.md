# Complete rational-parameter classification of the D14 graph exceptions

**Theorem.** For the two translated marked points on X14 of v312–313, at any finite nonzero rational parameter x the two shifted projective mod-five systems over K_x(zeta_5) have joint image A5², except exactly at x=±24/5, where the image is the graph of an automorphism of A5. For every eligible field K_x splitting B14 the two shifted systems are genuinely non-twisted-base-change except precisely at those parameters, where they are actual twisted classical base changes by v326. This is a theorem about this explicit family, not a solution of generalized Eichler–Shimura in general.

The individual image A5 is already proved for every such rational x in v322. By Goursat any failure of the joint image is a graph, giving a rational point on one of the two explicit genus-three sign-quotient curves of v324 (with h=1/(x²+4)). The positive sign has exactly one rational point, h=25/676, by v335; it gives x=±24/5 and its characteristic-zero Hecke explanation is v326. It remains only to exclude finite nonzero rational x for the negative sign. We now do so, without claiming a complete list of C_-(Q).

## Negative curve: good reduction at 3 and the rank-two formal plane

Use the exact isomorphism of v331 and the small quartic of v333 in coordinates A=[1:0:0], B=[0:1:0], P=[0:0:1], Q=[1:1:1]. Replace the third coordinate by 3z and divide by 27. The resulting good integral model at 3 is

    F=-8x³z+2x²y²+20x²yz+98x²z²−19xy²z−147xyz²
       −343xz³+y³z+49y²z²+343yz³=0.

The geometric smoothness checks for all three affine charts and an exhaustive F3 enumeration (good3.py) give exactly

    A=[1:0:0], B=[0:1:0], P=[0:0:1], R4=[0:1:1], R5=[1:2:1].

The true rank of Jac(C_-) is exactly two by v338. Take the independent rational classes G1=A−P and G2=B−P of v333. Exact section-space arithmetic over F3 gives 30G1=0 and −14G1+G2=0 and R5−P−20G1=0 in the special Jacobian. Define rational formal classes H1=30G1, H2=−14G1+G2. In the first congruence quotient modulo 9 use the tangent vectors from moving each of A,B,P by 3 in its smooth chart parameter: at A,B,P these lifts are [1:3:0],[3:1:0],[3:3:1]. These form a basis of the three-dimensional Lie space: evaluation of canonical differentials at the three noncollinear coordinate points is invertible. The exact congruence calculations give

    H1=(2,2,0), H2=(2,2,2),  Q−P=(0,0,1).

Thus their leading vectors are independent and span the plane a=b. Because the rational Jacobian has rank two, all rational classes in the formal subgroup have formal logarithms in the Q_3-span of log(H1),log(H2). Their depth-one reductions are independent; they form a primitive lattice in the ambient formal logarithm lattice, so the leading vector of any nonzero rational formal class in any depth lies in this same plane. No assertion about 3-adic saturation or finite index of the two global generators is needed.

In A and B disks the tangent vector is respectively (1,0,0) and (0,1,0), not in this plane. Hence each disk contains at most one rational point: if another point differed from A or B, the first nonzero Abel–Jacobi term would be that disk tangent, since its linear term is a unit in some coordinate. Since A,B themselves are rational, the disks contain exactly those points. The original h of A is 0 and of B is 1/4, neither giving finite nonzero rational x.

The R5 disk also contains no rational point. Lift its center to [1:2:1] modulo 9. Its degree-zero class relative to P, less 20G1, is in the formal subgroup and has direction (0,2,2), while changing its local parameter by 3 gives direction (1,1,1). Under the linear functional omega(v)=v_1−v_2, the first vector is nonzero and the latter vanishes. Thus no lift in this residue disk can be the image of a rational point difference. This is a whole-disk obstruction modulo 9.

### Exact group arithmetic certificate

km.py implements the Khuri–Makdisi addflip method on the smooth genus-three plane quartic over R=F3 or Z/9 as in v333. With D0=2 times a hyperplane, V_n=H^0(nD0) consists of homogeneous forms of degree 2n modulo F. A degree-eight effective divisor D is encoded by W_D=H^0(2D0−D). Point classes are represented as D=A+7P, B+7P, 8P, etc. The dimension-six kernel comes from explicit Cartier jets at P and a simple evaluation at the other rational section; when the other section shares the reduction of P, its degree-eight relative Cartier divisor has local equation w^7(w−delta), giving the modified last jet. The script checks the smooth-chart expansions and all ranks.

For divisors D,E, the product W_D W_E is H^0(4D0−D−E), dimension 14. Taking the preimage under multiplication by V1 gives U=H^0(3D0−D−E), dimension 6. Pick a primitive section u from U, with divisor D+E+F0; then the subspace {s in V2 : s U lies in u V2} is W_F0 for the negative sum class. These facts follow from the degree-8 line bundles being basepoint free and the degree-product surjectivity used in v333 (degrees at least 2g+1). They hold over R: high-degree cohomology is free and commutes with base change; the checked unit pivot minors give bases of the product spaces, and every kernel basis is explicitly multiplied back into its constraints. Divisors arising from primitive selected sections are relative Cartier and all rank checks take place on their special fibers as well. In particular this is genuine arithmetic in the relative Picard functor, not a comparison of heuristic p-adic point labels.

A class is zero exactly when there is a **primitive** section s in V1 satisfying s V1⊂W_D. The code solves this constraint in R by unit pivot elimination; in the possible-zero cases the mod-three kernel has dimension one, so a primitive lift exists precisely when the normalized free-coordinate lift solves the equations. Nonzero vectors killed by 3 are not mistaken for principal relations. The above comparisons (including all mod-nine formal-vector labels) are direct exact group comparisons to sums of the three tangent divisors. No assumption about approximate Coleman periods enters.

## Two remaining disks: a tame local squareclass obstruction

It suffices to exclude the desired rational parameter, not all points, in the disks P and R4. From the branch analysis of v324 and good-reduction proof of v327, the cover to the h-line at h=0 (=ν infinity) is tame with inertia index at most two: before the x→ν=x² quotient the comparison cover at x infinity is unramified. The good-reduction normalization has the disjoint horizontal branch sections as established there. Locally above h=0, a rational residue disk thus has form h=c w^e, with e=1 or 2 and c a unit (or an invertible unit power series) and the local parameter w vanishes at a section above 0. This description holds after étale localization; since the residue point is rational, the local section over h=0 and the unit squareclass descend, equivalently take the smooth formal disk over Z3. The small smooth proper model is the same good-reduction curve by uniqueness of the smooth model of this genus.

We certify two distinct Q3 points over h=162 in each of P and R4. The root centers in h-local-cert.py are checked by exact integer/rational Hensel inequalities v3(F(S0))>2v3(F'(S0)) for the degree-60 graph equation at h=162, giving correction valuations at least 56. Pairwise distances strictly separate the roots. Applying the previously certified degree-56 weighted canonical-map polynomials and exact coordinate change, the lower bound on their changes from the Hensel correction is strictly greater than the minimum coordinate valuation; thus the projective images modulo 3 are rigorously (P,P,R4,R4). These are true Q3 points of the smooth negative graph curve.

Each such disk therefore has e=2: if e=1 the smooth formal disk maps isomorphically to the h disk, so cannot contain two different points with the same h. Since 162=2·3⁴ the unit c in each disk has residue squareclass 2. Every nonzero h in either disk thus has nonsquare squareclass 2 over Q3. But for a rational x with h=1/(x²+4) and h reducing to 0, v3(x)<0 and h is a square in Q3: equivalently ν=(1−4h)/h has the same squareclass as h because 1−4h is a 3-adic square. This contradiction excludes both P and R4 disks for finite rational x. An independent low-precision Hensel certificate over h=−9, graph-negative-local-h.py, gives the same obstruction in R4, and directly checks nonexistence of those lifts at h=3.

The five good-reduction disks are exhaustive. Consequently the negative sign produces **no** nonzero finite rational x at all. Together with v335 and v326 this proves the theorem.

## Replay

The only large inputs are the already frozen v324 graph-equations.json and v331 graph-map-rr-1.json. Put them in an adjacent directory named bianchi-genus-one-qm14, or adjust the single input-directory line of h-local-cert.py. The exact v331/v333 coordinate matrices are built into that script. Replay the small arithmetic:

    python good3.py
    python km.py 3
    python negative-cert.py 9
    python h-local-cert.py

The proof uses v338 exact rank-two certificate and v335 completeness of the positive curve. Neither a full point count on the negative curve nor a global first-priority claim is made.
