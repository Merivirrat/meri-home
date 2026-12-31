# A second unconditional Bianchi mod-25 control over Q(sqrt(-3))

This independently tests the same Hecke-only relative mod-25 inverse
algorithm (v417) and the 5-primary class-group certification method of the
companion `bianchi-mod25-hecke-Qi` note. In this case the x-coordinate field
has a much smaller root discriminant, so an unconditional analytic
certificate needs only 415 principal ideals. It is a constructed control,
not a claimed unknown packet found in a catalogue.

## Actual modular curves and direct paired level 5

Write K=Q(w), w²−w+1=0. The reference is the integral generalized
Weierstrass curve
```
E0: y²+(1+w)xy+y=x³+x².
```
Its conductor has norm 73. Its short coefficients (checked from c4,c6
in `make-input.gp`) are
```
A0 = 17/48−3w/16,    B0 = 109/864−w/8.
```
The direct symplectically paired level-5 family of
[Fisher, Explicit moduli spaces for congruences of elliptic curves,
Theorem 3.1, proof, N=5](https://api.repository.cam.ac.uk/server/api/core/bitstreams/42d8a40d-9732-4b9e-9aaa-3e35f6faae9e/content)
at (lambda:mu)=(w/4:1), verified symbolically using the full degree-12
Klein form and Hessian/Jacobian syzygy, gives the target
```
E1: y²=x³+A1 x+B1,
A1 = -160343499997w/55788550416 - 32331380729/20920706406,
B1 = 11862629870476409w/4941387170271576
          + 29293484270073625/177889938129776736.
```
Its conductor norm is 145543303171453=11²·73·17599·936259 by exact
ellglobalred. The paired identification E0[5]≈E1[5] is supplied by the
direct family theorem, with the reference K-isomorphism from the
generalized to short equation.

The reference mod-5 image is GL2(F5): at p=19,w=8 the trace 2 gives
projective order 3 (normalized trace square 1 mod5), and at p=61,w=48 the
trace 2 gives projective order 5 (Frobenius discriminant has valuation one
at 5, excluding scalar mod5). The cyclotomic determinant has full image
since K∩Q(mu5)=Q. The S5 subgroup and central extension argument in the
companion Q(i) note then proves full linear image. Both curves are non-CM
and modular by [Caraiani–Newton, Theorem 7.1(1)](https://arxiv.org/abs/2301.10509).
Their squared traces at the two conjugate good primes above 7 are
respectively (4,16) for E0 and (4,1) for E1. Thus neither is projectively
equivalent to its conjugate, and both give genuine non-base-change
rational Bianchi packets of trivial central character.

## Degree-24 field and certified absence of class-group 5-torsion

The reference x-coordinate field F=K(x(P)), P nonzero 5-torsion, has
relative degree 12. Its compact exact reduced defining polynomial is
```
z^24+20z^22+170z^20+820z^18+2535z^16+5345z^14+7910z^12
 +8275z^10+6075z^8+3075z^6+1117z^4+225z²+25.
```
`field-pre-data.gp` stores the exact original w and x(P) as field
elements reduced modulo this polynomial; the blind stage checks their
identities. Reduction of the original (large) polynomial expressions
modulo the defining polynomial does not change the field elements.
`discriminant.gp` verifies irreducibility, complete polynomial
discriminant factorization 2^24·3^60·5^26·61^8·73^8, then computes
the maximal-order discriminant by nfinit/nfdisc:
```
disc(F)=3^12·5^22·73^8, signature (0,12).
```
The stabilizer of ±P in GL2(F5) has surjective determinant; hence
F(mu5)/F has degree four and F has no fifth root of unity.

Apply the class5-bound theorem proved in the companion Q(i) note:
if Cl(F)[5] is nonzero, the cyclic unramified degree-five extension of F
has degree 120 over Q and the same root discriminant, and every principal
prime ideal of F splits completely. The unconditional Weil–Poitou
explicit formula for
F_c(x)=exp(-(x/c)^2)/cosh(x/2) implies
```
log rd(F) >= gamma+log(4 pi)−4.3/c²−2c sqrt(pi)/120
            +(4/24) sum_{q in P} sum_{m=1}^{m0}
                     log(Nq) exp(-(m log(Nq)/c)^2)/(Nq^m+1).
```
Here P is any finite set of distinct principal prime ideals, and the
integral bound, positivity of zeros, and prime contribution are justified
in detail in the companion note from the proof of
[Kim–Miller, Theorem 3.1](https://arxiv.org/pdf/1606.09320).
The `principal.gp` replay checks exact principal-ideal HNF equality of
each of the 415 distinct prime ideals of norm ≤3000, with each actual
generator computed from a provisional bnf. The correctness of this exact
ideal equality does not depend on certification of the provisional group.
With c=12 and m0=1 the fully rational directed-bound script
`class5-bound.py D3` proves the lower bound exceeds log rd(F) by at least
```
208727280699599 / 3600000000000000 > 0.05797.
```
This contradiction proves Cl(F)[5]=0, without GRH. No assertion of full
class number one or of saturation of the provisional unit group is needed.

## Exact blind recovery

`make-input.gp` supplies only the target conductor and 804 source Hecke
coefficients at split primes p≡1 mod5 through 30000 to the blind script.
The target equation/parameter never appears in `recover.gp`. S consists
of all places of F over 5,11,73,17599,936259; their numbers are
2,4,4,14,10, respectively, for |S|=34. Since Cl(F)[5]=0 and mu5 is
absent, the full candidate Kummer space F(S,5) has dimension 11+34=45.
The script checks exact principal ideal factorization for each of the
45 proposed S-units; the first 11 are actual units. Full rank of their
fifth-residue matrix then proves their independence mod fifth powers,
hence completeness without a separate unit saturation algorithm.

As in v417, for each labeled Frobenius transvection at a prime of F
above a K prime with good reduction, evaluate the nontrivial upper-root
parameter via actual finite-field E0[5] group operations and Weil pairing
over F_(p^5). The difference of target and reference Hecke traces mod25,
divided by 5 times that transvection parameter, gives the exact Kummer
Frobenius exponent in F5. The **first full rank 45 occurs at p=6691 after
55 prime-ideal tests**, and all **234** tests pass through 30000.
The unique coordinates in the checked basis are
```
[0,4,2,2,1,1,0,0,2,3,0,0,0,0,0,1,4,0,0,0,0,4,0,0,1,0,0,1,4,0,
 1,4,0,0,0,1,0,0,4,1,4,1,4,0,0].
```
`recovered.gp` stores the exact field element.

The independent posthoc stage `validate.gp` finds cusp factor degrees
[2,5,5]. Evaluating the quotient of the two arbitrary-order monic
quintics at the known target w/4 gives the **inverse** of the recovered
class modulo fifth powers. The program finds an actual global fifth
root and verifies it. This inversion calibrates which of the unlabeled
quintics has positive weight; it is not a failure of the trace formula.

This gives a second genuinely imaginary-quadratic, paired modular
control of the entire exact class recovery. It uses neither the full
5-torsion splitting field nor any 25-torsion division field. It does not
establish the existence of rational points on arbitrary mod-25 twists.

## Replay

From the common workspace root:
```
bash bianchi-mod25-hecke-D3/run.sh
```
The wrapper regenerates all arithmetic inputs, verifies the maximal-order
discriminant, principal-ideal proof and explicit-formula inequalities,
then executes the exact blind and posthoc stages. It does not rely on
full class/units certification using bnfcertify.
