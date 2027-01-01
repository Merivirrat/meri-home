# Canonical-character rational-prime gcd certificates for full quaternionic occurrence

This note gives an even simpler source-specific **necessary finite ramification
list** for a full K-defined division quaternion surface A realizing a rational
rank-two Bianchi source. It uses no class number, no principal generator of a
nonrational ideal, no GRH/ERH, and no classification of the canonical character's
local exponent at a ramified coefficient prime. The result is a direct
source-trace specialization of the classical isogeny-character constraints
in K. Arai, *Non-existence of points rational over number fields on Shimura
curves*, arXiv:1409.3317, Acta Arith. 172 (2016), 243–250, §2 Proposition 2.1,
Corollary 2.3, Proposition 2.4 and the principal rational ideal identity
in §3, <https://arxiv.org/abs/1409.3317>. No priority claim is made for the
canonical-character identities. The difference from Arai's uniform moduli
bound is that the source supplies the **actual integer Frobenius traces**,
allowing these nonzero integers or gcds to be much smaller.

A finite list of candidates is not an existence result for A. Eliminating
all possible division discriminants rules out the QM branch, not proves
the elliptic branch of generalized Eichler–Shimura.

## 1. Two exact constraints from rational prime ideals

Let K be imaginary quadratic. Let the source supply exact good-prime
integer traces t_v, with characteristic polynomial X²−t_v X+Nv and Hasse
bound. Write

    T_i(t,N) = π^i + barπ^i,
    T_0=2, T_1=t, T_(i+1)=t T_i − N T_(i−1).

Suppose a hypothetical full QM surface over K has all its Frobenius
polynomials the squares of the source's, and its rational quaternion
division algebra D is ramified at p. Replace it by a K-isogenous surface
with full maximal order if necessary (as proved in the preceding
source-finite-QM note by Galois-stable lattice enlargement and integrality
of rational endomorphisms preserving every Tate lattice). Let ρ_p be the
canonical residue character of the maximal-order QM surface (Arai §2).
For any good place v away from p its reduced trace modulo p satisfies

    T_i(t_v,Nv) ≡ ρ_p(Frob_v)^i + ρ_p(Frob_v)^(pi) mod p,
    ρ_p^(p+1)=χ_p,

with χ_p the cyclotomic character. The first identity is Arai Prop.2.4
combined with the norm of the canonical character; see also
arXiv:1411.1162 §3 equation (3.1). The character ρ_p^12 is unramified
outside p (Arai Prop.2.1). Corollary 2.3 of arXiv:1409.3317 says that
at every place P|p, the value of its Artin-unit character on a rational
prime q≠p satisfies

    r_P(q^(−1))² ≡ q^(e_P f_P) mod p.

We need only its twelfth power, so no sign ambiguity. For any rational
q≠p, applying global reciprocity to the principal ideal q O_K yields

    ∏_(v|q) ρ_p(Frob_v)^(12 e_v)
       = ρ_p^12((q))
       ≡ ∏_(P|p) q^(6e_Pf_P) = q^12 mod p.          (1)

Here unramifiedness of ρ_p^12 outside p makes the ideal evaluations
legitimate even where the underlying surface is bad; we only use the
Frobenius trace relation at source good places. The identical
rational-principal-ideal computation appears in Arai §3, with exponent
6[K:Q] in general degree. No local exponent classification is invoked.

### Inert rational q

If q is inert in K, v=qO_K is the unique place with e_v=1 and Nv=q².
If the source is good there, (1) gives ρ_p(Frob_v)^12≡q^12, so its
p-power conjugate is also q^12. Therefore

    p divides I_q := T_12(t_v,q²) − 2 q^12,
    whenever p≠q.                                  (2)

If q does not divide t_v, then I_q≠0: the ordinary Frobenius roots have
q-adic valuations 0 and2, so equality of their twelfth powers' sum to
2q^12 (and product q^24) would force both equal q^12, impossible.
Thus **one ordinary inert good source trace suffices** to bound every
ramified p in the finite set {q}∪{prime divisors of |I_q|}. Unlike the
previous principal-ideal method this covers all p, including p≤7 and
primes ramified in K; only p=q is exceptional, because (1) requires q≠p.
Equivalently every ramification prime divides q·I_q; this includes
p=q without assuming the local character is unramified there. For several
inert ordinary q one can simply take the gcd of these products. Do not
naively omit the q factor, because the condition at q is not available
when p=q.

### Split rational q

If q splits as v·v̄, both good, their residue norms are q, and (1) gives
ρ_p(Frob_v)^12 ρ_p(Frob_v̄)^12=q^12. But
ρ_p(Frob_v)^12 ρ_p(Frob_v)^(12p)=q^12 by cyclotomic norm. Thus the
twelfth powers of the two canonical residue characters are conjugates.
Taking their traces gives the especially simple identity

    p divides S_q := T_12(t_v,q) − T_12(t_v̄,q).       (3)

A ramified coefficient prime p of a full K-defined quaternion algebra
cannot split K (the faithful D-action on Lie(A) splits D⊗K), hence p≠q
always in (3). No ordinary trace assumption is needed for this
congruence. Whenever one S_q is nonzero, the gcd of all such differences
bounds every ramified p. This is a source-only certificate with no
quadratic-unit computations or class group needed. If the source is a
twist of base change with conjugate trace squares equal, these twelfth
power differences vanish; then use the inert criterion instead, or the
principal-generator bound as a fallback.

### Ramified rational q

If q ramifies in K, qO_K=v² and Nv=q. At a good source place v, (1)
gives ρ_p(Frob_v)^24=q^12 mod p for p≠q; this value is already in F_p.
Consequently

    p divides q·R_q,  R_q := T_24(t_v,q) − 2 q^12.     (4)

The factor q includes p=q. If q does not divide t_v, then R_q is
nonzero by the same ordinary argument (root valuations 0 and1, while
equality would force both 24th powers to equal q^12). This gives an
additional useful trace cut at the finite primes ramifying K where
the source happens to be good.

### Unified integer gcd

For each usable rational prime q form one integer: S_q from (3) in
the split case (both source places good), q I_q from (2) in the inert
case (one good place), or q R_q from (4) in the ramified case (one good
place). Every ramification prime divides every such integer, without
exception. If any integer is nonzero, the gcd over all available cuts
is a finite nonnegative integer, and all possible ramification primes
are among its prime divisors. Zero cuts carry no restriction. This is
a simple exact-integer screening algorithm directly from the Hecke
record, including p≤7; no class-group calculations are needed.

Combine (2), (3), and (4), plus the necessary conditions that p not split K,
and must not split any ordinary Frobenius field of the source. If fewer
than two primes survive, there is no indefinite division quaternion
algebra of the required sort, because its number of finite ramification
primes is positive and even. All computations are in Z from exact
source Hecke rows. Any surviving pair is a candidate only, not an
asserted geometric realization.

## 2. Availability of witnesses for genuinely non-dihedral compatible systems

For a strongly absolutely irreducible rank-two source with rational
traces, cyclotomic determinant and full projective Zariski monodromy
PGL₂ at one coefficient prime, an ordinary inert good prime exists
under these explicit hypotheses. This is a theoretical termination
argument, not an effective bound on its rational prime. For a stored
Hecke table one simply tests whether the required nonzero integer is
already present.

Fix complex conjugation c∈G_Q\G_K, c²=1, and let σ be conjugation by c.
Consider the joint projective representation on G_K, with components
r and r^σ. The identity component of its algebraic image is either
the product of two simple PGL₂ groups or the graph of an automorphism
(Goursat). The compact p-adic image is locally open in that identity
component. Indeed each projective Lie algebra is nonzero because the
corresponding image is infinite and compact, and is stable under the
Zariski-dense adjoint action, hence equals the full simple Lie algebra;
the same argument on the subdirect product yields product openness
or graph openness. One may pass to a small normal σ-stable open
subgroup throughout. These arguments also hold for a nonsplit rational
inner form, using its simple adjoint Lie algebra.

For g∈G_K, the rational outside-coset element F=cg has
F²=σ(g)g, hence its projective image under r is
r^σ(g) r(g). In the product case this product ranges over a neighborhood
with independently variable factors, so its projective class function

    Θ(B)=tr(B)²/det(B)

is not constant. In the graph case r^σ(g)=S r(g) S^(−1) on the small
subgroup, with S²=1 projectively from σ²=1 and density. The automorphism
S is defined in the relevant rational inner form by Galois invariance
and centerlessness. If S≠1 restrict x=r(g) to a small neighborhood
in the positive-dimensional torus centralizing the semisimple
involution S (if S=1 choose any maximal torus). There
SxS^(−1)x=x² and Θ(x²) is nonconstant. Thus there is an open outside
coset set whose square has Θ not in {0,1,4}. This property is invariant
under G_Q conjugation: for any outside F, conjugation by an outside
h∈G_Q can be written h=kF with k∈G_K, and hF²h^(−1)=kF²k^(−1).
Conjugation by an inside element is immediate. Chebotarev on a finite
quotient contained in the open condition supplies infinitely many inert
rational q outside the finite bad set. At such q we have

    Θ(r(Frob_q²))=t_(qO_K)²/q² ∉ {0,1,4}.

If q divided the integer trace, Hasse |t|≤2q would force exactly one of
0,1,4 for this value; contradiction. Thus the inert trace is ordinary
and (2) provides a nonzero finite-list certificate. This argument does
not require that the source be genuinely non-base-change; non-dihedral
projective monodromy is the relevant hypothesis.

For **genuine non-twist-base-change** sources with the same monodromy
hypothesis, the joint projective image is the product rather than a graph.
Indeed if the projective conjugacy held on a finite-index normal
subgroup, its dense image and trivial projective centralizer would extend
the conjugacy across the whole G_K; combined with the common determinant
this would give a quadratic twist-equivalence to the conjugate.
In the product case the class functions Θ(x^12) and Θ(y^12) are
independently variable near identity. Equivalently the normalized
power traces can be chosen different (inequality of their squares
already implies inequality). Chebotarev at degree-one K-primes yields
split rational q with S_q nonzero. Thus the even simpler split-pair
gcd also terminates in the genuine case. No assertion is made for
CM/dihedral or nongeneric projective images when these monodromy
hypotheses are unavailable.

## 3. Use in the inverse algorithm

1. Check stored exact source rows at rational split pairs (3), inert
   primes (2), and ramified primes (4); retain prime divisors of the
   unified integer gcd.
2. Apply the source local split-Frobenius square test to each remaining
   p, and enforce that full QM D must split K and be indefinite.
3. If every possible ramification set is eliminated, only the elliptic
   possibility remains **conditional on the generalized Eichler–Shimura
   alternative**. Otherwise the surviving finite list supplies precise
   quaternion discriminants for Shimura-moduli inverse tests.

This sequence removes uniform-in-K or class-number restrictions from
the finite candidate problem whenever the needed actual ordinary or
split-pair source trace is available. It also avoids relying on the
local exponent case classification from Jordan §4; that classification
remains useful as an alternative source-specific bound when these
particular traces are missing from a finite record.
