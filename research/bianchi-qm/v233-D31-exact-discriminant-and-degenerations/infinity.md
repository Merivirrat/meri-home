# Supplement: the infinity chart of v233

Set v=1/u and use the plane equation g_v(X,Y,Z)=v⁴ f_(1/v)(X,Y,vZ). Exact substitution in the 15 polynomial coefficients shows that g_v is polynomial in v and that

 g_0(X,Y,Z) = -839808000 (X²+31Y²)².

Thus the projective limit in this chart is a double pair of conjugate lines (defined over Q(sqrt(-31)), meeting at [0:0:1]), not a smooth genus-three curve and not a doubled *smooth* conic like the nine finite P9 fibers.

For a ternary quartic, the partial-derivative resultant is of degree 27 in the quartic coefficients and under a linear substitution A in the variables transforms by (det A)^36. The latter exponent is 27 from the variable substitution of three cubic forms and 9 from the chain-rule linear combination of the three cubics. Hence

 Res(grad g_v)=v^(4*27+36) Res(grad f_(1/v)).

The degree-129 resultant of v233 has nonzero leading coefficient, so the order of vanishing in this infinity chart is exactly 144−129=15. Together with v233 this describes the complete exceptional parameter locus of these explicit canonical plane models, including infinity. It does not assert stable reduction type or triviality of the Serre twist. The exact substitution is in infinity.py.
