# Concrete restriction-of-scalars equations for a known class-number-two CM Bianchi surface

## Model

Let
```
K = Q(sqrt(-3)),    R = Q(sqrt(5)),
M = Q(sqrt(-15)),   L = KR = H_M,
w = (1+sqrt(5))/2.
```
The elliptic curve over the real quadratic field R is

  Y²+(w−1)XY+(w−1)Y
    = X³+(w+1)X²+(8w−1)X+(14w+2).

Its maximal-order CM is by M; its j-invariant is
(-191025+85995√5)/2. Its conductor over R equals (45).
On L its exact conductor is (15), with exponent 2 at each
of the unique primes above 3 and 5, absolute norm 50625.

Set A = Res_{L/K}(E_R ×_R L), an abelian surface over K.
This is base change of Res_{R/Q}(E_R). Its L-function is
the square of that of the Bianchi form with LMFDB label

  2.0.3.1-5625.1-a.

The classical source is the unique quadratic-coefficient
newform of level 225 and weight 2, label 225.2.a.f,
which has CM by M and inner twist by K. The existence
of its associated abelian surface over K was already
recorded in §2 of Cremona–Dembélé–Pacetti–Schembri–Voight,
On rational Bianchi newforms and abelian surfaces with
quaternionic multiplication, arXiv:1907.12103, DOI
10.1007/978-3-030-80914-0_11 (2022). That source listed
no explicit equation in this case. This calculation gives
a small explicit elliptic model and Weil restriction
description instead of an abstract modular abelian factor;
it is not a claim of a first labelled realization in
the literature.

The CM realization theorem and ramification addendum
give that End_K^0(A) is indefinite quaternion division
of discriminant 15 (ramified exactly at 3,5).
No elliptic curve over K realizes the individual rank-two
system, since M has class number two and its degree-two
singular moduli are real. See the [ramification addendum](ramification-addendum.md) and [v56](../v56-dihedral-geometric-realization/README.md).

## Explicit affine equations

For a direct affine description of the surface, put r=√5
and write x=x0+r x1 and y=y0+r y1 in L over K. Define

  U=x0*y0+5*x1*y1, V=x0*y1+x1*y0,
  H=x0²+5*x1², J=2*x0*x1.

The two equations on this affine Weil restriction chart,
obtained by expanding 2 times the displayed Weierstrass
equation, are

  2(y0²+5y1²)+5V−U+5y1−y0
      =2(x0³+15x0*x1²)+5J+3H+40x1+6x0+18,

  4y0*y1+U−V+y0−y1
      =2(3x0²*x1+5x1³)+H+3J+8x0+6x1+14.

Their coefficients are rational, so also in K. These
equations describe the Weil restriction of the affine
Weierstrass open subset; the abelian surface itself is
the Weil restriction of the proper smooth elliptic
curve, not merely an arbitrary projective closure of
these affine polynomials. The natural polarization of
the Weil restriction is principal (product of the
conjugate elliptic polarizations, descending by Weil
restriction), and is geometrically decomposable. We
do not claim an indecomposable principal polarization
or a genus-two Jacobian equation.

## Exact arithmetic proof

1. PARI/GP computes in level 225, weight 2, trivial
   character, newspace of dimension 7 the six Galois
   orbits, with one quadratic orbit with coefficient
   field y²−y−1. The exact mfisCM calculation of this
   form gives discriminant −15. We verify the quadratic
   twist by character −3 lies in the same level-225
   newspace by mftobasis (exact coefficients returned
   in the level-225 basis). Its basis-coordinate vector
   equals the conjugate of the original vector. Both
   forms also agree after coefficient conjugation
   through the common-level Sturm bound 60, including
   zero and bad-prime coefficients. Hence base change
   to K is cuspidal and rational. This is the previously
   identified classical source for label 5625.1-a.

2. The absolute field L may be represented by
   t⁴−4t²+64=0, with t=√5+√−3, r=(t+8/t)/2, s=(t−8/t)/2.
   Its discriminant is 225, its class number one
   (certified), M has discriminant −15 and class number
   two (certified), and rs=√−15 embeds M. Thus the
   relative discriminant of L/M has norm 1, and
   L is precisely H_M.

3. The Hilbert class polynomial for the maximal order
   of M is computed exactly as X²+191025X−121287375.
   The chosen j is one of its roots. Define
   k=j/(1728−j). The short model
   E0: y²=x³+3k x+2k over L has that j.
   Its exact bad prime support is the primes of L over
   3,5,7,11. The dihedral construction in [v56](../v56-dihedral-geometric-realization/README.md) shows that
   **some quadratic twist of this fixed CM curve E0/L
   realizes the restriction of the rank-two representation**
   of f to G_L: its CM field and infinity type are fixed
   (choose the embedding matching the inducing character),
   and the ratio of the two M-valued algebraic CM
   characters is finite in μ(M)={±1}. The other maximal
   CM j choice is immaterial to this argument: the two
   CM elliptic curves have the same CM field and their
   chosen one-dimensional characters have the same
   M-norm type after selecting the embedding. Since
   the restriction of f is unramified outside 3,5 by
   classical modularity, the possible twist characters
   must be unramified outside the union S of the prime
   support of E0 and 3,5. This follows from
   Néron–Ogg–Shafarevich at a coefficient prime
   different from the residue characteristic. Thus all
   permitted twist classes belong to the finite
   L(S,2), with no extra height restriction.

4. L has class number one and unit rank one, and S has
   six primes, so L(S,2) has dimension eight (free unit,
   root of unity, and six S-unit factors). The exact
   basis is computed and verified in model-replay.gp.
   For a good rational prime p and P of L of residue
   degree f, the trace of the known classical
   representation restricted to G_L is a_p(f) if f=1
   and a_p(f)²−2p if f=2. These traces are rational
   integers, and the candidate E0's absolute traces
   match. Nonzero signed traces impose exact quadratic
   linear equations. The displayed solver has full
   rank eight already at primes above 13,17,19,31,61
   and a unique squareclass solution:
   d=−77(1+√−3)/2. Writing a=(1+√−3)/2, note that
   d/77=a⁴, a square in L. The short quadratic twist
   thus admits the real model with
   A4=6240√5−3675, A6=320320√5−188650.
   Exact minimal-model conversion over R gives the
   small E_R stated above, and direct base-change
   verifies its L-conductor (15).

   Crucially, since existence of a twist in this
   **exhaustive finite space** is proved in step 3,
   a full-rank sign system identifies the actual
   representation globally, rather than merely
   proposing a curve from a finite match. The proof
   needs no estimate about a finite number of sampled
   traces. As additional exact arithmetic checks, the
   replay compares all 404 good L-prime traces above
   rational p≤997 with restriction of the computed
   classical newform. All agree.

5. Independently of the literature's known label
   identification, the pinned public source file
   newforms/newforms.3.1-150000 has row 1110 with
   label 2.0.3.1-5625.1-a, blob object
   84b0e431cd8ac3ef6eb023ac89e67dc974db8c6d.
   Its 200-entry coefficient vector agrees exactly with
   the LMFDB public data for that label. The base-change
   coefficient formula computes all 198 good stored
   values (two entries at the bad rational primes 3,5
   are omitted), and they all match. This source
   comparison corroborates the already published
   exact classical source identification and is not
   substituted for the global character proof.

## Reproduction

Run using PARI/GP 2.17.2 or compatible from this folder:

```
gp -q -f -s 500000000 model-replay.gp
```

For optional exact actual-source comparison, use
```
python3 restore-source.py
gp -q -f -s 500000000 compare-source.gp
```
The public raw file is large. If it is already cached
locally use `restore-source.py --blob FILE` to verify
the exact Git blob SHA and row. Alternatively a trusted
copy of the pinned specific source row can be supplied
with `--row FILE`; its exact metadata and trace-vector
digest are checked. The generated target-data.gp is
not for publication; no upstream bulk trace vector or
blob is redistributed. Source manifest and calculation
logs suffice to reconstruct all checks.

## References

* Cremona–Dembélé–Pacetti–Schembri–Voight, arXiv:1907.12103,
  DOI 10.1007/978-3-030-80914-0_11, §2 (prior known
  5625.1-a/classical225.2.a.f example).
* Cremona, JLMS 45 (1992), 404–416, DOI 10.1112/jlms/s2-45.3.404,
  class-number-one/two CM extra-twist abelian surfaces.
* [Direct CM theorem v56](../v56-dihedral-geometric-realization/README.md) and [ramification addendum](ramification-addendum.md).
* Pinned source data and public LMFDB label
  https://www.lmfdb.org/ModularForm/GL2/ImaginaryQuadratic/data/2.0.3.1-5625.1-a.
