# v157 — a ramified-prime inverse, and an explicit discriminant-15 full level-3 curve

**Result.** For full maximal-order QM with a compatible principal polarization,
the splitting field of full level modulo central ±1 at a division prime can
be extracted from signed Hecke traces. At discriminant 15 and prime 3 the
connected coarse level curve over k=Q(zeta_3) has the explicit equation

    (z^3-1)^2 (w^3-1)^2 = 25 z^3 w^3,

where the curve means the smooth projective normalization. It has genus 13.
We identify the actual degree-two intermediate cover by exact Frobenius
calibration on the independently certified D1767 example (v68), not just
by selecting a geometrically possible model. The genus-two and genus-three
reflection quotients, and an isogeny decomposition of the Jacobian, are
explicit below. This supplies a concrete inverse for odd ramified level,
rather than another search over rational Igusa invariants.

This is a construction of the inverse *parameter space*: not a proof that
every Bianchi compatible system occurs on it. No new generalized
Eichler–Shimura existence theorem, new Bianchi label, or worldwide first
claim. The argument and computations were separately red-teamed with the
strong native reasoning model; this is not external peer review.

## 1. Extracting a marked finite level field

Let B/Q be indefinite of squarefree discriminant D, O a maximal order,
and ell | D. Assume a rational-trace absolutely irreducible degree-two
compatible system with cyclotomic determinant, and that its intrinsic
trace algebra at ell is division (see v139). Its compact Galois image is
in O_ell^×, the units of the unique maximal order in the local division
algebra. Write P for its maximal ideal. Then P²=ell O_ell. For x≠0,
v_ell(Nrd x) is the P-adic valuation normalized by v_P(P)=1.
In particular

    g ≡ ±1 (mod ell O_ell)
      iff  Nrd(g ∓ 1) ≡ 0 (mod ell²)
      iff  1 ∓ a_v + Nv ≡ 0 (mod ell²)

at each good Frobenius v not over ell. Either sign is allowed. This is
the exact complete-splitting criterion for the field cut out by the
representation in (O/ell O)^×/{±1}. At ell=2 it reduces to the earlier
mod-4 rule. At odd ell>3 it is **not** the criterion modulo all scalar
units.

The full finite unit group has size ell²(ell²−1); reduced norm onto
F_ell^× has kernel of size ell²(ell+1). Dividing by the central sign
gives order ell²(ell²−1)/2 and norm-one order ell²(ell+1)/2 for odd ell.
For ell=2 the central sign vanishes, and the order is 12. These statements
follow from the local unramified quadratic residue field, the additive
ideal P/P² of order ell², and norm surjectivity on the residue field.
The finite field L/K has bounded degree and ramification supported
on the coefficient prime and the conductor. For fixed K, finite S and
a degree bound there are finitely many possible extensions (Hermite,
with a bounded local different at each fixed degree). Their complete-
splitting sets distinguish finite Galois extensions by Chebotarev.
One can enumerate fields and eliminate candidates by successively
computing good Hecke traces; this terminates when the full field is
identified. It is not necessary to assume the desired geometry exists.

Set k'=K(zeta_ell), a subfield of L since the determinant of ±1 is 1.
Over k' a connected component of the O-linear, symplectic full-level
moduli of QM with its fixed compatible polarization has the constant
coarse deck group

    G = (O/ell O)^1 / {±1}.

The pairing is fixed by reduced norm one; local norm-one reduction
surjects onto this group (lift then correct the norm by a unit congruent
to 1 in the unramified quadratic subfield), and strong approximation
of SL_1(B) gives the connected complex monodromy. This is a statement
about the specified full-level component, not the Atkin–Lehner quotient.
For each injective identification of Gal(L/k') into the constant deck
group, twist the covering by the resulting cocycle. Include all
identifications; a splitting field does not by itself fix the marking.
A non-special geometric realization over K must lift to a rational
point of one such twist over k'. Conversely a rational point alone only
provides a candidate: one still has to verify the descent to K, full
endomorphism algebra, polarization, and global compatible-system match.

Principal congruence ell is torsion-free modulo the central sign:
a finite-order norm-one element has integral trace in [-2,2], and
Nrd(u∓1) divisible by ell² forces u=±1 (ell=2 permits the value 4,
which is itself the opposite central sign). The usual coarea formula
for the full maximal-order curve gives

    2g(Y)-2 = |G| phi(D)/6.

In particular D=6,10,14 at ell=2 recover genera 3,5,7; D=15 at ell=3
has |G|=18 and genus 13. These twisted curves have finitely many
k'-rational points by Faltings. This finiteness is unconditional, but
general effective exhaustive point enumeration is not. The effective
three-mark height theorem proposed in OpenAI's December 11, 2026
arithmetic tensor geometry/Vojta preprint, if valid and applied with
its hypotheses and constants, would give a conditional effective bound
also for this empty-divisor, genus>1 case; see v150. We neither assume
that proof has been independently established nor claim numerical
height constants here.

## 2. The discriminant-15 deck group and its S3 quotient towers

Write X=X_15 full maximal-order Shimura curve. It has genus 1 and two
elliptic points of order 3, as in Lawson §2. At the ramified prime 3,
the norm-one residue group is C4, and its quotient by ±1 is C2.
Its action on P/P²=F9 is multiplication by the residue ratio a/a^3;
for a generating C4 it is inversion. The exact finite deck group is
therefore G=(C3)^2 ⋊ C2 (inversion), a generalized dihedral group.
Its commutator is V=(C3)^2. The intermediate cover E'=Y/V -> X is
the unramified degree-two cover given by Lawson's sigma_3
(Proposition 7.1).

The two elliptic inertia groups are different lines in V: otherwise
quotienting by the common line would give a connected unramified S3
cover of an elliptic curve, impossible since its geometric fundamental
group is abelian. Thus the four lines H in V give four S3 quotient
covers Y/H -> X, two with one surviving branch point (genus 3) and two
with both (genus 5). The former two will determine all of Y by
compositum over E'. Taking reflection quotients gives genera 2,2,3,3,
respectively. Riemann–Hurwitz gives all of these numbers.

## 3. Identifying the arithmetic degree-two cover (not just its genus)

Elkies, *Shimura curve computations*, §5.2 equation (76), gives

    X: y²=−(3s²+1)(s²+27).

The two elliptic points are at s=infinity, y/s²=±i_3 where i_3²=−3.
Choose the positive one as origin, over k=Q(i_3). The birational
elliptic coordinates are

    x = 2 i_3 (y+i_3 s²),
    Y = (x²−324)/(2 i_3 s),
    E: Y²=(x−82)(x−18)(x+18).

The other elliptic point is (82,0). The inverse on the open set is
s=(x²−324)/(2 i_3 Y), y=x/(2 i_3)−i_3 s².

In either genus-three S3 quotient Y/H, above its unique branch point
the two preimages on E' are individually rational over k. Indeed
their tame inertia characters on the normal C3 are opposite, and both
C3 and mu_3 are constant over k. A Galois element interchanging these
preimages would have to invert the inertia character, which is
impossible. This also follows from the Kummer local valuations.
Choose the preimage above the chosen first elliptic point as E' origin.
The map E' -> E is now a 2-isogeny; the dual has one of E's three
rational 2-torsion points (r,0) as kernel. Shifting coordinates by r and
applying the ordinary 2-isogeny formulas gives the only possibilities

    r    a'     b'       E': y'²=x'(x'²+a'x'+b')
    82   -328   1296
    18    56    10000
   -18   272    4096

The arithmetic twist of this isogeny is already fixed because an
origin over the chosen point has been proved rational. We identify
which of these three is sigma_3 by the following exact arithmetic
calibration.

Use the actual D1767 QM15 polarized surface/control v68, label
2.0.1767.1-9.1-a (and its twists). The full Shimura coordinates of
Guo–Yang Example 32 are

    3Y0²+(X0²+3)(X0²+243)=0,
    (X0,Y0)=(135,252 sqrt(−1767)).

The change X0=3s, Y0=3y gives s=45,y=84 sqrt(−1767).
The v68 model, full maximal O action, and global trace identification
were verified there. The sign quotient is unaffected by changing
a quadratic twist or conjugating the O-marking, since the residue
quotient of the local division order is intrinsic.

At degree-one primes of K(i_3) of norm p≡1 mod 3, the reduced residue is
in (F9)^1={±1,±i}. The two residue classes have sigma_3 sign + precisely
when the rank-two trace is not 0 mod 3. The candidate dual-isogeny
fiber, on the other hand, has splitting sign given by the quadratic
character of x−r (ordinary 2-isogeny descent; all our tests avoid zero).
The exact check.py directly counts the genus-two sextic at p=13,157,241,
and the four compact-type elliptic chart polynomials at p=7 (v68).
All choices of the two embeddings give the same signs:

    p       rank-two trace a     candidates r=(82,18,−18)    actual
    7        0                    (+,-,-)                     -
    13       2                    (-,-,+)                     +
    157      10                   (+,+,+)                     +
    241     -18                   (-,+,-)                     -

At p13 alone only r=-18 survives; p7 and p241 independently reject
the inappropriate covers. v68 supplies the local good reduction
certificate at p7; the other counts check smooth sextic reduction
directly. We conclude that the genuine arithmetic intermediate
sigma_3 cover over k is the r=-18 choice.

Normalize x'=64t,y'=512v. Then

    E': v²=t(t²+17t/4+1),
    E' -> E: x=16(t+1/t)+50, Y=64v(1−1/t²).

The nontrivial deck transformation is T=(0,0), translation by T,
(t,v)↦(1/t,−v/t²). The other elliptic point (82,0) has preimages
Q=(1,5/2) and Q+T=(1,−5/2), with 2Q=T.

## 4. The two actual cyclic cubic covers

For the first genus-three S3 quotient, over E' the degree-three cover
ramifies at O,T only, with opposite nonzero local Kummer valuations.
The function t has divisor 2T−2O. Since mu_3 is constant, choose the
cyclic generator to match those valuations. Over the algebraic
closure, the Kummer class divided by [t] belongs to the unramified
H¹(E',mu_3)=Pic(E')[3]. Translation T acts trivially there but the
reflection demands inversion of the class. As 2 is invertible on
3-torsion, the difference is zero. Descent (or the Kummer sequence
and Hilbert 90) shows that over k the only ambiguity is a constant
k*/k*³: write z³=κt.

In this normalized coordinate, the reflection sends t↦1/t. A
k-defined reflection on the cyclic cover therefore satisfies
(z·r(z))³=κ². Its product is a constant in k because the covering curve
is geometrically connected, so κ² is a cube, hence κ itself is a cube.
After scaling z and composing the reflection with a cubic deck
element, obtain z³=t and z↦1/z. The same argument, with origin Q,
gives the second actual cyclic cover w³=t', t'=t(P−Q), not an arbitrary
cubic twist. Translation by T again sends t'↦1/t'.

Addition of −Q on E' yields

    t'=(t²+21t/2+1+5v)/(t−1)².

Elimination of v gives precisely

    (t−1)²(t'−1)²=25tt'.

The two Kummer classes are independent over the algebraic closure
because they have disjoint nontrivial branch supports {O,T} and
{Q,Q+T}. Thus the degree-nine compositum over E' is the actual full
cover Y (the two distinct quotient kernels intersect trivially).
This proves the arithmetic equation over k

    (z³−1)²(w³−1)²=25 z³ w³.

The base projection is given by t=z³,t'=w³ and
v=[t'(t−1)²−t²−21t/2−1]/5, followed by the isogeny in §3.
The indicated polynomial has degree 6 in w and the actual extension
over k(z) has degree 6, so the affine equation has the claimed
irreducible function field (there is no vertical component as its
coefficients have gcd 1). Normalize at the boundary. Extending k to
Qbar retains connectedness. Its equation is rational, while the full
constant deck action uses k=Q(zeta_3). The deck actions are

    (z,w)↦(zeta_3^a z,zeta_3^b w),
    (z,w)↦(1/z,1/w).

A common reflection can be chosen as above, by independent cubic
deck corrections. The genus 13 also follows directly from the degree
9 map to E' with four distinct inertia-3 points.

## 5. Explicit low-genus quotients and Jacobian decomposition

Each of the two one-branch S3 quotients, after z³=t and W=z^(−1)v,
is the genus-three hyperelliptic curve

    W²=z(z⁶+17z³/4+1).

Reflection acts by (z,W)↦(1/z,−W/z⁴). Put U=z+1/z.
Its reflection and complementary (hyperelliptic times reflection)
quotients are, respectively,

    C2: V²=(U²−4)(U³−3U+17/4),
    F : S²=U³−3U+17/4,

where V=(z−1/z)W/z² and S=W/z². Here C2 has genus two and F
genus one. The base elliptic map of C2 may be written using
e1=U³−3U+17/4, e2=(U²−1)V, since
e2²=e1((e1−17/4)²−4); this elliptic curve is isomorphic to E (scale e1 by 16 and shift by -18).

For the product quotient z w, write R=(t−1)(t'−1)/5, so R²=tt'.
Let h=R/(zw), whence h³=R and h²=zw. Set d=t−t'. Then

    d²=(h⁶−7h³+1)(h⁶−3h³+1).

This is genus five, and the reflection is
(h,d)↦(1/h,−d/h⁶). Its reflection quotient and complementary
hyperelliptic-reflection quotient, with U=h+1/h, are

    C3: V²=(U²−4)(U³−3U−7)(U³−3U−3),
    P : W²=(U³−3U−7)(U³−3U−3),

of genera three and two, using W=d/h³,V=(h−1/h)W.
Each stated hyperelliptic polynomial is separable. Translation Q
on E' takes (t,t')↦(1/t',t), so it interchanges the two one-branch
covers and the two both-branch covers, respecting the reflection
up to conjugacy by cubic deck elements. This is over k because the
Kummer functions transform exactly.

Let G=Dih(F3²). Its rational irreducibles are the trivial and sign
characters and four two-dimensional standard representations indexed
by the translation lines. The sign does not occur in H¹(Y) since
reflection acts on E'=Y/V by translation, hence trivially on H¹.
For each standard representation, its multiplicity space is the
anti-reflection H¹ of the respective S3 quotient, or equivalently
the H¹ of the complementary hyperelliptic-reflection quotient.
There are two copies of the F multiplicity and two of the J(P)
multiplicity. All group correspondences are defined over k.
The rational group-algebra idempotents therefore give an isogeny

    J(Y) ~ E × F^4 × J(P)^4  over k,

with E isogenous to E' and dimensions 1+4+8=13.
In particular J(C2) ~ E × F, J(C3) ~ E × J(P). No assertion that the
factors are simple or pairwise nonisogenous is needed.

Twisting by a cocycle is **not** simultaneous quadratic twisting of
all the multiplicity spaces. Tensor each respective standard factor
with its two-dimensional finite Artin representation after twist.
Upon restricting to a field where the projected cocycle is in the
chosen reflection subgroup, the corresponding standard factor splits
as 1⊕chi. The reflection quotient itself is unchanged over that field,
while the complementary quotient is a quadratic twist. Indeed for
any S3 cocycle the orbit of a reflection subgroup has size at most
three, and its normalizer is exactly that subgroup. Thus full inverse
rational points can be constrained by the fixed C2 or C3 over
explicit extensions of degree at most three of k'. This gives a
lower-genus strategy, not a proof of rational-point completeness.

## 6. A direct arithmetic inverse for B15 without guessing Igusa invariants

For a target compatible system meeting §1 at ell=3, first use traces
mod 3 at split determinant primes to determine the sign character:
trace 0 iff nontrivial sign. Over its fixed field M/k', of degree at
most 2, the image of the coarse level representation lies in (C3)^2.
The full L/M is elementary abelian of exponent 3 and is unramified
outside the known support. Since mu_3 is in M, it is given by a
subspace of M(S,3); if the sign extension is nontrivial, the possible
subspace is anti-invariant under its nontrivial automorphism. Use
exact trace mod 9 complete-splitting tests from §1 to isolate L.
Enumerate possible ordered Kummer classes alpha,beta whose span is
the extracted subspace, including dependent or trivial classes if
the image is smaller. Over M the explicit inverse curves are

    (alpha z³−1)² (beta w³−1)² = 25 alpha beta z³w³.

They are twists of the explicit genus 13 cover. Recover the point
on E' using t=alpha z³,t'=beta w³, then X as before. Filter the
marked descent to K and perform the full global comparison (not
merely the mod-9 test). This is an exact finite candidate framework,
with the point-solving stage unconditionally finite but not proven
generally effective. The special ramification points require
separate CM analysis. It should be possible to implement finite
Selmer/Chabauty certificates on the quotient curves for individual
Bianchi inputs, as in v143–v153; those certificates are not yet
claimed here.

## Sources and reproduction

* N. D. Elkies, *Shimura curve computations*, arXiv:math/0005160,
  §5.2 (especially (76)): https://arxiv.org/abs/math/0005160
* T. Lawson, *The Shimura curve of discriminant 15 and topological
  automorphic forms*, Forum Math. Sigma 3 (2015), e3,
  §§2, 7 (Prop. 7.1): https://doi.org/10.1017/fms.2015.1
* J. Voight, *Quaternion Algebras*, Chapters 28,39,43:
  https://jvoight.github.io/quat-book.pdf
* J. Guo and Yifan Yang, *Equations of hyperelliptic Shimura curves*,
  Example 32: https://arxiv.org/abs/1510.06193
* Prior exact geometric control: ../v68-D1767-QM15-Mestre-Hecke
* Prior intrinsic local trace algebra: ../v139-intrinsic-schur-decision
* Prior conditional effective heights: ../v150-conditional-effective-orbifold-inverse

Run python3 check.py (SymPy). replay.log is the exact output. The
identification of the arithmetic cover uses the cited full Shimura
coordinate and prior v68 certificate; the script reproduces the
calibration point counts and symbolic identities. A focused priority
search for discriminant 15 ramified full level 3, genus 13, and explicit
equations located Lawson's degree-two covers and Elkies' base curve,
but did not locate the displayed full equation. This is not a
comprehensive priority search. Treat the result as new to this
research project, independently audited, rather than an established
first-discovery claim.
