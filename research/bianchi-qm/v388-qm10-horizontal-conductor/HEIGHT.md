# Constructing a small generic parameter for every represented field

Let n be any positive squarefree integer passing the main note's exact test. For K=Q(√−n), the smallest ordinary multiplicative height H(t)=max(|a|,b), t=a/b in lowest terms with b>0, among finite t inducing K and avoiding 0 and 1 satisfies
\[
 \sqrt{n/158}\ \le H_{\min}(K)\ \le 214\sqrt n .
\]
Any *fixed* larger exceptional set may be avoided at the cost of a different absolute upper constant. In particular membership does not become ineffective on removing the three deficient specializations of the joint projective image.

**Construction.** Put 102n=d²q with q squarefree and d|102. In L=Q(√−53), all primes dividing q are split or ramified, including 2,3,17,53 when present. Choose one prime ideal over each such prime and take their product J of norm q. Existence of the conic point gives q as a rational norm from L. Indeed the Hilbert symbols are symmetric, so (q,−53)_v=1 at all places; equivalently, q is represented by the rational form X²+53Z². For a witness α of norm q, the fractional ideal (α)/J has norm 1 as an ideal of Q. Its exponents vanish at inert and ramified primes, and at each split pair are opposite. Thus (α)/J=I/conj(I) and [J] is a square in the ideal class group. This proof works for either orientation of each split prime. It does not require knowing α computationally.

The square group in Cl(L)=C6 has three elements. Either prime of L above 3 represents an inverse of the other and is a generator of C6; this can be checked in certified PARI/GP and independently: an ideal of norm 3 cannot be principal, nor can its square be principal because X²+53Z²=9 forces Z=0 and then the ideal above 3 is not equal to its conjugate. Its class therefore has order 3 or 6, either of which makes its square generate the square subgroup. (To deduce C6 without PARI, reduced primitive positive forms of discriminant −212 are (1,0,53), (2,2,27), (3,±2,18), (6,±2,9).) Consequently one of O_L or the two ideals of norm 3, call it A, makes J A² principal. Without the sharper bound, Minkowski already gives an inverse square-root ideal of norm ≤9. Write a generator of J A² as x+z√−53, with x,z integral since O_L=Z[√−53]. With c=N(A)≤3 we have x²+53z²=q c². Set
\[
 t=(z+5x)/(51z),\qquad y=10c/(dz).
\]
For z≠0, -F(t)=ny². If t is not exceptional, reducing this fraction gives
\[
 H(t)\ \le\ 3\sqrt q\cdot\max(5+1/\sqrt{53},51/\sqrt{53}) <214\sqrt n .
\]
If z=0, then q=1 and n=102. If t=0 or 1, its squareclass shows n=13 or 6. These three fields respectively admit finite generic t=−43/17, −2 and 31/16 (for n=102,13,6); these all meet the stated bound. More generally multiply the generator by any of finitely many fixed rational norm-one elements distinct modulo ±1. Their projective slopes are all different; choose more than the size of the excluded set and clear their fixed denominators. This keeps the O(√n) bound. For the converse, primitive t=a/b yields n as the squarefree part of 2(51a²−2ab+26b²), which is at most 158H(t)².

**Counting consequence.** The number of *distinct fields* arising for H(t)≤B is of exact order B²/√log B, both unrestricted and after requiring QM10 eligibility, by this two-sided comparison with the discriminant-ordered theorem. Thus the mean number of distinct rational parameters per represented field among all rational parameters of height ≤B has order √log B. In the eligible subfamily use positive parameter density in v316. These are order estimates, not sharp constants in the height ordering.

**Replay.** From this directory: gp -fq height.gp; stderr must be empty. The GP proof certifies Cl(L), finds principal generators, tests all 4428 represented squarefree n≤50000, checks the conic identity exactly and reports the largest ideal norm actually used (3). It uses four fixed norm-one rotations for convenience; its coarse assertion allows the fixed denominator of those rotations. The sharper 214 estimate follows from rotating only the three listed exceptional fields as in the proof.

Independent review: certified GP replay reproduced all 4,428 witnesses with empty stderr. The three exceptional parameters were checked by exact rational squares independently. The proof gives the stated explicit bound even though the replay uses a coarser bound after rotations.
