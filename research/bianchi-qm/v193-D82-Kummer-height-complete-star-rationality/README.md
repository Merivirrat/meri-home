# v193 — D=82 completed by an effective Kummer height certificate

**Result.** With v187 and v192, all 24 specified hyperelliptic level-one full marked Shimura curves now have the following property: every non-CM point over any imaginary quadratic field has rational full Atkin–Lehner (star) quotient parameter. No height cutoff. This is a theorem about the indicated marked moduli, not yet a theorem about every unmarked QM isogeny class and not a direct Bianchi automorphic nonexistence theorem. The separate question of worldwide priority needs a full audit.

## D=82 quotient

In [Guo–Yang, Equations of hyperelliptic Shimura curves, Appendix A Table 3](https://arxiv.org/pdf/1510.06193), the model is
```
y²=4s⁴+4s³+s²−2s+1
x²=−19s²+18s−11.
```
The full star quotient is the s-line. The quotient by the involution simultaneously changing both signs is the genus-two C defined by w²=F(s), where F is the product of the two right hand sides. We show J_C(Q)=C2 exactly.

The Jacquet–Langlands quotient of the new weight-two space at level 82 is the dimension-two simple factor (the distinct elliptic factor has a3=−2). Exact Euler factors at 3,5 are X⁴+4X²+9 and X⁴+2X²+25, respectively, agreeing with the degree-two Hecke factor. The nonzero central modular-symbol vector on the simple dimension-two modular factor yields analytic rank zero in both conjugate embeddings; Kolyvagin–Logachev gives algebraic rank zero. The group orders 14,28,126 at good primes 3,5,11 bound rational torsion by 14, and the quadratic branch factor gives nonzero rational 2-torsion. The only remaining issue is 7-torsion.

## A certified global height bound (not a heuristic cutoff)

Apply the classical Kummer embedding from [J. S. Müller, Explicit Kummer surface theory for arbitrary characteristic, sections 2 and 4](https://arxiv.org/abs/0910.2589). For a generic divisor with support (a,y_a),(b,y_b) use affine coordinates (1,s0,p,z), with s0=a+b, p=ab, z=(F0−2y_a y_b)/(s0²−4p), where F0 is the standard polarization polynomial of the sextic. The defining quartic K is obtained by eliminating y_a*y_b via its squared norm, and multiplication by 2 is given globally by quartic homogeneous polynomials delta_j, unique up to projective scale and multiples of K.

Instead of importing large formula tables, dup82.gp constructs the delta_j by exact interpolation over rational a,b in [-7,7] and quadratic extensions. The two-point Hermite cubic approximates the two chosen square roots and their derivatives to order two. Its residual quadratic intersection gives the doubled divisor (with the sign immaterial on Kummer). After omitting the monomial s0²z² using K, the homogeneous interpolation matrix has 624 rows, 136 columns and kernel dimension one. Therefore the already-proved existence of four degree-four duplication polynomials makes this an exact recovery, not an approximation. All calculations are over Q. Homogenize with coordinate X0 to degree four.

The script next finds four exact homogeneous degree-eight identities
```
d0 X_i^8 = sum_j A_ij(X) delta_j(X) + B_i(X) K(X)
```
where A_ij and B_i are integral degree-four forms. The 165 x 175 linear system is solved over Q and all four identities are verified; d0=236700218506281658718737987114503283704862867456. For each i the sum of the absolute coefficients of the four A_ij is at most
```
B = 561441573144454135976972640060188402946057262644620593455104 < 10^60.
```
Let X be a primitive integral Kummer coordinate vector and H=max|X_i|. The identities imply gcd_j delta_j(X) divides d0 because gcd_i X_i^8=1, and choosing a maximal coordinate gives d0 H^8 <= B H^4 max_j |delta_j(X)|. After gcd normalization, H(2P)>=H(P)^4/B. For torsion P the sequence of doubling iterates is finite, hence H(P)<=B^(1/3)<10^20. This bound works for all points, including all projective charts. It uses no rank conjecture, effective Mordell conjecture or unverified height estimate.

## Unique local lift and rational impossibility

The independently enumerated finite Jacobian at 11 has 125 nonidentity reduced Mumford classes, precisely six of which are killed by 7. Thus its 7-primary subgroup is cyclic. If rational 7-torsion exists, by multiplying a nonzero rational point we may assume it reduces to the specific nonzero class represented in the original even sextic chart by u=X²−2, v=6X+4. This divisor has distinct finite support and 2v is invertible modulo u in characteristic 11; it is outside the canonical hyperelliptic fiber. Its Kummer residue is (1:0:9:10). The corresponding odd-chart Mumford data are (X²+3,3X+4), confirmed by the enumeration.

Any rational lift of this 7-torsion class must satisfy delta composed three times equals the original point in projective Kummer coordinates, since 8P=P. The script lift82.py independently solves the homogeneous [8] fixed-point equations together with K=0 over Z/11^80; no intermediate affine denominators are needed. In the affine chart X0=1 the equations are K=0 and delta^3_i−s_i delta^3_0=0, i=1,2,3, where delta^3 denotes the third *composition* of duplication. The three equations indexed 0,1,2 have Jacobian determinant 5 modulo 11 at our residue, so Hensel uniqueness applies to every actual rational torsion lift. The fourth equation is also checked at final precision. This is independent of the native audit's direct Mumford jet vanishing formulation, whose Jacobian determinant was 2 modulo 11 and which independently produced the same residue.

In particular a=-s0 mod 11^80 is
165729076154440997126739864478864921736847774688651382539265100876551613802959797542.
The reduced fraction r/t congruent to this residue in the replay is
```
r=153590426686111450900279445305544416319711
t=242987537716730815077877983471924938009797.
```
We do not assume this large fraction is the true local value. Rather, if a=u/v were rational with |u|,v<=10^20, then ut−vr is divisible by 11^80 and has absolute value at most 10^20(|r|+t)<11^80 (checked exactly). It must be zero, contradicting the coprime large denominator t. But an actual rational torsion point would give such a small fraction as the ratio −X1/X0 by the global homogeneous bound. Therefore no rational 7-torsion exists, proving J_C(Q)=C2.

## All quadratic points and scope

There are two classes in Pic²(C)(Q). The canonical fiber class contains the hyperelliptic pencil, hence a trace divisor in this class has rational s. The other class is represented by the quadratic branch pair −19s²+18s−11=0,w=0 and has a unique effective degree-two divisor by Riemann–Roch. For a quadratic point of X lying above this latter pair we have x=0, fixed by the nontrivial Atkin–Lehner sign change of x alone (the product w2 w41); hence CM. Points projecting to infinity already have rational s. This proves the claimed property of X82 and completes the 24/24 marked hyperelliptic level-one list.

## Reproduction

Run gp -fq -s 400000000 dup82.gp > dup82.log, gp -fq d82.gp and python cantor82.py, then python lift82.py in this directory (Python with SymPy). The generated logs are included. GP arithmetic and the alternate Kummer Hensel solver were independently replayed; exact rational inequalities replace any heuristic reconstruction. This is internal independent verification, not peer review. 
