# Local occurrence on every connected full-level orientation component

This strengthens bianchi-local-semistable-occurrence under exactly its semistable local compatibility hypotheses. Fix a rational coefficient prime ell congruent to 1 modulo 4 and a G_K-stable lattice T of the prescribed two-dimensional system. Choose any perfect alternating G_K-equivariant pairing
     
    T × T → Z_ell(1).

Such a choice is an integral orientation of the one-dimensional cyclotomic determinant. The following assertion is stronger than merely obtaining points on an unoriented union of twists.

**Theorem.** At every place v of K the prescribed paired lattice is exactly symplectically isomorphic to T_ell(E_v) for some elliptic curve E_v/K_v. At each good finite place, E_v can be chosen with good reduction. In particular, for each n≥1, the connected (oriented) full-level modular-curve twist prescribed by T/ell^nT and that pairing has an adelic point in its noncuspidal locus, integral at almost all places. This holds for either orientation squareclass, and indeed for any integral pairing normalization, at every depth simultaneously locally.

We prove the orientation adjustment separately from the already established linear occurrence theorem. Thus we need not re-prove the crystalline/BT, Honda–Tate/Serre–Tate or Tate uniformization input. The new ingredient is elementary prime-to-ell isogeny adjustment. The conclusion does not assert a global rational point or a Hasse principle.

## 1. The good-reduction adjustment

Let L=K_v have residue characteristic p, residue k=F_q, and let E/L be a good-reduction linear witness from the previous theorem, identifying T_ell(E) and T as G_L-representations. Write E_0/k for its good special fiber. We show there is an L-isogeny E→E' of degree a rational prime r prime to p ell such that r modulo ell is a nonsquare.

The special fiber's Frobenius pi has integral characteristic polynomial X²−aX+q. If pi is scalar, it is an integer in End^0(E_0) (indeed pi=±sqrt(q) by its polynomial); since End(E_0) is torsion-free this is an equality of actual endomorphisms. Therefore it fixes every projective r-torsion line for every r≠p.

If pi is non-scalar, its polynomial has distinct roots in characteristic zero, since elliptic finite-field Frobenius is semisimple. The root field

    F=Q(pi)=Q(sqrt(a²−4q))

is imaginary quadratic by the Weil bound (strict in this non-scalar case). It cannot equal the **real** quadratic field Q(sqrt(ell)), since ell≡1 mod4. The compositum of these two distinct quadratic fields has Galois group C2×C2. By Chebotarev there exist infinitely many rational primes r splitting in F and inert in Q(sqrt(ell)). Exclude p,ell and the finite set dividing the discriminant of the polynomial. At such r the polynomial is split with distinct roots in F_r, so Frobenius on E_0[r] fixes a line. The quadratic reciprocity character for Q(sqrt(ell)) is the Legendre symbol (r/ell); our choice is a nonsquare modulo ell.

In the scalar case choose any r≠p,ell with (r/ell)=−1 instead, which exists by Dirichlet. In both cases an F_q-defined cyclic subgroup scheme of E_0[r] of order r is now available. Since r≠p, the finite étale r-torsion of the good model extends over O_L. The equivalence of finite étale covers over a Henselian local ring and its residue field lifts this subgroup uniquely to an O_L-defined finite étale subgroup of the good model. Quotienting by it gives a degree-r L-isogeny E→E' with good reduction; equivalently, good reduction follows from the quotient abelian scheme or NOS. This argument works also at p=ell, and does not impose any crystalline orientation assumption on the original lattice.

The degree is an ell-adic unit, so the isogeny induces an integral G_L-isomorphism f:T_ell(E)→T_ell(E'). Its multiplier on the canonical Weil pairings is r:
     
    e_(E')(f u,f v)=r e_E(u,v).

This is the standard dual-isogeny relation. Thus the good-reduction linear witness may be replaced by another witness multiplying the induced pairing on T by a nonsquare unit. Every good place supplies both squareclasses.

## 2. The Tate adjustment

At a Steinberg place use the exact split or unramified quadratic-twisted Tate witness from the previous theorem. Write it, before twisting, as E(q_E). For any rational prime r≠ell (one may also choose r≠p), the map

    E(q_E) → E(q_E^r),     z mod q_E^Z ↦ z^r mod q_E^(rZ)

is an L-defined isogeny of degree r: its kernel is the rth roots of unity as a group scheme. Choose (r/ell)=−1; this flips the multiplier squareclass on the integral ell-Tate module, as above. The common quadratic twist preserves the isogeny and the same multiplier. The resulting reduction is still the relevant multiplicative type.

At a complex place the representation is trivial; the basis of any elliptic Tate module can be chosen with any pairing normalization directly.

## 3. From multiplier classes to exact prescribed pairings and adelic points

For any given linear local integral isomorphism, its induced pairing on the free rank-two T differs from the chosen pairing by a unit multiplier m in Z_ell^*. Sections 1 and 2 show that both possible squareclasses of m occur. Since ell is odd, every square unit modulo ell is already a square in Z_ell^* by Hensel's lemma. First choose the witness with m a square, and then pre-compose with multiplication by a unit s satisfying s²=m^(-1). The resulting G_L-linear isomorphism is an exact symplectic isomorphism at the full integral level. The same argument realizes any given pairing (including the other orientation).

For each n, the finite étale paired module T/ell^nT with pairing in mu_(ell^n) defines the standard full-level modular twist; the usual full symplectic level moduli with fixed Weil pairing is geometrically connected. One can formulate its descent directly as the moduli of elliptic curves equipped with a Galois-equivariant symplectic isomorphism from this prescribed paired torsion module. This formulation incorporates the cyclotomic action on the roots of unity in the descent. Since ell≥5, full level is fine on the smooth elliptic locus. Restricting the local exact symplectic witnesses gives noncuspidal local points on this single connected twist, not on a disjoint union.

At every good v not over ell, both the witness and its prime-to-ell torsion identification extend over O_v: the witness has a good abelian model, and both the target torsion module and its matching elliptic torsion are unramified, hence finite étale there. Thus the local points are integral at all but finitely many v, in the usual spread-out model of the modular twist outside ell and the prescribed support. They define an adelic point, for every n.

## 4. Boundaries and consequences

The real-quadratic auxiliary character is used only to ensure independence from the imaginary Frobenius quadratic field at every good place simultaneously. For ell≡3 mod4, this proof still works at each individual place whose non-scalar Frobenius quadratic field is not Q(sqrt(-ell)), and at all scalar and Tate places. In the exceptional coincidence it does not by itself give both orientations: all primes split in that Frobenius field are now squares modulo ell. No universal statement for this latter case is claimed.

For any fixed semistable target of the preceding local theorem we may choose one coefficient ell≡1 mod4. Even if the prescribed target has no global elliptic realization, the oriented level-ell^n curves are everywhere locally soluble at **all** levels. The earlier bounded-degree tower criterion would make global congruence points of bounded field degree at arbitrarily deep levels sufficient for actual occurrence. Thus, in this scope, the missing step is a global arithmetic existence statement on connected, locally soluble curves of growing level; a lack of a local symplectic orientation is not the obstacle. This uses no unreviewed theorem, no Hasse principle and no generalized Eichler–Shimura conclusion by itself.
