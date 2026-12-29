# v97 — Complete p=59 Euler factor, exact Picard rank, and algebraic half-spin correspondence

30 December 2026. This is a continuation of [v96](../v96-second-fibration-three-prime-control).
The first two local matches from v96 are valid but its p=59 trace match is
NOT a full local match. We now prove exact geometric Picard rank 18 of the
constructed model and rule out potential isomorphism to the target.
A separate theoretical advance derives the prescribed rank-four
Kuga–Satake map using published results rather than a general conjecture.
No general Eichler–Shimura theorem, new geometric target match, or
worldwide priority claim is made.

The initial high-level proof and modular Cartier algorithm were proposed
in a GPT-6.3 Astra Ultra research turn; independent GPT-6.2 Astra Ultra
audit checked Artin–Tate and the Clifford argument. The root task
independently implemented and replayed the modular recurrence, then
increased precision to recover the character sum directly.

## 1. Concrete model and local data

Take the v96 actual p=59 second-multiplication replay
(q-parameter remnant 135, operation word 4887838, followed by [1141]).
The residue field is k=F_(59²), w²=-19; encode a+bw as a+59b.
The three coordinate axes and the three rows below are the six lines:

    D = [2824    1 3378; 1 2459 3306; 617 108 1].

The scalar twist is 5+4w, of norm 34 mod 59 (nonsquare).
The original conic splitting factors 316 and 1154 have respective
norms 31 and 42, both nonsquares. Thus both differences on the twisted
model are Frobenius-fixed and both differences become anti-invariant
on its opposite twist. All 20 triple minors are nonzero, independently
checked in verify.py. The v96 exact first character sum on the untwisted
model was -7218, hence the twisted four-dimensional trace is t=256.

Put q=59²=3481. The target and now-certified actual factors are

    Ptarget(T) = (T²+6706T+q²)(T-q)²
               = T⁴-256T³-22452450T²-3102044416T+146830437604321;
    Pactual(T) = T⁴-256T³-20447394T²-3102044416T+146830437604321.

The difference is 2005056 T². The model does not realize the target.

## 2. Efficient exact character sum modulo p^3 (and p^5)

We independently replayed the proposal in C++. On the affine torus
substitute Z=1 and put

    F = (2824X+Y+3378)(X+2459Y+3306)(617X+108Y+1)/(XY).

The original homogeneous branch polynomial has the same squareclass
on this torus, and all omitted coordinate points contribute zero
since all coordinate axes are branch lines. Over the quadratic extension
of k the twist scalar is a square. Use the unramified coefficient ring
R=(Z/p^a Z)[w]/(w²+19), sigma(w)=-w.

For depth d=4 let N=p^d-1 and z=F^(N/2) on the Teichmüller torus.
Then z mod p is the quadratic character. The polynomial

    H3(z)=(15z-10z³+3z⁵)/8

agrees with the character mod p³: H3(±1)=±1 and both first and second
derivatives vanish at ±1; zero residues contribute zero as well.
For precision 5 we used the truncated binomial series

    H5(z)=z*sum_{j=0..4} binom(-1/2,j)*(z²-1)^j
         =(315z-420z³+378z⁵-180z⁷+35z⁹)/128.

The same argument works modulo p⁵, including the zero residues
because N/2 >= 5. Orthogonality of the Nth roots of unity gives the
character sum S modulo p^a as N² times the corresponding combination
of coefficient sums C_k of F^(kN/2) at all exponents divisible by N.

Let n_s=(p^s-1)/2, b=(p-1)/2=29, Phi(F)=F^sigma(X^p,Y^p),
Delta=F^p-Phi(F), and let Lambda retain only exponents divisible by
p and divide them by p. Delta is divisible by p. A current term
P_j F^(k n_s-j), with P_j divisible by p^j, transforms by

    P'_ell = sum_{j+ell<a} binom(k*n_(s-1),ell)
             Lambda(P_j F^(bk-j) Delta^ell).

This follows by expanding (Phi(F)+Delta)^(k*n_(s-1)), dropping
terms divisible by p^a, and using Lambda(H G(X^p,Y^p))=Lambda(H)G.
Next stage uses F^sigma. Eliminate Delta^ell in each step by expansion:
the summands are
    (-1)^(ell-r) binom(ell,r)
     Lambda(P_j F^(bk-j+pr)) (F^sigma)^(ell-r), 0<=r<=ell.
Thus powers only up to 263 (precision3) or 497 (precision5) are needed.

For each k with d0=(k-1)/2, the lattice triangle of possible exponents
N(i,j) satisfies i,j >= -d0, i+j<=d0. Initialize P_0=X^iY^j, P_j=0
for j>0, run s=4,3,2,1 and take the coefficient of X^iY^j in the final
P_0. This extracts exactly the coefficient of X^(Ni)Y^(Nj).
Sum these over the triangle. At s=1 only ell=0 contributes.
cartier.cpp computes these sums by dense polynomial powers of the
three line products and sparse Cartier states, independently written
from the formula. It also replays the d=2 control.

Precision 3 (p³=205379):
    k=1:  6536 + 202901w
    k=3: 17333 + 190983w
    k=5: 59459 +  32863w
    S (depth 4) = 89903 mod 205379;
    S (depth 2) = 198161 = -7218 mod 205379.
On the quadratic extension the two differences each contribute q²,
so t2=S-2q² and t2 mod p³=89903. The target t2=44970436 has
residue 197814, and is already excluded without Artin–Tate.

For precision 5 (p⁵=714924299), the same direct computation yields
the exact S=65195046, because by the four-dimensional Weil bound
and two conic contributions |S|<=6q²=72704166 < p⁵/2.
Then t2=40960324 and e=(t²-t2)/2=-20447394. Poincaré duality
implies det=±q⁴, where the negative sign forces e=0; it follows
that the determinant is positive. Reciprocity fixes the remaining
coefficients as above. This second calculation does NOT require
Artin–Tate, ordinarity or any guess about half-spin models.

## 3. Independent three-candidate compression (mod p³ suffices)

For future filters the lower precision calculation is useful.
If det is positive write P(T)=T⁴-tT³+eT²-q²tT+q⁴.
Here e is nonzero mod p³ by Newton's identity; determinant positive
follows. For the actual twisted K3 and its opposite twist,
the known sixteen and eighteen divisor subspaces have negative-square
discriminants (absolute values 2^16 and 2^16*36, up to squares).
If P(q) is nonzero, Tate for K3 over finite fields gives exact
NS(Fq) rank18 for the actual model. Artin–Tate gives the positive
special value P(q)/q³ equal to |disc NS| times a square.
For the other twist, if P(-q) is nonzero, rank is 16, and there
are two -q difference eigenvalues contributing the factor 4;
the positive special value is 4P(-q)/q³. See Auel–Shaikh
[Artin–Tate refinement, eq. (2.2)](https://math.dartmouth.edu/~auel/papers/docs/AS_refinedAT.pdf).
There is no need to know the geometric Picard rank here.
If P(±q)=0, the corresponding square condition below holds with zero.
Since q is itself a square, we get the integer square conditions

    e+2q²+2qt = A²,    e+2q²-2qt = B².

The character residue implies p|e, so p divides A,B and q|e.
Let A=p u, B=p v. Then u²-v²=4t=1024.
Weil reciprocity pairs eigenvalues giving x,y within [-2q,2q],
with x+y=t and xy=e-2q²; therefore
u<=2p+t/(2p) and v>=0. Factoring (u-v)(u+v)=1024 gives exactly

|u|v|e|t2 mod p³|
|--:|--:|--:|--:|
|32|0|-22452450|197814|
|40|24|-20447394|89903|
|68|60|-9920850|190852|

Both precision calculations select the middle entry.
Interpretation as formal half-spin trace pairs (16,16),(8,32),(4,64)
does not prove existence of actual rational half-spin representations.
The same filter can be applied to other candidate states only after
checking good reduction, conic signs, trace and determinant and the
square-discriminant hypotheses. A future target match would have
finite-field NS rank20, whose absolute discriminant squareclass is
3417: the Artin–Tate special value there is 2q+6706=13668.
This is a diagnostic, not sufficient global identification.

## 4. Exact geometric Picard number and potential mismatch

v96 already certified at p=5 good reduction over F_125 with
P5(T)=T⁴-308T³+53750T²-4812500T+244140625. With
u=T+125²/T its two possible values satisfy
u²-308u+22500=0, i.e. u=154±8sqrt(19).
If T/125 were a root of unity, u/125 would be an algebraic integer,
contrary to its nonintegral quadratic-field trace 308/125.
Thus no additional geometric divisor in the complement at this good
prime, by the cycle class map alone. Specialization injectivity plus
the 18 independent classes proves geometric Picard rank exactly 18
of v96's characteristic-zero model. All regular candidates with this
same full p5 factor inherit the same proof.

The p59 result independently proves absence of normalized roots of
unity (u=128±sqrt(44698500), trace 256/3481).
The target has two normalized roots equal to 1 at this place,
so potential Galois isomorphism after ANY finite extension is
excluded: every power of actual normalized eigenvalues is still
different from 1. This is stronger than a failed finite local filter.

## 5. Published algebraic Kuga–Satake result applies to all regular six lines

Floccari, [Sixfolds of generalized Kummer type and K3 surfaces,
Theorem 5.7, Corollary 5.8, Remark 5.9](https://www.cambridge.org/core/journals/compositio-mathematica/article/sixfolds-of-generalized-kummer-type-and-k3-surfaces/F6E8A0F77300183F77DADC8F699B2BAE)
(Compositio Mathematica) proves existence of an algebraic
embedding of the actual transcendental Hodge structure in the
Kuga–Satake cohomology, plus rational HC for all powers, for an
isometric embedding in Lambda_Kum^3(2)_Q=U^3⊕<-1> over Q.
The rank-six base complement of six lines is M=U²⊕<-2,-2>.
In the last U⊕<-1>, let (e,f)=1, e²=f²=0, g²=-1. Then
e-f and e+f+2g are two perpendicular vectors of square -2.
Hence M embeds, and the actual T_X of every regular six-line
model (including Picard jumps) is a nondegenerate subspace of it.
This matches Remark 5.9 citing Paranjape.

Floccari's formal statement gives *some* algebraic embedding,
not immediately the specified standard map. For the exact rank-four
division-QM6 case there is an independent upgrade:

Let T=T_X, W=C^+(T)=B×B, B=(-1,3). W± are the two rational
central-idempotent summands, each dimension4 and the H¹ of a QM
abelian surface up to isogeny. These projectors and right B actions
are Hodge endomorphisms of weight one, hence abelian homomorphisms
with rational coefficients and algebraic. For nonisotropic w in T,
set phi(r)=w^(-1) r w, identifying right B actions, and
j_w(v)(a)=v a w. The rank-four simple K3 transcendental Hodge
structure has no nonzero maps to diagonal End(W±), since each is
four copies of B_left=Q⊕B^0, dimension1+3 as Hodge structures.
Kunneth and polarization projectors on abelian varieties are
algebraic; after pulling back via addition to extract any
same-copy H² component if necessary, the nonzero Floccari embedding
therefore has a nonzero cross component. If needed use polarized
adjoint to exchange orientations.

In Hom_Q(W+,W−) let H0=Hom_(B,phi)(W+,W−), dimension 4, and
D_r(g)(a)=g(ar) phi(r)^(-1). For quaternion generators i,j,
D_i,D_j commute and square to 1 (scalars cancel).
P=(1+D_i)(1+D_j)/4 is the algebraic projector to H0.
The whole cross block is the direct sum of the four spaces
H0*phi(r), r=1,i,j,ij, as follows by the central simple algebra
identity B⊗B^op=End_Q(B); they are the four simultaneous sign
characters. Thus one of the four translates of the nonzero
cross map by right multiplication projects nontrivially. This gives
an algebraic Hodge isomorphism f:T(1)→H0 by simplicity and dimension.
The standard j_w,+ lands in H0, since j_w(v)(ar)=
j_w(v)(a)phi(r), and is injective because v e+ has separate Clifford
degrees one and three; multiplication by w is invertible. It is a
Hodge isomorphism as in the standard left Kuga–Satake construction.
Thus f^-1 j_w,+ is a rational Hodge endomorphism of T; extend by zero
on NS and the other degrees. Corollary 5.8 for X² realizes it by
an algebraic cycle. Compose to obtain the prescribed j_w,+ as an
algebraic correspondence. Repeat independently for the reverse
block (the adjoint alone need not equal j_w,-). Adding yields the
exact standard tensor, not just some abstract embedding.
We assert this argument for rank 4, not the exact prescribed tensor
in ranks 2 or 3. The abstract Floccari assertion covers all jumps.

This gives rational cycles inducing the required maps on cohomology.
It does not assert Chow-level projector identities, give explicit
cycle equations or field-of-definition bounds, or show descent to
a prescribed K. For varieties over number fields the action may be
realized over some finite extension by spreading the cycles over
a connected parameter scheme and specializing to an algebraic point.

The distinct OpenAI [September 30, 2026 preprint,
Theorem 1.2](https://github.com/openai/math/tree/main/preprints/Algebraic-Kuga-Satake-correspondences-and-Hodge-conjectures-on-a-K3-quadratic-locus-September-30-2026)
claims exact algebraicity on T embedded in U²⊕<-1>⁴.
Our T=<6,6,-2,-2> embeds via e_i+3f_i in the two U's and pairwise
sums of the negative unit vectors. The original rank-six M embeds
as well, using U² and the two pairwise sums. The special preprint
was not among the three October 7 withdrawals; the general
October 3 KS paper was withdrawn, see [official history](https://github.com/openai/math/blob/main/history.md).
We do not rely on the special preprint or claim to have independently
verified all of it. See also Poon (2026)
[DOI 10.1002/mana.70173](https://doi.org/10.1002/mana.70173)
on explicit rank14 modular maps and Floccari–Fu (2026)
[DOI 10.1016/j.matpur.2026.103876](https://doi.org/10.1016/j.matpur.2026.103876).

## 6. Finite positive occurrence certificate, not termination theorem

Use the explicit geometric QM6 target A of v36 and the rational
multiplicity projector P_(s,t) on H²(Res A) constructed in v87.
On a rank18 candidate X the divisor Gram matrix gives the
cohomological transcendental projector pi_T, represented by a cycle
after defining the divisors over a finite extension. Over an explicit
finite extension L of the number field, if one produces a
cycle Gamma in CH²(X_L×(Res A)_L)_Q such that
P_(s,t) Gamma pi_T is nonzero in cohomology, it is a positive
potential occurrence certificate: equal rank4 and absolute
irreducibility of the target after any finite restriction give
isomorphism. Nonzero action can be certified by a polarization
adjoint trace or an appropriate cycle intersection. This is a
finite verification of a supplied cycle, NOT an algorithm known
to terminate in a cycle search or proof every target occurs.
In particular even an algebraic KS correspondence of a candidate
does not identify its two abelian factors with a fixed target.
The v96 model has now been disproved for that target.

## 7. Replay and next work

    g++ -O3 -std=c++17 cartier.cpp -o cartier && ./cartier
    g++ -O3 -std=c++17 cartier5.cpp -o cartier5 && ./cartier5
    python3 verify.py

Precision3 and precision5 logs plus exact finite-field determinant,
conic, candidate, and Picard checks are included. The p59 filter
can now use efficient exact character formulas rather than cubic
or quartic extension point-pair enumeration. Next steps: find
actual p59 full-target local hits while preserving p5/p13 or
derive explicit arithmetic maps to the two QM half-spin factors
(e.g. the v92 finite inversion). The required global occurrence
bridge remains open.
