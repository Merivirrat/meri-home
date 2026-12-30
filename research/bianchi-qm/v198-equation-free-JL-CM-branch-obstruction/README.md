# v198 — Equation-free Jacquet–Langlands and CM branch criteria: fourteen more discriminants

This version adds 14 full level-one discriminants to the 53 of v197, for **67 total**: D=129,161,166,183,237,770,798,858,870,910,1122,1190,1290,1302. The new method does not require explicit equations for either X_D or its hyperelliptic intermediate quotient. It uses exact modular-symbol ranks and Hecke determinants, Ogg CM fixed-point counts, and in D183 the CM class-group reciprocity action. The input classical theorems are cited below. The complete selected calculations were independently replayed. This excludes those full division QM geometric branches by v195; it is not a reverse occurrence theorem or a worldwide priority claim.

## 1. Identifying hyperelliptic intermediate quotients without equations

Let W_D be the full elementary abelian Atkin–Lehner group of the level-one curve X_D, and suppose the invariant differential space for W_D is zero (equivalently the star quotient has genus zero). For any nontrivial sign character chi:W_D→{±1}, put W=ker chi and Y=X_D/W. Then Y→X_D^* has degree two. If g(Y)≥2, the nontrivial residual AL involution is the hyperelliptic involution. This follows directly from the degree-two covering of a geometrically rational curve, no chosen rational coordinate required.

Ribet's Atkin–Lehner-equivariant Jacquet–Langlands isogeny (as stated explicitly in [Padurariu–Saia, Theorem 2.4, p.6](https://arxiv.org/pdf/2509.25368#page=6), citing Ribet/BD/HPS) identifies the differential signs on X_D with minus the classical w_p signs at each prime p|D. Thus on the plus weight-two modular symbol space at squarefree level D, group the simple newform factors according to the vector
```
chi_i(w_p)=−msatkinlehner(M,p,S_i)[1,1].
```
The exact central period functional evaluated at all basis symbols of a rational simple eigenspace is nonzero if and only if the central Hecke L-value of that factor is nonzero; its embeddings conjugate. When all relevant central periods are nonzero, Kolyvagin–Logachev yields rank zero for J_Y. Taking the determinant of (q+1)I−T_q on the indicated simple factors gives the exact #J_Y(F_q) for good q, since the isogeny identifies their rational Tate modules. One needs neither the actual polarization nor an integral isogeny to compute these good-place orders.

For torsion, prime-to-q injection into the reduction at each q gives an upper bound N. The implementation first takes the gcd of all orders, then only corrects the q-adic valuation for the exceptional reduction characteristic q using the gcd with that particular prime excluded. This is sharper than indiscriminately taking lcm of all omitted-prime gcds. If N≤2, J_Y(Q) is killed by 2.

## 2. Rational 2-torsion lower bound from disjoint CM blocks

When N is larger, Ogg's fixed-point count (see [Padurariu–Saia, Proposition 2.3, p.5](https://arxiv.org/pdf/2509.25368#page=5), citing Ogg 1983) gives a model-free lower bound for J_Y(Q)[2]. For each m|D with chi(w_m)=−1 the fixed points of w_m in X_D give a block of branch points of Y→X_D^*. These blocks are disjoint, since the stabilizer of a geometric point under a finite group of automorphisms of a smooth curve in characteristic zero is cyclic (the tangent action is faithful), and W_D has exponent 2. The stabilizer of a fixed point of w_m is exactly <w_m>, so W acts freely on its fixed-point set. Thus the block size is #Fix(w_m)/|W| and each block is Galois stable. Every hyperelliptic branch point is in one of these blocks: its lift is fixed by an involution in the nontrivial coset.

For N=1 the fixed-point count is a sum over CM orders of discriminants −4,−8 for m=2; −m,−4m for m≡3 (mod 4); −4m otherwise. If d is the discriminant of the order, D_K its fundamental discriminant, c its conductor, the number for that order is h(d) times the product over p|D/m of (1−(D_K/p)) if p does not divide c, and zero if p divides c. At a maximal division order an optimally embedded quadratic order must be maximal locally, justifying the conductor condition. In the script the total block sizes are checked equal to 2g+2 independently by Riemann–Hurwitz.

For k nonempty branch blocks, stable even unions modulo the total branch set yield a rational 2-torsion subgroup of dimension k−1 if all block sizes are even, k−2 otherwise. This is the classical identification of hyperelliptic J[2] with even branch subsets modulo complement. If 2^r=N, this saturates the entire upper bound and proves J_Y(Q) is killed by 2.

## 3. From the quotient to all quadratic points

This applies just as well to higher genus hyperelliptic Y. For a quadratic image Q downstairs, the trace divisor E=Q+Q^c has a rational class in Pic². If J_Y(Q) is killed by2 its class is invariant under the hyperelliptic involution h. If E is in the hyperelliptic pencil (the only moving degree-two linear system), Q and Q^c exchange. Outside that pencil the effective representative is unique, so h(E)=E, hence the two points either exchange (star rational) or are both fixed. In the latter case any lift upstairs is fixed by a nontrivial AL involution in the nonidentity coset and hence is CM. Thus non-CM quadratic points upstairs always give a rational star image. This requires no model and no numerical height cutoff.

## 4. Thirteen exact sign computations

The sign vectors below are indexed by the increasing primes dividing D; each row chooses one sign group and hence W. The observed all-plus star eigenspace is zero independently of the enumeration of candidates from the [pinned star list](https://api.github.com/repos/fsaia/GenusAtMost2/git/blobs/07020081f41db3288adb7dec5d1646b954a49e19).

|D|chi|g(Y)|upper torsion N|block lower rank r|
|---:|---|---:|---:|---:|
|129|−,+|2|1|0|
|161|−,+|3|2|0|
|166|−,+|2|1|0|
|237|−,+|2|1|0|
|770|−,−,−,+|3|4|2|
|798|+,−,+,+|2|4|2|
|858|−,+,−,−|2|2|1|
|870|−,−,+,−|2|4|2|
|910|−,−,−,+|2|4|2|
|1122|−,+,+,+|2|4|2|
|1190|+,−,−,−|2|1|0|
|1290|+,−,−,−|2|4|2|
|1302|−,−,−,+|2|4|2|

The attached branchscan.gp and large.gp/log contain every exact central-symbol vector, Hecke-determinant output, prime-specific torsion bound, block count and Riemann–Hurwitz validation. None of the selected eigenspaces has a zero central-period functional; for D237 the first basis coordinate vanishes, the second does not, so all basis coordinates are tested, not just the first.

## 5. D183 — CM reciprocity gives a finite reduction exponent-two certificate

Y=X183/<w61> has genus 3, selected sign (−,+). Exact modular symbols give rank zero, finite order upper bound 4, and #J_Y(F11)=1396. In this case all eight hyperelliptic branch points come from w183, in two blocks corresponding to discriminants −183 and −732, class number eight each. Ogg's count and [González–Rotger §5 Theorem 5.8 and Lemma 5.9](https://arxiv.org/pdf/math/0612732#page=16) identify the CM sets as simply transitive class-group torsors, and w61 with Artin action of the ideal at 61. The two quaternion primes 3,61 are ramified in the CM field and prime to the order conductor, so there is no orientation splitting; class group computations and the trivial stabilizer of w61 on w183 fixed points give nontrivial order-two translation. Passing to Y therefore gives two C4 torsors of branch points.

Both quadratic orders have class group C8. Prime 11 splits; in the two orders the prime form over 11 has order exactly 8 (fourth powers respectively Qfb(3,3,16) and Qfb(3,0,61), nonprincipal, eighth powers principal). The Artin symbol is a generator even if inverse arithmetic convention is used. Therefore on the two C4 branch blocks Frobenius at 11 has permutation cycle type (4,4). This is explicitly checked using exact GP quadratic form arithmetic in d183.gp/log; the Galois module J[2] at good odd 11 specializes faithfully.

For two four-cycles, the first full four-cycle gives one even stable class, and selecting alternating points in both four-cycles gives a second independent class, sent to its complement by Frobenius. Thus J(F11)[2] has order at least 4. Since v2(1396)=2, the finite 2-primary group is killed by 2, and rational 2-primary torsion injects. This gives the same rational-star criterion, without a model for Y. All 14 new discriminants are proved.

## Reproduction and context

Use PARI/GP 2.17.2, e.g. gp -fq -s 400000000 branchscan.gp, and similarly large.gp and d183.gp. Classical prior work supplies equivariant JL, Ogg fixed counts, CM reciprocity, and hyperelliptic branch descriptions; the above selection and exact screening of new rank-zero quotients is the project's deduction. No full priority claim. The broader 85 genus-zero level-one star list is a candidate set, not asserted solved in full here. 
