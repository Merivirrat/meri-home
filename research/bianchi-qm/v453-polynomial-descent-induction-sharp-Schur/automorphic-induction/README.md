# Schur indices under automorphic induction and the Bianchi-to-paramodular bridge

The goal is to transfer the intrinsic local Schur sieve from
rational Bianchi GL2 sources to their higher-rank induced spin
systems, without assuming initial geometric occurrence.
The geometric Weil-restriction/paramodular relationship is
classical and treated, for example, by
Berger--Dembélé--Pacetti--Şengün, [arXiv:1404.5142](https://arxiv.org/abs/1404.5142),
Theorem 4.1; Schembri, [arXiv:1804.07225](https://arxiv.org/abs/1804.07225);
and Cremona--Dembélé--Pacetti--Schembri--Voight, section 9 of
[On rational Bianchi newforms and abelian surfaces with quaternionic multiplication](https://sweet.ua.pt/apacetti/papers/BianchiExample.pdf).
We isolate the local index relation, which does not need to
assume that a form arises from an abelian variety. No priority
claim is made for the previously known geometric relationship.

## 1. Rational Schur index preserved by induction of distinct conjugates

Let H be a normal subgroup of finite index r in a profinite
group G. Let rho be a continuous absolutely irreducible
n-dimensional representation of H over Q_p-bar whose
character takes values in Q_p. Suppose the r conjugate
representations are pairwise inequivalent. Then
Ind_H^G rho is absolutely irreducible with Q_p-valued character,
and its rational trace algebra is isomorphic to

    A(Ind rho) ~= M_r(A(rho))

as a central simple Q_p-algebra (same Brauer class, same
local Schur index).

Proof. Put A(rho)=M_{n/d}(D) with D central division of
degree d, and let W be its unique simple left module, of
Q_p-dimension nd. It gives an H-representation whose extension
of scalars consists of d copies of rho, and
End_H(W)=D^op by the trace-span description of A.

By Mackey/Clifford, Ind rho is absolutely irreducible since
the conjugates are distinct. Its character is zero away from
H, and on H is the sum of the rational conjugate characters.
The rational representation Ind W extends to d copies of
Ind rho over Q_p-bar. Mackey and Frobenius reciprocity give

    End_G(Ind W)= direct sum_(g in G/H) Hom_H(W,W^g)=D^op,

since all nonidentity summands vanish after scalar extension.
The induced representation is semisimple: its restriction
to H is a direct sum of the semisimple conjugates and an
H-equivariant projection onto any G-subrepresentation may
be averaged over G/H in characteristic zero. Thus the
division commutant shows it is a simple rational module.
Its image algebra is central simple of degree nr and its
division index is d (from the commutant). By double
centralizer it is M_{nr/d}(D)=M_r(A(rho)). This proves
the claimed local relation.

For quadratic K/Q, if rho is a genuine Bianchi source
then its projective conjugate inequivalence implies the
required inequivalence. No geometry is used to compute the
index. If a source is conjugation invariant, the induction
can be reducible, and the lemma does not apply.

## 2. Relation to the amended paramodular converse

Assume the hypotheses of the Berger--Dembélé--Pacetti--Şengün
theta lift, in particular the non-Galois-invariant cuspidal
weight-two Bianchi source with trivial central character,
and the usual compatible spin Galois representation
identified with automorphic induction by good Euler factors.
The theta-lift spin dimension is four.

If the original rational source has an actual elliptic
realization E/K, its Weil restriction to Q is an abelian
surface with End_Q^0=Q (use Mackey on Tate modules and
Faltings). If instead it has actual full indefinite
division-QM surface B/K with local division index two
at its ramified primes, its Weil restriction is a simple
abelian fourfold with End_Q^0 the same quaternion division
algebra. Its eight-dimensional Tate system consists over
coefficient closures of two copies of the induced spin
representation. The induced four-dimensional system has
the same local division Schur primes as the Bianchi source,
so cannot be the full H1 of an abelian surface over Q.
In particular the corrected paramodular-conjecture
alternative allowing quaternionic fourfolds is necessary;
this phenomenon is already explained geometrically by
Schembri and the cited classical works.

Conversely, if the induced source is an actual constituent
of H1 of any abelian variety over Q (not just a predicted
abelian surface), restriction to G_K supplies the original
rank-two constituent, and the v450 unconditional
carrier-compression argument gives an actual elliptic or QM
realization over K. Thus this restricted amended-paramodular
occurrence problem and the genuine rational Bianchi occurrence
problem have the same missing geometric input. Passing to the
theta lift by itself cannot remove that input.

## 3. Source-only consequences for the catalogue

The v452 exact squared-trace audit certifies every one of the
215,166 genuine-coded rational non-CM labels by an unequal
split squared-trace pair. Each therefore has a nonconjugate
source and, under the established absolute-irreducibility
hypotheses, an absolutely irreducible degree-four induced
compatible system. The v450 native checks and v447 earlier
sieve certify all coefficient Schur algebras split in the
genuine scope outside the 18 earlier recognized QM-control
labels. By the lemma, the same all-p Schur conclusion holds
for the corresponding distinct-label induced spin systems.
Conjugate pairs have the same induced system, so this is a
source-label count, not a count of pairwise distinct GL4
isomorphism classes. The nonzero local Schur primes in the
geometrically verified QM controls persist in their
inductions. The arithmetic theorem applies even without an
abelian carrier; for the split labels there is still no
claim of universally existing abelian surfaces.

The earlier theta-lift computations in v220 explicitly
constructed 166 Q-isogeny classes from globally certified
elliptic curves. Those are realized examples, distinct from
the larger local-Schur-only catalogue statement here.

## 4. Polarization sign gives a short definite-quaternion exclusion

This is a useful alternative to the complex rank-one argument of
v450 and also applies to rank-four symplectic sources. Related
general symplectic/orthogonal classification appears in Florit
et al., *Abelian varieties genuinely of GL_n-type*,
[arXiv:2412.21183](https://arxiv.org/abs/2412.21183), Theorem 7.5
and Remark 7.6; the definite case was noted as an expected
exclusion by Boxer--Calegari--Gee--Pilloni (2021), §10.4.1.
We give the direct argument for the rational-character,
absolutely irreducible constituent situation, not a claim to
the general classification.

Suppose an actual simple abelian carrier A/F has rational
endomorphism algebra D, a quaternion division algebra over Q,
and over an algebraic closure k of a coefficient field
its Tate module is V^{direct sum 2}, where V is
absolutely irreducible and has a nondegenerate alternating
G_F-equivariant pairing to k(1). Choose a polarization of A
defined over F. On V tensor k^2 the polarization pairing is
the tensor of the alternating pairing on V and a bilinear
form b on its two-dimensional multiplicity space: the space
Hom_G(V,V^vee(1)) is one-dimensional by Schur's lemma. As the
whole pairing is alternating and nondegenerate, b is
symmetric and nondegenerate.

Under the Faltings commutant identification
D tensor k = M2(k), the Rosati involution is exactly the
adjoint involution with respect to b, hence is of orthogonal
type. The involution type is unchanged by scalar extension.
If D were definite over Q, the only positive involution
on the real Hamilton algebra would be its canonical
quaternion conjugation, of symplectic type. (Every other
first-kind involution is conjugation composed with an inner
automorphism by a pure quaternion; a perpendicular pure
quaternion makes the trace of xx^dagger negative.)
This contradiction excludes definite D.

In particular, for a rational rank-four symplectic
compatible system over Q of Hodge indices 0,0,1,1, any
actual H1 carrier reduces to a simple A of dimension two
or four: the local-degree Hodge multiplicity obstruction
in v450 implies each local Schur index divides two, so
the global division index divides two by Brauer reciprocity.
In the four-dimensional carrier case its quaternion algebra
is indefinite by the polarization sign argument. This
conditional reduction needs actual H1 occurrence and the
symplectic pairing, not the full collection of standard
motive conjectures. It does not supply initial occurrence.
For rank two the pairing is automatic from the cyclotomic
determinant; the same argument rules out a definite
quaternion carrier even without strong irreducibility on
every finite extension (absolute irreducibility over F
suffices).
