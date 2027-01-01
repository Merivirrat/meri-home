# An effective inert-prime witness for the nonzero source Schur gcd

This strengthens the earlier qualitative inert-prime argument
behind the source rational-prime gcd (v442-v447), by using one
specified large residual projective image and effective
Chebotarev. It also explains why more exact Hecke coefficients
at inert primes naturally resolve the zero-gcd finite-catalogue
cases. It is an effective bound conditional on the explicitly
stated residual-image hypothesis, not an unconditional uniform
small-prime bound for all Bianchi sources.

## Theorem

Let K/Q be imaginary quadratic and let r be a rank-two
compatible system with rational integer good traces t_v and
cyclotomic determinant. At one auxiliary prime l>=11 suppose
its residual projective representation

    P:G_K -> G <= PGL2(F_l),   PSL2(F_l) <= G,

has this actual image, unramified outside the specified finite support. Let S be the rational primes dividing
the field discriminant, l and the norm of the level (or any
larger known finite bad support). Set R=2*product of odd primes
in S and M=|PGL2(F_l)|=l(l²-1). Then there is a good rational
prime q inert in K, with

    q <= (4*M²*R)^(4*12577*M²),

at which the integer

    q*(T_12(t_v,q²)-2*q^12),  v|q,

is nonzero. Here T_0=2, T_1=t, T_m=t T_(m-1)-Q T_(m-2)
is the integer Frobenius power-trace recurrence at norm Q.

In particular the unified rational-prime Schur gcd of
v444 is nonzero as soon as coefficients at all good inert
rational primes up to that bound are included. No geometry
of the source is assumed. The bound is deliberately large.

## Proof of the finite group step

Take sigma in G_Q outside G_K. Put
P^sigma(h)=P(sigma h sigma^-1) and
H=image(P,P^sigma) inside G x G; both projections are onto G.
The common kernel in G_K is normal in G_Q (sigma interchanges
the two kernels, since sigma² belongs to G_K). It cuts out
a finite Galois extension L/Q of degree at most 2*M².

Write u=P(sigma²). On the outside coset,

    P((h sigma)^2)=P(h) P^sigma(h) u.

Let C=PSL2(F_l). The kernel in the second factor of H's first
projection is normal in G. Since C is nonabelian simple, and
its centralizer in PGL2(F_l) is trivial, every nontrivial
normal subgroup of G contains C. (Indeed its intersection
with C is normal in C; if trivial then the commutator with C
is trivial.) Hence there are two cases.

* If that kernel contains C, take P(h)=1 and vary P^sigma(h)
  through C. The displayed squares range over the full coset
  C*u in PGL2(F_l).
* If that kernel is trivial, H is the graph of an automorphism
  f of G. Here G=C or PGL2(F_l). Over a prime field, every
  automorphism of C is induced by conjugation by some
  x in PGL2(F_l); the same follows for G=PGL2 from the
  characteristic simple subgroup and its trivial centralizer.
  Since f²=Int(u) on G, the trivial centralizer gives u=x².
  The outside squares are consequently (P(h)x)², with
  P(h)x varying over a coset containing a C-coset.

Choose the split torus of order l-1 if l=3 mod4, and
the nonsplit torus of order l+1 if l=1 mod4. The chosen
order is 2r with r odd and r>=5. Its generator t has
nonsquare determinant class: this is clear for the split
diagonal torus, and for the nonsplit torus use multiplication
by a generator of F_(l²)^*, whose norm generates F_l^*.
The two C-cosets therefore contain t and t² respectively.
In the first case select t or t²; in the second case
select its square, t² or t⁴. The orders are 2r or r
(all semisimple), with r odd and at least five; none divides
6. The use of semisimple torus elements is essential:
a nontrivial unipotent can have large projective order but
equal eigenvalues and hence gives no trace-power cut.

The resulting element of Gal(L/Q) is outside Gal(L/K);
by construction the projective order of the image of its
square does not divide 6. This condition is invariant
under conjugation in Gal(L/Q): conjugating outside G_K
may exchange P and P^sigma, but for a square of an outside
element the two images are conjugate. Explicitly if
g=h sigma, then g² commutes with g, hence conjugation of
g² by sigma equals conjugation by h^-1. Consequently a
whole conjugacy class has the desired property.

## Discriminant bound and prime selection

Enlarge L to L'=L Q(sqrt(R)), where R is squarefree and
even, so every rational prime in S ramifies in this extra
quadratic field. A lift of the chosen conjugacy class to
Gal(L'/Q) exists and any unramified prime in that lifted
class avoids S. The degree m=[L':Q] is at most 4*M², and
L' is unramified outside primes dividing R. At any rational
prime p its Galois local ramification index e is a divisor
of m. The standard local different bound
v_L'(different)<=e-1+e*v_p(e), summed over the local factors,
gives

    v_p(disc L') <= m*(1+v_p(m))
    |disc L'| <= (R*m)^m <= (4*M²*R)^(4*M²).

Apply the explicit unconditional Chebotarev bound of
Ahn and Kwon, *An explicit upper bound for the least prime
ideal in the Chebotarev density theorem*, Ann. Inst. Fourier
69 (2019), 1411--1458,
[Theorem 1.1](https://www.numdam.org/item/AIF_2019__69_3_1411_0/),
with exponent 12577. Since the base is Q this gives the
announced rational prime bound. No Riemann hypothesis or
conditional effective Chebotarev estimate is used.

The prime q is inert in K because its Frobenius is in the
outside coset. Its Frobenius at the unique place v of K is
the square of that outside Frobenius. Let alpha,beta be
the residual eigenvalues at v; their ratio has order not
dividing 6. Thus, in algebraic closure of F_l,

    T_12(t_v,q²)-2*q^12
       = alpha^12+beta^12-2*(alpha*beta)^6
       = (alpha^6-beta^6)^2  !=  0.

Since q != l, the displayed integer cut times q is nonzero.
This proves the effective finite stopping bound for the
source gcd (under the large residual-image hypothesis).

This is a finite group/Chebotarev strengthening of the
earlier qualitative projective Goursat argument. It is
not a geometric occurrence theorem. It supplies neither
the auxiliary large-image prime for an arbitrary source nor
a practical bound small enough to enumerate all such q.
