# v111 — Numerical half-spin period inversion to exact algebraic candidates

30 December 2026. Native research using the v110 finite list of
polarized quotient candidates, with two independently implemented
period/quotient computations. This is a reconstruction trail;
numerical period and Néron–Severi identification are **heuristic**
and not used as a global representation certificate. The exact
algebraic branch equations established at the end are used by v112.

## Numerical construction

For the given v36 sextic over K=Q(sqrt(-19)), integrate dx/y and
x dx/y on adjacent-branch-root arcs with the sin² substitution.
At 65 decimal digits the alternating-arc relation holds to about
1e-68 and the Riemann bilinear relation to 1e-69. Using the
resulting numerical real complex structure, recover three small
integral candidate Riemann forms by rational null relations.
Find a positive alternating form of Pfaffian ±6 and its two
order-four polarized automorphisms. The integer identities
I²=-1, I^t E6 I=E6 are exact; numerical commutation with the
complex structure is not a formal proof of geometric endomorphism.

Use the mod2 and mod3 kernels of the candidate (1,6)-form,
and enumerate six possible mod2 maps and two compatible mod3
maps modulo the order-four automorphism. For each quotient
compute the exact rational HNF lattice change, integral principal
alternating form, Gaussian automorphism, and a Gaussian
hyperbolic basis using Smith integer equations. All 12 candidate
lattices admit the even split Gaussian basis; the associated
ordinary genus-four period matrices are numerically symmetric
and positive. The integer lattice computations are exact.

Fast double-precision ellipsoid sums for the ten MT theta
characteristics gave regular six-line parameters via the
quadratic inverse in v108 (11 of the 12 computed in the root
float run; the final poorly conditioned case was not needed).
Both association roots were retained. On the evaluated cases
the reconstructed normalized brackets agreed at ~1e-14;
24 relabelings satisfied the two tangent and orthogonality
equations to numerical precision. This is evidence of the
expected rank-four locus, not by itself a global proof.
The independent second computation obtained all 12 quotient
lattices and analogous numerical results.

For the root case k=2, sign+ the 135-digit evaluation gives
a real arrangement. Independently, the second calculation
for k=2, sign− produced e.g.
    (u,v,s,l) ≈ (1.758031742250346, .7816114997807744,
                  8.731134234657587, 3.986369990626821).
Its association partner, after signed relabeling, is
    z≈.32995000839232192718363347,
    u≈−.12934712677955300761149478,
    l≈−.07312841372792776797786636,
    s≈−.33485469085834836396512073,
    v≈.09804922786777985695758127.
The even mod2, sign− cases at the three cubic embeddings of
F0=Q(b), b³+172b−516=0 gave conjugate invariant values to
the available ~50+ digit precision.

## Exact algebraic reconstruction of the signed chart

Use squared complementary bracket coordinates divided by
their sum; on the fixed pointwise-pentagon A4 these split
into orbits of lengths four and six. Reconstruct their two
polynomials from the three cubic embeddings of F0. The
second computation identified small integer coefficients
after multiplication by 16884, in agent_orbit_polynomials.json.
The root case sign+ had scale 393396; it was not selected
for the subsequent global model.

For the sign− case, on a signed chart normalize
    L1,L2,L3 axes, L4=(1,1,1), L5=(1,u,v), L6=(1,s,l).
Set z=(u-sv)/(4l). The orthogonal equations imply
    u=l(z+1)², sv=l(z−1)², s+v=l(z²+3-u).
All ten squared bracket orbit coefficients can thus be
expressed in z,l alone, using symmetry in s,v.
The first and third coefficients of the quartic orbit polynomial
give an explicit elimination resultant in z with degenerate
factors z=0,±1 and two quartic factors ±z.
Choosing the plus quartic (with h=(181+3b+b²)/9) yields
    z⁴−(4h+2)z²+(40h/3)z+1−4h=0.
The remaining cubic in l comes from the first orbit sum.
The *exact* Groebner verification in verify_candidate_equations.py
reduces every coefficient of both the quartic and sextic
squared orbit polynomial modulo the three defining equations
for b,z,l. All ten coefficients match exactly. This verifies
the reconstructed polynomial identities without depending on
numerical PSLQ accuracy. It is not yet a proof that the
candidate's period equals the target period; v112 develops
the explicit splitting field, descent, and Frobenius tests.

## Files and reproduction

In this directory run periods.py 65, numerical_lattices.py,
quotient_periods.py and theta_float.py (skips an ill-conditioned
float case). periods.py 135 upgrades the root computation;
theta_precise.py 2 1 uses the saved quotient lattice.
Recognize_partition_orbits.py and orbit_polynomials.py perform
the exploratory sign+ reconstruction. The independent sign−
coefficient input is agent_orbit_polynomials.json, and the
exact proof of consistency is verify_candidate_equations.py.
The larger intermediate quotient/float JSONs can be regenerated
by their scripts; the 135-digit selected root values are retained.
The exact sign− Groebner certificate and equations are retained.
No claim of global target identification or novelty beyond
the concrete project calculations.
