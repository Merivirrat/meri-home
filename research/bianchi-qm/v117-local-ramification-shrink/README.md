# v117 — Remove 5, 7 and 19 from the ramification support; three conjugate polarized models are distinct

30 December 2026. Independent native GPT-6.2 Astra Ultra local
analysis and root replay. The exact model is v112's norm sextic
over F0=Q(b), b³+172b−516=0, with scalar twist −43. F=F0K,
K=Q(sqrt(−19)). Its half-spin surfaces A1,A2 over F exist
by v116. The earlier safe set S was {2,3,5,7,19,43}.
We now prove that the source T and its 3-adic spin lifts
are unramified over F away from the smaller set **{2,3,43}**.
In particular the actual QM surfaces A_i have good reduction
at all other F-primes by Néron–Ogg–Shafarevich.
We do not claim good reduction at any of 2,3,43, or that
the source equals the known v36 Bianchi target.

## 1. Triangle chart and exact local checks

Over the cubic resolvent E0/F0, with cyclically conjugate
a_i roots of a³+a²−14a+8, the lines occur in pairs
    X_(i−1) − c_i^± X_(i+1),
    c_i^± = beta_i (1±sqrt(r_i)),
with indices mod3 and the exact r,beta in v112. The basis
X_i are cyclic conjugates of U+aV+a²W. In this chart the
sextic is the product of the six forms times the scalar
−43, and the product of the eight one-from-each-pair minors is
    Dcross = ∏(1−c_0^ε c_1^δ c_2^η)
           = −113b²/128+183b/64−243/256.
The norm to Q is −3^10 7² 19 / 2^24. The other minors
factor into slopes and pair differences, as in v113.
All identities and the local calculations below are
replayed in local_models.py/log.

### At 7

F0 splits completely (two primes have b=1, one b=5;
the integral basis/decomposition is in v114). The
resolvent cubic is irreducible mod7 and unramified,
so after unramified extension to the residue F_(7³),
r,beta and 1−r are units with sqrt(r) available. For
b=1 no one-from-each-pair determinant vanishes. For b=5
exactly one such determinant vanishes (sign triple −,−,−
for the square-root choice in the script). The norm
valuation of Dcross at7 is2, so that single local
determinant has valuation2. All other minors units.
There is precisely one triple-concurrency degeneration,
of multiplicity2 in the smoothing parameter. The
ordinary-node analysis of v113 then gives simultaneous
resolution after an unramified extension (see below).

### At 19

There is a simple F0-prime b=10 and a ramified F0-prime
b=14. Over the unramified cubic resolvent and square-root
splitting, the exact field computation gives precisely
one vanishing cross determinant at b=10, none at b=14.
All pair slopes and differences are units. The norm
valuation is1, so the sole determinant has valuation1
at the simple prime. In F/F0 this prime ramifies of
degree2 (K=Q(sqrt(−19))), making its valuation2.
The same ordinary-node simultaneous resolution applies.
Over F0 itself the quadratic determinant character
can ramify; the unramified assertion here is over F.

For both 7 and19, the triple-concurrency construction
of v113 reduces the resolved model locally to a single
A1 smoothing, with parameter t of valuation2 and all
other moving nodes resolved separately. In the étale
local quadratic model xy=w²−t, the usual simultaneous
resolution uses a blowup of (x,w−sqrt(t)) after adjoining
sqrt(t). Since t is a uniformizer squared times a unit
and the residue characteristic is odd, this square root
is available after unramified extension. All branch
forms and scalar −43 are already defined after an
unramified splitting extension, with −43 a unit.
The ordinary-double-point vanishing-cycle calculation (or
simultaneous resolution in an étale local/algebraic-space model)
shows trivial inertia on H² at l≠p, in particular l=3.

### At 5

This case is not a degeneration: denominators can be
removed by a diagonal change of basis. F0_5 is
unramified cubic, and the resolvent splits there.
The script lifts all three roots a in the integral
basis modulo 5^10. In the printed cyclic order,
    v5(r_i)             = (0,0,−2),
    v5(beta_i)          = (1,1,−1),
    v5(beta_i²(1−r_i))  = (2,2,−4).
Hence each slope c_i^± and each pair difference has
valuation respectively (1,1,−2): for the two unit r_i,
1−r_i is a unit by the last row; for the other r_i,
sqrt(r_i) has valuation−1. Their square roots live in
unramified extensions. Set X_i=5^{d_i}Y_i, choosing
(d0,d1,d2)=(2,0,1), and divide the two pair forms by
5^{d_(i−1)}. This makes every slope and pair difference
a unit because d_(i+1)−d_(i−1) negates its valuation.
The removed branch scalar is 5^{2 sum d_i}, a square.
The cross-product Dcross is unchanged and has norm a
5-unit, so all eight integral cross minors are units.
The a_i Vandermonde is a unit (distinct mod5);
the coordinates give a valid integral double-plane
model after unramified splitting with no triple points.
Thus good reduction of the resolved double plane and
unramified cohomology follow.

Combining these three arguments with the previous
regularity outside S shows unramified T|G_F at every
prime outside S'={2,3,43}. The canonical 3-adic spin
lifts R_i of v115 are also unramified there: the projective
action, cyclotomic norm and target residual C8 characters
are unramified (the known target has good reduction
outside the indicated support; at 5,7,19 its explicit
P3 division field is unramified over K at these primes).
On inertia their sole permitted scalar is then +1 by
the residue normalization. Accordingly the surfaces of
v116 have good reduction there. This shrinks the
elementary-3 class-field comparison in v115.

## 2. Distinct cubic conjugates as polarized double planes

The three b-conjugate K3 models over F cannot simply be
identified by a projective equivalence of their six-line
arrangements. At rational prime 6047 the three distinct
roots of the defining cubic are 5679,4818,1597, and
the compact quartic Z(T) of v112 splits completely for
each, with all 20 minors nonzero. For each arrangement
enumerate all 720 choices of ordered lines, normalize
the first three to coordinate axes, the fourth to
(1,1,1), and the last two to first coordinate1. The
lexicographic minimum of the resulting four residues is
a complete projective orbit invariant. Exact results:
    b=5679: (27,2058,3447,5799)
    b=4818: (22,62,4336,4795)
    b=1597: (3,1498,3660,3425)
All three are different. This is valid also over the
algebraic closure of F_6047 because a projectivity
between four frames of rational lines is defined over
F_6047. Any characteristic-zero projective equivalence
would specialize, since normalized frames have unit
minors in these regular reductions. Thus the three
geometric polarized (degree-two double-plane) models
are distinct. This does **not** exclude unpolarized K3
isomorphisms, Hodge isogenies or Galois descent of the
spin isogeny classes. It only removes the simplest
possible descent by projectively identifying conjugate
branch configurations. See line_orbit_control.py/log.
