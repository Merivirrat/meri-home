# End-to-end inversion of a genuine Bianchi control at level 25 from residual field and Hecke data

The previous notes recover an actual elliptic reference at level 5 from
the degree-twelve residual field (bianchi-mod5-paley-conic, v420), and
recover the next relative Kummer class from signed mod-25 Hecke traces
(bianchi-mod25-hecke-D3). Here these stages are integrated, followed by
a blind parameter search in the newly constructed reference's direct
5-congruence family. The synthetic genuine target is actually recovered,
with exact conductor and all 804 stored integer Hecke traces, not merely
a matching residual class.

This is an unconditional, reproducible control of the targeted inverse
algorithm. It is not a general rational-point algorithm for all
level-25 twists (high genus), a new missing catalogue packet, or a
proof of generalized Eichler--Shimura. The geometric tools are the
classical Shepherd--Barron--Taylor/Klein/Fisher constructions; the
arithmetic class recovery and independent source-only integration are
as proved in the preceding notes.

## 1. Strict source-only inputs and reference selection

Let K=Q(w), w²−w+1=0. The only source target inputs are its full-image
degree-twelve vector-class residual field as in v420 (absolute degree
24), its conductor ideal, the 412 signed residual Hecke rows
`source-signed.gp`, and the 804 exact integer Hecke rows in the
companion D3 `trace-data.gp`. The target system is the already
constructed synthetic genuine E1 of the companion D3 control:
the source-generator script reads its equation solely to write these
trace/conductor data. No subsequent inverse stage reads that equation.
The new reference's x(P) coordinate is derived from the residual field,
not read from the old curve.

The v420 source-only Paley conics and their Klein j-maps depend only on
the residual field. The script reference.gp evaluates the two maps in
the previous height-order box and then recovers the quadratic scalar
twists **using the target E1 signed traces**. The two smallest distinct
j-values are selected by exact ideal-based height. Both give actual
linear 5-congruent models by the full-rank character reconstruction
theorem of v420. In the present support the sign-class dimensions are
18 and 17, attaining full rank at p=157 (21 tests) and p=109 (18 tests),
respectively; all 319 and 322 nonzero trace tests pass.

The second, distinct derived model is
```
E2: [w, 2, 1+w, 25w−18, −35w−3], conductor norm 3139=43*73.
```
It is not the original historical reference of the target E1 control.
Its mod-5 representation is the prescribed one, and its actual
modularity follows from Caraiani--Newton Theorem 7.1(1). Full residual
image excludes CM, and its two Frobenius traces over p=7 are 2,1,
excluding even twisted base change. The direct orientation is conic 2
as certified in v420. Both the known synthetic target, a direct Fisher
family point of the original norm-73 reference, and E2 correspond to
that same paired modular twist. Thus their congruence is paired
symplectically. The E2 division polynomial over the supplied degree-24
field factors [1,1,10]; an exact linear root (checked by substitution)
provides the new 5-torsion vector-class label.

## 2. Exact relative mod-25 class from target traces versus E2

The companion D3 proof rigorously eliminates the entire 5-primary
class group of this degree-24 field by 415 verified principal ideals
and an unconditional explicit-formula bound. Its maximal-order
discriminant is 3^12*5^22*73^8 and signature (0,12).
The support now lies above 5,11,43,73,17599,936259. There are
2,4,6,4,14,10 primes over these, respectively. With no mu5 in the field,
the complete Kummer group has dimension 11+40=51. The provisional PARI
basis is checked by exact principal-ideal factorization; rank 51
proves actual independence and completeness modulo fifth powers.

For good labeled primes with nontrivial mod-5 unipotent Frobenius,
the same trace-to-Kummer formula of v417 applies using E2's actual
5-torsion finite-field Weil pairing and transvection parameter.
The first full rank 51 occurs at **p=7321 after 65 tests**; all
**240** exact tests through 30000 pass. The recovered field element
is stored in recovered.gp. Its coordinates in the verified basis are
```
[0,0,0,3,1,3,0,2,4,2,0,0,0,0,0,4,1,1,4,0,4,1,0,0,0,0,0,1,
 0,0,4,0,0,4,1,0,4,1,0,0,0,4,0,0,1,4,1,4,1,0,0].
```
This entire inverse stage uses the newly constructed E2 and the target
trace packet, rather than the historical reference E0. No mod-25
division polynomial or splitting field is constructed.

## 3. Explicit parameter search, before inspecting the target's equation

The script family-E2.gp constructs the direct Fisher level-5 family
from E2's short coefficients
```
a = 411w/16−39/2,   b = −3589w/72+2975/288.
```
It verifies symbolically the degree-twelve Klein cusp form D and
Hessian/Jacobian forms A,B of degrees 20,30, including
4A³+27B²=(4a³+27b²)D⁵ and leading coefficients a,b (reference at
infinity). Over the vector-class field the cusp factor degrees are
[2,5,5], as in the single-Kummer equation of the earlier general
mod-25 inversion. For the arbitrary-order monic quintics Q1,Q2
the quotient R(t)=Q1(t)/Q2(t) at a correctly oriented parameter
must have class Drec or Drec^-1, depending on the arbitrary labeling.

The sieve computes separate masks for these two choices at 34 degree-one
field primes through rational p=601, all p≡1 mod15, outside the above
support and away from denominators. The prime ideal labels are determined
by the actual reduction of w. For each local parameter t in F_p∪{∞},
we check whether the residue of R(t)/Drec or R(t)*Drec is a fifth power.
At a zero of either reduced quintic the mask is conservatively both
choices; no unit-only exclusion is applied. At infinity the quotient
of monic quintics is 1. If the parameter numerator and denominator both
reduce to zero, that prime also gives no exclusion. These conventions
cannot eliminate a true point due to a nonprimitive representative or
a zero/pole of the Kummer function.

The integer search represents any finite t as
(a0+b0*w)/(c0+d0*w), with |a0|,|b0|,|c0|,|d0|≤H.
We may require gcd(a0,b0,c0,d0)=1 and choose the sign so
c0>0 or c0=0,d0>0; dividing a common rational gcd or changing sign
does not change t or increase H. No extra primitive **ideal** assumption
is made. The compiled exact sieve first tested H=32, then H=64.
(The original target j or equation has not been supplied to the search.)
Results:
```
infinity: excluded for both masks
H=32:  8,224,656 representative tuples, no survivor
H=64:  127,666,992 tuples, one surviving tuple
       [-31,-45,4,-8,1]
       t=(−31−45w)/(4−8w)=(121−107w)/12
```
The last entry is the direct quotient mask. This is finite-box
completeness only, not a claim that the high-genus curve has no other
rational points.

The survivor passes an actual exact fifth-root computation
in the degree-24 field: R(t)/Drec has a fifth root verified by powering,
whereas R(t)*Drec does not. The Fisher direct family gives an actual
elliptic curve at this parameter. The resulting conductor ideal HNF
is exactly the source
```
[13231209379223, 11771430736043; 0, 11],
norm 145543303171453.
```
All **804 exact integer Hecke coefficients** in the source trace packet
agree, not just mod 5 or mod 25. The exact minimal model is
```
[ w+1, w+2, w,
  15410032207w−10021468749,
  494289661286670w+33888825518336 ].
```
The paired direct family and equal relative class also prove the
prescribed level-25 congruence. Even if the two quintics were initially
unlabeled, the full-rank trace recovery on the E2 reference with these
same 804 rows identifies the candidate's actual relative class uniquely.
No reliance on the arbitrary factor order is necessary.

## 4. Independent posthoc verification (not an inverse input)

Only after the unique parameter, model, exact Kummer condition and
source conductor/trace tests have been completed does posthoc.gp
read the original synthetic E1 equation. The two short models have
exactly equal j-invariant. Their coefficient twist ratio is the
square of −243w, which is checked by exact algebra. Thus the constructed
model is K-isomorphic to the actual original target E1.
This validates full occurrence for this mathematical control, rather
than inferring characteristic-zero equality from a finite trace packet
alone.

The target's known full determinant mod-5 image, non-CM and genuine
modularity were rigorously established in the companion D3 control.
The present result supplies the missing stages: actual reference
construction without the historical curve, exact next-level class
recovery, and actual rational-point inversion of that class in a
nontrivial degree-24-field/Kummer problem.

## Replay

From the common workspace root: bash bianchi-from-hecke-mod25/run.sh.
The wrapper uses the frozen verified v420 conic/j-map data and the
companion D3 source trace and class5-certification inputs. To independently
reproduce those inputs first, run their published run.sh scripts.
In this replay the old target equation is used only by make-source.gp
to generate signed source data, and by posthoc.gp after all inversions.
The wrapper checks both search logs, exact root/conductor/trace
certificate, and final posthoc equality, rejecting GP errors.
