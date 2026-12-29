# v93 — Excluding the entire v91 parameter line over F for the genuine D19 target

29 December 2026. Ordinary Dot calculation and proof, **no additional GPT-6.3 Work turns**. This is a material negative result about the explicitly parametrized line of v91. For a regular or degenerate residue of its parameter at 13, the local tensor of v36 is impossible. It does not exclude the original two-dimensional double-pentagon family, models defined over larger fields, arbitrary K3 models or the known QM genus-two realization.

## 1. Statement and setting

Use v36's actual full-QM6 system rho over K=Q(sqrt(-19)), v91's Galois degree-six field F=K(theta) with theta³-theta²-57theta+551=0 (the diagonal fixed field), and E=FR where R is the rational cyclic cubic conductor43, alpha³+alpha²-14alpha+8=0. For q in P¹(F) let X_q be the nondegenerate member, when defined, of the norm-form parameter curve (1)-(2) of v91. Assume its geometric rank is 18, as required for rank-four tensor occurrence.

**Theorem.** No such q in P¹(F) gives X_q whose normalized rank-four transcendental representation potentially realizes (rho tensor rho^c) chi_cyc^{-1}. Even a comparison after a finite extension is excluded.

This is an exact local obstruction at the inert prime p=13, treating **all** residues of q in P¹(F_169), not just nice rational residues and not just the examples. For a regular reduction, finite exact counts rule out the necessary trace. The only two singular residual parameters are treated by stable degeneration to a product-Kummer of CM j=0 elliptic curves, incompatible with the target's ordinary Frobenius field. For q=∞ the parameterization has a regular limit, and its reduction is counted explicitly.

## 2. Target local invariant

For the actual genus-two v36 model y²=2F(x) (the seven coefficients in v36), ordinary square-character point enumeration over F_{13²}=F_13[w]/(w²+19) gives

    #C(F_169)=148,   trace on H¹=22,   a_v=11.

We independently replayed this using the norm character on the quadratic field. The polynomial and discriminant in v36 certify good reduction there. The two identical rank-two constituents of its Jacobian give trace11 and determinant169. This is ordinary (13 does not divide 11). Its eigenvalues alpha_v,beta_v satisfy X²−11X+169 with discriminant −555, so their Frobenius field is Q(sqrt(-555)); one root is a 13-adic unit and the other has positive valuation.

The prime 13 is inert in K, hence rho and its K-conjugate have the same Frobenius polynomial there. At each place of F over this prime (F/K splits there, since theta mod13 has one simple linear factor and an irreducible quadratic, and K local residue field already contains the quadratic), the expected weight-two tensor eigenvalues are

    alpha_v², 169, 169, beta_v²,

and its trace is 121. If the K3 tensor is potentially isomorphic over F, it is a quadratic scalar twist on G_F by the strongly irreducible tensor and invariant pairing argument of v89. At a regular place both compatible representations are unramified, so the necessary K3 trace is ±121. At bad reduction we can still compare after a finite local extension by the assumed potential isomorphism, without needing any sign.

## 3. Exhaustive regular-residue test over F169

The local E/F residue field is the degree-three extension of F169: alpha³+alpha²-14alpha+8 is irreducible mod13 and remains so over its quadratic field. Work in the cubic field by representing alpha and its conjugate beta=(-10+alpha+alpha²)/2; sigma is substitution alpha→beta, giving its order-three action, independently of which orientation represents the Frobenius (note that the residual permutation group is cyclic). For each q in F169 and infinity execute the exact v91 formulas in this field: trace-zero conic, xi, A,C, six lines, normalized parameters, signed tangencies and splitting characters. Check every one of twenty determinants.

There are 168 regular residues: 167 affine q and q=∞ with v=−v0 (the limit of the rational formula at infinity). Exactly two affine q values, 2 and −2, are singular in the formula (since 1+3q²=0). The other calculations do not encounter zero denominator, a triple-line incidence or degenerate conic in characteristic13; both conic square classes are nonzero and the signed identity holds.

Point counting on each regular residue can be done directly on the norm form in F169-rational homogeneous coordinates U,V,W. For each P² point, the quadratic character is that of N(X)N(M). As the six lines are in two orbits of length three, not one of the fifteen nodes is rational (the permutation on unordered pairs has all orbits of length3). Hence the number of rational points on the resolution is 1+qfield+qfield²+S where qfield=169 and S is the sum of those characters. The basic geometric rank16 algebraic classes have trace qfield (only H is fixed). The two extra difference axes are not swapped by this order-three permutation (the discriminant classes are individually fixed); their signs are given by the two **actual** normalized splitting scalars delta a0(a0+1), delta A0(A0+1). We compute these in the cubic splitting field and descend the quadratic characters by the norm. This is valid because Frobenius cubed has the same value on a quadratic character as Frobenius itself. The rank-four trace is consequently S−qfield(c1+c2). The same formula with cancellation of fixed nodes works in split cases too, but we do not assume split nodes for this test.

Two independent implementations completely agree: small.cpp expands the norm as a homogeneous polynomial by multiplying the three conjugate linear forms; small_direct.cpp directly evaluates M in the cubic algebra for each projective point then evaluates its norm via the integer cubic formula (checked against the first implementation's N(X) at every retained point):

    N(a+b alpha+c alpha²)
    =a³−a²b+29a²c−14ab²+38abc+180ac²−8b³+8b²c+112bc²+64c³.

The identical trace histograms (including q infinity with S=627, trace289) are:

    trace : multiplicity
    -315:12 -177:12 -127:12 -105:12 -33:12 3:12 9:6 17:6
     45:12  125:12  231:12  255:12 289:18 363:12 441:6.

They sum to 168. Neither +121 nor −121 occurs. Hence all regular residues are excluded, independently of whether their mod-2 data match.

## 4. Treat the two degenerate residues by stable reduction

When q reduces to ±2 modulo the place over13, the denominator 1+3q² vanishes but the trace-zero conic numerator does not: v0 and sigma v0−sigma² v0 are orthogonal for the trace bilinear form with squared norms 6 and 18, nonzero modulo13; their coefficients 1−3q²=2 and 2q=±4 in the residue field are nonzero. As the residue is in the cubic FIELD, all the conjugates have poles of the same order. Thus n=N(v) has a pole and z=18/n tends to zero. We now use an explicit stable replacement, not the failing norm chart.

After extending the local field to split R and, if necessary, a finite scalar twist, write the three trace-zero roots as

    v_i=ζ^i u+ζ^{-i}u^{-1}, i=0,1,2,    ζ³=1, ζ≠1,

with u tending to zero (choose the reciprocal and reverse orientation if needed). This follows by Fourier transforming the trace-zero triple: u and u^{-1} are (v0+ζ^{-1}v1+ζ^{-2}v2)/3 and (v0+ζv1+ζ²v2)/3, with product1 by sum v_i²=6 (here v0 denotes the first component of the varying triple). Since some v_i has a pole, one of u,u^{-1} has positive valuation. All expansions below have denominators prime to 13.

Then z=18u³/(1+u⁶), and the v91 coefficients satisfy

    A_i=((3−v_i)/v_i)²,
    x_i=1−9ζ^{-i}u²+O(u⁴),
    C_i=x_i/A_{i+1},
    N(A)=(z−1)²=1+O(u³).

Use the two triples of lines in X,Y,Z and the matrix (last rows ordered 4,5,6)

    [A0,1,C0; 1,C2,A2; C1,A1,1].

Normalize its first row and first column to 1 by unit diagonal row and column scalings: the exact matrix becomes

    [1,1,1;
     1,x2,N(A)/x0;
     1,N(A)/x1,N(A)/(x0 x1)].

This calculation is independent of choices of finite extension. The second-row corrections through order2 are (0,−9ζ u²,+9u²); the third-row corrections are (0,+9ζ²u²,−9ζ u²). Put X+Y+Z=u² W, so Z=u²W−X−Y. Divide the last three line equations by u². The first three have nonzero limits X,Y,−X−Y. The last three limits are

    W,   W−9X+9ζ²Y,   W+9ζX−9Y.

The limiting six distinct lines form two distinct ordinary triple points: [0:0:1] and [ζ²:1:0]. No line in one pencil contains the other center. The line joining them is J=X−ζ²Y=0, not a branch line. There is no fourfold point or repeated line; all branch singularities are ordinary double or ordinary triple points, hence the double plane has only ADE singularities. The transformations change the branch scalar by units and u^6 (square), so a finite quadratic extension can handle any scalar twist; the geometric stable model is the resolved limiting double cover. Over mixed characteristic 13 with only these double/triple branch singularities, the flat double cover has rational double points in both fibers. Artin's simultaneous-resolution theorem (M. Artin, *Algebraic construction of Brieskorn's resolutions*, J. Algebra 29 (1974), 330–348, Theorem 2, [DOI](https://doi.org/10.1016/0021-8693(74)90102-1)) gives a simultaneous minimal resolution after finite base change in the category of algebraic spaces. The double and triple branch points are respectively A1 and D4; the residue characteristic 13 is good for these types. Smooth proper base change applies to the resolved algebraic space, and no scheme model is required. Thus after finite local extension there is good reduction to this geometric resolved double plane.

On J=1, the two triples are separately polynomials in t=Y/J and s=W/J:

    first roots: 0, −ζ, ζ²;
    second roots: 0, 9, −9ζ.

The double cover is birational to z²=f1(t)f2(s). This is the Kummer quotient of the product of the elliptic curves y²=f1(t), y²=f2(s) by simultaneous inversion. Each has fourth branch point at infinity and cross ratio −ζ (rescale the nonzero finite roots); hence j=256(1−lambda+lambda²)^3/[lambda²(1−lambda)²]=0, as 1+ζ+ζ²=0. All these statements hold in characteristic13 (ζ distinct from 1, 9 nonzero).

The j=0 elliptic curve over F13 is ordinary: y²=x³+1 has 12 points and trace2, Frobenius field Q(sqrt(-3)). After a finite residue extension both j=0 factors become isomorphic to this standard curve. The H² of the Kummer product then has exactly one 13-adic UNIT eigenvalue, the square of an ordinary elliptic Frobenius root after the common residue-power extension, and that eigenvalue lies in Q(sqrt(-3)). All other eigenvalues have positive valuation, including those from the resolution. In contrast, the target's unique unit root is alpha_v², with alpha_v in Q(sqrt(-555)). Under any further finite residue extension these unique unit roots are replaced by their powers. No equality is possible: powers alpha_v^{2m}, m>0, are nonrational since their conjugates beta_v^{2m} have positive 13-adic valuation while they are units; the two distinct quadratic fields intersect in Q. This excludes a potential tensor comparison on any subspace of the limiting K3's H² even after further extension.

Thus q reducing to either singular value ±2 is excluded as well. Together with §3 (including infinity), this proves the theorem. It is a local obstruction for every q in F; a q in a larger field can have additional residue values not included in the regular enumeration, so the quantitative scope must not be enlarged.

## 5. Supplemental full F59² sieve

Before finding the stronger 13 obstruction, we completed the efficient Hasse/trace search for all F59² residues using the v91 type parameterization. This can also be reused in other families. The target at the inert 59 has trace a_v=16 and tensor trace 256 as in v91. In R the prime59 is split, so all six lines are defined in the residue coordinates X,Y,Z. For the branch product f=XYZ M1 M2 M3, the character sum in F_{p²}, p=59, satisfies

    S_{p²} mod p = H^p H,   H = coeff of X^29 Y^29 Z^29 in (M1 M2 M3)^29.

Indeed summing f^{(p²−1)/2} on the affine chart kills all coefficients except that of X^{p²−1}Y^{p²−1} (the higher multiples cannot fit into the degree with the Z factor). The infinity chart is a branch line. In f^29, all three exponents lie between 29 and 116, so to have i+p j=p²−1 the only possible exponent i congruent to p−1 is 58 itself. Then the coefficient in f^29 (f^29)^p is the indicated norm. This directly establishes the congruence by finite-field polynomial summation, without needing a Hasse–Witt theorem. Algebraic corrections are multiples of p and disappear, so H^p H must be ±256 mod59, i.e. 20 or 39. C++ table enumeration of the 465 monomials of degree29 and 108345 admissible pairs of triples yields:

    3481 affine residues; 3420 regular, 61 outside regular chart;
    144 regular residues pass the necessary congruence.

The independent rational q=2,3,7 checks yield norms21,22,12 as predicted from v91. On these 144 residues, we counted exact F59² points; cyclic reorderings and Frobenius conjugation give equal counts, reducing the work to 24 certified orbits of size6. Four orbits (24 residues) pass the **trace** condition, all trace −256. This alone is not a full Euler comparison or a solution, and §3–4 excludes all of them when considered in the same globally parametrized q/F curve. The 59 filters can still be reused for a more general two-parameter family or larger extensions. The raw survivors and grouped exact counts are supplied as CSV and source; field encoding a+b*sqrt(40) maps to a+59b.

## 6. Research implications

The successful one-parameter algebraic solution of the norm–trace equations in v91 is therefore too restrictive for the specified target over the minimal cubic descent field F. This is stronger than excluding a handful of controls or counting only rational reductions. It rules out a whole F-rational parameter line, but a two-dimensional family of norm–trace solutions may still contain the target, and the geometric finite period inversion of v92 still has independent interest. Next: change the geometry of the trace-norm constraint to a genuine two-parameter family, or permit larger fields and actual two-variable period matching. Do not continue a bounded q∈F height search on v91 for v36.

Sources: [v36](../v36-genuine-D19-QM6-inverse/) for exact local geometric compatible system and residual field, [v88](../v88-double-pentagon-QM6-K3/) and [v89](../v89-QM6-level2-descent/) for conic classes and potential comparison, [v90](../v90-norm-form-QM6-descent/), [v91](../v91-norm-trace-parameter-family/), [v92](../v92-half-spin-finite-period-inversion/). For the Kummer birational construction, the explicit two-pencils equation above directly proves the needed special case, not an assumed inverse of a period map. We use the classical simultaneous-resolution theorem for ADE surface singularities in good characteristic. No 6.3 Work quota was used in this batch. No global novelty or peer-review claim.

## Reproduction

From this directory, using a C++17 compiler, run:

```sh
g++ -O3 -std=c++17 small.cpp -o small
./small 13 > checked13.csv 2> checked13.log
g++ -O3 -std=c++17 small_direct.cpp -o small-direct
./small-direct 13 > checked13-direct.csv 2> checked13-direct.log
diff checked13.log checked13-direct.log
diff small13.log checked13.log
g++ -O3 -std=c++17 hasse.cpp -o hasse
./hasse > survivors.csv 2> hasse.log
g++ -O3 -std=c++17 exact.cpp -o exact
./exact > exact.csv 2> exact.log
```
