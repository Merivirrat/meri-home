# One explicit Brauer class for the D228 reverse twist

Let K=Q(a), a²=−57, and let X/K be the everywhere locally soluble, smooth
level-nine reverse twist of v277. We prove that a **single** class of
Br(X)[2] obstructs K-rational points. Its evaluation on X(K_v) is 1/2 at
the unique place dividing 2, and zero everywhere else. This strengthens the
four explicit classes in v284, whose four-class optimality was only for a
different two-place test. One class is globally minimal since X has adelic
points. The same geometric statement transfers to the four v277 sister
labels. This is not a general claim about all twists of X(9), a new QM
realization, or the generalized Eichler–Shimura conjecture.

## The actual symbol

Use the same octic field T=Q(z,i) containing K, z⁴−3z²−12=0, the quotient
P′:X_T→E′ with E′:y²=x³+n², n=−10z³−24z²−26z−56, and L=T(ξ), ξ³=−n²,
as in v277 and v284. In the PARI/GP integral basis of the following field:

    L = Q[y]/(y²⁴−16y²¹+128y¹⁸−592y¹⁵+1828y¹²−3872y⁹+3200y⁶+2560y³+1024),

take β with coordinates

    210,140,276,-60,-92,51,33,56,1,47,-46,-60,
    11,23,86,140,-16,-35,106,-131,33,160,0,8.

The verifier constructs the embeddings of T and ξ, checks that N_(L/T)β
is square and factors the complete ideal (β): one prime over 2 to power 12
and four primes of residue degree 4 over 5 to power 1. Our class is

    B = Cor_(L(X)/K(X)) (β, x(P′)−ξ).

On E′_L the second entry has divisor 2(ξ,0)−2(O), so the quaternion is
unramified and extends to the elliptic curve; pullback and corestriction
extend it to X. Its normalized evaluation is the elliptic Kummer pairing:
at O the square leading coefficient gives invariant zero. At good odd
places outside the support both local cohomology classes are unramified,
so the cup is zero; K has no real places. At the only T-place above 3
the local 2-Kummer space is zero. At the inert 5, the 12 projective
residue points have Kummer masks 1773,2995,3422; the valuation mask
for β is 30, orthogonal to each. Each cubic-field prime is counted
once, not once per conjugate coordinate. This uses the verified local
table from sepdata.gp; a second all-projective-points verification is
available in the v279 audit-pure2.gp. No test at 29 is needed by this
single class (the inherited input scripts happen also to print that row).

## Computation at 2

Write v for the unique dyadic K-place, and π=1+a for a uniformizer.
The three factors T_i of T⊗K_v are K_v,K_v, and its unramified quadratic
extension. All use v_i(π)=1. The local 2-Kummer spaces of E′ in these
factors have dimensions 2,2,4. Exact local x-witnesses, all nonempty
products of their Kummer images, and explicit Hilbert symbols give the
rows for β, in the bases reproduced by single-verify.gp:

    T_1: (0,1)       T_2: (1,0)       T_3: (0,0,0,0).

Thus only two rational branch components contribute. If their four
basis bits are packed low-to-high, B evaluates by the parity of the
intersection with binary mask 6. These computations check the full local
spaces, not merely images of some global rational points. To shorten
large-number Hilbert computations, each input is divided by an even
power of a uniformizer, and is then replaced by a small congruent
representative. Its relative error has valuation strictly greater than
2v_i(2), so the quotient is provably a square.

We cover both charts of P¹(K_v): (u:v₀)=(k:1) with k integral, or
(1:k) with k∈πO, including k=0 (infinity). The symbol v₀ here is a
homogeneous coordinate, not a place. The four geometric branch coordinates
are s_j. For a point above (u:v₀), its coordinates satisfy
Z_j³=λD_j(u−v₀s_j) for a common λ∈K_v*. In a disk k=c mod π^h, every
nonzero linear factor whose center valuation is below its perturbation
bound has constant valuation and leading residue. Across those stable
factors the valuations of D_j(u−v₀s_j) must be equal modulo 3.
In the residue-degree-two factor, its leading unit (using the common π)
must have residue 1: cubes in F₄* and scalars from F₂* both equal 1.
Violation excludes the whole disk, including any potential cusp in another,
unresolved factor. We do not impose a unit condition on an unresolved
zero factor.

For the two T_i=K_v components, let d=u−v₀s′ with the second marked branch
s′ used by v277, and let g be the homogeneous quotient cubic from that
construction. It satisfies W³=g and d|g. Writing c_x,c_s,C for the
certified nonzero constants of the local quotient map,

    X₀=c_x W/d,       x(P′)=(X₀−C/X₀²)/c_s²,

where c_x=4AA/scale0², C=4ν²/27 and c_s=CSm in the code. Over K_v any
cube root is unique: no nontrivial cube roots of unity are present.
At a chart center c, the error valuation of a polynomial P(k) is at least

    e_P=min_{j≥1} [v_i(coeff_j P(c+h′))+j·h],

where h′ is a formal variable. When g,d remain nonzero with stable
valuation, let W_c be a Newton approximation to g(c)^{1/3}: the code
checks that the **unit** cube residual has valuation ≥80. If g is a local
cube, its true root differs from W_c by valuation at least

    e_W=min(e_g,v_i(W_c³−g(c)))−2v_i(W_c).

Indeed W²+WW_c+W_c² is a unit times π^{2v_i(W_c)} by the residue field F₂.
If g has constant valuation not divisible by 3, the entire disk is empty.
For d_c=d(c) and X_c=c_xW_c/d_c, the program carries the error through
the two rational maps with the rigorous bounds

    e_X=v_i(c_x)+min(e_W−v_i(d_c),v_i(W_c)+e_d−2v_i(d_c)),
    e_x=e_X+min(0,v_i(C)−3v_i(X_c))−2v_i(c_s).

It requires e_X>v_i(X_c). For a root-field prime Q over the current
T-place, the computed x_c−ξ can represent x(P′)−ξ only when
e(Q/i)e_x>v_Q(x_c−ξ)+2v_Q(2). This proves equality of squareclasses
by Hensel and is explicitly checked before any mask is accepted.
The certified squareclass is compared with all four local-basis
combinations and its Hilbert symbol is also evaluated directly.

A pole-centered disk is not assumed empty. If v_i(d) can increase, use
g=d·g₂ and the verified nonzero stable quadratic factor: then
v_i(X₀) ≤ v_i(c_x)+(v_i(g₂)−2 inf v_i(d))/3. For a sufficiently
negative bound this implies (1) x(P′) is square from y²=x³+n² and
v_i(n²/x³)>2v_i(2), and (2) 1−ξ/x(P′) is square in the root field.
Its Kummer coordinate is then trivial, also at the pole (the origin).
If these tests are inconclusive the program refines, never discards,
the disk. In the final exhaustive grid all surviving disks are finite
and disjoint from the branch locus.

## Exact leaf certificate and replay

A binary uniformizer tree terminates at depth 9. Independently of that
tree's traversal, a flat grid checks all residues mod π⁹ in both charts.
Since π²=2(a−28) with a−28 a unit, (π⁹)=(16π). Representatives of
O/π⁹ are i+j a with 0≤i<32, 0≤j<16: divisibility by 16π is equivalent
to both coefficients being divisible by 16 and the sum of their quotients
even. The reciprocal chart uses just those with i+j even. Of the 512
finite and 256 reciprocal disks, the only nonempty ones are the following
finite disks (the code also checks a true cube witness at each center).

| (i,j) in k ≡ i+j a mod π⁹ | four-bit Kummer mask | 2 inv_v B |
| :--- | ---: | ---: |
| (0,13) | 3 | 1 |
| (8,5) | 5 | 1 |
| (16,13) | 12 | 1 |
| (24,5) | 10 | 1 |

No reciprocal disk remains, and none of the four contains a branch cusp.
All choices above a basepoint have the fixed two rational-component bits;
the third component contributes zero regardless of its cube-root choice.
Thus inv_v B=1/2 on all X(K_v). Combined with zero elsewhere this proves
the claimed single-class obstruction.

From the reconstructed v277 directory plus v279 pure2.gp and v284
sepdata.gp, run PARI/GP 2.17.2:

    gp -s180M -q -f single-verify.gp

Check both the ending PASS and empty stderr. The certificate needs neither
a cache nor an S-unit computation nor a Selmer bound; the compact β itself
is sufficient. The standard underlying descent machinery is classical
(e.g. [Stoll, finite descent](https://arxiv.org/abs/math/0606465)).
