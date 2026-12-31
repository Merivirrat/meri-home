# The positive D14 graph quotient has exactly one rational point

**Theorem.** Let C be the positive genus-three sign quotient of the degree-60 D14 comparison, in the orientation of graph-equations.json. Then C(Q) consists of the point (h,S)=(25/676,8660/13). Hence the only positive graph exceptions with finite nonzero rational parameter x are x=±24/5. The negative quotient is not covered by this conclusion.

## 1. A single unramified double cover captures all rational points

Use the certified Q-isomorphism of GRAPH-RATIONAL-MODELS.md, followed by the Q-linear transformation in graph-positive-small.py. The rational point above becomes P=(0:0:1). The resulting small plane quartic G is

    (7x²+y²)² + z(−98x³−49x²y−28xy²+3y³)
      + z²(−49x²+49xy−14y²) + 49xz³ = 0.

Put
    A=−41x²−14xy+xz−13y²+24yz+16z²,
    B=35x²+18xy−7xz+7y²−12yz,
    C₀=−49x²−14xy+49xz−5y².

The identity B²−AC₀=−16G is exact (the letter C₀ denotes a quadratic form, not the curve). The three quadrics have no common geometric zero on the quartic in characteristic zero or three, since a common zero would be singular. For each squareclass d, the cover Y_d in P⁴ is given by (A,B,C₀)=d(u²,uv,v²). On the A≠0 or C₀≠0 charts this is an étale double cover, with involution i:(u,v)↦(−u,−v). It is geometrically connected: a geometric section splitting the cover would square a linear section of O_C(1) to A, impossible since A has rank three (also at 3). Thus Y_d has genus 5, and O_Y(1) is canonical by complete-intersection adjunction.

For a primitive integer representative of a rational point of C, A and C₀, when nonzero, give the same squareclass d. At a prime p not dividing the largest Smith invariant 2458624 of the degree-four multiplication matrix ⟨A,B,C₀⟩·Q[x,y,z]₂, at least one quadratic value is a unit: over Z_p their degree-four multiples span all quartics, including x⁴,y⁴,z⁴. The only possible support is {2,7}. Good reduction at 3 is checked on all three projective affine charts by a homogeneous Jacobian test; C(F₃)={(0:0:1)}, where A=16 is a unit square. This leaves d=−14,−2,1,7. For each of d=−14,−2,7, exhaust primitive projective charts over Z/7^k (first unit normalized to 1) to impose G=0 and A,C₀∈d·squares. The numbers of surviving residues at successive depths 1,…,5 are respectively (1,28,49,784,0), (1,7,196,1078,0), (1,28,49,784,0). The square test used for an entry of valuation less than k is only its parity and its reduced-unit Legendre symbol, both necessary. No possible lifts were dropped. Therefore every rational point lifts to Y=Y₁, on which W±=(0:0:1:±4:0) are rational. The same smooth good-reduction charts give Y(F₃)={W+,W−} (meaning their reductions).

## 2. The Prym has rank exactly one

By [Bruin, The arithmetic of Prym varieties in genus 3, Theorem 1.1](https://arxiv.org/abs/math/0408069), the polarized Prym J=Prym(Y/C) is the Jacobian of y²=−det(M_A+2t M_B+t² M_C₀), symmetric matrices for the indicated ternary forms. Multiplying y by 2 gives

    f(t)=−12005t⁶+24010t⁵−29155t⁴+93100t³−191835t²+160874t−54269.

The discriminant primes are 2,5,7. The sextic root field T may be written with monic generator y⁶−2y⁵+20y⁴−20y³+105y²−42y+154; PARI verifies the actual root θ of f in that field. The class group is certified to be C₆; its S-class group at S={2,5,7} is trivial. A basis for the 2-S-unit classes of T consists of the torsion unit −1, two fundamental units, and six S-units. Of 512 products, exactly 64 have square norm. For the even-degree fake map use T*/(T*² Q*). At an odd good prime the valuation vector of a fake Selmer class agrees with that of a rational scalar modulo 2, by [Stoll, Implementing 2-descent, Prop. 5.10](https://doi.org/10.4064/aa98-3-4). Multiplication by the finitely many required rational primes removes all valuations outside S. Since the S-class group is trivial, the nine unit products suffice; the rational classes of −1,2,5,7 must ultimately be quotiented out.

At 2 the sextic factors into one quadratic and one quartic extension. Their respective quadratic subfields, testing all seven quadratic squareclasses of Q₂, are Q₂(√−1) and Q₂(√−5), with no common quadratic. Thus condition (‡) of Stoll §5 fails. Rational J[2] locally has dimension one: in the even-subsets quotient on six letters both local orbits are even, and an even subset can never be sent to its complement (that would require cardinality three). J(Q₂)/2 has dimension 1+2=3. Over a local field the period divides g−1 ([Bruin–Poonen–Stoll, Explicit descent, §3](https://klein.mit.edu/~poonen/papers/descent.pdf)), so there is a *rational divisor class* of degree one for this genus-two curve. This statement does not presume a local rational point or actual degree-one divisor. Stoll Lemma 5.1 then gives kernel of dimension one on J(Q₂)/2, hence dyadic fake image dimension exactly two.

Take a quadratic point with t=(−5+4√−1)/5, and another with t=(−5+2√5)/3. For each, f(t) is tested to be a square in the indicated quadratic extension of Q₂. The trace divisor minus the degree-two infinity fiber therefore gives in the fake map the class Norm(t−θ) modulo scalars and squares (the degree-two fiber contributes the trivial class in this quotient). The two such classes are independent: no nonempty product is a square times a common Q₂ scalar, checking all eight local scalar classes at both primes. By the proved dimension they give the entire local image. Exactly 16 of the 64 global norm-square products land in this span. Every one of those 16 is explicitly matched to one of the rational classes generated by −1,2,5,7 via a square-root test in T. Thus the global fake 2-Selmer group is zero; imposing further local conditions cannot enlarge it. Stoll Prop. 5.5 yields true 2-Selmer dimension at most one (indeed one, since the primitive transitive sextic permits neither an odd factor nor a stable partition into two triples). J(Q) has no nontrivial torsion: at good primes 11,13,17,19 the orders are respectively 168,132,207,296; use prime-to-residue-character injection at the other primes as well.

The degree-zero class H=W+−W− in Jac(Y) has 2H=(1−i)H in J(Q), interpreting J as the identity component of the norm kernel. This class is nonzero: 2W+∼2W− would give a hyperelliptic map on Y. Its hyperelliptic involution commutes with i and is distinct from i, so would descend to a hyperelliptic involution on C, which is a smooth plane quartic. Consequently J(Q) has rank exactly one. Alternatively the nonzero first-order class in the next section proves this lower bound.

## 3. A transverse mod-nine direction

The formal degree-zero subgroup of Jac(Y) consists of classes reducing to zero at 3. Set m=10, so mH is a rational Prym point. It reduces to zero, but is nonzero to first order mod 9, and is not along the tangent to (1−i) of the W+ disk. Here is the full finite certificate and its interpretation.

Use affine chart z=1, parameter w=y near W±. Since ∂G/∂x(P)=49 is a unit and A(P)=16, the sections x(w),u(w)=±sqrt(A),v(w)=B/u(w) exist over Z₃. The sign changes both u,v and leaves x,y fixed. For δ=0,3,6 in R=Z/9, let E₊=9W₊+W₊(δ), E₋=9W₋+W₋(δ), where the moved sections have y=δ. Each is a relative effective Cartier divisor of degree 10; in its respective formal disk its ideal is generated by w⁹(w−δ), including when δ=0. The class E₊−E₋ is
    mH + (1−i)[W₊(δ)−W₊].
All three are trivial modulo 3 and all three are nontrivial modulo 9.

**How the last assertion is checked.** Write V=H⁰(Y,O(3)) of dimension 20. Modulo 3 and modulo 9 the complete intersection's cubics are spanned by pure x,y,z cubics and u,v times pure quadrics: use u²=A,uv=B,v²=C₀. Choose mod-three independent monomials to obtain an R-basis by Nakayama; the code verifies rank 20, as also follows from degree 24 and genus 5. Products in O(6) have degree 48, so 49 Taylor coefficients at W+ determine a section in the special fiber. They also determine a section over R, by successive reduction; the high-degree section spaces are locally free and commute with base change (negative dual degree). The algorithm uses precisely these 49 coefficients.

Let A₊,B₋ be the subspaces of V vanishing on E₊,E₋. These are kernels of ten explicit jet conditions; the last is coeff(w⁹)+δ coeff(w¹⁰)=0, all earlier coefficients zero. Surjectivity in the special fiber (also checked by rank) gives free kernels commuting with reduction. Fix b∈B₋ whose value at W+ mod 3 is nonzero; this choice is crucial. Then div(b)=E₋+R_b with the residual divisor *disjoint* from E₊. On the special fiber E₊−E₋ is principal exactly when there exists a nonzero a∈A₊ satisfying aB₋⊂bV: O(3)(−E₋) has degree 14, hence is basepoint free, and this condition forces div(a)≥R_b as well as E₊. Equality follows from the degree. Over Z/9 we only require necessity: a principal difference would provide such an a with nonzero reduction, by multiplying b by the indicated relative rational-function trivialization. Thus to rule out principality it suffices to rule out lifting that special-fiber line.

For each δ, form this linear system M a=0 with products computed as power series, projecting modulo bV by a unit pivot minor. Its reduction modulo 3 has one-dimensional kernel. Fix its generator a₀; a lift nonzero modulo 3 exists iff M₀ a₁=−M a₀/3 mod 3 is consistent (rescale a possible lift first). In all three cases the augmented rank is larger, so no lift. This proves the three assertions above. The script does not conflate absence of a primitive lift with absence of a vector killed by 3.

**Why this proves completeness without p-saturation.** The Abel–Prym differential on the W+ disk is nonzero in the special fiber: the anti-invariant canonical coordinates are u,v, and u(W+)≠0; pullback under 1−i multiplies anti-differentials by 2, a unit. The determination of signs of the canonical coordinates is intrinsic since the invariant subspace has dimension g(C)=3, and x,y,z span the space pulled back from the plane canonical model. Thus the three displacements for δ=0,3,6 fill one line of the first congruence quotient. Non-principality of all three E₊−E₋ says that the nonzero leading class of mH is transverse to that line.

Now the rational Prym points in the formal kernel form a subgroup of the torsion-free group of rank one. For any generator R₀ of that subgroup, the leading direction of every nonzero multiple in any successive 3-adic congruence quotient is the same. This follows from the formal logarithm on the first congruence subgroup at an odd unramified prime (or [3] raises depth by one and preserves leading direction). Because mH is nonzero already in the first quotient, R₀ has depth one; one need not know the index of mH over the integers or claim that it is a generator. Hence any rational W different from W+ in its disk would give (1−i)[W−W+] whose first nonzero term is the disk tangent, contrary to transversality. Explicitly the local parameter w has positive valuation e; the integral formal Abel map has nonzero linear coefficient, so the difference class has depth exactly e with that leading direction. The negative disk follows by i. Since these are the only two reduction disks, Y(Q)={W+,W−}. Their common projection is the unique point of C(Q).

## Independent replay

From the common workspace root:

    python bianchi-genus-one-qm14/graph-prym-positive-local.py
    tools-pari/installed/usr/bin/gp -fq -s 500M bianchi-genus-one-qm14/graph-prym-positive-rank.gp
    python bianchi-genus-one-qm14/graph-prym-chab.py 10

The three small certificates are independent of CRT recovery caches. To redo the discovery of the Prym net, run graph-prym-net.py 0; to connect this small quartic to the original 60-sheeted graph, use graph-map-verify.py 0 and graph-positive-small.py. No actual solution of the full negative graph problem, generalized Eichler–Shimura, or global priority is asserted.
