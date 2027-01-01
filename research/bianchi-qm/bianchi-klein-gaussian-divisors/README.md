# Bounded extra rational divisor search, Gaussian control

Enumerated 140,041 distinct lines y=mx+n over Q(i), where m and n
have Gaussian integer numerators in the square [-5,5]^2 and
denominator in {1,1+i,2,2+i,2−i,3,3+i,3−i,2+2i,3+2i,3−2i}.
Exact number-field quartic factorization finds only the two
quadratic factors on y=x+1+i and one quadratic factor on
y=(1−x)/2. The latter is the remaining pair of a tangent line
through the known P1, so its class relative to 2P0 equals
H−2P1−2P0. The former line has its two complementary
quadratic divisors summing to H. Testing one factor's class
via actual formal group arithmetic over both 13-adic places gives
coordinates (9,12) modulo13 in the two known divisor span;
the tangent residual class likewise has (5,11).
This does not prove the first divisor is in the rational
span, only that it does not provide independence by this test.
There is no new certified rank direction or exclusion of
higher-height/higher-degree divisor classes.
The scripts degree2.py and degree2-2.py, with logs, in the
companion p13 folder verify the formal comparisons.
