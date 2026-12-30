# v166 — A priori effective Schur precision from three inert primes and p-adic exponentials

31 December 2026. Extends v165/v139: the previous local Hilbert-symbol algorithm terminates adaptively but did not give an a priori precision before building finite nonabelian Galois representations. A 6.3 Ultra derivation and independent 6.2 Ultra review yield the following certified, computable precision; the review simplifies the computation to p-adic log cross-products and a denominator-free quaternion pair. All finite-place statements here are independent of the new weight-one occurrence theorem (when identifying the quaternion with an actual abelian variety's endomorphism algebra, v163 remains applicable). No claim of worldwide priority; the p-adic exponential theorem and finite comparison are classical.

## 1. Three-marker obstruction to approximate characters

Use the setting and N of v165. Fix any coefficient place lambda|l with F=M_lambda. The inert scan in v165 gives infinitely many good inert rational primes p such that D_p=U_N(a_v,omega(v)p²)-2p^N≠0; select three distinct p_i different from l. For the dihedral case, choose p inert in K but split in the other imaginary quadratic CM field from v163, and avoid all bad primes. The induced eigenvalue ratio then has nonzero ideal valuations at distinct primes of the CM field, so is not a root of unity; such primes exist by Chebotarev. In the non-dihedral case v165's dense projective coset argument proves existence. All three polynomials have distinct roots (if repeated, their root normalized by p is a root of unity of order dividing N since N is even and N/2 divisible by ord omega). Every root has complex absolute value p_i and is a unit at lambda.

Choose a finite extension H/F containing roots alpha_i,beta_i of the three polynomials and an unramified quadratic extension of F (for the degree-two Schur algebra). Let w be the normalized valuation of H, pi_H a uniformizer, q_H residue cardinal, e_H=w(l), e_rel=e(H/F). Let

    R = 2(l-1)(q_H-1) ∏_{u∈S, residue char p_u ≠ l}(p_u-1).

A continuous character of G_(K,S∪l) to (O_H/pi_H^h)^× taking values z_i modulo pi_H^h at Frob_(p_i), with z_i either alpha_i or beta_i, must satisfy

    ψ(p_i^R) ≡ z_i^R (mod pi_H^h),  i=1,2,3,

for a single character ψ:Z_l^×→(O_H/pi_H^h)^×. This follows by applying global reciprocity to the principal rational idèle p_i. Outside S∪l and the inert prime (p_i), the unit evaluations are trivial. At S away from l the restriction to rational units has tame quotient of size dividing p_u-1; the pro-p_u part has image in the residue unit group of order dividing q_H-1. Thus R kills these evaluations, uniformly in h. At the primes over l the products of local characters on rational units give ψ (with inversion if required by arithmetic reciprocity). The inert prime has valuation one. This argument also covers l=2 and all wild ramification.

The local rational unit character restricted to principal units (1+l Z_l for odd l; 1+4 Z_2 at 2) lifts to a continuous homomorphism into O_H^×: that domain is procyclic Z_l; lift a generator value from principal units modulo pi_H^h to 1+pi_H O_H and take its continuous Z_l-powers. Since R is a multiple of 2(l-1), every p_i^R is in this principal domain, so no lift of the torsion part of the unit group is required.

Let L_i=log_l p_i, Z_i=log_l z_i. If h>e_H/(l-1), taking the l-adic logarithm of the displayed congruences yields, for a common b∈H (the logarithmic derivative of the lifted character),

    w(b L_i-Z_i) ≥ h-w(R).

Hence for any pair i,j,

    w(L_j Z_i-L_i Z_j) ≥ h-w(R)+min(w(L_i),w(L_j)).

For every choice of the three roots, some cross-product L_j Z_i-L_i Z_j is nonzero. Otherwise all log ratios equal b. The three L_i are Q-linearly independent: an integral relation among them makes a positive rational product of distinct primes a local root of unity, hence 1 and all exponents zero. After multiplying the logs by one common torsion-killing and sufficiently large l-power, the exponential on their rank-three integral span converges for both exponents 1,b and has algebraic values (powers of p_i,z_i). The p-adic six exponentials theorem, J.-P. Serre *Dépendance d’exponentielles p-adiques*, Thm 1, pp.2–3, https://www.numdam.org/item/SDPP_1965-1966__7_2_A4_0.pdf , then forces b∈Q. Write b=n/m with integers m>0,n. The kernel of the l-adic logarithm on local units is torsion, so z_i^m/p_i^n is a root of unity. By purity at a complex embedding n=m. Thus z_i/p_i is a root of unity, in fact of degree≤2d over Q as z_i is a root of the degree-two M-polynomial. Its order divides N_d and N; since the other normalized root is omega(v_i)/(z_i/p_i), this gives D_(p_i)=0, contradiction.

**Explicit finite precision h.** For each of the eight root assignments, compute the cross-products by increasing l-adic precision until one nonzero pair C_ij=L_j Z_i-L_i Z_j has certified valuation. This search terminates by the theorem just proved. Take an integer h strictly larger than e_H/(l-1) and all eight quantities

    w(R)+w(C_ij)-min(w(L_i),w(L_j)).

This computable h excludes all possible approximate characters of G_(K,S∪l) matching one root at each of the three chosen primes. It is fixed *before* building any nonabelian quotient. One could alternatively enumerate all finite unit characters at increasing precision and use König's lemma; the log cross-product method is stronger as it avoids this character enumeration entirely. It gives a precise numerical computation once p_i and H are known; no claim of a simple uniform bound solely in terms of conductor and degree.

As a consequence every coefficient representation of the rank-two non-dihedral Bianchi system is absolutely irreducible. If it were reducible after coefficient extension, its semisimplification would have rank-one characters, and one can express their values in a finite local field from a distinct-root Frobenius g and trace of gh via the character formula (tr(gh)-beta tr h)/(alpha-beta). The characters are continuous, integral units by compactness, and unramified outside S∪l. Enlarge H if necessary to include those roots (the selected marker already distinguishes them); the reciprocity and exponential argument then rules out even an exact such character. This irreducibility consequence is **not new**: Böckle–Hui, *Weak abelian direct summands and irreducibility of Galois representations*, Theorem1.1, https://arxiv.org/abs/2404.08954, published Math. Ann. DOI https://doi.org/10.1007/s00208-025-03252-0 , shows the weak abelian direct summands of semisimple number-field-rational Galois representations are locally algebraic; if a cusp rank-two system splits, its characters are algebraic Hecke characters and strong multiplicity one contradicts cuspidality. Applied after finite normal restriction and Clifford theory the same argument excludes dihedral splitting for the non-dihedral form; scalar restriction would force all projective eigenratios to be bounded-order roots of unity, already excluded by the inert scan. Thus the unconditional all-prime rank-two comparison scope of v165 has a classical route. Our use of three markers is to obtain a finite precision, not assert priority of the irreducibility theorem.

## 2. Finite precision for the actual quaternion Hilbert symbol

Write delta_i=w(alpha_i-beta_i), and set

    m=max_i{h+delta_i, 2delta_i+1}.

There is no character of G_(K,S∪l) modulo pi_H^m whose three marker values satisfy the three Hecke polynomials mod pi_H^m. Indeed if w((u-alpha_i)(u-beta_i))≥m>2delta_i, exactly one difference has valuation >delta_i and the other exactly delta_i, so u agrees with one of the two roots modulo pi_H^h. This contradicts §1.

Fix one of the chosen distinct-root Frobenius elements g, write its eigenvalues alpha,beta, delta=w(alpha-beta). In a diagonalizing H-basis for g, write each group matrix

    rho(y)=[[A_y,B_y],[C_y,D_y]].

Some y satisfies w(B_y C_y)<m. Otherwise determinant is a unit, and since all traces are integral, A_y,D_y are units for every y (their product is a unit and their sum integral). Compactness of the image in any fixed basis gives minima b0=min_y w(B_y), c0=min_y w(C_y); neither is infinite by irreducibility. If b0+c0<m, choose y attaining b0 and z attaining c0; then C_y has valuation >c0 and B_z> b0. Matrix multiplication and the diagonal units give w(B_yz)=b0 and w(C_yz)=c0, contradiction. Therefore b0+c0≥m and all cross products B_y C_z are π_H^m-integral. Thus A_y mod π_H^m is a genuine multiplicative character in O_H^×/(π_H^m), unramified outside S∪l, satisfying the three characteristic polynomials. The preceding exclusion is a contradiction. This proves the quantitative lemma without assuming an integral eigenbasis or any bound for its denominator.

Now work directly with integral trace formulas over F (the chosen H is only for the precision proof). Set t_g=tr rho(g), t_y=tr rho(y),

    X=2rho(g)-t_g I,                Y=2rho(y)-t_y I,
    a=2tr rho(g²)-t_g²=(alpha-beta)²,
    d=2tr rho(y²)-t_y²,
    c=2tr rho(gy)-t_g t_y,
    Z=aY-cX.
    b=a(ad-c²).

Then X²=a, Z²=b, XZ=-ZX, all by the rank-two trace identities. These formulas contain no division even at 2. Direct calculation in the diagonal basis yields

    b=4(alpha-beta)^4 B_y C_y.

Consequently b is nonzero for some y with w(b)<m+4delta+2w(2). The Hilbert pair (a,b)_F is exactly the degree-two trace algebra. Take

    n_lambda=ceil((m+4delta+4w(2))/e_rel).

For this chosen y, the available precision mod pi_F^n_lambda gives error of strictly larger valuation than w(b)+2w(2) in H; dividing by e_rel yields the requisite squareclass determination over F. The value a is already known exactly and its precision also suffices. Thus we can precompute n_lambda using only the ramification set, coefficient field and three good Frobenius polynomials, with finite p-adic log computations. The existence of y is certified by the preceding obstruction, not by testing many arbitrary words.

Use v165's uniform finite trace set over H and enumerate finite representations modulo pi_H^(e_rel n_lambda); all matching candidates have the same word traces as the actual representation. Evaluate tr(g²),tr(y²),tr(gy) for all y in the candidate finite image (g is the chosen Frobenius lift there), lift their actual F-valued residues, and search for a b whose nonzero valuation passes the squareclass precision inequality. At least one succeeds. This computes the Hilbert symbol over F exactly. No need to increase n_lambda while enumerating nonabelian representations. The finite search of v165 is still available without this bound. A more economical projective-quotient method is described in v139; the present formula deliberately uses actual traces via the uniform test, not an unreviewed projective normalization.

## 3. Numerical certificate on the previously known v36 example

K=Q(sqrt(-19)), inert traces a_(2)=2,a_(3)=-3,a_(13)=11, level support 43 and trivial central character. The first two normalized roots have orders 6 and 3. Though these two are not themselves nonzero D_p markers, they give a more economical *direct two-prime exclusion* for lambda=2,3 (wholly separate from the general three-marker proof).

At 2 use p=3,13; at 3 use p=2,13. The only other rational bad residue characteristic is 43, and the relevant local target's residue unit group order is 3 or 8, coprime to 43; R=42 suffices. In Z₂^×, 3^42 generates the same closed principal subgroup as 13^42 since v₂(3²-1)=v₂(13²-1)=3; in Z₃^×, 2^42 and 13^42 generate the same closed subgroup since v₃(2²-1)=v₃(13²-1)=1. The first assigned root's 42nd power equals the corresponding p^42, so a matching character must have the ratio to the cyclotomic character trivial on that subgroup. Therefore it forces (alpha_13/13)^42≡1 at the same precision.

Integer Chebyshev recurrence independently replayed in both derivations and root arbitrary-precision arithmetic:

    2·13^42 - U_42(11,169)
      = 229081276924948969720177502751606013076286554880
    v_2 = 8, v_3 = 3.

Since normalized roots are inverse, the valuation is twice v_l((alpha_13/13)^42−1). At 2 the splitting working field can be unramified: h=5, m=5, choose g=Frob_(13) with delta=0, n_lambda=9. At 3 the working field has ramification index 2: h=4, both root differences for p=2,13 have H-valuation 1, so m=5; choose distinct-root g at the known Norm 5 trace 2 place (discriminant -16, delta=0), n_lambda=3. These are sufficient exponents, not claimed optimal. They were computed before constructing any modular higher-layer representation. The actual v36 local Schur types were already established historically by v139; this does not redo those field enumerations or find a new automorphic realization.

## 4. Status

New relative to v139/v165: the nonabelian comparison depth can now be precomputed from finite arithmetic Hecke data using the six-exponentials theorem, p-adic log cross-products, and quantitative exclusion of rank-one matrices. The local existence/irreducibility and p-adic transcendence inputs are classical; the concrete combination is recorded without priority claim. For all usual Bianchi inputs the complete intrinsic finite Schur algorithm of v165 can therefore be run unconditionally on the abstract compatible systems, and its identification with a geometric endomorphism algebra plus actual model search uses the v163 occurrence input. No claim of small complexity or actual broad implementation. 
