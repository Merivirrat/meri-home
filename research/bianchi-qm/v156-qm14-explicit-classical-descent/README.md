# v156 — Explicit minimal ray twists and classical descent invariants

This calculation concerns the two explicit full-QM14 surfaces of v154
with rational parameters j14=-2/3 over K=Q(sqrt(-109)) and j14=2/5 over
K=Q(sqrt(-989)). Their actual modularity as twists of classical base
changes is proved in v154. The exact conjugate Möbius computations in
v155 show that their rank-two representations satisfy

    ρ^c ≅ ρ ⊗ χ_{-10}|_{G_K},

where c is the nontrivial conjugation of K/Q. We find explicit finite
characters η achieving

    η^c / η = χ_{-10}|_{G_K}

and thereby a definite untwisting which descends to a classical newform.
The characters have provably minimal conductor norm, and we determine
the classical nebentypes and coefficient fields exactly. No classical
level including its dyadic exponent, newform label, or genuinely
non-base-change Bianchi form is claimed.

## 1. Exact finite ray-class calculation

The character χ of -10 is the pullback of the quadratic Dirichlet
character of discriminant -40 through the ideal norm. Choose the
conjugation-invariant big modulus

    m109 = (40) P109,       m989 = (40) P43,

where P_r is the unique prime above the indicated ramified rational prime.
The pullback of χ_{-40} is a ray class character modulo m: if an
algebraic integer is 1 modulo (40), its norm is 1 modulo 40, and the
same holds for locally primitive principal ideals of the ray group.
The two field class groups and the ray class group structure are computed
using PARI/GP 2.17.2 with unconditional bnfcertify.

Use the following convention: the cyclic ray invariants are n_i and
generators g_i; an integer row k denotes the character
η(g_i)=exp(2πi k_i/n_i). The conjugation matrix C has jth column the
coordinates of conjugate(g_j) in these basis generators. It is computed
by conjugating the two integral-lattice basis columns of each ideal and
applying bnrisprincipal. Exact cyclic-order relations and C²=1 are
verified modulo each row's order.

Put N=lcm(2,n_i). Then η^c/η=χ is precisely the linear congruence system

    sum_j (C[j,i]-δ_ij) (N/n_j) k_j
           ≡ N/2 · [χ(norm g_i)=-1] (mod N), for every i.

Here χ(norm g_i) means the rational Dirichlet character of discriminant
-40 evaluated at that norm. The script first solves the linear system,
then enumerates all character vectors in their finite cyclic ranges
to minimize conductor norm and, secondarily, character order. The exact
results are:

D=109:

    cyclic orders = [216,12,4,4,4]
    conjugation =
    [199,72,108,108,54;
      11, 5,  0,  0, 9;
       2, 0,  3,  0, 3;
       0, 0,  2,  1, 1;
       0, 0,  0,  0, 1]
    χ exponents   = [0,0,2,2,2]
    η exponents   = [27,9,0,0,0], order 8.

A total of 1728 ray characters solve the congruences. The generator
ideals, in the HNF convention of the script, are

    [[8731,8283;0,1], [2970641,2944502;0,1],
     [320461,85420;0,1], [10901,1090;0,1],
     [765617,669806;0,1]].

D=989:

    cyclic orders = [504,24,4,4,2]
    conjugation =
    [449,126,378, 0,252;
       2, 13,  6,12, 12;
       2,  2,  3, 2,  0;
       0,  2,  2, 1,  0;
       0,  0,  1, 1,  1]
    χ exponents   = [252,12,2,2,0]
    η exponents   = [126,6,0,0,1], order 4.

A total of 1344 ray characters solve the congruences. The generator
ideals are

    [[3,1;0,1], [425139,7659;0,3],
     [331617,97547;0,1], [89727,35934;0,3],
     [853809,480316;0,1]].

The explicit matrices, generator checks and congruence residuals are
in minimize.log. These data also fully prescribe the characters at
every prime coprime to m via its bnr class. The script lists all
prime ideals at rational primes 3 through 1300 coprime to m, with
norm, ramification/residue degrees, the square-root residue where
defined, character order and root-of-unity exponent. It directly
checks the conjugation ratio at all these places; the generator
congruences, not these finite prime tests, are the global proof.

## 2. Global minimality of the conductors

The conductor of χ itself is (20) in both fields, namely P2^4
and both primes over 5 to exponent 1, by the exact ray character
conductor computation. (The rational 2-adic conductor exponent of
the Dirichlet character is 3; its pullback is indeed smaller than
the naive exponent 6 because K is ramified at 2.)

The minimizing η conductors are

    D109 : P2^5 · P5(-1) · P109, norm 17440, order 8,
    D989 : P2^5 · P5(-1) · P43,  norm 6880,  order 4.

Here P5(-1) is the prime where sqrt(-D) reduces to -1 mod 5.
These are not just minima in a bounded search: every character
solving the equation must have at least the following contributions.

* At the unique prime above 2, conjugation acts trivially on
  U^k/U^{k+1}, k≥1, because it is the automorphism of a wildly
  ramified quadratic local field with residue field F2 (the residue
  of the ratio between a uniformizer and its conjugate is 1).
  If η had conductor exponent ≤4 it would make η^c/η trivial
  on U³, whereas χ has exponent 4. Thus the exponent is at
  least 5 and the contribution to the norm is at least 2^5.
* At the two conjugate split primes above 5, χ has exponent 1.
  If η were unramified at both, so would be the ratio, impossible.
  Thus at least one contributes norm 5.
* At the ramified prime P109 for D109, respectively P43 for
  D989, χ is unramified but χ(Frob_P)=-1 by the Kronecker
  value. If η were unramified there, conjugation would
  preserve the Frobenius coset of that same local place, and
  the ratio on Frobenius would be 1. Thus η must be ramified
  there, contributing norm at least 109 or 43.

The lower bounds multiply to the attained norms. Moreover all
characters whose norm is exactly this lower bound must have
conductor dividing the chosen big modulus, so the secondary
minimality of the orders 8 and 4 at minimal norm also follows
from the finite enumeration.

## 3. Classical descent and exact nebentype

Let σ=ρ⊗η^{-1}. The verified ratio and v155 imply σ^c≅σ.
The previous v154 modularity proof gives some classical weight-two
representation whose restriction to G_K differs from σ by a finite
character. Write σ = r_{f_0}|_{G_K}⊗ξ with ξ finite. Comparing
its conjugate and using the extension r_{f_0}, we obtain a finite
self-twist of r_{f_0}|_{G_K} by ξ^c/ξ. But an intertwiner for
this self-twist commutes linearly with the restriction to the
finite-index kernel of ξ^c/ξ, and strong absolute irreducibility
forces the intertwiner to be scalar. Thus ξ^c=ξ.
A c-invariant finite G_K-character extends to G_Q (for an index-two
normal subgroup, choose a square root for the value of the outside
generator squared; the two extensions differ by χ_K). The extension
is finite and twisting the known classical representation yields
an odd weight-two representation extending σ. This avoids
assuming oddness of an arbitrary extension. Thus we have a
classical newform f whose restriction is exactly σ, up to the
usual χ_K-twist ambiguity.

The determinant on G_K is the cyclotomic character times η^{-2}.
Its Dirichlet nebentype is identified without searching a modular
form space:

* D109: let ψ109 be the quartic Dirichlet character with
  ψ109(6)=i, where 6 is a primitive root mod 109. The exact
  norm characters on the ray generators give
  η²=ψ109^{-1}∘Norm. The conductor of η² is P109.
  Since ψ109(-1)=-1, the even Dirichlet extension of η^{-2}
  is ε=ψ109·χ_{-436}; the other extension is odd and cannot
  be the nebentype of a weight-two form.
* D989: η² is unramified on K and equals χ_{-43}∘Norm,
  equivalently χ_92∘Norm. The even Dirichlet extension of
  η^{-2} is therefore ε=χ_92, since χ_{-43} is odd and
  χ_K=χ_{-3956} is odd.

These equalities are global because norm-composed characters are
defined on the chosen ray group and their coordinates agree on
every generator (the comparison printed in the exact log).
For the modulus-109 and modulus-43 Dirichlet characters it
suffices that a ray principal element is 1 modulo the ramified
prime, which implies its norm is 1 modulo the underlying
rational prime. The alternative character χ_92 differs from
χ_{-43} by the quadratic character of K, whose norm pullback
is trivial.

## 4. Exact classical coefficient fields

We use the actual good-prime Tate traces, not merely a finite
statistical match. At split p good for ρ and η, the classical
coefficient is a_p(f)=a_v(ρ)/η(v). At inert good p,

    a_p(f)² = a_{p²}(ρ)/η(v) + 2p ε(p),

by taking the trace of the square of the Frobenius matrix
with determinant p ε(p). The extension ambiguity affects
only the sign at inert p.

All traces of σ on G_K lie in L0=Q(ζ8) for D109 and L0=Q(i)
for D989: this is true at good Frobenius places by rationality
of the QM traces and the character values, and suffices by
Chebotarev/Brauer–Nesbitt for comparing coefficient conjugates.
In each case L0 belongs to the classical coefficient field.
Indeed at split11 for D109 the Tate trace is 1 and η(v)=ζ8;
at split37 for D989 the Tate trace is -7 and η(v)=i. A
coefficient-field automorphism fixing L0 therefore fixes the
restriction to G_K. By strong irreducibility, its extension
to G_Q can differ only by a character of Gal(K/Q), so the
classical coefficient field has degree at most two over L0.

An exact inert reduction distinguishes this quadratic degree.
The script inert_traces.py counts points on the explicit
v154 sextics over F_{p²} by directly enumerating finite-field
squares (not a floating or numerical L-function calculation).
It uses the arithmetic ray character table and the proven
nebentype. For D109, inert7 is good: the sextic reduces to
degree five with one point at infinity, and the exact count
is #C(F49)=50. Thus a_49(ρ)=0, η(v)=1, ε(7)=-1, giving
a_7(f)²=-14. For D989, inert17 is good, #C(F289)=330, so
a_289(ρ)=-20, η(v)=-1, ε(17)=-1, giving a_17(f)²=-14.
This rational number is nonsquare in the respective L0:
Q(ζ8) has quadratic subfields Q(i), Q(sqrt(2)), Q(sqrt(-2)),
none Q(sqrt(-14)); and the same assertion is obvious for Q(i).

Hence the exact coefficient fields are

    D109: Q(i,sqrt(2),sqrt(7)), degree 8;
    D989: Q(i,sqrt(14)), degree 4.

This uses the actual automorphy proof of v154, not a purported
identification from the few inert traces. It determines neither
the sign at inert primes nor the precise classical level.

## 5. Odd parts of the conductors

This section uses the independent exact local cluster certificate
in v155. At the odd bad-model primes, the cluster data have only
odd proper clusters and the splitting field has tame ramification
degree at most two. After at most a further tame quadratic
extension all principal cluster valuations ν are even, so the
odd-characteristic cluster criterion gives good Jacobian reduction
and wild Swan conductor zero. At determinant-one rank-two inertia
the invariants of a nontrivial finite tame image have dimension
zero: if one eigenline were fixed, determinant one would force
both eigenvalues 1, and finite-order semisimplicity makes the
matrix trivial. Thus every such bad place has rank-two conductor
exponent two.

Specifically D109 has tame exponent two at the inert3 and at
just the split5 place where sqrt(-109)≡-1; at the other 5 place
its Jacobian has good stable reduction. The bad 5 place has
unramified root field and all principal ν odd, so a uniformizer
quadratic twist changes the ν to even and gives good reduction;
its inertia on ρ is the nontrivial central quadratic character.
D989 has tame exponent two at both 3 and both 5 places; at
the 3 places the root field is unramified and all principal ν odd,
so both are central tame quadratic. The 5 root field is ramified,
hence inertia nontrivial on the two-division and not scalar.
The inert7 place has good reduction. These are exact properties
of the displayed models at the indicated places, not just bad
sextic discriminant valuations.

It follows that the rank-two Bianchi odd conductor norms are

    D109: 3^4·5^2 = 2025,
    D989: 3^4·5^4 = 50625.

For the classical descended f, at the D109 bad split5 place the
constructed η has conductor exponent one and η² is unramified
there, so its central quadratic inertia cancels the surface's
bad inertia; at the other 5 place both are unramified. At inert3
the inertia of K and Q coincides and η is unramified, so exponent
two remains. At 109 the surface is good and η is nontrivial
tame on I_K, hence σ has no I_K-invariants; the larger rational
inertia still has none and is tame. No other odd primes can be
bad. Thus

    N109(odd) = 3²·109².

For D989 the twist by η does not remove either 5 inertia
(they are non-scalar and η has only a quadratic possible
inertia there). It leaves the central tame quadratic at both
3 places, which a further *classical Dirichlet twist* by χ_{-3}
removes without changing coefficient field or nebentype. At
43 η is ramified while the surface is good, yielding exponent
two by the same argument as 109. At the other ramified prime
23 both surface and η are unramified on I_K, so rational inertia
acts through the order-two quotient I_Q/I_K. The determinant
ε=χ_92 is nontrivial on this quotient, hence its eigenvalues are
1 and -1 and conductor exponent one. Therefore

    N989(odd) = 3²·5²·23·43²,
    N989^(χ_{-3})(odd) = 5²·23·43².

## 6. A finite bound for the missing dyadic level

The dyadic exponent need not be known exactly to give a finite
classical search. Brumer–Kramer, [The conductor of an abelian
variety](https://www.numdam.org/article/CM_1994__92_2_227_0.pdf),
Compositio Math. 92 (1994), 227–248, Theorem 6.2, p.243, gives

    f(A/F) ≤ 2g + e_F[pd+(p−1)λ_p(d)],
    d = floor(2g/(p−1)),  λ_p(Σ r_i p^i) = Σ i r_i p^i.

At either dyadic completion here, g=2, p=2, e_F=2, d=4,
and λ_2(4)=8, so f(A/F)≤36. Since the ℓ-adic representation
of the full-QM surface is two copies of ρ at a coefficient
prime ℓ≠2 splitting B14, its rank-two conductor is at most 18.
Both surfaces are potentially good at this place: the division
quaternion endomorphisms act on the toric part of semistable
reduction, which, if nonzero, would give a faithful rational
representation of a division quaternion algebra of dimension at
most two, an impossibility. The inertia image of ρ is therefore
finite, and its determinant (the cyclotomic character) is trivial
on this inertia. On every ramification subgroup the invariant
subspace has dimension either zero or two: if there were a fixed
line, semisimplicity of finite representations together with
determinant one would force the whole subgroup to act trivially.
By the nested upper ramification filtration, the conductor of the
rank-two twist σ=ρ⊗η⁻¹ is accordingly bounded by
max(a_F(ρ),2a_F(η))≤max(18,10)=18. This does not require an
exact computation of the actual upper break.

The quadratic local extension F/Q₂ is totally ramified with
discriminant exponent 2 in both cases. For a classical descent
r_f of σ, conductor induction and the decomposition
Ind σ = r_f ⊕ (r_f⊗χ_K) give

    a_Q₂(r_f)+a_Q₂(r_f⊗χ_K) = a_F(σ)+2·2 ≤ 22.

Hence at least one of these two classical descents has dyadic
conductor exponent at most 11. Both have the same nebentype,
whose conductor exponent at 2 is exactly two, so both dyadic
exponents are at least two. Twisting by χ_K leaves the above odd
conductor unchanged: at the ramified odd places 109 or 43 the
restricted inertia on I_K already has no invariants, and at 23
(in the D989 case) twisting by the sign interchanges eigenvalues
1 and −1 of the rational inertia quotient. Elsewhere χ_K is
unramified at odd places. The additional χ_{−3} twist in the
D989 case is unramified at 2. Thus for *one* classical descent
there is an explicit finite list of possible levels:

    D109:  2^a · 106929,   2 ≤ a ≤ 11,
    D989:  2^a · 1063175,  2 ≤ a ≤ 11 (after the χ_{−3} twist).

The coefficient fields determined above are unchanged by these
quadratic Dirichlet twists. This is a finite search bound only,
not an actual dyadic exponent, a practical enumeration claim,
or an identified named classical newform. The character
minimality pertains to the explicit η, not necessarily to the
least possible classical level under arbitrary twists.

## 7. Full classical fingerprints and finite search

The extended ray table evaluates the exactly constructed characters
at all prime ideals over rational odd primes at most 1300 coprime to
the respective big modulus. On every entry it checks the conjugate
ratio with χ. Applying the formulas of section 4 to the independent
400 model-derived good Tate traces in v155, classical_table.py
produces classical_table.csv (one row per original place). The
result contains 389 split-place coefficients, including 194 complete
conjugate pairs for which equality is checked, and eight inert-place
coefficient squares. Two ramified places, 109 for D109 and 43 for
D989, have newform coefficient zero by section 5, not by substitution
into an unramified-prime formula. At the good surface prime over
23 for D989, the restricted trace is −6 and η=1, with residue norm
23. Since rational inertia has the two characters 1 and −1, only
one of the two restricted Frobenius eigenvalues gives the coefficient
of the invariant line. Consequently a_23(f) is one of the roots of
X²+6X+23. The final CSV column includes the optional χ_{−3} twist
for D989 (unchanged inert squares; polynomial X²−6X+23 at 23).
No unresolved inert sign is assigned.

There is a finite in-principle algorithm to finish the classical
identification. Enumerate primitive weight-two newforms at the
finite levels from section 6 with the established nebentype and
coefficient fields, treating all embeddings of the coefficients
as candidates. The classical automorphy proof guarantees at least
one candidate. Compare their split coefficients and inert
coefficients squared (with the same determinant) against the exact
Tate point counts. If the restrictions of two candidate
representations to G_K are not equivalent, Chebotarev density and
Brauer–Nesbitt produce a good prime of K where their traces differ.
Every such prime gives one of precisely these split-coefficient or
inert-square tests. Thus enumerating increasingly many good places
and eliminating contradictions eventually leaves exactly the
correct restriction class, although there is no claim that the
present finite fingerprint already does so. Strong absolute
irreducibility on G_K implies that two extensions of that
restriction to G_Q differ only by χ_K: after making the restrictions
equal, their conjugating matrices at an outside coset representative
differ by a scalar (Schur's lemma), and its square is 1. This is the
only ambiguity. Within the finite classical list this equivalence
can be tested exactly by comparing primitive Dirichlet twists and
Fourier expansions to the classical Sturm bound at a common level
(for both weight and character), using finite-dimensional modular
form arithmetic. This last Sturm comparison concerns classical
forms already in the list, not an assertion that a fixed Sturm
bound on surface traces establishes automorphy. The model-derived
trace enumeration thereafter has a termination guarantee up to
the two descents, but the large level bounds make it impractical
without further reductions; we have not executed it.

## Reproduction and scope

The independent ray computation with exact generator matrices,
congruence solution enumeration and conductor minimization is
minimize.gp/log. The inert point-count and classical field
calculation is inert_traces.py/log. Run replay.sh; it needs
Python 3+SymPy and PARI/GP 2.17.2. Optionally supply the path to
the previously generated v155 hecke_table.csv to replay all 400 rows
as well (no copy of that earlier table needed). The latter script reads
the locally generated ray table from minimize.log. The source
coefficients of the two sextics are included in the counting
script (our own v154 models). No third-party bulk Hecke data
are needed here. The v154 full QM/modularity certificate and
v155 conjugate twist/local reduction certificates are separate
prerequisites.

These are explicit classical descent invariants of two actual
QM surfaces. The ray method is finite and completely exact in
these cases; the arithmetic of quadratic twists, local
conductor and finite class characters is classical. No assertion
of worldwide priority is made.
