# Exact normalized j-map and reference fiber on the Gaussian source quartics

An additive certificate to the source-field Gaussian inverse. From the
already recovered primitive quartic form F alone (with coefficients in
Q(i)), export-coeff.gp obtains the 15 ordered Gaussian coefficients.
The exact sparse polynomial calculation klein-jmap.py constructs

- H: the determinant of the 3-by-3 Hessian matrix of F;
- J: the bordered determinant, with grad H as last row/column and zero
  lower-right entry;
- L: the determinant with columns (or rows) grad F, grad H, grad J.

Each is divided by its actual Gaussian content, a harmless nonzero
scalar. Degrees are 6,14,21. In the quotient of Q(i)[x,y,z] by F the
computation verifies every coefficient of the exact identity

    J^3 = k H^7 + l L^2.

The constants are respectively

    (k,l) = (472+230i,-216), (5/2+2i,27/2).

All three covariants are nonzero in the quotient. This is the same
Klein invariant normalization and orbit-divisor argument proved in
the Q main note: the H-, J-, and L-divisors give the order-7, -3, -2
branch orbits, respectively, and hence the induced modular map is

    j = 1728 J^3 / (k H^7).

This is an exact algebraic calculation, not numerical interpolation.
The maps are constructed without the reference elliptic equation.

## Posthoc calibration

Only after the quartics and maps are fixed, use the known original
Gaussian reference E0:y²=x³+(-2-i)x-1-i. Its exact j-invariant is
(-162432+186624i)/41. For each orientation solve F=0 and

    1728 J^3 - j(E0) k H^7 = 0.

On z=1, elimination of x gives an exact degree-168 resultant in y.
PARI's nfroots over Q(i) computes all field-rational roots, followed
by each x-gcd and field-root computation. The z=0,y=1 chart and
[1:0:0] are checked separately. Reject any point with H=0 and verify
all retained points by substitution into F and the exact j-map.

The first orientation has no Q(i)-rational point in this fiber.
The second orientation has exactly one:

    [(-35476-17738i)/5, (-3528-1176i)/85, 1].

This is a check of an actual point and of the pairing orientation.
It neither classifies the whole genus-three curve nor finds a point
from an arbitrary Bianchi source without the supplied j-value.

Run from the common workspace root after the main Gaussian package:

    bash bianchi-mod7-gaussian/run-jmap.sh

The two logs record exact coefficient identities and a complete
field-rational fiber check. The reference equation is only used in
posthoc-jfiber.gp, not in the covariant inverse.
