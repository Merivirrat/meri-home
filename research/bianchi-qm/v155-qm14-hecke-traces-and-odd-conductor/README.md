# v155 — Exact conjugation character, 400 Hecke traces, and odd conductor of the two QM14 Jacobians

30 December 2026. Concrete automorphic data for the two full-QM14 genus-two Jacobians constructed and proved automorphic in v154. Fields K109=Q(sqrt(-109)), K989=Q(sqrt(-989)); specific models v154 j=-2/3 and j=2/5. The conjugation twist is computed exactly, 400 Hecke eigenvalues are obtained by exact counts, and the **complete odd-prime conductor** of each rank-two constituent is determined. The dyadic conductor and named classical form are not determined here.

## 1. Exact conjugation character

The fields of moduli of the genus-two curves are Q, so their conjugates have the same absolute invariants. The two conic parameterizations of v154 differ by a projective linear map. Write q for the conic point, B=diag(1,14,3D), d=(x,1,0), G(x)=(d^t B d)q-2(q^t B d)d. All Mestre conic matrices and the cubic are rational. From q and its conjugate compute the inverse parameter of G^c:

    m(x)=(G^c_1 q_3-G^c_3 q_1)/(G^c_2 q_3-G^c_3 q_2).

After cancellation it is m(x)=n(x)/den(x):

|D| n(x) | den(x) | scalar gamma |
|---|---|---|---|
|109| -218x-98w | 7wx-218 | 1/20234828125000 |
|989| -1978x-378w | 27wx-1978 | 1/236172282470703125000 |

For the actual normalized sextics F of v154, the exact polynomial identity is

    F^c(x)=gamma·den(x)^6·F(n(x)/den(x)).

The scalar gamma lies in the squareclass of -10 in both fields. More precisely gamma/(-10) is respectively the square of w/148512500 and w/1528314062500 (checked by exact polynomial evaluation and field square-root computation). Gamma is not itself a square.

The projective map is K-defined; thus the conjugate pp curve is the quadratic twist of the original by this scalar. Writing c for the field involution and chi the character of K(sqrt(-10))/K,

    rho_A^c ~= rho_A tensor chi    (both controls).

This holds for the rank-two system because twisting the genus-two curve twists the whole Tate module by chi and the division quaternion action gives the unique split rank-two constituent. The conjugation character is fixed by c and is the restriction of the rational quadratic character of discriminant -40. It is nontrivial, even though the system is a finite-character twist of base change by v154.

## 2. Good-prime Hecke traces

For each control compute the first 200 primes of K outside the bad-model rational prime support, in increasing ideal norm (split prime labelled by residue of w). For v of norm Q, the smooth special-fibre sextic point count N1 yields

    a_v=(Q+1-N1)/2

for the rank-two system. Count over F_p for split/ramified primes and F_(p²) for inert primes, using the norm test for squares. Exact finite-field arithmetic and Hasse bounds a_v²<=4Q are checked for all 400 rows in hecke_table.csv. The mod4 full-splitting criterion is independently checked 199 times (18 splitting) for D109 and 198 times (14 splitting) for D989. On conjugate split row pairs the rule a_(v^c)=Kronecker(-40,p)·a_v is checked 195 and 196 times respectively (counting ordered rows when available). These are independent checks of exact field/twist identities, not numerical evidence used as a modularity proof.

## 3. Exact odd-prime conductor by root distances

The bad-model supports from v154 are {2,3,5} for D109 and {2,3,5,7} for D989. Construct the degree-24 S4 splitting field of the scaled quartic from v153. Embed K and the six actual sextic roots. At every odd prime above the bad-model support compute exact valuations of all 15 root differences and the leading coefficient, normalized over K. The full matrices and labels w mod p appear in cluster.log.

By [Best et al., A user's guide to the local arithmetic of hyperelliptic curves, arXiv:2007.01749, Theorems 5.1, 5.4, 5.5 and Remark 5.7](https://arxiv.org/abs/2007.01749), at odd residue characteristic good Jacobian reduction is characterized by unramified root field, odd proper clusters and even principal-cluster nu exponents. All proper clusters here are odd, and computed root-field ramification degrees over K are 1 or 2, so every odd bad prime is tame: the Jacobian attains good reduction over at most a further ramified quadratic extension of the root field.

For e=1, principal clusters are the root cluster and one inner triple when present, or only the root cluster at p7. The checker reconstructs clusters from ultrametric matrices and computes nu_s=v(leading coefficient)+sum_r min(d_s,v(r-r0)), using a root r0 in the cluster. For e=2, ramification already excludes good reduction.

|D|prime|w residue|root e|principal nu when e=1|rank-two conductor exponent|
|---|---:|---|---:|---|---:|
|109|3|inert|2|—|2|
|109|5|1|1|12,18|0|
|109|5|4|1|9,15|2|
|989|3|1|1|-3,3|2|
|989|3|2|1|-3,3|2|
|989|5|1|2|—|2|
|989|5|4|2|—|2|
|989|7|inert|1|6|0|

The exponent follows exactly: rank-two inertia is finite and cyclotomic determinant unramified away from the coefficient prime. Any common invariant line forces finite inertia trivial (both eigenvalues 1), so on a tame bad prime the exponent is two. At bad e=1 primes the odd nu values become even after uniformizer quadratic twist, so inertia is the nontrivial central order-two action. At e=2 actual mod2 inertia is nontrivial, hence rank-two inertia cannot have order two (a determinant-one involution is -I, trivial mod2). Good reduction is attained after degree at most four tame ramification, so inertia has order four. This records projective ramification as well.

Odd part of the rank-two conductor ideal:

    D109: P_3^2 · P_(5,w=4)^2, norm 2025.
    D989: P_(3,w=1)^2 P_(3,w=2)^2 P_(5,w=1)^2 P_(5,w=4)^2, norm 50625.

The full dimension-two Jacobian conductor is the square. All other odd primes are good; no calculation of the dyadic exponent is asserted.

The good primes with singular displayed reduction are also exactly counted:

* D109, (5,w=1): two smooth stable elliptic components after cluster normalization, y²=3X⁴+2X³+X²+2 and y²=4X³+X+2 over F5. Both point counts3, both trace3, hence a_v=3.
* D989, inert7: normalized smooth model over F49, point count22 and a_v=(49+1-22)/2=14.

The normalized charts in good_clusters.gp/log give these Euler factors, without assuming a globally minimal sextic.

## 4. Next step: explicit finite descent character

The exact conjugation rule is an input for solving eta^c/eta=chi over K in finite ray class characters. Twist rho_A by eta^-1 to obtain a conjugation-invariant rank-two system, whose extension to a classical modular representation is defined up to the quadratic character of K/Q by v154. Once eta is found, split-prime classical Hecke coefficients and inert-prime squares follow directly from the table, and local inertia types give the exact odd classical level. The dyadic conductor remains the harder local part. This is a constructive control for two rational seeds, not a method automatically producing curves for arbitrary Bianchi systems.

## Reproduce and scope

Run replay.sh with PARI/GP and Python. All geometry and modularity prerequisites were independently proved in v154. The conjugation identity and local conductor were separately audited; local arithmetic uses the published odd-prime criterion, not synthetic cohomology or unverified new theorems. Neither this study nor the earlier inverse computation identifies a named form or claims worldwide priority.
