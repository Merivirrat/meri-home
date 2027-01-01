# Source-specific finite quaternion-discriminant list from one ordinary Hecke trace

Let K be any imaginary quadratic number field, and let a rational
weight-two source compatible system have integer trace t_v and
cyclotomic determinant at good places. We seek to bound possible
**full K-defined division quaternionic** surface realizations A/K
with the source rank-two Frobenius polynomials squared on V(A).
No such realization is assumed to exist; the result is a finite
necessary candidate list, and can exclude the entire QM alternative.
The method specializes the classical canonical-isogeny-character
constraints of Jordan and Arai to fixed source traces. Primary source:
K. Arai, arXiv:1411.1162, §3, §6 Proposition 6.1, equations (6.1)–(6.3)
and Lemma 6.5, <https://arxiv.org/abs/1411.1162>, referring to
B. W. Jordan, *Points on Shimura curves rational over number fields*,
J. Reine Angew. Math. **371** (1986), 92–114, §4–5. The source-specific
argument replaces the uniform-over-all-points exceptional-set problem
by fixed integer traces. It needs neither ERH nor the hypothesis that
the base class number is >1. We make no priority claim for the
canonical-character constraints themselves.

## 1. Input and finite list

Choose ONE good split rational prime q of K, a place v|q, and let t=t_v
be its integer source trace. Assume

    t²<4q, gcd(t,q)=1, L_v=Q(√(t²−4q)) ≠ K.

Choose any positive h and β∈O_K with principal ideal (β)=v^h.
Such h exists by finiteness of the class group. It need not be minimal
or the exact class exponent; an exact ideal-equality check certifies
the witness even if class number information is provisional. Then
Norm(β)=q^h. Let T_j=T_j(t,q) be the exact integer Frobenius power
trace recurrence

    T_0=2, T_1=t, T_(j+1)=t T_j − q T_(j−1).

Set T=T_(12h) and define three explicit integers

    A1 = T − Tr_K/Q(β^12),
    A2 = T − q^(4h) Tr_K/Q(β^4),
    A3 = T − 2 q^(6h).

They are **all nonzero** under the input conditions. Every rational prime
p ramified in a full K-defined quaternionic algebra D of a matching
surface is then in the finite list

    {p≤7} ∪ {p|disc(K)} ∪ {p prime, inert in K, p|A1 A2 A3}.       (∗)

Each of the three products may be sharpened by gcd across a finite
set of good split source places, carrying their own h,β. The possible
canonical-character exponent type at p is global, so one must take
the union of prime divisors of the three separate gcds, not just use
a prime-by-prime independent choice of the type. Furthermore the
types A2 and A3 have congruence restrictions modulo3 and4 respectively
from Arai Prop.6.1. We can conservatively retain them if not explicitly
using those restrictions.

Additional inexpensive filters: p cannot split K; D has an even
number of finite ramification primes (indefinite quaternion algebra);
at each ordinary good source trace field L_w, p must not split L_w
(see §5). If fewer than two candidate primes survive, **no such
full division-QM surface can realize this source**. This by itself
does not prove an elliptic curve exists; it only eliminates the QM
alternative.

## 2. Full defined endomorphisms and maximal orders

If End_K⁰(A) contains an indefinite rational division quaternion D,
then its action on the two-dimensional K-Lie algebra of A is faithful:
a nonzero element of the division algebra is a quasi-isogeny and has
invertible differential in characteristic zero. Extending scalars
gives a nonzero algebra map D⊗K→M₂(K), hence an isomorphism (central
simple and both dimension4 over K). Thus p∈Ram(D) never splits K.
Any ramified p not dividing disc(K) is inert.

We may assume a maximal order O⊂D acts over K after a K-isogeny.
Indeed choose O containing the original order O0; for each l where
the order is not already maximal, enlarge the Tate lattice to
O_l T_l(A). It is a finite-index larger G_K-stable lattice, because
all D endomorphisms are defined over K. The finitely many quotients
by T_l(A) define actual K-rational finite torsion subgroup schemes;
quotient A by their product and identify rational Tate spaces by the
isogeny. On the resulting A', all O elements preserve every integral
Tate lattice. An element b∈End_K⁰(A') preserving all lattices is an
actual K-endomorphism: choose an integer m with mb integral, then mb
kills A'[m] since on each l-primary torsion for l|m it acts by a
multiple of l^v_l(m) on the integral lattice. Hence mb factors through
multiplication-by-m over K, proving b integral as a morphism. Thus
O acts, and the K-isogeny did not change any compatible trace or
characteristic-zero good place. This justifies applying the canonical
character theory with maximal order, without assuming the input
surface's initial endomorphism order was maximal.

## 3. Local canonical character and the three source congruences

Let p>7 be a ramification prime of D inert in K. On the unique
nontrivial proper O-submodule of A[p], which has order p², the G_K
action gives a character ρ:G_K→F_(p²)*, determined up to p-th power
(Arai §3, Jordan). The reduced degree-two characteristic polynomial
at a good v≠p is congruent to

    (X−ρ(Frob_v))(X−ρ(Frob_v)^p) mod p.

Indeed it is the reduced characteristic polynomial of the representation
into D_p*, and the canonical reduction character describes its residue
field eigenvalues (Arai §3 equation (3.1)). Its reduced characteristic
zero roots are the source Frobenius roots, since the full rank-four
polynomial is their square. Thus for m≥1 the trace modulo p of
ρ(Frob_v)^m + ρ(Frob_v)^(pm) is T_m(t_v,Nv).

Jordan's local power character theorem (as stated in Arai Prop.6.1,
derived there from Jordan Cor.4.13 and Remarks4.10,4.14) gives
ρ^12 unramified outside p, and at the unique inert p-place, with
local reciprocity in Arai's convention,

    ρ^12(u)=u^(−b) mod p  on O_(K,p)*,
    b∈{12, 12p, 4(p+2), 4(2p+1), 6(p+1)}.

These are local assertions for a maximal-order QM surface over the
unramified quadratic completion K_p; the base class-number hypothesis
in Arai's *uniform bound on all rational points* is not part of this
local classification. Hence they apply to class-number-one K as well.
Because q splits K, q≠p. The principal ideal (β)=v^h is prime to p.
Global reciprocity and ρ^12 unramified elsewhere give the identity
(Arai (6.1))

    ρ(Frob_v)^(12h) = β^b mod p.

The trace of this element in F_(p²)/F_p, using β^p≡barβ mod p,
is respectively

    Tr(β^12),                    for b=12 or12p;
    q^(4h) Tr(β^4),              for b=4(p+2) or4(2p+1);
    2q^(6h),                     for b=6(p+1).

For the second identity, β^(4p+8)=barβ^4 β^8, and
β^4 barβ^4=q^(4h); for the third, β^(p+1)=q^h. The trace is unaffected
by replacing the canonical residue character by its conjugate. Thus
p divides one of A1,A2,A3. This derives all three conditions directly,
without any GRH-dependent bound on exceptional p. For the exceptional
third case the same conclusion also follows from Arai Lemma6.5(1):
ρ^12χ^(−6) is unramified everywhere, becomes trivial after raising to
a class-group exponent, and then the power trace is 2(Nv)^(6h).
Since our argument uses principal β, no class exponent is necessary.

Only the listed local character theorem and the reduced trace relation
are invoked, not the global Theorem1.1 of Arai which requires class
number >1, nor its set Nprime or effective least-prime/ERH estimates.
The source good place is known from the compatible system (unramified
away from the supplied conductor); a hypothetical matching abelian
surface has good reduction there by the compatible representation and
Néron–Ogg–Shafarevich. The exact trace comparison therefore applies.

## 4. Why the differences cannot vanish, even when v is principal

Let π,barπ be the complex conjugate roots of X²−tX+q. They generate
L_v and have product q. Since v is split and (β)=v^h, no positive power
β^j lies in Q: its principal ideal is v^(jh), whereas the ideal of a
rational number in K has equal exponents at v and its conjugate.
Thus Q(β^j)=K. If A1=0, the pairs (π^12h,barπ^12h) and
(β^12,barβ^12) have the same sum and product q^12h, hence the same
unordered roots. Consequently K=Q(β^12)⊂Q(π)=L_v, a contradiction.
If A2=0 the pairs (π^12h/q^4h,barπ^12h/q^4h) and
(β^4,barβ^4) have the same sum and product q^4h, yielding the identical
contradiction. If A3=0 then both π^12h and barπ^12h equal q^6h.
But gcd(t,q)=1 implies the two roots have q-adic valuations 0 and1,
whereas q^6h is neither valuation0 nor12h. Contradiction. This is why
the source field condition L_v≠K, rather than the *nonprincipal*
condition on v used for a uniform bound, works in every imaginary
quadratic field including class number one. It yields a nonzero
integer product and the finite candidate list (∗).

## 5. Further source split-prime exclusion and existence of usable input

For any ordinary good place w, the hypothetical QM surface reduces to
a surface isogenous over its residue field to an elliptic curve of
trace t_w squared, by ordinary elliptic existence and Tate's isogeny
theorem. The full D embeds via specialization into M₂(L_w), whose
center is its imaginary quadratic ordinary Frobenius field. Extending
scalars gives D⊗L_w ≅ M₂(L_w), so no rational prime ramified in D can
split L_w. Check each finite candidate p from (∗) by exact p-adic square
conditions on the integer discriminants t_w²−4Nw. This can only shrink
the list. If a source split local Schur algebra is already certified,
that also excludes the corresponding p.

For a strongly absolutely irreducible rational rank-two compatible
system with projective Zariski closure PGL₂ at a coefficient place r,
the ordinary input condition is not an unreasonable extra hypothesis.
Choose a rational coefficient prime r split in K for which the stated
monodromy is known. The rational trace Schur algebra at r is a degree-two
central simple Q_r algebra, split or division. The projective compact
image has nonzero Lie algebra, invariant under its Zariski-dense
adjoint action; simplicity of the rank-one adjoint Lie algebra forces
openness in the projective local group. This is the standard
p-adic analytic group argument (finite Lie dimension and infinite
image). In either inner form there are regular elements close to
identity with nonsplit quadratic characteristic field over Q_r and
nonzero trace: in the split form use a small multiple of a traceless
matrix with nonsquare square; in the division form a noncentral
quaternion has nonsplit reduced quadratic polynomial. These conditions
are open. Chebotarev then gives positive-density good Frobenius
classes with this property; degree-one primes have density one among
prime ideals of K, and Hasse at a large degree-one rational prime
means a nonzero integer trace has gcd(t,q)=1. Its imaginary quadratic
Frobenius field cannot equal K because r splits K but is nonsplit in
the Frobenius field. Thus the search for a single usable trace
terminates under these explicit monodromy hypotheses. Alternatively,
no monodromy theorem is needed when the actual finite Hecke record
already contains such a trace; one directly checks the input condition.

Conversely at a coefficient prime r whose rational Schur algebra is
split, openness in the split projective group and Chebotarev supply
an ordinary good trace discriminant that is a nonzero square in Q_r.
A division Schur algebra cannot contain an element with a split
separable reduced polynomial, since it would have zero divisors.
This gives an exact positive split-witness criterion, not a finite
negative witness by blindly scanning traces.

The finite list above circumvents that negative-witness issue for the
full QM inverse: only the explicitly computed finite candidate primes
need consideration. We do not claim all surviving D occur, nor the
universal generalized Eichler–Shimura conjecture. The point of the
source-specific list is to limit or eliminate the QM branch before
constructing a Shimura-moduli parameter.
