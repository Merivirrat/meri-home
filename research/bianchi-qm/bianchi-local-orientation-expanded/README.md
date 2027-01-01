# Complete opposite-orientation verdict at depth four for the 332 certified Bianchi controls

This is a finite **orientation verdict**, not a classification of all
rational points of the modular twists, and not a proof of generalized
Eichler–Shimura. The initial source consists of the 232 D31 and 100 D59
previously globally certified elliptic-curve model labels. For the full
paired level-7^4 (2401) inverse problem we prove:

* **308 labels:** opposite/antisymplectic orientation has no local
  point at a specified place of their base imaginary quadratic field,
  hence no global point.
* **24 labels:** there is an actual base-field rational prime-degree
  isogeny of degree 3 (14 labels) or 5 (10 labels). Both degrees are
  nonsquares modulo7 and prime to7. These isogenies give actual
  opposite-oriented noncuspidal points at **every level 7^n**.
* There are no unresolved labels in this orientation dichotomy.

The direct orientation is realized for each label by its already
certified elliptic model. This does not say the two orientations have
only the exhibited points, nor that distinct labels are inequivalent
as elliptic-curve isogeny classes. We use exact local arguments, not
finite traces as a modularity proof.

## 1. Sharper depth bound via scalar Frobenius precision

Use the high-depth ordinary local criterion in
`bianchi-local-orientation-deep/README.md` (with explicit classical
Tate and Freitas–Mocanu references). We strengthen its sufficient
inequalities. Let M be the integral source Frobenius matrix and let
0≤k≤n be any certified scalar depth: M=aI+p^k A with a∈Z_p*.
(For k=0 this condition is automatic by taking a=1; for k>0 the unit
property follows from invertibility.) Suppose the target Frobenius
matrix M' is congruent to M modulo p^n after an invertible change of
basis and both have determinant q. Choose an integral lift of that
change of basis and perform the exact conjugation; then M'=M+p^n Y.
The two-dimensional determinant identity gives

    0 = det(M')−det(M)
      = p^n(a tr(Y)+p^k tr(adj(A)Y)+p^n det(Y)).

Therefore tr(Y) is divisible by p^k and the trace congruence is enhanced
from p^n to p^(n+k). The same identity applies to the characteristic
polynomial of any Frobenius lift of a potentially multiplicative target
(with determinant q). The source discriminant D has odd p-valuation
when L=Q(√p*) is imaginary, whereas a potentially multiplicative target's
is (q−1)². Thus they cannot meet the congruence if n+k>v_p(D).
Potential-good unramified targets are genuinely good as before. The
source integer trace t is uniquely determined by Hasse whenever

    p^(n+k) > |t|+2√q.

This sharper sufficient condition replaces p^n>4√q (it also works
with k=0). Both are tested using integer inequalities.

Once the traces are equal, X=2M−tI is divisible by p^k. The direct
interpolation from the preceding theorem

    C0 = (C+D^(-1) X' C X)/2

exactly intertwines Frobenius, and the error

    C0−C=(X'C−CX)X/(2D)

is divisible by p^(n+k−v_p(D)). Hence C0 has the original mod-p
intertwiner if n+k>v_p(D). The same integral Tate Hom argument and
inert-prime degree-parity proof apply without change. The exact
orientation-existence converse by actual cyclic isogenies is also
unchanged. In particular no claim of full Tate-module equality or
higher-digit correspondence follows from this single-level theorem.

When p=7, D=−7 fπ² and v₇(D)≥3, one can certify k≥1 without any
7-division field: reduce to the finite residue field and verify that
Frobenius is scalar modulo7. Its characteristic polynomial has a
repeated root in F₇. If the matrix has a nontrivial unipotent part,
the projective action on the 24 x-coordinates of nonzero 7-torsion
has an orbit of size divisible by7. Conversely a scalar matrix
permutes these x-coordinates with order dividing3. The search uses
factor degrees of the degree24 division polynomial; the independent
verification instead checks

    x^(q³) = x modulo ψ₇(x).

If this holds, π³P=±P for every nonzero P∈E[7]. Linearity forces a
common sign (apply to P,Q,P+Q for independent P,Q), so the nontrivial
unipotent part is absent. Thus k≥1. In the four selected scalar cases
this equality is certified exactly; we do not claim larger scalar depth.

## 2. Adding eight twist-good first-level certificates

`bianchi-local-orientation-twistgood/scan.gp/log/data.gp` tests the
remaining additive potentially good local places for a quadratic twist
with good reduction. For residue characteristic odd, test the two
ramified classes represented by a uniformizer times a unit nonsquare.
At residue characteristic2 the uniformizer and the representatives
1+π^j b (1≤j≤2e, b in a residue-field additive basis) generate the local
squareclasses, since residue multiplicative group has odd order and
U_(2e+1) consists of squares by Hensel. Only actual successes are used;
no claim is needed about negative cases. Twisting both curves by the
same quadratic character preserves symplectic type, as explained in
`bianchi-local-orientation-deep/README.md` §7 (Freitas–Mocanu
Corollary 5.23 covers the first-level Q_l case).

Eight D31 labels at dyadic places acquire actually good ordinary twists
of residue q=2 and trace ±1. They have the unconditional residue theorem
of `bianchi-local-orientation-good2/README.md`. All eight explicit twist
parameters are verified by changing to an integral local minimal model,
checking good reduction and enumerating all affine points over F₂ in
`bianchi-local-orientation-twistgood/verify.gp/log`. No additional D59
label is claimed by this scan. These eight are additional to the 198
first-level labels previously identified by v435/v436.

## 3. Extended good-prime certificates

Starting from the earlier complete arithmetic source and the
1500-bound intermediate data, `scan.gp` tests larger rational split
primes up to 50000, and inert primes up to1500, applying §1 with k=0
or the independently checked k=1. This is a search for positive
witnesses; the completeness of the final orientation partition does
not require excluding every candidate at every tested prime. The
selected witnesses and minimum certified depth in this scan are in
`data.gp`:

```
                         mod 7   mod49  mod343 mod2401
D31       (232 labels)     180     188     204     212
D59       (100 labels)      26      78      96      96
combined  (332 labels)     206     266     300     308
```

These are certified upper-depth thresholds for the obstruction, not
assertions that every label's first obstructed level is exactly its
listed level. Independent `verify.gp/log` verifies all 32 improved or
new selected deep witnesses (16 per field), comparing the exact source
model and prime, local good model and independent finite-field
quadratic-character trace, t²−4q=−7 fπ², ordinary condition, conductor
prime residue condition, and the two strengthened depth inequalities.
It verifies four k=1 witnesses by the division polynomial modular
power method of §1, rather than by the search's factor-degree method.
Largest new selected residue field is q=6449. Earlier unchanged
witnesses are independently certified in the preceding deep and
good-dyadic packages. This is exact finite arithmetic.

## 4. Actual global opposite-oriented partners for every remaining label

The remaining D31 20 labels and D59 4 labels all have a prime-degree
isogeny over their original base field, recorded in
`bianchi-local-orientation-isogeny/data.gp`: respectively 12+2
of degree3, 8+2 of degree5. `verify.gp` constructs actual rational maps
from each source equation to a nonsingular short target equation; the
maps are stored in `maps.gp`. They have coordinate form

    (x,y) ↦ (P(x)/G(x)², Q(x,y)/G(x)³).

Writing Q=R(x)y+S(x), the verifier checks the target short cubic equation
identically after imposing the **original** source Weierstrass relation

    y²+(a₁x+a₃)y=x³+a₂x²+a₄x+a₆.

In particular both the coefficient of y and the constant coefficient
are checked exactly. It verifies deg P equals the prime degree, deg G
=(degree−1)/2, coprimality, and target nonsingularity. The rational map
extends to a morphism of smooth proper elliptic curves; the x-coordinate
has a pole at infinity, so it sends the origins to each other and is a
group homomorphism. Its degree is exactly the x-coordinate rational
map's degree, since the x-projections both have degree2. Thus they are
actual rational isogenies, independently of the computed isogeny matrix.
On prime-to-degree level 7^n torsion an isogeny has Weil pairing
multiplier its degree =3 or5; their symbols modulo7 are −1, so it
gives an antisymplectic noncuspidal point for all n≥1. The maps do
not provide new isogeny classes, and no priority claim is made.

The final verifier checks exact disjoint union of all 332 source labels
between the ≤4 local certificates and these 24 global isogeny witnesses.
Thus it is an unconditional complete orientation classification for this
finite set **at level 7^4**. For greater n the 308 local exclusions persist
by reduction of any level-p^n isomorphism, and the 24 isogeny witnesses
persist at every level. We do not infer that the local exclusions hold
at lower levels than those actually certified.

## Replay order

Run the already certified preceding wild/good2/deep packages. Then from
workspace root run (remove append outputs before regeneration):

    gp -fq bianchi-local-orientation-twistgood/verify.gp
    gp -fq bianchi-local-orientation-isogeny/verify.gp
    gp -fq bianchi-local-orientation-expanded/verify.gp

The explicit `data.gp`, `maps.gp`, and the exact preceding model data
are the input certificates; the larger search scripts are reproducible
but not logically necessary for verification. All proofs are unconditional.
