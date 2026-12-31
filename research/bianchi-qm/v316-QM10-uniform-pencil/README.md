# QM10: a uniform pencil with six fixed high-genus exception curves

**Theorem.** For rational t set F(t)=-2(51t²−2t+26), K_t=Q(√F(t)), and

    Z=u, A=u+t, B=u+1,
    u= (−(2t+1) ± √F(t))/53.

These are the two points in a rational pencil on the full marked conic B²+2A²+50Z²=0. Except for a single finite set of rational parameters (not a different finite set for each K_t), their two mod-3 projective Morita systems jointly have image A4² over K_t(ζ3). Whenever K_t splits B_10, the full marked objects have K_t-models and yield genuine rational weight-two Bianchi forms. The exact fractions of eligible t are 22/25 among integers and 9/10 among ordinary-height rational parameters. The result does not assert any effective enumeration of the finite exceptions.

## 1. The pencil and its ramification

Use the explicitly identified full marked model in [Hill–Lawson, §5.3](https://arxiv.org/pdf/0902.2603), coordinates A²=T−27, B²=4−2T (Z=1), where T is the parameter on the full Atkin–Lehner quotient of [Elkies, §4.4](https://arxiv.org/pdf/math/0005160). The orbifold values T=2,27,∞ have order two and T=0 order three. Since the map from the marked conic ramifies of index two at the first three, the four geometric elliptic points on the marked conic are

    [A:B:Z]=[±3√−3:±2:1],

all of order three. There are no other elliptic points (also follows from the genus formula e₂=0,e₃=4).

Project from O=[1:1:1] using t=(A−Z)/(B−Z). O is off the conic. Setting B−Z=1 yields 53u²+2(2t+1)u+2t²+1=0, hence the equation. The projection has degree two with two simple branch points (F has negative nonzero discriminant). No line from O contains two of the four elliptic points: the horizontal and vertical pair lines require B=±2Z or A=±3√−3 Z; the other lines require A/(3√−3)=±B/2. None holds at O. Their tangent lines are also avoided, since 2A+ B+50Z is nonzero at each of the four points. Thus the two branch loci on the conic, of the line cover and its pullback by the deck involution w of the pencil, are disjoint; neither contains a fixed point of w.

Over k=Q(ζ3), the normal closure of the four-line cover is regular H=PSL₂(F₃)=A4 (strong approximation and projective cyclotomic determinant as in v307–308). Each of its four elliptic inertia groups has image of order three: a nontrivial lift of order three after removing its possible central sign cannot reduce to I in SL₂(Z₃), since 1+3M₂(Z₃) has no nontrivial torsion by the 3-adic logarithm. Its pullback by w likewise has four order-three branch points. Despite A4 not being simple, the covers are geometrically linearly disjoint: a common normal subfield would be unramified everywhere on the conic over Qbar because the branch sets are disjoint; no nontrivial unramified cover of P¹ exists. The product has arithmetic group H² over k(X_10), since this group already occurs geometrically and each projection lies in H. The compositum over k(t) is Galois, and its inertia at either ramification point of X_10→P¹_t is an actual involutive swap. Consequently the fixed regular group is W=A4≀C2. The inertia on P¹_t consists of two swaps and four single-factor order-three elements.

An important distinction from mod 5 is that the fixed constant field k is imaginary quadratic. But K_t≠k for EVERY rational t in this pencil: were F(t)=−3s², then

    (51t−1)² − 34(3s/2)² = −1325.

The right side has odd 53-adic valuation; 34 is a nonsquare modulo 53. A norm from the unramified quadratic field Q_53(√34) has even valuation, contradiction. For t=∞ the field is Q(√−102) and likewise differs from k. The discriminant F is negative, so K_t is always imaginary. Therefore specialization over k always surjects onto the outer C2.

## 2. Exhaustive subgroup classification and genus

Let G≤W surject onto C2; write U=G∩H². If a projection of U is proper, the swap makes both projections conjugate. Conjugate a swap representative by H² to (a,1)s; its square is (a,a) in U, so the two projections become equal and a lies in their common proper subgroup. They sit in a maximal subgroup M of H, V4 or C3, and G sits in M≀C2.

If the projections are full and U≠H², Goursat gives a graph of a common nontrivial quotient. The only choices of quotient are C3 or H. For H itself the graph of an automorphism has two types (Aut(A4)=S4 and Out(A4)=C2), identity or conjugation by a transposition after H²-conjugacy; its normalizer is the graph extended by the swap.

For the quotient C3=H/V4 use additive coordinates. The two graph relations in its square are b=a and b=−a. In the first case a swap representative (r,s)swap can be conjugated by (c,d) so that r+c−d=s+d−c, since 2 is invertible in C3. In the second case its square (r+s,r+s) necessarily belongs to the anti-diagonal, so r+s=0. Thus in either case G is contained in the preimage of the graph extended by the pure swap, up to conjugacy. There are exactly six types that suffice to cover deficient specializations. No assumption that A4 is simple is being made.

The six fixed quotient covers have degrees and genera below. Direct enumeration of the 288 wreath elements and the six coset actions in check.py verifies the cycle counts and Riemann–Hurwitz.

| subgroup type | degree | swap cycles | one-sided order3 cycles | genus |
|---|---:|---:|---:|---:|
| V4 product |9|6|3|7|
| C3 product |16|10|8|7|
| diagonal C3 quotient graph |3|2|1|3|
| antidiagonal C3 quotient graph |3|3|1|2|
| full inner graph |12|8|4|9|
| full outer graph |12|9|4|8|

The formula is 2g−2=−2d+2(d−c_swap)+4(d−c_3). All six genera exceed one, so Faltings applied over the single fixed k to the six fixed quotient covers gives finitely many possible deficient rational specializations across all the varying K_t. This finite set is not computed.

## 3. Exact eligibility and modularity

For primitive t=a/b, the sign of -2(51a²−2ab+26b²) is negative; 2 cannot split in the field because the marked point splits the Brauer class of the marked conic, ramified at 2 and ∞. The only additional requirement for B_10 to split over K_t is that 5 be nonsplit. For v5(t)<0, F(t)/t²≡−102≡3 mod5 is not a square. For integral t≠1 mod5, F(t)≡−2(t−1)² is a nonsquare. For t=1+5s the valuation of F is two, since

    F(t)/25=−2(3+20s+51s²) ≡4+3s² (mod5),

always nonzero. It is a square iff s≡0,±2 mod5. Thus 5 splits exactly in the residue classes 1,11,16 mod25 of the integral branch, with no nonintegral ones. Exact fraction in the integer ordering is 3/25 ineligible; primitive homogeneous pairs have t integral with mass 5/6 and equidistributed modulo 25 conditional on that branch. The fraction ineligible by ordinary P¹ height is (5/6)(3/25)=1/10. Thus 22/25 for integers and 9/10 for rationals are eligible. Removing finitely many group exceptions does not affect either fraction.

On each eligible point outside the uniform exceptional set, the determinant-cyclotomic Morita system has absolutely irreducible residual restriction to K_t(ζ3) and full joint A4². This excludes CM and gives the model by Jordan, potentially good reduction from the division quaternion action, and modularity by the Caraiani–Newton r=3 lifting argument used in v306–308. Its geometric endomorphism algebra is B_10, so an elliptic realization is impossible by Faltings. Joint independent conjugate projective mod-3 images prove it is not a finite-order twist of base change. As in v314, these are parameter density and geometric family statements; no conductor-density claim or inverse construction from a prescribed arbitrary Bianchi eigenpacket is made. Infinite distinct fields arise by Hilbert irreducibility along any eligible integral progression, since the quadratic cover has two simple branch points. There are no new frozen catalogue labels and no global priority claim.

The finite action checks also show, more generally, that with *two* additional disjoint single-factor order-two inertia types on the rational pencil (as at full marked D22), all six quotients remain high-genus; genera 7,15,3,2,15,14 respectively. To apply this latter statement one must separately identify a pencil avoiding its elliptic branches and control the fixed constant-field specializations, rather than infer such a statement for every pencil.
