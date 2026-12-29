# v158 — actual Hecke-only odd-prime inversion: D1767 QM15

**Result.** From the pinned 26 stored coefficients of the Bianchi
eigenform 2.0.1767.1-9.1-a alone, recover its exact full coarse mod-3 level
field, then solve the explicit v157 inverse curve to construct the full
Shimura parameter. The finite level field is a degree 72 Galois field
over Q, the splitting field of

    X^12 + 1525 X^9 - 3027 X^6 + 1525 X^3 + 1.

The inverse examines only seventeen surviving ordinary units, obtains
eight ordered pairs, and recovers j=225 with (s,y)=(±45,±84 sqrt(-1767)).
This is an arithmetic inverse construction directly from published
Hecke data for a previously globally certified case, rather than a
new Bianchi label or a proof that every QM15 target has geometry.

## 1. Separation of input, inversion and verification

* **Input:** the pinned published Hecke coefficients, field K, level
  support, and local division trace algebra of discriminant-15 QM.
  This is the actual D1767 label with prior certification in v68.
  Its division trace-algebra hypothesis is known for this control;
  for a new target it must be established independently (e.g. v139).
* **Inverse:** determine the quadratic sign and cubic Kummer space by
  complete global S-unit arithmetic and Frobenius tests, not using
  the known Shimura point or known geometric division fields. Solve
  the v157 explicit curve on a small ordinary-unit lattice shell.
* **Verification only:** geometry_field.gp and check_level3.py use
  the known point and separately recover its level fields and verify
  residue splitting directly. The desired parameter found by the
  inverse coincides with the v68 point, so v68 supplies the exact
  Mestre reconstruction, conductor, and global compatible-system match.

## 2. Exact field extraction from the stored Hecke input

Let K=Q(sqrt(-1767)), k=K(zeta_3)=Q(sqrt(-3),sqrt(589)).
The local quaternion division trace algebra at 3 gives the group
Dih(F3²) of coarse norm-one mod-3 level, with sign quotient C2.
At norm q≡1 mod3 the sign is nontrivial iff a_q≡0 mod3. Full splitting
is equivalent to 1±a_q+q≡0 mod9, as proved in v157. For primes of
higher absolute residue degree, obtain the compatible Frobenius trace
by the usual power recurrence. This enables using the norm-25 input
at the inert rational prime 5, which a degree-one-only search misses.

* Complete six-dimensional S-squareclass space in k (S over 2,3).
  Using 26 pinned input entries, the 34 sign rows have rank 6 and
  determine the unique nonzero sign character. The resulting degree-8
  sign field M/Q has reduced polynomial

      x^8 - 17 x^6 + 364 x^4 + 1275 x^2 + 5625,

  discriminant 9748688599521 and certified class group [4,2].
* In M the cubic S-unit class space has dimension 10, its
  anti-invariant part under M/k has dimension 4. The 28 full-split
  rows have rank 2, leaving a two-dimensional nullspace. All 16
  non-splitting rows are nonzero on it. Four explicit non-splitting
  witnesses exclude all four projective lines, so the actual
  Kummer space has dimension exactly 2, not just an upper bound.
* In standard PARI BNF coordinate order (three fundamental units,
  root of unity), the resulting two exponent columns are
  (1,0,0,2) and (0,1,0,0) modulo 3. They happen to be ordinary unit
  classes. This proves [L:M]=9, [L:k]=18 and [L:Q]=72.
  Global exactness is obtained from complete finite class spaces and
  splitting constraints; this is not a finite-prime extrapolation.

The secondary independent finite-field reconstruction described in
finite-field-proof.md uses the globally certified v68 model solely as
a Hecke oracle, at a larger sample of rational degree-one primes.
It provides a second check but is unnecessary to the primary inverse,
which uses the pinned stored Hecke data only. No newly computed Hecke
operators, sextic, or known Shimura parameter are needed in the primary
inverse.

## 3. Inverse parameter from a unit-shell search

The v157 cover was proved to be

    (z^3-1)^2 (w^3-1)^2 = 25 z^3 w^3.

Let t,t' be representatives in M of cubic classes of the extracted
space W. Seek two classes spanning W and solve

    A(t) A(t')=25, where A(t)=(t-1)^2/t.

Ordinary units are a search strategy (not a necessary condition in
general); the full inverse includes arbitrary representatives of
the classes. Enumerate all unit exponents in [-1,1] for three
fundamental units and all six roots of unity (162 initially).
Keep only the nontrivial units whose cubic classes lie in W. This
leaves 17. Check all ordered pairs for the displayed identity
and rank-two class span, reconstruct

    v = [t'(t-1)^2 - t^2 - 21t/2 - 1]/5,
    x = 16(t+t^(-1))+50, Y = 64v(1-t^(-2)),
    s = (x^2-324)/(2 sqrt(-3) Y),
    y = x/(2 sqrt(-3)) - sqrt(-3) s^2,

and test by rational linear algebra whether s,y lie in K. The script
discovers eight ordered pairs, all giving j=s²/9=225 and the four
signed K-points (±45,±84 sqrt(-1767)). This only exhausts the stated
finite ordinary-unit radius; it is not a complete rational-point
enumeration on the genus-13 twist. The recovered parameter is the
v68 globally certified one, which was not input to the search.

## 4. Closed absolute polynomial, independent geometric replay

From the recovered point s=45,y=84 sqrt(-1767), choose sqrt(-3)
so x=504 sqrt(589)-12150. Then

    t + 1/t = (63 sqrt(589)-1525)/2.

Thus t has the reciprocal polynomial
P(T)=T^4+1525T^3-3027T²+1525T+1. Translation by (82,0) on E
gives t'+1/t'=(-63 sqrt(589)-1525)/2. Therefore t,t^(-1),t',t'^(-1)
are exactly the roots of P. The two discriminants multiply to
-151875=-3·225², so the splitting field of P contains sqrt(-3);
it is exactly M. PARI independently gives quartic Galois group
D4 and reduces the compositum of Q(t) with Q(sqrt(-3)) to the
same reduced polynomial and class group as the Hecke extraction.
See geometry_field.gp.

Both t and t' are ordinary units, with exponents [-1,1,0,1]
and [1,1,0,5] in the standard BNF order; their classes span the
same Kummer space as the independently extracted Hecke classes.
Independently check_level3.py examines 512 marked rows over 88
rational primes p<2500, including 192 sign-nonsplit and 320
translation tests. All exact mod-3 and mod-9 splitting conditions
agree with the explicit covering. Two degree-one places over 13
give independent cubic residue vectors (1,0) and (0,1) in the
fixed residue primitive cube root convention. Thus the two
Kummer classes are independent.

The full field over Q is the splitting field of P(T³):
the roots are all cubic roots of t,t^(-1),t',t'^(-1), including
their primitive-cube-root multiples. This identifies the
degree-72 Galois field intrinsically, with [L:K]=36 and
[L:k]=18, the maximum coarse ramified level-3 degrees. The
Hecke-side finite-space reconstruction and geometric Kummer
independence each give exact degrees and an identical subspace.

## 5. Reproduction and status

Inputs and proofs: ../v157-qm15-full-level3 (level curve);
../v68-D1767-QM15-Mestre-Hecke (global identification).
Use PARI/GP 2.17.2 and Python3+SymPy. See the source extraction
and replay scripts for the pinned exact data and reproducibility.
No bulk upstream trace array is redistributed.

New to this project: exact odd-ramified full-level inversion
from stored Hecke data, including the full finite field and the
actual Shimura parameter. Independent computational and mathematical
audits passed. General occurrence, descent, and effective global
rational-point enumeration remain open. No worldwide-first claim
and no new Bianchi label established here.
