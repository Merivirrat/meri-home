# v105 — Three explicit minimal quartic fields for the corrected descent

30 December 2026. Concrete exact algebra following v104, independently
recomputed by GPT-6.2 Astra Ultra and root SymPy code. The input is the
known v36 QM6 target and the three quadratic factor discriminants from
v103. This supplies the actual coefficients of all three field
templates, and independent modular certificates of irreducibility and
pairwise distinction. It does **not** find the target branch-line
parameters or a new Bianchi geometric realization.

## 1. Explicit fields and diagonal automorphism

Let
    P(T)=T^6+2T^5+T^4−188T^3−169T²+190T+9311,
    a(T)=(-1591+395T−74T²+16T³−3T⁴+T⁵)/388.
Then a²−a+5=0, K=Q(a); w=2a−1. The two cubic fields over K
come from roots t,u of P with a(t)=a, a(u)=1−a. Their
compositum E has degree18 over Q (v103). Its small exact
presentation is
    a²−a+5=0,
    t³+t²+(1−2a)t−89−10a=0,
    u³+u²+(2a−1)u−99+10a=0.
In particular arithmetic in E has a rational 18-dimensional
monomial basis 1,a times degrees at most2 in t,u.

Choose
    g(T)=(2778649+370898T−170389T²−34753T³−3784T⁴+1423T⁵)/281494.
It is an exact order-three automorphism fixing a(T);
g²(T)=(-3060143−652392T+170389T²+34753T³+3784T⁴−1423T⁵)/281494.
The simultaneous substitution (t,u)->(g(t),g(u))
is a generator sigma of the diagonal Gal(E/F) because
v90 uses conjugate-oriented residual characters.
The raw v103 discriminants d_i(T), numbered i=0,1,2
in the JSON order, satisfy g:d0→d1→d2→d0 exactly.
(The independent audit used the inverse generator and
obtained the reverse order; the pairings are identical.)

The invariant
    h=t*u+g(t)*g(u)+g²(t)*g²(u)
satisfies h³−h²−57h−249451=0.
Its smaller primitive generator
    b=(4h²−175h−95)/1729,
    h=(461−17b+4b²)/7
satisfies b³+172b−516=0. The latter cubic is irreducible
over Q, hence F=K(b) since h and b are invariant and
the degree is 6 over Q. The cubic subfield has signature
(1,1), polynomial discriminant −19·1204² and field
discriminant −140524 by integral-basis computation.
The field F is not claimed to be totally real.

## 2. Explicit quartics and square root of relative norm

In L=Q(t) we compute exactly
    d0*d1*d2 = ((−294408+16848a)/14255)².
The square root lies in K, either by direct polynomial
identity or because it is invariant under the cyclic
automorphism of odd order. Thus for every cyclic pairing
m_j=d0(t)d_j(u), j=0,1,2,
    N_{E/F}(m_j)=(1166400/2851)².
This is the same norm square for all three pairings.

For m_i = sigma^i(m_j) (i=0,1,2), let e1=sum m_i and
e2=sum_{i<k} m_i*m_k. The quartic in v104 is
    Q_j(Z)=Z⁴−2e1 Z²−8*(1166400/2851) Z+e1²−4e2.
The explicit coefficients over F are in reduced_quartics.json,
using basis [1,a,b,a*b,b²,a*b²]. This is a six-dimensional
field representation with only two small defining relations.
Also quartics.json has the h-basis and the m_j in the t,u,a
basis, so the corresponding degree-six norm field J_j can
be built directly as E(sqrt(m_j)).

For illustration the j=0 polynomial is already over Q(b):
    Q_0(Z) = Z⁴
      −[(126592131744+5035862016b+760192128b²)/56897407] Z²
      −(9331200/2851) Z
      +(78971116562465045760+1131578057103851520b
         +456421750010689536b²)/66067651496401.
The j=1,2 polynomials are conjugate by a->1−a, b fixed,
whereas j=0 is unchanged, verified exactly.

## 3. Independent modular certificates

All three quartics have Frobenius cycle type 1+3 at
(p,a,b)=(61,8,6). For type 2+2 use (137,12,84)
for shifts 0 and 1, and (137,12,91) for shift 2.
The reductions are squarefree and all coefficients
are integral at these primes. The incompatible factor
degrees 1+3 and 2+2 exclude any proper factor over F.
The primes are unramified in the a,b ring (check the
two defining polynomial discriminants), so these are
actual residue-field reductions at degree-one places
of F.

The three fields are also pairwise nonisomorphic over F:
at (137,12,84) shift2 splits completely but shifts0,1
are 2+2; at (137,12,91) shift1 splits completely and
shift0 is 2+2. Thus the finite candidate list really has
three different F-isomorphism types, not duplicates.

The proof in v104 gives A4 splitting fields, and these
independent factor checks supply finite certificates of
irreducibility and distinction without relying on
an opaque number-field library classification.

## 4. Search consequence

The next inverse search can use these explicit fields,
either the quartics F'_j/F and the C3 two-orbit equations
over EF'_j, or the six-degree J_j/F edge fields and
N_{E/F}(ell0²−m_j ell1²) over the fixed F.
We have not yet selected the actual geometric pairing,
nor a coefficient/twist, and solving the line tangencies
alone will not ensure representation matching. The
full algebraic or half-spin occurrence certificate
remains essential.

Reproduction, from this directory with the v103 folder
next to it (the scripts resolve paths relative to themselves):
    python explicit_fields.py
    python expand_quartics.py
    python reduce_coefficients.py
    python modular_witnesses.py

All arithmetic is exact over Q, degree-six number fields,
or finite residue fields. No new OpenAI conjectural
theorem is used in these computations. No global priority
claim or external peer review.
