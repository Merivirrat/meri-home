# A higher-rank Schur-index divisibility sieve from Hodge and Newton data

The rank-two coefficient-place obstruction in v449 is a special
case of a general linear-algebraic constraint. This note records
the precise hypotheses, the higher-rank version, and what can be
applied to automorphic sources. The proof uses standard period
theory and central simple algebra, and is not a global geometric
realization theorem or a worldwide priority claim.

## Setup and notation

Let r:G_F -> GL_n(Qp-bar) be an absolutely irreducible continuous
representation with Qp-valued character. Its trace algebra A over
Qp is central simple of degree n; write

    A = M_{n/d}(D),   [D:Qp]=d²,

where D is central division. Thus d is the local Schur index and
d|n. Let W be the unique simple left A-module, of Qp-dimension
nd. The Galois action on W commutes with a unital right D action,
and W over Qp-bar is the direct sum of d copies of r.

All statements below use this rational W, not an assumed
n-dimensional Qp form of r. A nonzero finite-dimensional
Qp-vector space carrying a unital D action has dimension
divisible by d².

## 1. The Hodge--Tate local-degree obstruction

Suppose r is Hodge--Tate at a place v|p of F, with a given
Hodge index i of multiplicity m_i (parallel local Hodge
multiplicities, as for a regular representation). The
corresponding Hodge--Tate period space for W has dimension
d*m_i over F_v and carries the commuting D^op action.
Base extension of D to F_v has index

    d_v = d/gcd(d,[F_v:Qp]),

by the local invariant formula. A nonzero module over the
degree-d central simple F_v-algebra D^op tensor F_v has dimension
a multiple of d*d_v over F_v. Thus

    d_v | m_i, equivalently d | [F_v:Qp]*m_i.

For any regular Hodge--Tate source, d divides every local degree
[F_v:Qp] above p. In particular a place of degree prime to n
forces d=1. In rank two over an imaginary quadratic field this
recovers the known exclusion at a split coefficient prime.

## 2. Hodge--Newton contact obstruction

Assume r at v|p is potentially semistable, with parallel filtered
Hodge indices h_1<=...<=h_n. Normalize Newton slopes
lambda_1<=...<=lambda_n by p-adic valuation divided by the residue
degree. Choose a common dual normalization if necessary so the
Hodge polygon and Newton polygon use the same convention.

Suppose there is an interior integer r0 with

    0 < r0 < n, lambda_(r0) < lambda_(r0+1),
    sum_(i<=r0) lambda_i = sum_(i<=r0) h_i.

Then d divides r0.

Proof. Pass to a finite local extension L giving semistability
of W; labelled Hodge indices and normalized Newton slopes are
unchanged. Write M=D_st,L(W). Its slopes and Hodge indices are
those of the source repeated d times. The slope subisocrystal
M0 of the first r0*d slopes is canonical by the strict slope
gap, defined over L0, and stable under D^op. It is stable under
N, which lowers slopes by one, and phi. Give it the induced
filtration after scalar extension to L.

For any subspace with its induced filtration, its Hodge number
is at least the sum of the smallest Hodge indices of the
ambient module of that rank (this follows from the dimension
inequalities for each filtration step). Here the lower bound is
d times the sum of h_1,...,h_r0. By weak admissibility we also
have t_H(M0)<=t_N(M0), whose value is exactly this lower bound.
Thus equality holds. The inherited inequalities for every
(phi,N)-subobject give weak admissibility of M0.

By the exact, fully faithful Colmez--Fontaine equivalence,
M0 is the image of a semistable Qp G_L-subrepresentation W0
of W of dimension r0*d. The commuting unital D^op action
descends to W0. Consequently d² divides r0*d, proving d|r0.

This restriction is true for every such contact. In particular
if any contact rank is coprime to n, the trace algebra is split.
The ordinary rank-two case is the contact r0=1. A higher rank
ordinary regular source (distinct Hodge slopes and equality of
all Hodge and Newton slopes) also has r0=1. No condition on the
monodromy rank is needed.

## 3. Prime-to-p Frobenius and monodromy tests

If g is any image element, its characteristic polynomial P on
the n-dimensional source has coefficients in Qp. Factor it
over Qp as product of mutually coprime primary factors P_i,
each P_i a power of one monic irreducible polynomial. The
corresponding rational primary spaces of W have dimensions
d*deg(P_i) and commute with D^op. Hence

    d | deg(P_i) for every i.

This applies to every unramified Frobenius of a rational
compatible system and specializes to the familiar nonzero
square-discriminant criterion in rank two. A repeated root
cannot be treated as two distinct coprime factors.

At a place w with residue characteristic different from p,
the rational Weil--Deligne functor on W preserves its commuting
D^op action. The rank of its nilpotent monodromy operator N^k
is d times the corresponding rank on the n-dimensional source.
Its image is a D^op module; thus

    d | rank(N^k on r) for every k>=1.

For example, full regular nilpotent monodromy at one such place
gives rank n-1 and hence d=1. Use only when the actual monodromy
is known; semisimplified WD compatibility alone does not imply
nonzero N. Similarly the factor-degree argument applies to
the actual rational WD Frobenius, and therefore to semisimplified
local compatibility when its characteristic polynomial is known.

## 4. A combined arithmetic sieve

For a fixed coefficient prime p, the index d must divide the
gcd of n and all available integers in the three tests:
local-degree times Hodge multiplicities, Hodge--Newton contact
ranks, rational Frobenius primary-factor degrees, and actual
monodromy ranks. In particular, a regular algebraic rational
GL_n source over F with full local p-adic compatibility at an
ordinary place v|p has a Qp-rational model regardless of the
degree of F_v. If n is prime, a separable good Frobenius
polynomial possessing any proper factor over Qp gives such a
model. These observations are local obstructions, not statements
that the representation is algebraic-geometric.

Example rank four: primary degrees 2 and 2 only constrain d|2;
a Hodge--Newton contact at rank 1 or 3 forces d=1. A regular
Hodge--Tate local degree 2 also constrains d|2. If a rank-four
source has a genuine monodromy of Jordan type (3,1), N^2 has
rank one, so the local Schur obstruction vanishes even though
rank N=2 alone would not suffice.

The Bianchi v449 calculation is the n=2 application with
actual semisimplified local compatibility at the coefficient
prime as furnished by A'Campo--Hevesi--Thorne--Whitmore
[arXiv:2607.11763v1](https://arxiv.org/abs/2607.11763).
For higher-rank automorphic sources the same preprint states
that compatibility for regular algebraic cuspidal GL_n over
CM fields; the contact and degree tests only use the
semisimplified local parameter and Hodge indices. We do not use
it to infer full monodromy or construct an abelian carrier.
