# An effective squared-Hecke criterion for the twisted-base-change occurrence branch

The classical implication from projective conjugation invariance to
twisted base change is known: compare Lapid--Rogawski (1998),
Ramakrishnan (2000), and Cremona--Dembélé--Pacetti--Schembri--Voight,
[Remark 6.6](https://wrap.warwick.ac.uk/id/eprint/142464/7/WRAP-On-rational-Bianchi-newforms-quaternionic-multiplication-Cremona-2020.pdf)
in *On rational Bianchi newforms and abelian surfaces with
quaternionic multiplication*. The point here is an explicit finite,
source-only sufficient test that does not assume an elliptic model,
the correctness of a finite base-change-code heuristic, or any
local Schur splitting, followed by the actual geometric consequence
via classical modular Jacobians. The bound is intentionally coarse.
We make no priority claim for the classical automorphic argument.

## Theorem (effective finite signed-square test)

Let K/Q be imaginary quadratic, with c its nontrivial
automorphism. Let pi be a cuspidal parallel-weight-two Bianchi
automorphic representation of trivial central character, whose
good Hecke traces lie in Q. Assume its rank-two compatible
representation is strongly absolutely irreducible and its
projective monodromy is Zariski dense PGL2. Choose a coefficient
prime l for which this is so. Let S contain all rational primes
dividing the level, field discriminant, and l. Put

    R = 2*product of the odd primes in S,
    B = 4*l^18,
    Qmax = (R*B)^(12577*B).

Suppose that at every split good rational prime q<=Qmax with
q outside S, the two places v,c(v) above q satisfy

    a_v(pi)^2 = a_c(v)(pi)^2.

Then pi is a finite-order-character twist of the cyclic base
change of a weight-two classical newform over Q. Consequently
its compatible system is realized by an elliptic curve over K
or by a full indefinite division-QM surface over K (the latter
has L-function equal to the square of the source L-function).
If the source Schur algebra is split at every coefficient
prime, the realization is elliptic. If any split good prime
has differing squared traces, the source is not a twisted
base change. These alternatives do not decide geometric
occurrence of arbitrary genuine non-base-change forms.

The coefficient l need NOT give a two-dimensional rational
model of the source: the adjoint is rational regardless.

## 1. The coefficient-independent rational adjoint

By the trace-algebra argument, the Q_l-span of the image
matrices on the absolutely irreducible rank-two source
is a central simple algebra A of degree two. It is rationally
defined from the rational character, even when A is quaternion
division. Conjugation by the source gives a representation

    W : G_K -> GL(A^0),  A^0={x:Trd(x)=0},

on a three-dimensional Q_l-vector space. After scalar extension
this is the adjoint of the projective source. A compact image
preserves a Z_l-lattice T. At a good prime v away from l,
the adjoint trace is

    Tr W(Frob_v) = a_v^2/Nv - 1.

Choose complex conjugation sigma in G_Q outside G_K;
since K is imaginary quadratic sigma has order two.
Write W^sigma(g)=W(sigma g sigma^-1).
Both representations have the same compact image, hence the
same stable lattice T.

## 2. A uniform finite disagreement certificate

Inside M_3(Z_l) x M_3(Z_l), take C to be the Z_l-linear span
of the paired image matrices (W(g),W^sigma(g)), for all g in G_K.
It is a unital algebra, stable under swapping the two factors.
As a submodule of a finite free module over a DVR, it is finite
free of rank at most 18 and closed. The quotient C/l*C has
at most l^18 elements. The paired Galois image maps to its
unit group.

Assume the trace difference f(x,y)=Tr(x)-Tr(y) is not zero
on C. Its image is an ideal l^m Z_l for some m>=0.
Then f/l^m on C is integral and its reduction mod l is
nonzero on at least one actual paired image element
(otherwise it vanishes on their span). This device is important:
reducing the two original traces modulo one chosen l-adic
precision is insufficient, since the first nonzero difference
might occur at an arbitrarily high precision.

The finite field E/K killed by the paired image in
(C/l*C)^* has degree at most l^18; it is normal over Q
because sigma acts by swapping the factors. It is unramified
outside the chosen rational support S. The normalized trace
difference is a well-defined nonzero class function on
a suitable conjugacy class of Gal(E/K), and conjugating it
by sigma reverses its sign, retaining nonzero value.
Thus the larger Gal(E/Q)-conjugacy class of this element
still certifies trace disagreement. It lies in Gal(E/K).

Adjoin Q(sqrt(R)), to obtain a Galois field E'/Q of degree
b<=4*l^18=B. Every rational prime in S ramifies in that
quadratic field, and E' is unramified away from the primes
dividing R. The standard local different bound for a
Galois extension of degree b implies
v_q(Disc E')<=b*(1+v_q(b)), whence

    |Disc E'| <= (R*b)^b <= (R*B)^B.

Lift the preceding conjugacy class to Gal(E'/Q).
By Ahn--Kwon's unconditional explicit least-prime theorem
([Ann. Inst. Fourier 69 (2019), Theorem 1.1](https://www.numdam.org/item/AIF_2019__69_3_1411_0/)),
there is a rational unramified prime q<=Qmax in this class.
It is outside S and split in K, because the class lies over
the identity of Gal(K/Q). At either place above q, the two
adjoint traces differ. Hence the squared traces differ there,
contradicting the finite test hypothesis. This shows that f
vanishes on all of C, i.e. the two adjoint characters agree.

This algebra-span argument uses neither a numerical comparison
of L-functions nor a Chebotarev field extracted from a
conjectural elliptic curve. Its bound is uniform in the two
particular three-dimensional representations given this
support and coefficient prime.

## 3. Recovering the classical orbit

Adjoint character equality and irreducibility give an
intertwiner over Q_l-bar (Brauer--Nesbitt). The two projective
images are dense PGL2, so the intertwiner induces an algebraic
automorphism of the adjoint PGL2. The automorphism is inner.
It follows that the rank-two source rho satisfies

    rho^sigma ~= rho tensor chi

for a continuous scalar character chi. Both determinants
are cyclotomic, so chi is quadratic (possibly trivial).
Applying sigma twice gives a self-twist by chi*chi^sigma.
Strong absolute irreducibility excludes every nontrivial
finite self-twist: restrict an intertwiner to the kernel
of the twist, where irreducibility forces it to be scalar.
Thus chi^sigma=chi. Strong multiplicity one gives the
corresponding automorphic twist relation.

The classical twist-descent statement above suffices here.
For clarity there is also a direct finite-character argument
in our special imaginary quadratic, trivial-central-character
case. Because sigma has order two, the invariant quadratic
character chi of G_K extends to a quadratic character theta
of G_Q by prescribing value +1 at sigma. In class-field
language chi=theta composed with the idele-class norm.
Consequently chi is trivial on the fixed idele-class group
C_K^c=C_Q: the fixed-class equality follows from Hilbert 90
for K^*, and the norm of a rational idele is its square.

For imaginary quadratic K, the connected component C_K^0 is
the image of C^* modulo the finite unit group; the remaining
quotient P=C_K/C_K^0 is profinite. If a class in P is fixed
by c, choose a lift z in C_K. The ratio c(z)/z belongs to
C_K^0 and has norm one. On its circle component conjugation
is inversion, so c(w)/w maps that circle onto itself. After
adjusting z by a suitable w in C_K^0, we get a fixed lift.
Therefore chi is trivial on P^c as well.

The map delta:P->P, delta(z)=c(z)/z, has closed image.
The character delta(z)->chi(z) is now well-defined,
continuous and finite-order. It extends to a finite-order
character beta of P: find an open subgroup U whose
intersection with delta(P) lies in the character's kernel,
then extend the induced character from a subgroup of the
finite abelian group P/U. Hence beta^c/beta=chi.
Twisting pi by beta gives a c-invariant cuspidal pi.
Cyclic base change/descent now gives a cuspidal GL2
representation over Q. Its archimedean restriction to
W_C has the two unequal weight-two characters, so it has
the classical weight-two discrete series at infinity.
The finite-order beta does not change this weight.

## 4. Geometry and algorithmic meaning

Over a finite extension L/K killing beta, the original
rho occurs in the first homology/Tate representation of a
weight-two modular Jacobian factor over Q base-changed to L,
with the usual dual normalization. Frobenius reciprocity
and Weil restriction give an actual abelian carrier over K.
Use the classical rational-character carrier compression of
v450 (Faltings trace-center, multiplicity and Schur index;
the definite quaternion branch is excluded by strong absolute
irreducibility). We obtain the claimed elliptic or indefinite
QM surface over K, not merely an abstract rational trace
representation. This is a positive generalized
Eichler--Shimura occurrence implication for the tested branch.

The finite character chi can in principle be found by enumerating
quadratic characters unramified outside S and comparing signed
good-place traces. It is unique by the absence of self-twists;
the character search terminates by Chebotarev. Then enumerate
finite ray characters beta until the coboundary equation holds,
whose solvability has just been proved. Classical descent
and the modular Jacobian give a geometric target. The uniform
bound is very large and does not provide a practical algorithm
for equations of the resulting simple abelian factor. The
finite catalogues' base-change flags alone are not certificates
that this finite test has been passed.

References besides those named above: Arthur--Clozel cyclic
base change, Faltings's semisimplicity and endomorphism theorem,
and the pinned v450 carrier note (independent of OpenAI's
unverified global weight-one realization claim).

## 5. A limitation on potential totally real descent

The same projective comparison also gives a useful obstruction
to a tempting alternative route for the genuine branch. Suppose
there are a totally real field F (in a chosen algebraic closure
in C), a two-dimensional Galois representation s of G_F,
and a finite field L containing F and K such that
rho restricted to G_L becomes isomorphic to s restricted
to G_L after a scalar twist. Pass to the Galois closure L'
over Q. Complex conjugation sigma fixes F, and normalizes
G_L'. Since projectivization kills the scalar twist, the
projective restrictions of rho and rho^sigma to G_L' are
conjugate, via s(sigma). After conjugating one representation
to make their restrictions identical, for every h in G_K
the two images of h induce the same conjugation on the
common image of the normal subgroup G_L'. The latter remains
Zariski dense PGL2 (restriction to finite index preserves
connected dense monodromy). Its centralizer in PGL2 is
trivial. Hence the two projective representations agree
on all of G_K, and the preceding classical descent applies.

In particular a strongly absolutely irreducible genuine
Bianchi source cannot be realized just by scalar-twisting
and restricting a rank-two representation from a totally
real field after any finite extension. This does not rule
out higher-rank carriers, restriction of an induced
representation having multiple constituents, or geometrics
over a CM field. It explains why the tempting rank-two
potential-Hilbert-base-change route is not the missing
general Eichler--Shimura argument for genuine sources.
