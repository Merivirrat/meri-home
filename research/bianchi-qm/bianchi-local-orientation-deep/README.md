# Exact sufficiently deep ordinary local orientation criterion by Tate modules

This is a local criterion for full paired mod-p^n inverse problems. It
combines elementary matrix interpolation, Tate's finite-field isogeny
theorem, ordinary Frobenius arithmetic and prime-to-p isogenies. It does
not assert a global point exists or solve generalized Eichler–Shimura.
For context on local symplectic types at the first torsion level see
Freitas–Kraus, arXiv:1607.01218v5, and arXiv:2509.19938. Most directly,
Freitas–Mocanu, *Local points on twists of X(p) with applications*,
arXiv:2509.04294, <https://arxiv.org/abs/2509.04294>, Theorem 5.3,
gives the first-level good-reduction exact criterion over Q_l (with
additional nontrivial Jordan, trace-window and l mod p conditions),
and Proposition 5.6 gives the prime-degree isogeny converse. The
following high-depth statement uses their classical ingredients, extends
to arbitrary finite F/Q_l and to sufficiently deep p^n, and can allow
scalar mod-p Frobenius by the interpolation in §2. We make no priority
claim for the underlying theorems or local isogeny facts.

## 1. Statement

Let F be a finite extension of Q_l and let E/F have good ordinary
reduction Ebar over k=F_q. Let p≥5 be a prime other than l. Let

    t=q+1−#Ebar(k),  D=t²−4q<0,
    L=Q(√D),  fπ=[O_L:Z[π]],  p*=(-1)^((p−1)/2) p,

where π is Frobenius and D=disc(L)·fπ². Suppose n is sufficiently large:

    p^n > 4√q,  n > v_p(D).

Then the anti-oriented full level-p^n modular problem associated with
E[p^n] has **no F-point if and only if**

    L=Q(√p*) and every prime r≠p dividing fπ satisfies (r/p)=+1.

The equality forces p≡3 mod4 since L is imaginary. The necessity of
this arithmetic condition holds with no lower bound on n: if it fails,
an actual prime-to-p isogenous elliptic curve over F gives a nonsquare
Weil-pairing multiplier for every n. The sufficiency requires the two
explicit depth bounds above. The direct orientation always has an
F-point (E itself). We use “anti” for any multiplier nonsquare modulo
p; a unit modulo p^n is a square exactly when its residue modulo p
is a square, by Hensel. This matches the two usual full-level pairing
orientations.

## 2. Sufficiency: a deep congruence lifts modulo p to an actual finite-field isogeny

Suppose the arithmetic condition holds and E'/F has isomorphic p^n-torsion.
Since E has good reduction, the common mod-p representation is unramified.
If E' is potentially good, its finite inertia lies in the torsion-free
congruence kernel 1+pM₂(Z_p), hence it is trivial and E' has good reduction
by Néron–Ogg–Shafarevich. If E' is potentially multiplicative, Tate
uniformization up to a quadratic character gives a Frobenius polynomial
with roots ±1,±q (common sign), thus discriminant (q−1)². Its p-adic
valuation is even or infinite. But D=−p·fπ² for L=Q(√p*) imaginary,
so v_p(D) is odd and finite. These discriminants cannot be congruent
modulo p^n when n>v_p(D). Thus E' has good reduction. Equality modulo
p^n of its integer Frobenius trace t' with t implies t'=t by Hasse and
p^n>4√q. Its reduction is ordinary as well (l does not divide t).

Choose symplectic bases of the p-adic Tate modules of Ebar and E'bar,
with Frobenius integral matrices M,M'. They have the same exact trace t,
determinant q, characteristic discriminant D. A paired Galois-module
isomorphism at p^n is an invertible matrix modulo p^n commuting with
Frobenius across them. Choose any integral lift C. Then

    M' C − C M ∈ p^n M₂(Z_p).

Set X=2M−tI, X'=2M'−tI. Cayley–Hamilton gives X²=X'²=DI.
The exact interpolation

    C0 = (C + D^(-1) X' C X)/2

satisfies X'C0=C0X and therefore M'C0=C0M. Moreover

    C0−C = (X'C−CX)X/(2D) ∈ p^(n−v_p(D)) M₂(Z_p).

Since n>v_p(D), C0 is integral invertible and has exactly the same mod-p
matrix as the prescribed finite-level isomorphism. This is an elementary
exact finite-to-characteristic-zero intertwiner; no lifting hypothesis
about congruence of orders or volcano classification is needed.

Apply John Tate, *Endomorphisms of abelian varieties over finite fields*,
Invent. Math. 2 (1966), 134–144, main theorem (integral Hom theorem),
<https://pazuki.perso.math.cnrs.fr/index_fichiers/Tate66.pdf>. It identifies
Hom_k(Ebar,E'bar)⊗Z_p with the Frobenius-equivariant Z_p-linear maps between
Tate modules. Since C0 is a member of this space, reduce its coefficients
in a Z-basis of the actual Hom group modulo p and choose integral lifts.
This gives an actual homomorphism g over k with matrix congruent to C0
modulo p. It is nonzero, hence an isogeny, and its degree is prime to p
since its matrix is invertible mod p. The Weil-pairing multiplier of g
on Ebar[p] equals deg(g) modulo p, and this is precisely the multiplier
of the original finite-level isomorphism modulo p by construction.
We do not need g to lift to an isogeny E→E' over F: on prime-to-l torsion
specialization preserves the pairing, so its residue multiplier answers
the local orientation question.

## 3. Isogeny degree squareclass

We prove that **every** prime-to-p k-isogeny g between elliptic curves
of this ordinary finite-field trace has degree a quadratic residue
modulo p under the arithmetic condition.

Let r be any rational prime divisor of deg(g) for which (r/p)=−1.
For L=Q(√p*) quadratic reciprocity says r is inert in L (also r=2
by the Kronecker character). It cannot be the residue characteristic
l, since ordinary t is prime to l, and the two Frobenius eigenvalues
have l-adic valuations 0 and v_l(q), so l splits in L. Nor is r=p by
the prime-to-p property. By the fπ hypothesis r does not divide fπ.
Thus Z_r[π]=O_L⊗Z_r is the ring of integers in the unramified quadratic
extension of Q_r. The two T_r modules are stable under this ring, are
rank one over its fraction field (the π action is faithful on the
2-dimensional Q_r representation), and are torsion-free finitely
generated over this DVR. They are therefore free of rank one.

The isogeny g commutes with Frobenius, so acts between these rank-one
DVR lattices by multiplication by a uniformizer power times a unit.
Each uniformizer step has index r² because the residue degree is two.
Thus the valuation of deg(g) at r is even (for r≠l, the r-primary kernel
has cardinality given by the index on T_r). Every prime with Legendre
symbol −1 contributes an even power, and all other degree prime factors
have Legendre symbol +1 (except p which does not divide the degree).
Consequently (deg(g)/p)=1. By §2 the original pairing multiplier is a
square mod p, hence mod p^n. This proves the required impossibility.
Note that this argument uses no maximal-order class-number condition and
allows fπ divisible by p, provided the stated depth bound is respected.

## 4. Necessity, by explicit prime-to-p isogenies over F

First suppose L≠Q(√p*). The two quadratic characters are distinct,
so Chebotarev (or Dirichlet on the composite quadratic fields) supplies
r prime outside p·l·fπ·disc(L), split in L and a quadratic nonresidue
modulo p. The ordinary Frobenius characteristic polynomial splits into
two distinct roots modulo r, so Ebar[r] has an invariant one-dimensional
F_r subspace. For good reduction and r≠l, the r-torsion representation
of E is unramified and identified with Ebar[r]. Thus the subgroup lifts
to an F-rational cyclic order-r subgroup, giving an actual F-isogeny
E→E'' of degree r. This induces an antisymplectic (nonsquare multiplier)
isomorphism of E[p^n] with E''[p^n] for every n, since r is prime to p.

Second suppose L=Q(√p*) but fπ has a prime divisor r≠p of quadratic
symbol −1. Again r≠l by ordinary reduction. The Frobenius polynomial
has discriminant divisible by r², so a repeated root in F_r (for r=2,
t is even and q odd, hence polynomial T²+1=(T+1)²). It has an invariant
line whatever its Jordan form, giving the same F-rational cyclic
r-isogeny. Thus the arithmetic condition is necessary for absence of any
antisymplectic isomorphism, at arbitrarily deep level.

An oriented modular curve in characteristic zero is smooth. If its
F-points contained only cusps, any smooth cuspidal F-point would yield
an F-analytic disk containing noncuspidal F-points since the cusp locus
is finite. Hence obstruction to noncuspidal points is obstruction to all
F-points. Conversely the curves E'' above give actual noncuspidal points.
This establishes the exact local classification of §1.

## 5. Practical source side

For Hecke data at an unramified place determine q and the integer trace t
once the source congruence has depth p^n>4√q. The squareclass of t²−4q
and conductor of the Frobenius quadratic order are exact integer
computations. If ordinary local elliptic witnesses exist (i.e. one
orientation is realized), the criterion decides whether the other
orientation is impossible or guaranteed by a prime-to-p isogeny.
Without a reference witness it only gives uniqueness of a possible
pairing orientation, not existence. For p=7 and n=2 one needs q<150.0625,
v₇(D)=1 (if L=Q√−7), and the prime factors of fπ other than7 all in
quadratic residue classes mod7. Deeper levels permit proportionally
larger Hasse windows and possibly v₇(D)>1.

This complements, rather than replaces, the small-residue first-level
orientation pruning at q=2,4 and the wild inertia criteria of preceding
versions. It is a genuine higher-level branch elimination and does not
infer characteristic-zero geometric occurrence from finite torsion data.

## 6. Independently checked batch through rational primes 1500

On the 332 previously certified Bianchi curves, retain the 198 first-level
positive labels from wild inertia and the good-dyadic criterion. Test all
good places over rational primes l≤1500, l≠7, for ordinary trace t and
D=t²−4Nv=−7 fπ², with every prime divisor of fπ other than7 a square
modulo7. The smallest eligible depth is the integer n satisfying both
7^(2n)>16Nv and n>v₇(D). `scan.gp` checks the precise local good-reduction
condition and uses exact ellap on 46,526 places of the previously
uncertified labels. The selected best-depth witnesses are in `scan-data.gp`.
Scope is exactly the 332 models of the preceding batch. We do not claim
that this bounded scan rules out any remaining labels at larger primes.

```
minimal depth ≤ n    1    2    3    4    5
D31 (232 labels)   172  184  190  198  198
D59 (100 labels)    26   72   86   90   90
combined (332)     198  256  276  288  288
```

Thus 90 additional labels become certified by depths two–four, relative
 to the first-level local criteria. `verify-scan.gp` independently
checks all 90 chosen witnesses (26 D31 and 64 D59, largest residue
cardinality 1373) from the actual local minimal models. It enumerates the
finite residue field and evaluates the quadratic-character sum for
its Weierstrass equation, checks the local discriminant unit and all
coefficient integrality, recomputes the exact trace and the norm/ordinary
condition, and verifies both depth bounds plus every prime of fπ.
The certification concerns the *opposite pairing orientation*, not a
classification of isogeny classes or the full source representations.

Replay from workspace root (remove append-only outputs before replay):

    rm -f bianchi-local-orientation-deep/scan-data.gp
    gp -fq bianchi-local-orientation-deep/scan.gp
    gp -fq bianchi-local-orientation-deep/verify-scan.gp

The preceding v435/good2 positive sets are the first-level comparison
scope and are explicit in the inputs.

## 7. Common quadratic twist

If E/F has a quadratic twist E^d with good ordinary reduction, the
criterion applies to E after making the *same* twist to both sides of
any proposed p^n-isomorphism. Twisting tensors both modules by the same
quadratic character and preserves the Weil multiplier, by the geometric
origin-preserving twist isomorphisms. Conversely an anti-isogeny partner
for E^d twists back to one for E. Thus the theorem extends without new
hypotheses to the local quadratic-twist-good case (cf. Freitas–Mocanu
Corollary 5.23 for first level). This does not treat arbitrary
potentially good inertia; noncentral inertia is handled by separate
criteria such as those in v435.
