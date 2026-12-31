# Both comparison curves are nonhyperelliptic; their two-torsion pairings are not isomorphic

Write C+ and C− for the genus-three sign quotients of the degree-60 D14 comparison curves, and F(h,S) for the appropriate monic polynomial in graph-equations.json. The Jacobian computation in v327 proves End over Qbar is Z for each. We now prove:

* Both curves are nonhyperelliptic even geometrically, so have plane quartic canonical models and trivial geometric automorphism groups.
* The principally polarized J+[2] and J−[2] are not isomorphic as symplectic Galois modules. At the good prime 101 their numbers of fixed odd quadratic refinements are 8 and 4, respectively.
* In particular J−[2] is not symplectically the proposed six-letter representation obtained from Tu's six-line fiber at t=1/4 with two extra fixed letters. These conclusions do **not** decide abstract GL6 isomorphism, semisimplification, or the positive module's identification.

## Reproducible canonical computation in characteristic 101

The good-reduction argument of v327 applies at p=101 (horizontal branch sections distinct, and 2,3,5,7 are invertible). Work over the algebraic closure of F101. The weight bounds give F(a^-2,a^-1 U) a^60 in F101[a,U]. The degree 1770 in h of disc_S(F), computed for both signs, says that the discriminant in U at a=0 is nonzero. The limiting polynomial is monic, even of degree 60, thus has 60 distinct nonzero roots. The involution a ↦ −a pairs roots U ↦ −U; the 30 places over infinity each have ord h=−2, ord S=−1, ord dh=−3, ord F_S=−59. The nonzero discriminant also identifies the reduced primitive degree-60 equation with the known smooth degree-60 cover. Riemann–Hurwitz for genus 3 implies finite different degree 94: the total is 2·3−2+2·60=124, with 30 used at infinity. The discriminant-index formula therefore gives length 838=(1770−94)/2 for normalization modulo affine plane order.

The script factors disc_S(F) and for each root a in its residue field computes g_a=gcd(F(a,S),F_S(a,S),F_h(a,S)). Every g_a is squarefree, with sum of residue degrees times deg(g_a) equal to 838. Therefore the 838 distinct geometric plane singular points all have delta exactly 1. At such a plane singular point the conductor is its maximal ideal: the normalization quotient has length one, so is annihilated by the maximal ideal, and the conductor cannot contain 1. The dualizing differential dh/F_S freely generates the plane canonical module (adjunction for a monic separating plane equation). A numerator that lies in the conductor makes this differential regular on the normalization, by finite duality: Hom_A(B,omega_A) is the canonical module upstairs, and Hom_A(B,A)=the conductor B→A inside the common function field. At affine nonsingular points no condition is needed.

The 841 monomials h^i S^j with i,j≥0 and 2i+j≤56 satisfy the infinity bound. They are linearly independent as deg_S<60. Vanishing at all affine singular centers is computed by reducing these monomials modulo g_a and expanding in the residue-field power basis. The resulting F101 matrix has shape 838 by 841 and rank 838. Thus its kernel provides all three holomorphic differentials by the genus. Reducing products of their numerators modulo monic F shows that their six quadrics are linearly independent, whereas their 15 quartics have exactly one relation. The two resulting ternary quartics over F101 are recorded in the logs; an independent homogeneous Jacobian test certifies each is smooth. Over a DVR of good reduction the multiplication map on canonical sections commutes with base change (degrees 1 and 2); full rank on the special fiber implies full rank on the generic fiber. A genus-three hyperelliptic curve has its canonical image on a conic, hence is excluded. An automorphism acts on its Jacobian by a unit of Z, i.e. ±1; either sign acts trivially on projective canonical space, in which each curve embeds, proving the automorphism statement.

## Odd theta characteristics

In odd characteristic a nonhyperelliptic genus-three curve's 28 odd theta characteristics correspond Galois-equivariantly to the bitangent lines of its canonical quartic, counting a hyperflex line once. Intrinsically these are the Arf-odd quadratic refinements of the mod-two Weil pairing (theta-characteristic/quadratic-form correspondence). For each of the p²+p+1 projective lines the audit restricts the quartic to a binary form and asks whether it is a nonzero scalar times a square of a binary quadratic; this permits nonsplit contact pairs and hyperflexes. The answers are 8 on C+ and 4 on C−. Good reduction of the curves identifies the unramified mod-two modules there. The two numbers therefore distinguish the symplectic modules globally.

For comparison the sextic of Tu at t=1/4 has residue degrees 1,1,2,2 mod 101. With two further fixed letters, the standard genus-three symplectic module is even subsets of eight letters modulo complement, paired by intersection parity. A quadratic refinement attached to a two-subset B is q_B(A)=|A|/2+|A intersect B| mod 2. It is well-defined modulo complement. The 28 distinct q_B have odd Arf invariant (among even subsets modulo complement, q_B has 28 zeros, including zero); thus exhaust the odd refinements. The number fixed by cycle type 1^4 2² is binom(4,2)+2=8, not 4. Matching a finite list of mod-two Frobenius characteristic polynomials could not see this distinction. No Jacobian rank upper bound is inferred.

## Replay

From the common workspace root, GP may be set to the PARI/GP executable; graph-equations.json must be adjacent to the scripts.

    python bianchi-genus-one-qm14/graph-canonical.py 101 0
    python bianchi-genus-one-qm14/graph-canonical.py 101 1
    python bianchi-genus-one-qm14/graph-canonical-audit.py

The last command uses the included logs (or replace them with the first two commands' output); it verifies smoothness and bitangents independently from the construction. The Q-rational canonical equations themselves are not needed for these assertions. This is a calculation for two specific curves, not a priority claim for the general methods.
