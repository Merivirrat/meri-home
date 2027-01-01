# Exact reference j-fiber on the two source-only Q Klein quartics

This is an independent posthoc validation of the normalized j-maps
computed from the source-only degree-eight/degree-42 inverse, after
the equations and their covariants are fixed. The original reference
curve E:y²=x³−x+1 has j=−6912/23. For each of the two constructed
quartics, the j-map is 1728 J³/(k H⁷), in the notation of the
main note.

posthoc-jfiber.gp solves the exact equation of the quartic F=0
together with 23 J³+4k H⁷=0. On the affine chart z=1 the exact
resultant eliminating x has degree 168 in each orientation.
All rational roots are found by exact polynomial rational factor
tests, then back-substituted by a polynomial gcd in x. The z=0,
y=1 chart and the remaining point [1:0:0] are also checked. The
denominator H is required to be nonzero and the actual j-value
is verified by rational substitution.

Results:
- Source orientation 1: no rational point in this reference-j fiber.
- Source orientation 2: exactly one rational point
  `[-17738/5,1176/17,1]`.

This confirms the expected pairing calibration and an actual
rational point on the direct twist, without assuming an
automorphism or numerical coordinate recognition. It only
classifies the points above this **one** j-value; it is not a
classification of all rational points on either Klein quartic
and does not prove a general existence theorem.

Replay after the main package:
```
tools-pari/installed/usr/bin/gp -fq -s 2000000000 bianchi-mod7-axis-quartic/posthoc-jfiber.gp
```
The exact log records the degree-168 resultants and the final
PASS marker.
