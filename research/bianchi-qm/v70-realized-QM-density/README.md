# A quantitative partial elliptic-realization density theorem

This note proves a denominator lower bound over every imaginary quadratic
field and an upper bound for the **actually realized full non-CM
division-quaternionic-multiplication (QM) branch** over certain fields.
It is independent of finite database counts and of the generalized
Eichler–Shimura conjecture. The density-one consequence for all genuine
forms is conditional on that conjecture's geometric realization statement.

## 1. Statements

Fix an imaginary quadratic field K. Count normalized (equivalently,
cuspidal representations GL2/K with the usual parallel weight-two
archimedean component) rational Hecke eigensystems of trivial central
character by norm of their exact conductor ideal, counting twists as
different eigensystems if they are distinct.

Throughout the density denominator restrict to non-CM eigensystems.
Call such an eigensystem *genuine* if it is not a finite-order character
twist of base change from Q. Let E_K(X) count such eigensystems of conductor
norm <= X that are actually realized by an elliptic curve over K.

Let Q_K(X) count all rational weight-two eigensystems of trivial central
character, genuine or not, of conductor norm <= X realized by a
non-CM abelian surface A/K with

    End_K^0(A) = End_{Kbar}^0(A) = B,

where B is an indefinite rational quaternion division algebra. By
realization we mean the usual squared two-dimensional compatible-system
identity, including equality at all good places (equivalently the
squared L-function identity at almost all places). No assertion is
made that an arbitrary nonsplit local Schur algebra already yields
such an A.

**Theorem A.** For every imaginary quadratic field K,

    E_K(X) >>_K X^(5/6)/(log X)^4,  X -> infinity.

**Theorem B.** Suppose h_K > 1 and both 2 and 3 split in K. Then there
are only finitely many K-isogeny classes of the above full non-CM
division-QM abelian surfaces **up to quadratic twisting**, and

    Q_K(X) <<_K X^(1/2).

Thus for these K, the proportion of actually realized division-QM
forms among all genuine rational weight-two forms (or among all
geometrically realized genuine forms of these two kinds) is at most

    O_K(X^(-1/3) (log X)^4).

If one assumes generalized Eichler–Shimura's geometric dichotomy
that every genuine rational weight-two eigensystem under consideration
is realized either by an elliptic curve or by a non-CM division-QM
surface of the stated full-endomorphism type, elliptic-realized forms
have density one. The two bounds themselves are unconditional in the
sense that they invoke the cited theorems (in particular the precise
Caraiani–Newton version below) and no geometric-realization conjecture;
they do not establish
this general geometric dichotomy.

Theorem A supplies a quantitative lower bound for the denominator in
LMFDB's conjecture on elliptic realization of rational genuine Bianchi
newforms. Theorem B addresses the geometric QM numerator without
assuming that a Schur obstruction is geometrically realizable.

## 2. Proof of Theorem A

### 2.1. A local congruence forcing genuine modularity

The only quadratic subfield of Q(zeta_5) is the real field Q(sqrt(5)).
Consequently K and Q(zeta_5) are linearly disjoint. Chebotarev gives a
rational prime p > 5 splitting in K and p = 2 (mod 5).
Write p O_K = P P'. By Waterhouse, *Abelian varieties over finite
fields*, Ann. Sci. ENS 2 (1969), Theorem 4.1, both trace 0 (supersingular)
and trace 1 (ordinary) occur for elliptic curves over F_p.
Choose nonsingular short Weierstrass equations with these two traces.
The Chinese remainder theorem imposes their coefficients A,B,
respectively at P,P', on a single congruence class of pairs in O_K^2.

For every E: y^2=x^3+Ax+B in this class, the two reductions are good,
with a_P=0 and a_P'=1. They cannot be geometrically isogenous after any
extension of the residue fields, since one is supersingular and the
other ordinary. Therefore E is not geometrically isogenous to its
conjugate over K/Q, by specialization of an isogeny at good reduction.
In particular E is non-CM: a conjugate of a CM elliptic curve has the
same imaginary quadratic CM field and is geometrically isogenous.

At P the characteristic polynomial on E[5] is t^2+p mod 5.
Its discriminant -4p is a nonsquare mod 5 (p=2 mod 5). Hence E[5]
is irreducible over F_5 as a G_K-module, because a preserved F_5-line
would give an F_5-root for every group element. Caraiani–Newton,
arXiv:2301.10509v4, Theorem 7.1(1), proves modularity of this E.
This does not use any claim of full modularity over all imaginary
quadratic fields.

The attached weight-two eigensystem is rational and has trivial central
character. It is genuine even in the stronger twisted-base-change
sense: if it were BC_K/Q(pi_0) twisted by a finite-order Hecke
character, its two local factors at P,P' would differ by a character.
Both are unramified; LLC (or the unramified two-dimensional parameter)
then forces the intervening character to be unramified. Thus their
traces differ by a nonzero scalar, impossible when just one trace is
zero. The conductor of the form equals that of E (local-global
compatibility for the modular elliptic curve).

Concrete check K=Q(sqrt(-23)), a=(1+sqrt(-23))/2:
a^2-a+6=0, p=13 splits with a=5,9, and A=1, B=6a mod 13
gives pairs (1,4), (1,2). Their traces are 0,2, respectively
(the nonzero trace 2 suffices in place of 1).
Here p=3 mod 5, also giving nonsquare discriminant at trace 0.
See verify.py for exact point counts. The Chebotarev–Waterhouse
argument above avoids the need for an explicit table in arbitrary K.

### 2.2. Counting coprime coefficient pairs

In a fixed complex embedding of K, take H>=2 and consider

    0 < |A| <= H^4,       0 < |B| <= H^6,
    (A,B) = O_K,

in the single CRT congruence class from section 2.1.
The two local models are nonsingular, so A and B are not both zero
modulo either of P,P'.

For a finite set of additional prime ideals, remove the residue pairs
with A=B=0 at each prime. Lattice counting for the finitely many fixed
cosets gives, after division by H^20, a positive limiting main term.
Apart from the fixed CRT class, the local factors are 1-1/(N Q)^2.
Their infinite product is positive because the Dedekind zeta series
converges at 2.

To justify removal of all primes, let R be the norm cutoff, and suppose
a prime Q of norm q>R divides both A and B. Since A is nonzero,
q <= |N_{K/Q}(A)|=|A|^2<=H^8. For every integral ideal of K,
lattice shapes up to homothety come from finitely many ideal class
representatives. Consequently, uniformly in Q, a disk of radius U
contains O_K((1+U/sqrt(q))^2) elements of Q. For the relevant primes
q<=H^8 and U=H^4,H^6 this is O_K(U^2/q). The union bound for the omitted
primes is therefore at most

    O_K(H^20 sum_{N Q>R} (N Q)^(-2)) = o_R(1) H^20.

Choose R sufficiently large relative to the positive infinite local
density and then let H grow. Excluding A=0 and B=0 contributes only
O_K(H^12+H^8). We have proved that the number of coprime pairs in the
box and congruence class is >>_K H^20. No UFD hypothesis is used.

All curves are nonsingular by the chosen good prime. For two nonzero
pairs with the same j-invariant,

    j = 1728*4A^3/(4A^3+27B^2),       A^3 B'^2 = A'^3 B^2.

At each prime, 3 v(A)-2 v(B) determines both nonnegative valuations
because min(v(A),v(B))=0. Therefore A'/A and B'/B are units of O_K.
An imaginary quadratic field has only finitely many units, giving
bounded multiplicity for each j. Our box hence contains >>_K H^20
distinct j-invariants.

### 2.3. Passing from distinct j to distinct eigensystems

The norm of the displayed integral discriminant

    Delta = -16(4A^3+27B^2)

is O_K(H^24). The minimal discriminant divides the displayed
discriminant ideal locally. Ogg's formula (including wild primes)
gives the conductor exponent f=v(Delta_min)+1-m <= v(Delta_min),
with m>=1 the number of geometric components of the special fiber
of the minimal regular model. Hence N(cond E)<=C_K H^24.

Also h(j)=O(log H) by the displayed expression in integral integers
of archimedean absolute values O(H^12). The stable Faltings height
satisfies h_F(E) <= h(j)/12 + O(1): see Gaudron–Remond,
arXiv:1105.1230, Lemma 7.9, or Silverman's 1986 height comparison.

For E_1,E_2 defined over K and geometrically isogenous, Gaudron–Remond,
loc. cit., Theorem 1.4 provides an isogeny over Kbar with degree at most

    10^7 [K:Q]^2 (max(h_F(E_1),985)+4 log [K:Q])^2.

This is O_K((log H)^2) when E_1 is in our box. For any fixed E_1,
each possible j(E_2) of an isogenous E_2 in the box is the j-invariant
of a quotient E_1/C for a subgroup of order <= M=O_K((log H)^2).
There are sigma_1(n) subgroups of order n in (Q/Z)^2, as follows from
index-n lattices in Z^2 in Hermite normal form. Thus

    sum_{n<=M} sigma_1(n)
      = sum_{d<=M} d floor(M/d) <= M^2.

A geometric isogeny class accounts for at most O_K((log H)^4) distinct
j-invariants in our box. We get >>_K H^20/(log H)^4 distinct geometric
isogeny classes. They are, in particular, distinct K-isogeny classes,
and yield distinct modular eigensystems by Faltings and the equality
of good-prime traces.

Set H=(X/C_K)^(1/24). This proves Theorem A.

## 3. Proof of Theorem B

### 3.1. Bounding the quaternion algebras

The full K-defined endomorphism algebra acts faithfully on the
two-dimensional K-vector space Lie(A). In characteristic zero this
gives an injective K-algebra homomorphism

    B tensor_Q K -> End_K(Lie(A)) = M_2(K).

The map is injective because the source is a central simple K-algebra
and the nonzero homomorphism is unital, and dimensions are both 4.
Thus K splits B. In particular no ramified rational prime of B splits
in K (local invariant 1/2 remains nonzero in a split completion).

Fix a maximal order O' of B once and for all, not necessarily
containing End_K(A). We show that A is K-isogenous to A' with O'
acting integrally, preserving all the hypotheses. The two full
Z-orders agree locally at all but finitely many primes. At every prime l, set

    Lambda'_l = (O' tensor Z_l) T_l(A)  subset V_l(A).

These lattices are G_K-stable because all rational endomorphisms
commute with G_K. They contain the original Tate lattices and are equal
to them for all but finitely many l. The finite quotients
Lambda'_l/T_l(A) identify with G_K-stable finite subgroups of l-power
torsion in A over Kbar. Quotient A by their sum. The resulting
K-isogeny A->A' identifies T_l(A') with Lambda'_l in V_l(A);
every b in O' preserves all these lattices. To see b is integral over
K, choose an integer n with nb in End_K(A'). At every l^e exactly
dividing n, preservation implies nb kills A'[l^e]. Thus nb kills
A'[n] and factors over K through multiplication by n. The induced
endomorphism equals b in End_K^0(A'). This gives the asserted action.

Hence A' defines a K-point on the full Shimura curve M_B of
maximal-order-marked QM pairs (A',i), not just on an Atkin–Lehner
quotient. Its moduli interpretation is precisely the one in Arai,
arXiv:1411.1162v3, section 1. Since h_K>1 and K splits B, Jordan,
*Points on Shimura curves rational over number fields*, Theorem 6.6, implies
that only finitely many B can occur. Arai explicitly states this
split-case result in section 1 immediately after Theorem 1.2
(and extends finiteness to the nonsplit case in Theorem 1.1).
We need only Jordan's split case, not Arai's new extension.

### 3.2. Finiteness of full QM moduli

Since 2,3 split in K, neither divides the discriminant D of any B
under consideration. D is a squarefree product of an even number
r>=2 of distinct primes >=5. The genus formula for the full Shimura
curve of maximal order is

    g(M_B)=1 + product_{p|D}(p-1)/12 - e_2/4 - e_3/3,
    e_2=product_{p|D}(1-(-4/p)),
    e_3=product_{p|D}(1-(-3/p)).

Here the parenthesized expressions are Legendre symbols (primes >=5).
In particular 0<=e_i<=2^r. If r=2, the only products (p-1)(q-1)
strictly less than 48 are from (5,7) and (5,11); each has genus 3
by direct substitution. For all remaining pairs the formula gives
g>=1+48/12-4/4-4/3>2. If r>=4, product(p-1)>=4^r, and
g>=1+4^r/12-7*2^r/12>2. Thus all these Shimura curves have
genus at least 2. Faltings' theorem implies finitely many K-points
on each. There are finitely many curves by section 3.1. More generally, the
same conclusion and counting bound hold for any K with h_K>1 for
which every full maximal-order Shimura curve of genus at most one
with K splitting its quaternion algebra has only finitely many
K-points. Indeed all higher-genus cases are already covered by
Jordan and Faltings; this variant needs no split-2,3 assumption.

For a non-CM pair in this set, the full geometric endomorphism algebra
is B. Its automorphisms commuting with the embedded maximal order O'
lie in the center Q of B; the only invertible integral such elements
are +/-1. A coarse moduli point with one K-model therefore has
K-forms of the marked pair classified by H^1(G_K,{+/-1}), i.e. quadratic
twists of that model. (There is no need to assert that every moduli
point admits a K-model: use only actual ones.) This proves finiteness
up to quadratic twisting and K-isogeny. The argument uses unpolarized
marked QM pairs; no assumption that A is a Jacobian or principally
polarized is needed.

### 3.3. Counting levels in each twist family

Choose from the finitely many classes a finite set of seed surfaces
whose rank-two systems actually are modular of the specified weight
and central character, when such a seed exists. All actual realized
surfaces in the same class have rank-two compatible systems given
by quadratic twists of the seed, since K-isogeny preserves Tate
modules and the twist acts as its scalar character on the Tate module.
Strong multiplicity one shows that their modular eigensystems are
then the same quadratic twists.

Fix one seed and let S be its finite collection of bad primes together
with the primes above 2. At any prime outside S, its rank-two
representation is unramified; twisting by a quadratic character chi
with local conductor exponent a(chi) produces conductor exponent
2 a(chi). Therefore

    N(f_chi outside S) <= sqrt(X).

At the finitely many primes of S there are only finitely many
quadratic characters of each local field (equivalently local
squareclasses), so their conductor exponents are bounded uniformly.
Thus N(f_chi) <= C_S sqrt(X), irrespective of possible cancellation
of local conductor at primes in S.

For completeness, the number of global quadratic characters of
conductor norm <= Y is O_K(Y): identify characters with
K^*/K^{*2}. Away from the dyadic primes the conductor consists
exactly of primes with odd squareclass valuation. A given squarefree
ideal of odd ramified support has only boundedly many possible
classes, because the ratio of two such classes lies in the finite
group K(S_2,2) of squareclasses with even valuations outside the
dyadic places. Its finiteness follows from the finiteness of the unit
group modulo squares, the finite ideal class group, and the finite
dyadic valuation patterns. The number of ideals of norm <= Y is
O_K(Y) (for an imaginary quadratic field this follows directly by
lattice counting in finitely many ideal classes).

Consequently each seed contributes O_K(sqrt(X)) forms, and the number
of seeds is finite. This proves Theorem B. There is no claim that the
bound or finite seed list is computationally effective.

## 4. Scope and priority

K=Q(sqrt(-23)) meets h_K=3 and split 2,3, as checked in verify.py.
There are infinitely many such fields, for example
K=Q(sqrt(-p)) with primes p=23 mod 24. For these fields the discriminant
is -p, both 2 and 3 split, and the reduced primitive positive binary
quadratic forms (1,1,(p+1)/4) and (2,1,(p+1)/8), for p>=23, are
distinct reduced classes, hence h_K>1.

We distinguish actual full division-QM geometry from an automorphic
nonsplit local Schur class without known geometry. A general
Eichler–Shimura theorem would be needed to infer that every genuine
non-elliptic eigensystem here is in the counted branch. CM forms,
surfaces whose geometric endomorphism algebra is bigger than B, and
non-full K-defined quaternionic endomorphisms are not included in
Theorem B. (In the conjectured genuine non-CM dichotomy the stated
full QM condition is the one being used.) No general density claim is
made for class-number-one fields or for fields where 2 or 3 does not
split, since genus-zero or genus-one full Shimura curves may occur.

The argument combines classical arithmetic geometry (Jordan,
Faltings, Waterhouse, Ogg, and Gaudron–Remond) with the modularity
criterion of Caraiani–Newton and a coprime height-box lower bound.
It is a project-level quantitative result; we make no assertion of
global research priority without a systematic literature review.

### Primary references

- B. Jordan, *Points on Shimura curves rational over number fields*,
  J. Reine Angew. Math. 371 (1986), 92–114, Theorem 6.6; see the precise
  split-case application in K. Arai, *Points on Shimura curves
  rational over imaginary quadratic fields in the non-split case*,
  [arXiv:1411.1162v3](https://arxiv.org/abs/1411.1162), section 1.
- J. Voight, *Quaternion Algebras* (Springer, 2021), chapter 39,
  volume/genus formula for maximal orders,
  [chapter DOI](https://doi.org/10.1007/978-3-030-56694-4_39).
- G. Faltings, *Endlichkeitssätze für abelsche Varietäten über
  Zahlkörpern*, Invent. Math. 73 (1983), 349–366.
- W. C. Waterhouse, *Abelian varieties over finite fields*, Ann. Sci.
  École Norm. Sup. 2 (1969), 521–560, Theorem 4.1,
  [DOI](https://doi.org/10.24033/asens.1183).
- A. Caraiani and J. Newton, *On the modularity of elliptic curves over
  imaginary quadratic fields*, [arXiv:2301.10509v4](https://arxiv.org/abs/2301.10509),
  Theorem 7.1(1).
- A. P. Ogg, *Elliptic curves and wild ramification*, Amer. J. Math.
  89 (1967), 1–21.
- E. Gaudron and G. Rémond, *Théorème des périodes et degrés minimaux
  d'isogénies*, [arXiv:1105.1230](https://arxiv.org/abs/1105.1230),
  Theorem 1.4 and Lemma 7.9; J.H. Silverman, *Heights and elliptic
  curves*, in *Arithmetic Geometry* (Springer, 1986), pp.253–265.
- Arthur–Clozel cyclic base change and strong multiplicity one for GL2.
- LMFDB conjecture page, *Elliptic Realization of Rational Genuine
  Bianchi Newforms*,
  [Conjecture 25](https://lmfdb-conjectures.org/conjectures/25/).
