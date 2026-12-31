# v273 — unconditional 2-primary Sha vanishing and a finite 4-torsion Brauer–Manin obstruction

For the explicit genus-10 Hasse-principle counterexample X/K in [v272](../v272-D43-level9-Hasse-failure/README.md), we strengthen the Mordell–Weil obstruction to genuine finite abelian descent, and identify a bounded-size family of 4-torsion algebraic Brauer classes that explains it. No conjectural finiteness of a Tate–Shafarevich group is used.

The new arithmetic result is

    Sha(E'/F)[2^∞] = 0,     rank E'(F)=4,

for the genus-one quotient's elliptic isogeny partner E'/F from v270. In particular for A=Res_(F/K) E' and the morphism ζ:X→A obtained by the quotient and Weil-restriction adjunction, the finite abelian torsor

    Y = X ×_(A,[4]) A → X

has no everywhere locally soluble twist. At most **five classes in Br_1(X)[4]** suffice to produce a Brauer–Manin obstruction. The classes are specified via their required local linear functionals and global duality; we do not exhibit explicit central simple algebras representing them.

## 1. Exact 2-descent over the quartic fixed field

The degree-eight cusp field F and its involution σ:r→r^(-1) have quartic fixed field F0=Q(z), z⁴−3z³+3z²+15z−18=0. Recall the plus model from v270/v271:

    E0/F0: y²=x³+c,  c=165z³−812z²+2071z−1537.

It becomes isomorphic over F to E'. Its cubic 2-division field H=F0(ξ), ξ³+c=0, has absolute polynomial

    y^12−9y^9+9y^6+185y³−1728.

This field has signature (2,5), and its ideal class group is trivial. PARI bnfcertify(HB,1) certifies the actual class group is a quotient of the computed group; since that group is trivial this is sufficient. We do not assume uncertified unit saturation. There is one squareclass from roots of unity, six fundamental unit degrees, and nine primes over 2,3,43, giving dimension 16 for S-units modulo squares. The exact calculation verifies the sixteen unit and S-unit candidates via independent quadratic residue rows of rank 16, verifies their ideal support, and thereby proves they are a basis of this entire S-squareclass space. The class group of F0 is also certified trivial.

For the irreducible 2-division cubic the degree-three norm sequence is split, so

    H¹(F0,E0[2]) = ker(N:H*/H*² → F0*/F0*²).

At good primes outside S, the Kummer local condition is unramified, hence these classes are represented by S-units (the class group of H is trivial). The tested norm rows cut dimension 16 to 8; the norm of each remaining basis vector is checked to be a square exactly, so this is the exact norm kernel.

At a local place a point Q with x-coordinate x(Q) has 2-Kummer class x(Q)−ξ. The local Tate pairing of two norm-one squareclasses is the product of quadratic Hilbert symbols over the H-places over that place. Indeed over the splitting field the even-sum three-coordinate mod-two subspace carries the dot-product symplectic pairing, and corestriction gives the product of Hilbert symbols. The local Kummer image is isotropic for this pairing (principal polarization and local Tate duality). Thus orthogonality to any exact local point witnesses suffices for an upper bound on the global Selmer dimension, independently of whether the witnesses span the entire local image. The script computes these symbols for explicit witnesses whose local x³+c is independently checked to be a square by nfislocalpower.

| rational prime | residue e,f | witnessed local image dimension | remaining global dimension |
|---|---|---:|---:|
| 2 | 3,1 | 4 | 4 |
| 2 | 1,1 | 2 | 3 |
| 3 | 3,1 | 0 | 3 |
| 3 | 1,1 | 0 | 3 |
| 43 | 2,2 | 2 | 2 |

The resulting upper bound is two. There is no rational E0[2], and the two explicit free directions on E0/F0 from v271 are independent modulo 2, so Sel_2(E0/F0) has dimension exactly two.

## 2. An unramified quadratic Selmer-invariant lemma

**Lemma.** Let L/k be quadratic, unramified at every finite place, and E/k elliptic with E[2](L)=0. Suppose for every finite nonsplit place the Tamagawa component group of E over L_w has odd order, and at any real place of k becoming complex E(R) is connected. Then restriction identifies

    Sel_2(E/L)^Gal(L/k) ≅ Sel_2(E/k).

**Proof.** Inflation–restriction gives an isomorphism H¹(k,E[2])→H¹(L,E[2])^G because E[2](L)=0. It remains to descend the local Kummer condition. At a split place there is nothing to show. At a nonsplit finite place the extension is unramified quadratic. The Néron model commutes with unramified base change; let E^0 be its identity component. Galois descent of torsors and smooth connected reduction give H¹(Gal(L_w/k_v), E^0(O_w))=0: the descended torsor over O_v has a point over the finite residue field by Lang and hence an O_v point by Hensel. The quotient E(L_w)/E^0(O_w) is the group of rational points of the finite component group; its odd order and group order two imply vanishing of higher group cohomology. Thus H¹(G,E(L_w))=0. At a real place becoming complex the same vanishing follows by local Tate duality: the norm is surjective because E(R) is connected (already multiplication by 2 on E(R) is surjective).

Consequently the kernel H¹(k_v,E)→H¹(L_w,E) is zero by inflation–restriction. If the restricted cohomology class is Kummer, the descended one has trivial image in H¹(k_v,E), so is Kummer downstairs. The reverse is immediate. QED.

For F/F0 the hypotheses are checked in unramified-invariants.gp:

- F.disc/F0.disc² has absolute value 1, so the relative discriminant ideal is the unit ideal (the reciprocal embedding is explicit).
- E0[2](F)=0 by exact root test.
- E0 over F is isomorphic to E', whose displayed Weierstrass discriminant has support only over 2,3; the Tamagawa numbers there are 3,1,1,1, all odd.
- At real places of F0 the discriminant is negative, hence the real group is connected.

The involution acts linearly on V=Sel_2(E0/F), an F2-vector space. Since (σ−1)²=0, image lies in kernel and

    dim V ≤ 2 dim ker(σ−1) = 2 dim Sel_2(E0/F0) = 4.

The independent rank-four computation and odd torsion show E'(F)/2E'(F) has dimension four. There is equality, and the Kummer exact sequence gives Sha(E'/F)[2]=0. Every nonzero element of 2-power order would yield an order-two element after multiplication, so the whole 2-primary torsion is zero. Nothing is assumed about the other primary parts of Sha.

## 3. Actual finite 4-descent and 4-torsion Brauer classes

Set A=Res_(F/K) E'. Shapiro identifies A(K)=E'(F) and Sha(A/K) with Sha(E'/F), compatibly with local restrictions. Hence

    Sel_4(A/K) = A(K)/4A(K).

For an adelic point (x_v) of X surviving some twist of the pullback multiplication-by-four torsor, the local classes of ζ(x_v) in H¹(K_v,A[4]) are restrictions of one global class δ∈H¹(K,A[4]). They lie in the local Kummer images at all places, thus δ∈Sel_4(A/K). By the equality above this is represented by one common Mordell–Weil class. But v272 proved no such class satisfies the simultaneous local residue constraints, regardless of adelic coordinates elsewhere. Therefore the set surviving this one finite abelian descent is empty.

Stoll, [Finite descent obstructions and rational points on curves](https://arxiv.org/abs/math/0606465), Theorem 7.1 (published 2007), implies the algebraic Brauer–Manin set is empty. There is also a direct refinement to exponent four. Put M=A[4] and T∈H¹(X,M) for the pullback torsor. For q∈H¹(K,M^D), the cup product T∪q∈Br(X)[4] through M×M^D→μ4→Gm is algebraic, since q restricts trivially to the geometric curve. By the exact Poitou–Tate sequence for finite modules, the tuple of local values of T is the localization of a global H¹(K,M) precisely if its cup evaluations against all global H¹(K,M^D) vanish. Thus

    X(A_K)^(Br_1(X)[4]) = ∅.

See also Colliot-Thélène–Xu, [Brauer–Manin obstruction for integral points of homogeneous spaces and representation by integral quadratic forms](https://doi.org/10.1112/S0010437X0800376X), Theorem 4.1, for the relevant exact Poitou–Tate pairing. This is a genuine Brauer–Manin conclusion, not a heuristic implication of a Mordell–Weil sieve under conjectures.

## 4. A finite family of at most five Brauer[4] classes

The six K-primes used in v272 can be shortened to four, for example

    (p,a mod p) = (11,0), (11,1), (23,20), (31,5).

short-cert.gp tests all subsets of the six. Local coordinates are computed in z4-local.gp from the full groups E'(k_q)/4; the direct-product groups at the four selected K-primes are respectively (Z/4)^2,(Z/4)^2,(Z/4)^2,(Z/4)^4. The program fixes specific generators by exact independence tests on their doubles and converts both local images and global generators to the resulting coordinates.

Let P_v be the finite **necessary** local image set, formed by common t and the norm equality in v272. We deliberately include potentially extraneous cusp options. There are 5376 tuples in the four-fold product. Mod out by the four global generator images: projection to the first two blocks gives an isomorphism from the four-dimensional global coefficient group onto (Z/4)^4. The remaining quotient is (Z/4)^6; the local product has 3198 distinct discrepancy vectors, none zero.

The following five row characters on the four local blocks (vertical bar separates a block; values modulo 4) are explicit:

    3 3 | 3 3 | 0 0 | 0 0 0 1
    0 3 | 3 3 | 0 0 | 0 1 2 0
    0 0 | 1 2 | 0 0 | 1 0 0 0
    3 0 | 2 0 | 0 1 | 0 0 1 0
    0 0 | 1 3 | 1 0 | 0 0 1 0

Each annihilates every global generator, and their common zero set is disjoint from the entire 5376-tuple local product, verified directly in five-verify.py. These characters pull back to the four-primary local Kummer groups from reduction modulo four, and are zero on all other local Kummer groups. Since Sel4=MW/4 they annihilate the localization of the Selmer group.

The characters lift to global dual classes by standard duality. In the restricted product H of H¹(K_v,M), let L be the compact open subgroup of local Kummer images (at almost all places unramified), and I the image of H¹(K,M). A continuous character of L as above vanishes on I∩L, which is the localized Selmer group. It extends by zero on I to I+L. This is open, so the character is continuous; divisibility of Q/Z extends it to H, still continuous on the open L. Local Tate duality identifies the continuous character with a tuple of dual cohomology classes; as it annihilates I, the dual Poitou–Tate exact sequence identifies it with a localization of a global q∈H¹(K,M^D). Pairing the associated 4-torsion cup product with an adelic point of X agrees with the row. Thus **at most five** global algebraic Brauer classes of exponent dividing four suffice.

For this particular enlarged four-place local test, five rows are minimal among linear Z/4-valued functionals annihilating the globals: the common kernel of at most four functionals on (Z/4)^6 must contain a free subgroup of rank at least two by Smith normal form. Such a subgroup reduces to a two-dimensional F2 plane and contains twice that plane. All 651 such planes fail a necessary coset-disjointness condition against the 3198 discrepancy vectors (five-verify.py). The independent family search exhibits a free rank-one subgroup disjoint from them. This minimality is **only for this finite linear test**; we make no claim the actual curve needs five Brauer classes globally or that a different set of places cannot reduce the number. Neither the local rows nor the duality argument gives explicit central simple algebra representatives.

## 5. Scope and continuing research

This strengthens the specific Hasse failure to unconditional 2-primary Sha vanishing in its arithmetic elliptic factor, finite 4-descent and a bounded-size algebraic Brauer–Manin explanation. All number-field and local computations are exact. It is not a general Brauer–Manin theorem for level-nine twists, not a proof of generalized Eichler–Shimura, and not a priority claim for the standard invariant, descent, or duality methods. A next task is to apply the same lower-dimensional arithmetic factor and saturation procedure to other Hecke-reconstructed Bianchi twists and write actual concrete cohomology representatives.

Reproduce with PARI/GP: gp -fq two-certified.gp, gp -fq unramified-invariants.gp, and gp -fq z4-local.gp; then python five-verify.py and optionally python separating-family.py. The local coordinate tables and exact rank/saturation certificate inputs from v272 are included. No raw upstream Hecke data are needed.
