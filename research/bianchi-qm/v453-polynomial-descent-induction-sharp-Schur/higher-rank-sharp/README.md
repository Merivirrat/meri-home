# A sharper exponent in the global higher-rank Schur resultant

This is a refinement of the preceding global higher-rank
Schur-index cut (same hypotheses, and the same trace-algebra
reduction and finite ray-character sieve). It avoids a redundant
d-th power in the global reciprocity step.

Retain the notation n=md, degree d of the local division algebra
at coefficient prime p, f=[F:Q], determinant chi_p^k with k>=0,
B=B_n=lcm{b:phi(b)<=n}, and residue determinant character
eta:G_F -> F_(p^d)^*. The prior proof gives

* eta^B unramified away from p;
* eta(rec_w(a))^d = a^(-k*[F_w:Qp]) mod p for a in Z_p^*
  and w|p;
* at an unramified place v away from p, eta(Frob_v) is a
  product of m of the n indexed roots of the rational
  characteristic polynomial P_v reduced mod p.

Since d divides n, phi(d)<=d<=n. Thus d divides B. At w|p
we can raise the local rational-unit identity directly to B/d:

    eta(rec_w(a))^B = a^(-k*[F_w:Qp]*B/d).

Take a rational prime q not equal to p at which all v|q are
good. Apply global reciprocity to the principal idele q
under eta^B. Every local unit contribution outside p is
trivial; archimedean signs are trivial after the even power
B; at places above q the valuation is e_v=v_v(q). Since
sum_(w|p)[F_w:Qp] = f, we obtain, without further powering,

    product_(v|q) eta(Frob_v)^(e_v*B) = q^(k*f*B/d).

Let W_q be the same monic integer exterior-root-product
polynomial of the previous theorem, with roots

    gamma_(I_v) =
        product_(v|q)(product_(j in I_v) alpha_(v,j))^e_v,
        |I_v|=m.

The reduction formula now shows that one of its roots,
in a p-adic splitting extension reduced to algebraic closure
of F_p, satisfies gamma^B=q^(k*f*B/d). Thus the sharper
necessary integer cut is

    Cnew_(q,d) = q * Res_X(W_q(X), X^B - q^(k*f*B/d)).

Every coefficient prime with Schur index d divides this integer.
The factor q again covers the case p=q without a local
Frobenius comparison at the coefficient prime.
The polynomial is integral because d divides B and k>=0.

The new cut divides the former one
q*Res(W_q,X^(dB)-q^(k*f*B)): the second polynomial of the
former resultant is a multiple of the second polynomial of
the new resultant, by the difference-of-d-th-powers identity,
and resultants are multiplicative in that polynomial.
This improves precision of the finite gcd, possibly removing
redundant primes. The finite ray-character conductor constraint
and all Hodge--Newton/monodromy/primary-factor tests from
the preceding notes remain valid.

## Exact relation to the rank-two formulas

For n=d=2, B=12, m=1, F imaginary quadratic, k=1.
In the following identities R denotes the resultant
before the leading q. Write T_j(t,Q) for the sum of the
j-th powers of roots of X²-tX+Q.

* If rational q is inert, W_q has roots alpha,beta with
  product q². Hence

      R=(alpha^12-q^12)(beta^12-q^12)
       = -q^12*(T_12(a_v,q²)-2*q^12).

* If q splits as v,w, W_q has roots alpha*gamma,alpha*delta,
  beta*gamma,beta*delta with alpha*beta=gamma*delta=q.
  Put A=alpha^12, B'=beta^12, C=gamma^12, D'=delta^12,
  U=q^12. Then AB'=CD'=U.
  Factor the four differences, for example AC-U=A(C-B'),
  and similarly the other three. Their product is

      U^3*((A+B')-(C+D'))²
        = q^36*(T_12(a_v,q)-T_12(a_w,q))².

* If q is ramified and good, e_v=2 and W_q has roots
  alpha²,beta² with alpha*beta=q. Thus

      R=-q^12*(T_24(a_v,q)-2*q^12).

These are exactly the previously used rank-two inert,
split-pair, and ramified cuts up to powers and the harmless
factor q. In the split case q is itself already excluded as
a possible division prime by the local Hodge-degree argument.

## Improved residual nonvanishing threshold

Under the previous sufficient independent-SL_n monodromy
hypotheses, the same nonvanishing argument works with the
sharper cut: on determinant-one diagonal matrix with
exponents 1,2,...,2^(n-2),-(2^(n-1)-1), every nonempty
proper subset sum is nonzero with absolute value at most
2^(n-1)-1. The right-hand constant can be expressed via
the determinant to the integral power B/d (and the analogous
product in the quadratic case). Thus generic diagonal
choice makes all factors nonzero.

For the finite residual version at auxiliary prime l, one
can now require only

    l-1 > B*(2^(n-1)-1)

rather than the former extra factor d. The same actual
SL_n or independent joint SL_n x SL_n residual-image
hypotheses and exact Chebotarev bound apply.

This is not an assertion of nonvanishing for arbitrary
monodromy. In rank four with a weight-one reciprocal
polynomial and d=2, the exterior square still has a
reciprocal-pair root forcing the cut to vanish, so the
known limitation persists.

## Reproducible synthetic algebra test

The included check.py uses the same synthetic rank-four
reciprocal Weil polynomial at q=5 as the preceding note.
It verifies B_4=120, that the d=2 old/new cuts are both
zero, that the d=4 cuts are both nonzero, and directly
checks divisibility and reduced bit lengths of the exact
integer resultants. It also gives an exact symbolic check
of the three rank-two resultant identities, using variables
alpha,beta,gamma,delta with prescribed determinants. No
actual automorphic or geometric occurrence is claimed for
the synthetic polynomial.
