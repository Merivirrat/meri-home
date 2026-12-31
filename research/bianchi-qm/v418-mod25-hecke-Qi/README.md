# A genuine imaginary-quadratic control of Hecke-only mod-25 inversion

This is an unconditional computational control of the inverse algorithm in
`bianchi-mod25-hecke-recovery` (v417), using a genuine Bianchi system over
\(K=\mathbf Q(i)\). It is a deliberately generated control, **not** a new
previously missing packet found in a database. The target equation is kept out
of the blind inversion stage. Here the larger absolute-degree-24 x-coordinate
field makes ordinary full class-group certification expensive; an explicit
formula and exact principal-ideal checks eliminate the entire 5-primary class
group without assuming GRH.

## Reference, target, and paired residual module

Use
```
E0: y^2 = x^3 + (-2-i)x - 1-i        conductor norm 20992 = 2^9*41
E1: y^2 = x^3 + (65888-397216i)x -81694464+45987840i
                                      conductor norm 26051072 = 2^9*17*41*73
```
The mod-5 projective image of E0 is full. At p=29, i=12 its trace is −2,
giving projective order 3 because the normalized trace square is 1 in F5.
At p=61, i=11 its trace is 2, determinant 61; the discriminant
4−244 has valuation exactly 1 at 5, so its repeated mod-5 eigenvalue
cannot be scalar (a scalar reduction forces discriminant divisible by 25).
It gives projective order 5. The determinant is onto F5^* because
K∩Q(mu5)=Q. In PGL2(F5)=S5, a subgroup containing both orders 3 and 5
has order divisible by 15. Order 15 is impossible by its Sylow-5 normalizer;
order 30 would yield a transitive degree-four action of S5, impossible by
simplicity of A5. Order 60 gives A5, excluded by the nonsquare determinant.
The linear image contains SL2(F5): its commutator subgroup projects onto
PSL2(F5), and the central double extension has no section (the only
involution of SL2(F5) is −I). The full determinant then gives GL2(F5).

The target is the parameter (-1:1) of the direct, symplectically paired
5-congruence family of [Fisher, Explicit moduli spaces for congruences of elliptic curves,
Theorem 3.1 proof, N=5 case](https://api.repository.cam.ac.uk/server/api/core/bitstreams/42d8a40d-9732-4b9e-9aaa-3e35f6faae9e/content).
`family.py` verifies the full homogeneous Hessian/Jacobian discriminant
identity and recovers E0 at (1:0). Thus the residual identification used
in the theoretical inverse is an actual paired isomorphism, not an inference
from the subsequent finite traces.

Both curves are non-CM: a CM projective image is abelian on a subgroup of
index at most two, whereas the full S5 image is not. Both are modular by
[Caraiani–Newton, arXiv:2301.10509, Theorem 7.1(1)](https://arxiv.org/abs/2301.10509),
since their mod-5 action is irreducible. They give rational trivial-character
weight-two Bianchi packets. They are not twists of base change:
at the two conjugate primes over 13, their traces are respectively -2 and 0
(their squares are unequal). If their projective characteristic-zero
representations were conjugate, normalized Frobenius trace squares at these
good conjugate primes would agree. Thus this example takes place in the
genuine, non-base-change branch, not merely in a Q-curve example transferred
from Q.

## Unconditional class-group 5-primary certificate in degree 24

For P a nonzero reference 5-torsion point, compute only
F=K(x(P)), of relative degree 12 and absolute degree 24, as in v417.
`field-pre-data.gp` supplies the reduced degree-24 polynomial and exact
expressions for i and x(P), whose identities in the original division
polynomial are verified by the blind recovery script. The full residual image
proves that this is the correct degree-12 field over K. No full residual
splitting field is constructed. The determinant on the stabilizer of ±P is
onto F5^*, so [F(mu5):F]=4; F contains no fifth root of unity.

`discriminant.gp` verifies irreducibility, the complete factorization of
the defining polynomial discriminant
```
2^318 * 3^52 * 5^26 * 7^12 * 41^8 * 43^8,
```
including primality of the displayed factors, and computes the maximal-order
discriminant by PARI's exact nfinit/nfdisc algorithms. The result is
```
disc(F) = 2^56 * 5^18 * 41^8, signature (0,12).
```

The following class-group argument is elementary in its computational
certification once the standard unconditional Weil–Poitou explicit formula
is used. See the proof of Theorem 3.1 in [Kim–Miller, Class numbers of large degree
nonabelian number fields](https://arxiv.org/pdf/1606.09320). Their statement
aggregates same-degree primes in a Galois field; the explicit formula in its
proof applies to every number field, and the argument below sums verified
prime ideals individually, with no normality assumption.

Assume Cl(F) has nontrivial 5-primary part. Then there exists an everywhere
unramified cyclic extension H/F of degree 5 by class field theory. It is
totally complex of degree 120, with rd(H)=rd(F). Every **principal** prime
ideal of F splits completely in H, including primes whose rational residue
characteristic ramifies in F/Q. Let P be a finite set of such distinct
prime ideals. For c>0 set
```
F_c(x)=exp(-(x/c)^2)/cosh(x/2).
```
This is nonnegative. Its even transform has nonnegative real part throughout
the critical strip: on both boundary lines the real part is the Gaussian
Fourier transform, positive, and uniform vertical decay plus the harmonic
maximum principle gives the assertion inside. Hence the zero contribution
to the explicit formula can be discarded for a lower bound. Its pole
contribution has absolute value 2c sqrt(pi). Dividing the formula by 120,
and keeping only primes above the chosen P and the first m0 prime powers,
gives
```
log rd(F) >= gamma+log(8 pi)-I_c - 2c sqrt(pi)/120
            + (4/24) sum_{q in P} sum_{m=1}^{m0}
                         log(Nq) exp(-(m log(Nq)/c)^2)/(Nq^m+1),
I_c = integral_0^infinity (1-F_c(x))/(2 sinh(x/2)) dx.
```
The factor 4/24 uses the five distinct primes above each principal q,
each of the same norm, and the identity
Nq^(-m/2)/cosh(m log(Nq)/2)=2/(Nq^m+1). As
```
I_c = log 2 + integral_0^infinity (1-exp(-x^2/c^2))/sinh(x) dx
    <= log 2 + (7/2) zeta(3)/c^2 < log 2 + 4.3/c^2,
```
no numerical integration is necessary. The first integral identity follows
by substituting cosh(x/2) into the c→infinity term; the second uses
1-e^-u≤u and the positive geometric expansion of 1/sinh(x).

`principal.gp` enumerates all 6245 distinct prime ideals of norm ≤60000
from exact maximal-order prime factorizations. For every one, it computes
a candidate generator and **checks the exact equality of its principal ideal
HNF and the enumerated prime ideal HNF**. The provisional PARI bnf computation
is used solely to find these generators; even an incomplete class-group
computation could not produce a false principal-ideal equality. The list of
norms (with ideal multiplicity) is recorded in `principal-norms.txt`.
`class5-bound.py Qi` then uses c=16 and m0=4 to establish the preceding
lower bound minus log rd(F) is **strictly positive**, with rigorous rational
margin at least
```
48329331808561 / 1200000000000000 > 0.04027.
```
All logarithms and exponentials in this certificate use directed rational
bounds: log via the finite atanh series and geometric remainder, exp(-u)
from below by (1-u/2^20)^(2^20) with fixed-point downward rounding,
gamma>0.5771 checked by H_10000−log(10000)−1/10000, pi from elementary
Archimedean bounds, and zeta(3) via a finite sum and its integral tail.
This contradiction proves Cl(F)[5]=0 unconditionally. It does not require
the entire class number to be certified as 1. In particular the S-class group
has no 5-torsion.

## Blinded recovery and exact result

The only target input to `recover.gp` is `trace-data.gp`, generated by
`make-input.gp`: the exact conductor and 806 good Hecke traces over K
for p split, p≡1 mod 5, through 30000. It does not read the target equation,
the target parameter, or the Fisher cusp polynomial.

Put S over rational primes 2,5,17,41,73, containing both conductor supports
and 5. There are 1,4,6,8,10 primes above these, respectively, so |S|=29.
The S-unit rank is 11+29=40. The elementary Kummer exact sequence together
with Cl(F)[5]=0 and absence of mu5 gives
```
dim_F5 F(S,5) = 40.
```
The provisional unit generators supplied by PARI are not assumed saturated:
the script checks each of the 40 elements is an actual S-unit by exact
ideal factorization, and the first 11 are actual units. A rank-40 matrix of
their fifth-residue symbols certifies independence mod fifth powers, hence
they form a complete basis by the proved dimension. This also handles any
possible index in the provisional unit group, without full bnfcertify.

Using the trace-to-Kummer formula of v417, at unipotent residual Frobenius
with trace congruent to 2 mod5, and discriminant valuation exactly 1, choose
the corresponding fixed x(P) in F_p. Compute full reference 5-torsion over
F_(p^5), verify the actual Weil pairing and the nontrivial Frobenius
transvection a from Frob(Q)=Q+aP. With this pairing as fifth-root generator
the row is formed from the finite-field fifth-residue exponents of the
candidate S-units, and the right hand side is
(a_target-a_ref)/(5a) in F5. The first complete rank occurs at **p=5581
after 47 prime-ideal tests**. All **276** tests through p≤30000 pass.
The resulting unique class coordinate vector is
```
[2,4,4,0,3,2,3,1,0,0,3,0,0,0,0,0,3,2,0,2,3,0,0,0,0,0,0,0,0,0,
 1,0,0,4,0,0,0,0,4,1].
```
`recovered.gp` stores the exact algebraic representative. No higher-depth
Galois matrices or division-field calculations are used.

The posthoc `validate.gp`, deliberately after recovery, factors the Klein
cusp polynomial over F. Factor degrees [2,5,5] agree with the zero/positive/
negative exponent groups. With the monic quotient of the two quintics
normalized at infinity, its value at the known target (-1:1) agrees with
the recovered D mod fifth powers. The script computes an actual global
fifth root of the quotient and verifies it exactly. The two quintics are
initially unlabeled by factorization, and the choice between quotient and
inverse is a posthoc orientation calibration, as in v417.

This verifies the prescribed paired mod-25 inverse condition for a genuine
quadratic Bianchi control. It does not establish a rational point on an
arbitrary level-25 twist and is not a proof of the full conjecture.

## Replay

From the common workspace root run
```
bash bianchi-mod25-hecke-Qi/run.sh
```
The default GP path is the shared installed path; set GP to another executable
as necessary. The wrapper regenerates the source-only trace packet, validates
the maximal-order discriminant, regenerates every principal-ideal proof and
the rational formula bound, then executes independent blind recovery and
posthoc validation. It fails on GP error markers or absent PASS lines.
