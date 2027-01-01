# Coefficient-place ordinary slope obstruction for intrinsic Schur division

This note adds a local p-adic Hodge-theoretic test to the v444/v447
source-only Schur sieve, including at the coefficient prime itself.
The computational consequence uses the result stated in the July
2026 preprint of A'Campo, Hevesi, Thorne and Whitmore,
[arXiv:2607.11763v1, Theorem 1.2.1](https://arxiv.org/html/2607.11763v1).
We distinguish this additional literature dependency from the
published Mok-based exclusions of v447. The local slope lemma below
does not itself depend on any automorphic theorem.

## Lemma (ordinary division obstruction)

Let a continuous absolutely irreducible two-dimensional p-adic
representation of a number-field Galois group have rational Qp traces,
and let D/Qp be its degree-two trace algebra from v444. Suppose its
restriction at one place over p is potentially semistable with
parallel Hodge indices 0,1 (using a common dual normalization if
necessary), and its semisimplified Weil--Deligne eigenvalues have
normalized Newton slopes 0,1. Then D is split.

Proof. If D is division, the left-regular Qp space V=D, with Galois
action by left multiplication, is a four-dimensional representation
whose extension to a splitting coefficient field is two copies of
the original rank-two representation. Right multiplication by D,
or equivalently the commuting D^op action, is equivariant. Pass to a
finite local extension L where V is semistable, using stability of
semistability under coefficient descent and direct sums. Then

    M=D_st,L(V)  over the maximal unramified subfield L0

is a weakly admissible filtered (phi,N)-module of rank four with
parallel Hodge indices 0,0,1,1 and Newton slopes 0,0,1,1.
If the Tate/geometric normalization reverses the signs, use V^vee
and the corresponding dual action; in either convention the slope
difference is one, and equality of total Newton and Hodge numbers
fixes the normalized slopes in the nonnegative Hodge convention.

The slope-zero part M0 is canonical, has rank two over L0, and is
stable under every commuting right-D action. The relation N phi =
p phi N lowers slopes by one, so N(M0)=0. Give M0 the induced
filtration over L. All its Hodge indices are nonnegative, whereas
its Newton number is zero. Weak admissibility of M gives
t_H(M0)<=t_N(M0)=0, so equality holds. Every filtered
(phi,N)-subobject inherits the same inequality from M, hence M0
itself is weakly admissible. By the equivalence of weakly admissible
filtered (phi,N)-modules with semistable representations
(Colmez--Fontaine), including exactness and full faithfulness, M0
corresponds to a two-dimensional Qp G_L-subrepresentation that
carries the unital commuting D^op action. This is impossible:
a nonzero module over a quaternion division algebra has Qp
dimension a multiple of four. This contradiction proves the lemma.

This argument needs the actual Newton slopes, not merely de Rham
Hodge--Tate weights or crystallinity of the representation at p.

## Application to parallel weight two, trivial central character

At a good prime v|p with rational Hecke trace a_v prime to p,
the Frobenius polynomial X²-a_v X+Nv has a unit and a root
of valuation v_p(Nv). The slope difference is one.
For conductor exponent one at v, the generic local representation
with trivial central character is an unramified quadratic twist of
Steinberg, and the semisimplified Weil--Deligne Frobenius eigenvalues
in weight-one normalization differ by Nv (up to simultaneous sign).
The slope difference is again one. The exact monodromy rank is
irrelevant to the lemma. With local p-adic compatibility up to
semisimplification and Hodge weights 0,1, either case rules out
division at the coefficient p itself. In particular v447's
off-p Steinberg exclusion can be extended to p=v's residue
characteristic under this input.

Theorem 1.2.1 of A'Campo--Hevesi--Thorne--Whitmore gives de Rhamness
and semisimplified local Langlands compatibility at all coefficient
places for regular algebraic cuspidal GL_n over CM fields. It applies
to the parallel-two Bianchi systems. We do **not** infer the two
slopes just from Mok's earlier statement of crystallinity at suitable
inert spherical primes: the actual characteristic polynomial is an
additional issue (compare Jorza's 2010 thesis §6.2). The stated
42 additions below conservatively use the 2026 preprint in full.
This is not a conjectural geometric occurrence assumption, but
the relevant recent theorem is cited as a preprint, not described
as peer-reviewed here.

## Exact additional snapshot exclusions

Of the 88 remaining finite-list labels from v447's additional scope,
42 singleton candidate sets become empty, with 42 candidate-prime
exclusions (30 coefficient-place Steinberg and 12 ordinary).
All 42 are listed in the two independent computational logs, including
four genuine forms D643 1.1-a/b and 81.1-a/b with p=2, unique
prime norm 4, trace 1. Thus, with the cited additional theorem,
232,304 of the 232,483 pinned rational non-CM forms now have
all coefficient Schur algebras split. The remaining 179 include
65 known two-prime pairs, 36 additional two-prime candidate sets,
10 singleton candidate sets (including the two remaining genuine
D547 64.1-a/b) and 68 finite zero-gcd cases. No surviving candidate
is asserted to be a division algebra.

The source is pinned at JohnCremona/bianchi-data commit
73d00de01edf963b8ed144f0ac8a9f9460155a96. Python scan.py checks
the complete source manifest and uses independent norm ordering,
the pinned ideal Steinberg data and exact prime-to-p tests.
The independent GP audit.gp reads temporary source data generated
by the previously published ray-script, reconstructs each level
HNF from its generators, factors the unique nonsplit coefficient
prime, independently enumerates norm-ordered prime ideals and
recomputes all 42 exact tests. compare.py asserts equality.
No raw source Hecke input is redistributed here.

Replay from the common parent workspace containing the v447 data
directories, with its pinned checkout at /tmp/bianchi-source-pinned-v445:

    python bianchi-source-schur-at-p/scan.py
    python bianchi-intrinsic-schur-all-ray/generate.py
    python bianchi-source-schur-at-p/prepare.py
    gp -q bianchi-source-schur-at-p/audit.gp
    python bianchi-source-schur-at-p/compare.py

The counts concern local rational descent, not initial occurrence
in any algebraic variety. No universal generalized
Eichler--Shimura claim or priority claim is made.
