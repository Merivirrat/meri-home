# QM22: uniform rational pencil, completing the three genus-zero cases

For rational finite t put

    F(t)=−(440001t²−8800t+55), K_t=Q(√F(t)).
    X = [−t(2−200t) ± √F(t)]/[1+(2−200t)²],
    Y = (2−200t)X+t, Z=1.

**Theorem.** These two conjugate marked points on X_22 yield a joint projective mod-3 image A4² over K_t(ζ3) outside **one globally finite** set of rational parameters. When B_22 splits over K_t they are actual K_t-defined fully marked non-CM QM22 surfaces with genuine rational Bianchi systems (parallel weight two, trivial center, not twisted base change, no elliptic realization). The eligible parameter density is 17/24 for integers and 29/36 for primitive rational height. Together with v314 and v316 this gives such a uniform rational-pencil theorem for every maximal-order genus-zero discriminant D=6,10,22. It does not solve the inverse occurrence conjecture.

## 1. The explicit marked coordinates, branches and pencil

In [Genao–Phillips–Saia–Santens–Yin, §5.5](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/counting-points-on-some-genus-zero-shimura-curves/778AEFCE4EBB55AEA844AA66E40E7C33), the weight-four generators on the full marked curve obey f_(4,1)²+11 f_(4,2)²+11 f_(4,3)²=0. The canonical conic coordinates are [X:Y:Z]=[11 f_(4,2):11 f_(4,3): f_(4,1)]. The relation r4 gives f_(6,4)/f_(6,1)=f_(4,3)/f_(4,2); the same article identifies the Nualart Riera star parameter T=−f_(6,4)²/f_(6,1)². Hence T=−Y²/X² on the marked conic X²+Y²+11Z²=0. By their Lemma 5.8/Table 5 and [Nualart Riera, ch. 4 §4.2–4.3, elliptic cycles of X(22,1)+](https://diposit.ub.edu/server/api/core/bitstreams/73a6f3dd-8a7d-4ca7-b48b-4e87c2de893c/content), the star elliptic values T=1 and 27/16 arise from CM orders of discriminants −4 and −3, with star stabilizer orders 4 and 3, respectively. The other two star branch values have order 2. On the marked curve the corresponding elliptic points are exactly

    [1:±i:0] (order 2), [4:±3√−3:±1] (order 3).

Indeed T=1 yields the two points above a degree-two ramified star fiber; T=27/16 yields all four unramified preimages. The remaining star order-two points ramify and have trivial marked stabilizer. The marked count also follows by the classical formula e₂=2,e₃=4. This identifies the specified points in the same conic coordinates, not merely their CM fields.

Take the rational center O=[1:2:200]. No line through a pair of these six points passes through O. The same-field pair-lines are Z=0 for the first pair and, for the four order-three points, X=±4Z or Y=±(3√−3/4)X or Y=±3√−3 Z. Each is avoided. A mixed pair-line has equation Y=±i(X∓4Z)±3√−3 Z, and a rational point on it would have Z=X=Y=0 by linear independence of 1,i,√−3. No tangent at a branch point contains O: at an order-two point the tangent equation is X±iY=0; at an order-three point it is 4X±3√−3Y±11Z=0. The projection t=(2X−Y)/(200X−Z) therefore separates all branch points and is unramified at them. Set Z=1 and solve the conic after using Y=(2−200t)X+t. This gives the displayed F and points. At t=∞ the fiber lies in Z=200X, with field Q(√−440001).

## 2. Mod-3 wreath proof and the constant-field exclusion

The marked regular level-3 line normal cover has geometric group A4 over k=Q(ζ3), by strong approximation and determinant, as in v308/v316. Its two order-two and four order-three inertia groups retain their orders modulo 3 (trace zero for the former up to central lift, torsion-free principal congruence at 3 for the latter). The pullback by the duality w of the pencil has disjoint ramification, hence both covers have trivial common normal subextension on the geometric conic; an unramified extension of the projective line there is trivial. Their product is regular with H² over k(X_22). Above the two projection branch values the product is unramified, so inertia gives an involutive swap lift; over k(t) the group is W=A4≀C2 with two swaps, two single-factor order-two inertia classes and four single-factor order-three classes.

Crucial: no rational fiber field equals k. Put A=440001 and Q=440005; A≡1 mod5, v₅(Q)=1. If F(t)=−3s², completing the square yields

    (At−4400)²−3A s²=−11Q.

This would express a number of odd 5-adic valuation as a norm from the unramified quadratic Q₅(√(3A)), impossible since 3A≡3 mod5. The infinity fiber is also different from k since −A≡4 mod5 is square while −3 is not. Consequently all rational specialization groups in W surject onto C2.

The six subgroup types exhausting deficiency, including the C3 quotient graphs particular to A4, are proved in v316. The coset action script from that note also computes the two extra order-two contributions for this signature. The six genera (V4 product, C3 product, diagonal and antidiagonal C3-quotient graphs, inner and outer full graphs) are **7,15,3,2,15,14**, all at least two. They follow from 2g−2=−2d+2(d−c_swap)+2(d−c₂)+4(d−c₃). Every deficient specialization lies under a k-point on at least one of these fixed high-genus quotients. Faltings over k bounds the union of rational parameters by a single finite set as the quadratic field varies.

## 3. Exact local fractions

The field is imaginary since F is negative; 11 cannot split because its marked conic point splits the conic Brauer class (−1,−11) ramified at 11 and ∞. The extra B_22 splitting criterion is that 2 not split, i.e. F not a square in Q₂.

Rewrite F(t)=−[t²+11+11(2−200t)²]. On integral t this is 1−t² modulo 8. Hence even t≡0 mod4 is split at 2, even t≡2 mod4 nonsplit. For odd t, the polynomial F has two distinct 2-adic integral odd roots r1,r2: its leading coefficient is an odd unit and its discriminant divided by 4 is −11Q≡1 mod8. The quadratic formula gives v₂(r1−r2)=1, so their residue classes modulo 4 are distinct. On the unique closer-root class, n=v₂(t−r_i)≥2 and v₂(t−r_j)=1 for j≠i. Thus v₂(F(t))=n+1, even precisely when n is odd. Conditional on a fixed odd residue class mod4, Haar probability of exact n is 2^(−n+1); summing over odd n≥3 gives 1/3. In these disks the normalized odd unit of F is uniformly distributed modulo 8: write t=r_i+2^n v, v odd; the other normalized difference is (r_i−r_j)/2+2^(n−1)v, constant mod8 for odd v if n≥3. Therefore the probability of square among odd t is (1/3)(1/4)=1/12. Among integral t the split fraction is (1/4)+(1/2)(1/12)=7/24.

If t is nonintegral, u=1/t∈2Z₂. Then F(t)/t²=−[1+11u²+11(2u−200)²] is 3 modulo 8 for v₂(u)=1 and 7 for v₂(u)≥2; never a square. Thus rational-height primitive pairs have split fraction (2/3)(7/24)=7/36. As before local Haar fractions equal natural densities by congruence counting of integer or primitive rational pairs; remaining arbitrarily deep disks at the two 2-adic roots have vanishing measure. This proves the claimed eligible 17/24,29/36. The symbolic discriminant and convergence of exact dyadic counts are reproduced in check.py. The finite exceptional group locus has no effect on these densities.

## 4. Automorphy and scope

Apply the full-marking descent and mod-3 automorphy lifting argument of v308 and v316 to each eligible, full-image conjugate pair. The A4² product excludes projective conjugacy and CM, Jordan supplies the model over K_t, full division QM gives potentially good reduction and the height-two dimension-one Morita 3-divisible summand, and Caraiani–Newton gives modularity under the displayed residual conditions. There are infinitely many distinct fields by integral Hilbert irreducibility in an eligible progression, e.g. t≡2 mod4. The theorem is about this explicit pencil, not all quadratic points on X_22, has no effective list of exceptions, counts parameters rather than packets by conductor, and adds no frozen catalogue labels. We claim no established worldwide priority.
