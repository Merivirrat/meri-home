# v35 — D408 good reduction at 2, exact level 81, and labelled comparison via the published rational eigensystem computation

2026-12-28 (UTC+8). We close the local conductor gap for the four D408 genus-two inverse models constructed in v33. Both positive-genus dyadic components are exhibited over the original local field. Their global modularity was independently established in v33. The resulting label identification uses Cremona–Thalagoda–Yasaki's published computation of rational principal eigensystems, with its raw data and source format decoded below; we have not independently recomputed the Bianchi homology matrices. A separate Livné certificate or classical newform comparison remains desirable as an independent check. The form finder uses a finite search depth; the published scope and output support completeness but the header alone is not an independent formal exhaustion certificate. As with v34, these are twisted base-change forms, not genuine non-base-change ones.

## 1. Input

Let K=Q(w), w²=−102, and use the sextic F of v33. Its four twists are δ_a=6(12+w), δ_b=3(12+w), δ_d=−2(12+w), δ_e=−(12+w). The surface is non-CM full QM10, modular by the Q-building-block theorem or the v26 mod3 modularity criterion. The v33 certificate gives actual good Jacobian reduction outside places above 2,3. K has unique ramified primes over 2 and3.

For the residual cyclic cubic comparison, the argument of v34 applies to D408 with h_K=4 and squareclasses -1,2,3 for S={2,3}. Odd trace witnesses at p23,37,41 eliminate all nontrivial sign characters. The two inverse ray cubic characters mod9 are identified using the 23 good trace rows, with conductor p3²=(3), and residual field K(α), α³−6α+24 (cubic maximal order discriminant −3672, polynomial discriminant −14688). Both the surface and Bianchi targets have these parities.

## 2. Exact charts at the dyadic prime

The valuation ring of K_w at the dyadic place has uniformizer w (since w²=−102), v_w(2)=2 and residue F2. Work with the label-a twisted sextic T=6(12+w)F. The other three twists differ from label a by the class field genus characters 2 and −3 and their product (up to squares); these are unramified at this place. Indeed K_w=Q₂(sqrt(-6)) since 17 is a square in Q₂, and adjoining sqrt(2) or sqrt(−3) gives the unramified quadratic extension of K_w (the character may be trivial, but in either case unramified). Thus good Jacobian reduction at this place transfers to all four twists.

Two affine charts for label a:

1. x=4+w⁵Z, Y=y/w⁷. The integral normalized sextic T₁(Z)=T(4+w⁵Z)/w¹⁴ has coefficients modulo 8, in pair notation a+bw and ascending order:
[(5,0),(0,6),(2,0),(4,0),(0,0),(0,0),(0,0)].

2. Change X=1/x, y_inv=y/x³, and put X=2+w+w³Z, Y=y_inv/w⁴. The normalized polynomial T₂(Z)=X⁶T(1/X)/w⁸ at this substitution is integral, with coefficients modulo 8:
[(1,0),(0,6),(2,4),(4,0),(0,0),(0,0),(0,0)].

In both cases set H(Z)=1+wZ. Its square has residual coefficient pairs [(1,0),(0,2),(2,0),0,0,0,0] mod8. Thus each T_j≡H² mod4 exactly and the equation in the new coordinate Y'=(Y−H)/2 is
Y'²+H Y'=(T_j−H²)/4.
Modulo w the two equations become
Y'²+Y'=1+Z³ and Y'²+Y'=Z³.
Each is an affine smooth geometrically integral genus-one curve (the derivative in Y' is 1, and its smooth projective completion is an elliptic curve). Each has exactly three F2 points including infinity, trace 0. The integrality and congruences above are checked by direct binomial expansion and exact powers of w, with no approximate arithmetic. The [verify.js](verify.js) code independently replays both.

**Why these charts prove good reduction of the Jacobian.** Each chart, smooth along its special fiber, defines a divisorial valuation with residue function field of geometric genus one. The valuations are distinct: in the first chart v_w(x)=v_w(4)=4 (its correction has value5), in the second v_w(X)=1 so v_w(x)=−1. After any finite extension yielding a stable/semistable model, and passage to a geometric residue field, the generic components of both chart reductions still give distinct positive-genus divisorial valuations. A valuation centered at a closed point of a regular proper surface model can appear as a component after blowups, but those exceptional curves have geometric genus zero. Therefore both valuations appear as positive-genus components of the semistable model, and neither is lost on passing to the stable model. This can also be expressed by dominating both models with a common regular model. The arithmetic genus is two; hence the two genus-one components account for its entire geometric genus and the dual graph has no cycle. The stable fiber has compact type, so the Jacobian has good reduction over the chosen extension.

Both component function fields are given by smooth equations in charts defined over the original K_w. Inertia in the extended stable reduction fixes each valuation and acts trivially on its residue function field over Fbar2, since inertia fixes residue constants and the coordinates of the chart are defined over K_w. On the cohomology of a compact-type reduction H¹ is the direct sum of the component H¹'s. Thus the inertia action on the whole prime-to-2 Tate module is trivial, not merely scalar, by the good-reduction specialization over the extension. Néron–Ogg–Shafarevich proves good Jacobian reduction already over K_w. The Frobenius polynomial is (1+2T²)² and its rank-two trace is 0, matching the Bianchi datum.

## 2a. Independent dyadic check for D228

The analogous direct dyadic certificate works even for the D228 models that already have the independent Livné proof in v34. Write K=Q(w), w²=−57, uniformizer π=1+w, residue w=1, and use the label-b twist T=26(3−w)F from v33. Set H=w+π Z. The two charts are
- x=2+π³Z, Y=y/π⁵. T₁=T(2+π³Z)/π¹⁰ mod8 is [(3,4),(2,6),(0,2),(4,0),0,0,0].
- X=1/x=πZ, Y=y_inv/π². T₂=X⁶T(1/X)/π⁴ mod8 is [(7,0),(2,2),(4,2),(4,0),0,0,0].

They are integral and H² mod8=[(7,0),(6,2),(0,2),0,0,0,0]. Complete the square via Y'=(Y−H)/2. The reductions are Y'²+Y'=Z³ and Y'²+Y'=Z³+Z²+Z (the latter is changed to Z³ by translating Y' by Z). Both elliptic curves have three F2 points, trace0. Distinct x-valuations +2 and −1 exhibit two distinct genus-one components over F2, so the same argument proves good Jacobian at2. All other D228 twists differ by unramified quadratic chars at this place: K_2=Q₂(i), since 57 is a Q₂-square, so −1 gives the trivial extension and 3 is the unramified quadratic squareclass over K_2 (via −3). Thus all four D228 models have good dyadic Jacobian reduction, independently confirming their level.

## 3. Exact conductor and newspace

Our candidate has division-QM B10. At the place over3 its modular local component is principal series (v29–30; even just the prime-to-residue-characteristic versions plus the known two distinct Schur division primes suffice). The two inverse inducing inertia characters have orders among 1,2,3,4,6 from rational traces, and the nontrivial residual cubic part at coefficient 2 has conductor exponent exactly 2 by the ray computation. Reduction mod2 preserves that odd-order part. At residue characteristic 3 a quadratic part is tame and has conductor exponent at most1, so the full character has conductor exponent 2; the rank-two local conductor is exponent4. With the dyadic good-Jacobian certificate above and the previous odd-place checks, the rank-two conductor ideal is p3^4=(9), norm81, for every twist. Their modular representations therefore belong to the rational weight-two, trivial-character newforms at level 81.1 over K.

## 4. Identification using the published rational homological computation

Cremona–Thalagoda–Yasaki, *Bianchi Modular Forms over Imaginary Quadratic Fields with arbitrary class group*, arXiv:2502.00141v2, §3.2 discusses computation of all principal eigensystems by commuting Hecke matrices, §3.4 rational homological eigenforms and discarding those with nonsquare full eigenvalues, and §5/Table7 covers all levels of norm ≤100 for 121≤|disc K|≤1000. The exact input field here is |disc K|=408, norm81. The source file
https://github.com/JohnCremona/bianchi-data/blob/73d00de01edf963b8ed144f0ac8a9f9460155a96/newform-data/2.0.408.1/81.1
has Git blob 0016ea87f316b411442a7d19b6430fb0929cb13a and begins
```
2 15
1 0 1 0 10 2 1 2
25
```
In John Cremona's bianchi-progs implementation code/newforms.cc, blob b85cbf743e11eb102e600fd7309781db8b7c2e5f, functions read_from_file() and output_to_file(), the first line encodes n1ds (number of rational new homological eigensystems) and n2ds (dimension of remaining nonrational homological eigenspaces). For class-group 2-rank nonzero, the next line contains new1dims and new2dims organized by quadratic self-twist; the first entry of each is the non-self-twist part. In particular the computed rational count consists of one non-self-twist rational principal eigensystem and one self-twist rational principal eigensystem. The paper's Theorem 3.1 identifies full eigensystems matching one principal eigensystem up to unramified class-group twists; with trivial central character these twists here are the four quadratic characters of Cl(K)=C₂². The output code lists all such unramified twists (modulo self-twists). The full newspace dimension is 56 (dims/dimtabnew.102.1-100, blob 09fe6459200b149147914ed0cb16ea6d2ac75eba); we do not confuse this dimension with the number of rational newforms.

The four constructed surfaces are non-CM and their trace fields are rational: the geometric trace of Frobenius is two copies of the rank-two constituent, so each arithmetic constituent trace lies in Q and is an algebraic integer. They have no nontrivial quadratic self-twist because the rank-two representation stays absolutely irreducible over every finite extension. Consequently, **using the published rational principal-eigensystem enumeration**, all four must lie in the sole rational non-self-twist orbit. The public list contains exactly that four-element orbit with labels a,b,d,e. The pairs of exact signed traces at (23,w−17) and (37,w−34) are, respectively:
a=(−3,−5), b=(−3,5), d=(3,−5), e=(3,5).
Our explicitly twisted curves give precisely these four patterns, so each label is distinguished within the orbit. This is a computational identification via the published eigensystem computation and the proven exact level, rather than a finite trace match in an unbounded space. The remaining independence caveat is that we have adopted the authors' enumeration and have not replayed their Bianchi homology. An independent comparison would remove that dependence; the D408 Livné test set has been constructed, but the public file has only 25 Hecke values, insufficient for that test alone.

## 5. Sources and scope

- [Our v33 equations, modularity and odd local checks](../v33-two-D10-level81-candidates/); [v34 exact Livné proof for D228](../v34-D228-exact-global-identification/).
- Cremona–Thalagoda–Yasaki https://arxiv.org/abs/2502.00141v2, §3.2, §3.4, Table7.
- https://github.com/JohnCremona/bianchi-progs/blob/db34999c07ab3c380130c4c80e117ebd5a3159c7/code/newforms.cc, raw rational data format and output routine; pinned raw data above.
- Néron–Ogg–Shafarevich, stable reduction and compact type; the dyadic calculation gives explicit genus-one charts so does not depend on assuming good reduction from invariant valuation alone.

These examples address the concrete inverse problem and show the local normalization needed at residue characteristic 2. They are known twisted-base-change automorphic systems, and do not establish the general reverse conjecture or novelty of all equations in the literature.
