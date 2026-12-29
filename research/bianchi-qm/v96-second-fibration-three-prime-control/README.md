# v96 — Second elliptic fibration, Weil-reciprocity norm lifting, and joint full Euler factors at 5 and 13

29 December 2026. Ordinary Dot research and independent replay. This bypasses the precise *regular multiplication orbit* obstruction at 5 established in v95. The new positive construction uses a different elliptic fibration of the same parameter K3 and tracks the missing norm constraint by Weil reciprocity. We also find a common seven-operation word yielding the full local rank-four Euler polynomial at both 5 and 13 on one F-rational model. No claim of global realization or universal conjecture, exact rank18, or a new classification of geometric elliptic fibrations.

## 1. Second fibration

Use K,F,E=FR as in v90–v95. The parameter surface has
```
Tr(x)=z²+3, N(x)=(z²−1)².
```
The separate norm constraint is N(A)=(z−1)². We keep a witness B∈E with N(B)=z−1 and set A=B². This is not an additional restriction: v94 explains why a norm witness exists whenever the squared norm equation does, and all A with the same norm yield F-isomorphic norm double planes by Hilbert 90.

Set U=x/(z²−1). Then Tr(U)−4N(U)=1. This is a cyclic cubic form of a four-nodal Cayley cubic, and the parameter surface is its double cover by the square relation. Fix the projective direction [v] in the trace-zero plane of E/F, and write U=a+bv. With c=S₂(v), n=N(v), t=(a−1/2)/b, expanding the norm gives
```
4N(a+bv)−3a+1=4[(a−1/2)²(a+1)+acb²+nb³].
```
Eliminating a and b and using N(U)=1/(z²−1) gives the genus-one fiber
```
D(t)=n−2ct−8t³=N(v−2t),
Y²=(6ct+9n)D(t),
z=Y/D(t),
x=[4n−8t³−4(3t²+c)v]/D(t).
```
For example one checks Tr(x)=z²+3 directly; the norm follows either from the elimination or by expanding N(x) with the cubic identity v³+cv−n=0. Conversely take v=x−(z²+3)/3, t=(9−z²)/6 on the indicated affine open. For other scalings v, the corresponding t scales identically, and the formulas give the same x,z. The three roots of D are v_i/2. The fourth root t0=−3n/(2c) is distinct generically because D(t0)=n(4c³+27n²)/c³ and the separable cubic has nonzero discriminant. Thus the fibration has a rational zero O=(t0,0), unlike the first fibration of generic index 3 in v94. It is defined over F; all coordinates use trace, norm, and the F-defined direction in E. The same geometric K3 has 52 classified elliptic fibrations in Bertin et al., [arXiv:1501.07484](https://arxiv.org/abs/1501.07484); we make no claim of a new geometric fibration type. The specific formula/descent is used here for this inverse problem.

For arithmetic calculations use u=1/(t−t0), W=Yu², G=6cD(t0), and X=Gu, Z=GW. Then
```
Z²=X³+6cD'(t0)X²+G·6c(−24t0)X−48cG².
t=t0+G/X, Y=GZ/X².
```
For the second-fibration operation Bop, take [−2] via the negative of the usual tangent-and-chord double: slope l=(3X²+2gA X+gB)/(2Z), Xn=l²−gA−2X, Zn=Z−l(X−Xn). Recover x',z' by the displayed inverse.

## 2. Norm lifting on the second fibration

The square relation on this fiber is
```
z²−1=8N(t+v)/D(t).
```
Hence h=z−1 has simple zeros Q0=(−v,D(−v)) and its E/F conjugates, and simple poles Q∞=(v/2,0) and its conjugates. Indeed at a root of D the ramification parameter has Y of order one and D of order two; at infinity z tends to zero. The zeros at t=−v_i on the z=+1 sheet are simple generically. Thus div(h)=sum Q0_i−sum Q∞_i, and h(O)=−1.

For input point P and output P'=[−2]P, the affine tangent function g=Z−Z(P)−l(X−X(P)) has divisor 2[P]+[P']−3[O]. Weil reciprocity, for the disjoint-support generic points, gives
```
h(P)^2 h(P') / h(O)^3 = N(g(Q0)/g(Q∞)).
```
If N(B)=h(P), define the next witness by
```
B' = −g(Q0)/(g(Q∞) B²).
```
Since the cubic norm of −1 is −1, N(B')=h(P'). This is an explicit F-rational lifting of the operation to the norm-plane equations after taking A'=(B')² and C'=x'/sigma(A'). All denominators must be checked; the finite certificates below use regular inputs at every step. The generic operation is a rational map on the parameter surface that preserves existence of the norm witness. The first-fibration operations [m]P+2-torsion (m≡1 mod3) preserve z and B, as established in v94.

## 3. Full local polynomial at 5, independent replay

The target at the two primes of K over 5 has rank-two traces 1 and 2. F/K residue degree3, R splits in F125. Their degree-three powers have traces −14 and −22 and determinant125. Hence target tensor trace 308, power-two trace (196−250)(484−250)=−12636.

In the v95 encoding a+5b+25c for F125=F5[theta], take v91 q=theta (5). Our independent calculation uses the direction v=x−(z²+3)/3 rather than the unit conic direction of the original formula; these differ by scaling. The input z=89, x=(45,109,74), B=(16,60,124); in the second fibration the scaled data are
```
v=(59,18,83), c=77, n=47, t=84, t0=38,
gA=109,gB=24,gC=59, P=(14,71), [−2]P=(13,110).
```
The inverse gives z'=30, x'=(28,10,17), B'=(24,11,42). N(B')=z'−1, actual A'=(36,121,52), C'=(70,26,117). All 20 line minors and the two signed tangency relations and splitting scalars are checked in local5.py/second5.py. The canonical A=(118,1,1), C=(28,10,90) yields an F125-isomorphic norm model. The exact rank-four trace is +308 for both.

We independently count both actual and canonical models over F15625=F125[sqrt(2)], using the character of a+b sqrt(2) as chi(a²−2b²). The unnormalized six-line character sum on the affine chart equals 18614 for both, so the trace is 18614−2·15625 = −12636 (the conic signs at degree two are both positive). At degree one their signs are both negative, and S=58. Newton and reciprocal pairing give e2=(308²+12636)/2=53750; e2≠0 forces determinant sign +. Therefore the entire polynomial of the 4-dimensional complement of the known 18 classes is
```
T^4−308T^3+53750T²−4812500T+244140625.
```
It is exactly the target tensor polynomial at both places above 5. The second operation was not among v95's excluded multiplication-orbit maps; this does not contradict that theorem. See second5.py (actual witness), cube5.cpp (degree-two direct character count), and their outputs.

## 4. A common seven-operation word yields two full Euler factors on one model

Define operation codes 0..3 to be the first-fibration [−2] with respectively no shift, T0,T1,T2; 4..7 to be first-fibration [4] with those respective shifts, and 8 the second-fibration [−2] with norm witness from §2. Every first multiplier is 1 modulo3. Words are executed left to right.

We computed finite transition graphs on (z,x) from all regular seed residues at 5 and 13 (including infinity), retaining smooth z and valid affine outputs. For finding words, the B witness is projected away; the tangent-evaluation condition is checked when replaying a promising path. The graphs include 10628 states at 5, 27360 states at 13; a backward breadth-first search in their product from the specific 9 F125 full-Euler target states and 6 F169 full-Euler target states (orbits from §3 and v95) found the common word
```
4887838
```
for initial q=119 at 5 and q=17 at 13. This is a direct constructive word, not a claim of minimality among all possible operations. The search is limited to the specified codes and stops after ten seed-pair hits. Graphs are regenerated from source rather than published as large arrays.

Independent replay with actual B witnesses:
- At 5, q=119=4+3theta+4theta², word yields z=30, x=(28,10,17), B=(45,26,13). The same x,z as the full match of §3 and norm witness, so Hilbert 90 identifies the complete Euler polynomial.
- At 13, q=17=4+w in F169, word gives z=2, x=(6,9,8), a cyclic conjugate of the full-matching rational x=(12,8,6) of v95. All intermediate B witnesses verify their norms in the cubic field over F169, and the final norm model is isomorphic to the v95 control. Consequently full polynomial at 13 is (T²+217T+28561)(T−169)².

By CRT, q₂=4−25w+13theta+39theta² is one F-rational parameter meeting these congruences at every place of F over 5,13. Applying the same word using the specified rational formulas over F gives one compact norm-plane model, with nonvanishing denominators witnessed by the local replay and regular reduction at both residue characteristics. On the entire corresponding coset the two *full* Euler factors agree. This is not a global realization, and rank of the individual model in characteristic zero is not asserted.

## 5. Attempting the third local constraint at 59

We use the same word over the split R residue algebra in F59² and check actual B witnesses, then all line/tangent tests and Hasse congruence, and exact point counts for Hasse survivors (as in v93–95). The bare word yielded 504 regular cyclic/conjugation representatives,20 Hasse survivors, zero ±256 traces.

The final local first-fibration point has exact order60 in the first component at 5, and order6 in the cubic field at 13 (direct finite group additions). Thus following the word by [m] in the first fibration for m≡1 mod60 preserves both full local states (and automatically m≡1 mod3, so cyclic descent is valid). We run a cached scan of such m at 59, using the actual norm witnesses. This searches for a third *trace* match only, not the full local polynomial at 59.

The finite scan found no hit for m=1,61,...,1081, but at **m=1141** there are four hits, all −256. Representative q=135 (=17+2w in F59²) gives z=3039, x=(2071,3397,1063), B=(3366,359,3408). An independent replay in both actual A=(2824,108,3306), C=(3378,617,2459) and canonical norm coordinates gives the same exact trace −256, Hasse norm39. Since 1141≡1 mod60, it preserves the two full matching points at 5 and13. This is one joint three-prime control, not a juxtaposition of unrelated local models.

### Explicit CRT parameter and sign

Take **q₃=784−1650w−767theta+1534theta²**. Direct congruences are q₃≡4+3theta+4theta² mod5, q₃≡4+w mod13, q₃≡17+2w mod59. Starting from v91 at this q₃, perform the word 4887838 and then first-fibration [1141] without a shift. Every operation is defined over F with the norm witnesses as above, and the local receipts certify the relevant denominators and smooth regular configurations. A chosen scalar twist gives the desired sign at 59 without changing the two complete factors: multiply the product of norms in the double-plane equation by δ=5+4w. Its norm to Q is 329. At the two primes over 5 the values are 4 and1 in F5, so it is a square; at 13 the norm residue is 4, square; at 59 the norm residue is 34, nonsquare. The trace sign at 59 reverses, giving +256, while the full factors at 5 and13 are unaffected. This follows directly from multiplication of the character sum and both conic splitting scalars by the same square character. The model is an explicit compact norm equation over F, defined by these rational operations. It has verified **two full Euler polynomials and a third exact signed trace**, not three full Euler polynomials and not a global occurrence proof. No assertion of exact characteristic-zero Picard rank or of the complete 59 characteristic polynomial is made.

## 6. General second-fibration group-law closure (useful next step)

For any two generic points P,Q with norm witnesses, the secant (or tangent) g has divisor [P]+[Q]+[R]−3[O], R=−(P+Q). Weil reciprocity gives B_R=−g(Q0)/(g(Q∞)B_P B_Q). In this elliptic fibration inversion sends (z_R,x_R) to (−z_R,x_R), and N(x_R²/(z_R²−1))=z_R²−1. Thus B_{−R}=−x_R²/((z_R²−1)B_R) is an explicit norm witness for the positive sum. This proves preservation on the disjoint-support regular open for arbitrary rational additions and not just the negative-double map. It supplies further local adjustment mechanisms. Boundary cases with coincidences, poles or singular fibers need separate treatment. The next credible task is to finish the 59 Euler polynomial (e.g. via exact p-adic point-count machinery), then test further good-prime factors, while retaining both known complete Euler factors. The many free congruence choices are not proof of global occurrence.

## Replay

C++17 and Python 3. The graph CSV arrays are generated locally (not included as raw large files).

```sh
python3 second5.py > second5.log
g++ -O3 -std=c++17 cube5.cpp -o /tmp/v96-cube5
/tmp/v96-cube5 > cube5.csv
python3 graph5.py > graph5.csv
g++ -O3 -std=c++17 graph13.cpp -o /tmp/v96-graph13
/tmp/v96-graph13 > graph13.csv
python3 jointgraph.py > jointgraph.log
python3 replay_word5.py > replay_word5.log
printf '4887838\n' > words5_long.txt.test
g++ -O3 -std=c++17 oneword13.cpp -o /tmp/v96-word13
/tmp/v96-word13 > oneword13.csv
g++ -O3 -std=c++17 order13.cpp -o /tmp/v96-order13
/tmp/v96-order13 > order13.log
g++ -O3 -std=c++17 extend59.cpp -o /tmp/v96-extend59
/tmp/v96-extend59 4887838 > extend59.csv 2> extend59.log
g++ -O3 -std=c++17 replay59.cpp -o /tmp/v96-replay59
/tmp/v96-replay59 > replay59.log
```

base13.cpp and base59.cpp adapted from v95 helpers, local5.py unchanged v95 point-count helper. Graph13 and oneword13 use the same group formulas, but the first ignores B for exploration and the second requires actual norm identity at each B-step. Source and local computations have been reviewed and replayed internally, not externally peer-reviewed. This uses no extra 6.3 Work calls.
