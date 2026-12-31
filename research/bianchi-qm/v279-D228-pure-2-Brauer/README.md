# The reverse D228 twist already has a 2-torsion Brauer–Manin obstruction

Let X/K denote the smooth, everywhere locally soluble curve of genus ten from
v277. Let T be its degree-four branch field over K and let E'/T be the odd-
isogenous quotient appearing there. The map X -> A=Res_(T/K)E' is defined
over K (adjunction from the elliptic quotient after extending to T). **There
is no adelic point of X whose image in A survives [2]-descent. In particular
X(A_K)^{Br(X)[2]} is empty.** This explains the Hasse failure without the
3-Selmer ray sieve and does not require Mordell–Weil generators, any
finiteness conjecture for Tate–Shafarevich groups, or a new result about
the generalized Eichler–Shimura conjecture.

Write F0=Q(z), z^4-3z^2-12=0, T=F0(i), and let sigma denote the nonidentity
automorphism of T/F0. Over T the normalized curve E' descends to
E0/F0: y²=x³+n², n=−10z³−24z²−26z−56. The quartic two-descent in v277
(two.gp, positive-sign part) certifies that Sel₂(E0/F0) consists of two
classes, labelled 0=trivial and 1=delta. The explicit delta is the norm-one
squareclass in the 2-torsion cubic field H of E0, represented in its
certified integral basis by (79,69,−56,60,−50,16,−20,19,−21,35,40,24).
The script also checks the cubic-generator embedding of this H, not just its
absolute defining polynomial.

## Why it suffices to locate those two classes

If (x_v) survived [2], there would be a c in Sel₂(E'/T) whose localizations
are the 2-Kummer classes of the projected points. Corestriction from T to
F0 is compatible with local Kummer images and hence cor(c) belongs to
Sel₂(E0/F0). At rational 5 the unique K-place is inert with residue field
F25; sigma on K induces the nonidentity embedding, so a *single* local
input x_v determines both parts of the corestriction. In a common residue
field one adds P and sigma P, and uses the quartic field's residue degree
to test the resulting Kummer image. The complete table below forces
cor(c)=0. Therefore c+sigma(c)=res cor(c)=0 and c is invariant.

We recall why the invariant class descends **as a Selmer class**. The
relative discriminant T/F0 is 1, E'[2](T) is zero, the Tamagawa numbers
over the four T places above 2 and 3 are all 1, reduction is good everywhere
else, and both real fibers of E0 are connected (discriminant −432n⁴<0).
Inflation–restriction first gives a unique d in H¹(F0,E0[2]) restricting
to c. The images of d under H¹(F0_v,E0[2]) -> H¹(F0_v,E0) die over T_w.
At a nonsplit finite v the extension is unramified and
H¹(Gal(T_w/F0_v),E0(T_w))=0: for points in the Néron identity component
use unramified descent, Lang's theorem on the connected special fiber,
and Hensel; the finite component group has odd order. At a real nonsplit
place use local Tate duality and norm surjectivity onto connected E0(R).
At split places this is immediate. Consequently d lies in Sel₂(E0/F0)
(the unramified quadratic invariant lemma of v273). No assumption that
the entire octic Selmer group is itself invariant is made.

## The contradiction at two K places

At 5 the local image of an invariant class d must be nonzero: only delta
is compatible with one of the actual projective points. At the split
K-place over 29 specified by a=sqrt(-57) mapping to 1 modulo 29, only
the *trivial* d is compatible. This contradiction eliminates c. The
conditions use a single K-place over each of 5 and 29: the conjugate
29-adic input is not constrained.

| K residue field | # X(Fq) | cusp points | points at infinite parameter | possible cor(c) | possible invariant d |
|---|---:|---:|---:|---|---|
| F25 | 12 | 0 | 0 | 0 | delta |
| F29, a=1 | 30 | 0 | 0 | not used | 0 |

All maps extend at the testing places (good reduction). The code checks
unit denominators, the normalized 2-torsion cubic, cusp discriminant and
separability of the branch fields. Good reduction away from the exponent 2
makes the special-fiber Kummer coordinates sufficient. For a general local
point with x equal to a 2-torsion root r, the Kummer value in that
component is f'(r); infinity uses the trivial class.

There are two different checks. In pure2.gp the parameter k is enumerated
in P¹(Fq), the three scalar cosets (or one when q=29) are accounted for,
and the four coordinates Z_j are reconstructed on all Frobenius orbits.
The local test compares the quadratic residue characters of x(P)−r_j with
delta and with 1, in the correct residue compositum for each root, both
over T for P and over F0 for the corestriction. A common nonzero cube root
of unity acts freely on the homogeneous solutions; division by their number
counts projective points.

In audit-pure2.gp one instead enumerates every projective coefficient
vector of Z in the four-term power basis of the étale branch algebra.
The curve condition is exactly that Z_j³/D_j have the form A+B s_j for
all four branch roots. This tests 16,276 and 25,260 projective triples
respectively and makes no preliminary choice of parameter/scalar classes.
The independent Kummer test actually halves P, writing 2H=P over a finite
extension, computes Frobenius^d H−H in E[2], and takes its Weil pairing
with (r_j,0). In characteristic not 2 this pairing is +1 precisely when
that difference is either zero or (r_j,0). It agrees with Kummer localization
of delta tested at each root field; choices of halves do not affect the
pairings. The program checks every computed half and every projection.
Both replays include the projective boundary rather than silently deleting it.

## From the Selmer contradiction to Br[2]

Let h:X -> A be the above morphism and pull the universal [2]-torsor back
along h. For every xi in H¹(K,A[2]^D), cup this torsor class with xi by
the canonical evaluation pairing. This gives a class in Br(X)[2] itself.
If an adelic point were orthogonal to all these cup classes, finite-module
Poitou–Tate exactness would make its tuple of local Kummer classes come
from H¹(K,A[2]), equivalently from Sel₂(E'/T) by Shapiro and the local
conditions. This is exactly what the table disproves. This proves that
2-torsion Brauer classes suffice, not that there is a single explicit
class accounting for every adelic point. Compare the general finite descent
discussion in Michael Stoll, *Finite descent obstructions and rational
points on curves*, Algebra & Number Theory 1 (2007), §7,
https://arxiv.org/abs/math/0606465 .

Replays from the v277 directory, after rebuilding the upstream source as
there: gp -q -f two.gp; gp -q -f pure2.gp; gp -q -f audit-pure2.gp.
The latter two depend only on the already constructed reverse curve and its
normalized map, not on the 3-Selmer groups or ray characters used in v277.
