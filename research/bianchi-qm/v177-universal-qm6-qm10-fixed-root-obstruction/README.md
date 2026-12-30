# v177 — Universal fixed-root geometric obstruction for QM6 and QM10 over imaginary quadratic fields

Theorem (marked nonspecial full maximal quaternion multiplication branch). Let K be any imaginary quadratic field, and A/K a geometrically simple abelian surface with full maximal-order rational quaternion multiplication of discriminant 6 or 10 defined over K. Choose the K-isogenous principally polarized representative from v170. On the nonspecial standard marked Shimura family (Baba–Granath) whose full two-division quartic covers were established in v140/v145, assume the associated degree-four étale root scheme has a K-rational point. Then the unmarked Shimura parameter j is rational. In particular such A and its quadratic conjugate become geometrically isogenous. For the full mod-2 image in A4, a fixed root occurs precisely for trivial or cyclic order-three image, not V4 or A4 image. Thus **a geometrically genuine full maximal QM6 or QM10 surface over an imaginary quadratic field must have full mod-2 image V4 or A4** on this marked non-CM branch.

This is an unconditional geometric statement under the stated classical marked-cover hypotheses. It is not a claim that a Bianchi form is necessarily a quadratic twist of classical base change, which requires a separate automorphic/projective descent. No inclusion of arbitrary discriminants or exceptional singular/CM moduli. The proof is a new project-level deduction from existing marked quartic covers; targeted search did not locate an identical theorem, worldwide priority is unestablished.

## 1. QM6 fixed-root (strengthening v175 statement)
The quartic from v140 is X⁴+2jX−j with square discriminant over the marked field. A K-root r≠0 gives j=r⁴/(1−2r); marked square j gives 1−2r=t² with t∈K*, t≠±1. Because the whole polynomial has square discriminant and is separable, the remaining scaled cubic Z³+Z²+Z+1/t² also has square discriminant whether or not irreducible. Thus y²=−3t⁴+14t²−27. The proof of universal rationality of t in v175 §4 did not need irreducibility: fixed E':Y²=X(X²+14X+81) has E'(Q)=C2; trace T leads to impossible k²+3u²=32 over Q, trace O gives rational t by sign and conjugation. This therefore covers trivial mod2 as well as C3. See ../v175-C3-inverse-and-rationality/ for detailed elementary rank/torsion and trace proof. It does not exclude full V4 or A4, which have no fixed root.

## 2. QM10 rational-root descent to a fixed genus-one curve
Use v145 full level-two quartic
  τ(X−1)²(X²−6X+1)+32X³, τ=8j.
A finite K-root r, in the nonsingular marked locus, satisfies τ=−32r³/D where D=(r−1)²(r²−6r+1). The marked field requires 1−τ/2 and τ−27 squares. Direct polynomial identities:
  1−τ/2=(r²+4r−1)²/D,
  τ−27=−(r−3)²(27r²−22r+3)/D.
As denominator and numerators are nonzero away from the special fibers, this is equivalent to the pair of square equations
  u²=r²−6r+1,   v²=−27r²+22r−3.
Degenerate root r=1,0,3, r²−6r+1=0 or r²+4r−1=0 corresponds to τ infinity,0,27, infinity or2, respectively, outside the nonspecial locus. Rational root infinity is also special. The affine change
  l=(5r−1)/(7r−1), U=(7l−5)u/2, V=(7l−5)v/2
gives
  C: U²=2l²−1, V²=2−5l².
At exceptional r=1/7 or l infinity the projective coordinate is already rational; the generic argument below uses the smooth projective intersection of the two indicated quadrics in (l,U,V,h) with homogenizing h. The model is smooth genus1: two disjoint pairs of square-root branch points on P¹_l, degree4 and four simple inertia2 places, so genus1. Both quadratics are nonconstant, independent squareclasses and degree2, with disjoint roots; the point-at-infinity chart is unramified.

## 3. Exact Jacobian and rational Picard group
Over Q parameterize the first r-conic by u=1+s r, giving r=−2(s+3)/(s²−1). Then second equation yields the quartic
  W²=−3s⁴−44s³−234s²−604s−843, W=v(s²−1).
Its classical binary-quartic invariants (I=12ae−3bd+c², J=72ace+9bcd−27ad²−27b²e−2c³) are I=5376,J=663552, hence Jacobian short form y²=x³−145152x−17915904 (standard binary-quartic Jacobian). Via x=144X+432,y=1728Y this is
  E1: Y²=X(X+4)(X+5).
The coordinate identity, invariants and shift are checked exactly in verify.js; no numerical identification of j alone.

Prove E1(Q)=C2×C2 by elementary 2-isogeny descent. Dual E2:Y²=X(X²−18X+1) has only positive x (for x<0 RHS negative) and b=1, so the standard descent image α(E2) is {1}. On E1 the x-squareclasses are supported on 2,5 and sign; rational two-torsion gives classes 1,−1,5,−5. Any additional class would force class2 by multiplying one of these. The descent quartic for class2 is
  n²=2m⁴+9m² e²+10e⁴, gcd(m,e)=1.
Modulo8 the RHS is 5 if both odd, 2 or6 if exactly one odd. No squares. Thus |α(E1)|=4, |α(E2)|=1, and the standard 2-isogeny rank formula 2^rank=|α(E1)|·|α(E2)|/4 gives rank0. Good reduction orders at 3,7,11 are 4,12,8 by independent point counts, so torsion divides4 (prime-to-residue torsion bounds), exactly the full rational order-four two-torsion.
The genus-one C has a rational degree-two divisor given by l=1,U=1,V=±sqrt(-3). Thus Pic²(C)(Q) is a torsor with rational point under E1(Q), so has precisely four rational divisor classes.

## 4. Four involutions and impossibility of the three nontrivial conjugacy behaviors
On the projective C model U²=2l²−h², V²=2h²−5l² there are four distinct Q-involutions with genus-zero quotient:
  f_v:(l,U,V,h)→(l,U,−V,h);
  f_u:(l,U,V,h)→(l,−U,V,h);
  g_+:(l,U,V,h)→(−l,U,V,h);
  g_-:(l,U,V,h)→(−l,−U,−V,h).
They have four fixed geometric points each, respectively on V=0,U=0,l=0,h=0 (the last follows after multiplying homogeneous coordinates by −1). They are therefore reflections on the genus-one curve, by RH. Each determines a unique degree-two geometric divisor class (the fiber of the quotient), invariant under Galois; distinct reflections yield distinct classes because the reflection is uniquely P↦D−P in the degree-one Picard torsor. These four classes exhaust Pic²(C)(Q) by §3, even when a quotient conic lacks Q-points.

For any P∈C(K), the divisor P+P^c is Q-rational. Its class is among these four. Subtracting P and using injectivity of degree-one classes on a smooth genus-one curve gives P^c precisely the corresponding reflection of P. At h=0 the coordinate r is rational already. Otherwise normalize h=1:
- If f_u, both l and V are rational, so V²+5l²=2. This is impossible over Q: at the ramified prime 5 of Q(sqrt(-5)) a norm unit has square residue, whereas 2 is nonsquare modulo5. A solution would be a local unit since 2 has valuation zero.
- If g_+, l^c=−l and U rational. Then l²≤0 in the complex embedding (l purely imaginary), so U²=2l²−1<0. Impossible.
- If g_-, l and V purely imaginary, hence V²≤0, but V²=2−5l²>0. Impossible.
- Only f_v remains, forcing l, and thus r=(l−1)/(7l−5), rational. The projective exceptions yield rational r as well.

It follows that the Shimura parameter τ=−32r³/D and j=τ/8 are rational over every imaginary quadratic K in the fixed-root branch, independently of its class group, conductor or rank over K. This elementary Picard argument is the D10 counterpart of the universal D6 trace obstruction in v175 and extends that proposition from C3 to the fixed-root case (C3 or trivial). No assertion that C itself has no imaginary quadratic points; only that the resulting r coordinate is rational.

## 5. Relation to the original research
For A/K of this full marked type, j rational implies the conjugate has the same BG geometric family parameter; with unique principal polarization class for maximal B6/B10 (Rotger) and v170 K-isogeny to a maximal representative, A_bar and A^c_bar are isogenous. By Faltings the constituents are potentially equivalent on finite restriction, so it cannot lie in the geometrically genuine independent-conjugate branch used in v86/v87. This proof uses classical exact arithmetic and marked-cover theory, no height conjecture, no recent anonymous realization theorem, no finite trace heuristic. The mod-2 Hecke test can classify residual image independently of geometry in the division-at-2 case, but failure to find a V4/A4 residual field would still need careful exact analysis before excluding a purported genuine form.

Prior project v140, v145 cover formulas and v175 QM6 C3 proof; classical BG, Rotger, binary-quartic Jacobian, and 2-isogeny descent. No first-priority claim.
