# Complete 7-congruent elliptic-curve classification, one rational control

Combining the v430 direct and v431 opposite-pairing rational-point
certificates for the control E: y²=x³−x+1 (Cremona 92b1), both
genus-three Klein twists have exactly two rational points.
This is unconditional, using the rank-two proofs in v429 and
the exact MW/Chabauty local arithmetic in the companion folders.

The four points are noncuspidal (their exact j-invariants are finite)
and have pairwise distinct j-invariants, computed by the modular
covariants and checked in v429. The corresponding curves, in
Weierstrass coefficient notation [a1,a2,a3,a4,a6], are:

| Orientation | Model | Conductor |
|---|---|---|
| direct | [0,0,0,-1,1] | 92 |
| direct | [0,1,0,-7709,-295233] | 13524 |
| opposite | [0,1,0,-1888229,994814775] | 4692 |
| opposite | [0,0,0,-5444825294699072604486991,-5762230698120181942688679676469651930] | 686519210084 |

Every elliptic curve over Q with a G_Q-equivariant isomorphism of
its full mod-7 representation to that of E is represented by
one of these four points: the multiplier on the Weil pairing
has square or nonsquare class. By composing with a scalar
automorphism of E[7], that multiplier can be normalized to
1 or -1, respectively (-1 is nonsquare modulo 7). These are
exactly the moduli problems X_E(7) and X_E^-(7) described in
Poonen--Schaefer--Stoll, §§4 and 7. The exact source identification
and j-maps were established in v424/v427/v429. The residual
representation is full projectively, so its centralizer
in GL2(F7) consists of scalars; in particular each of these
noncuspidal rational points gives the indicated Q-isomorphism
class in the corresponding oriented moduli problem. This is
not merely a statement about j-invariants or a finite conductor
search. Curve and twist verification is recorded in v429,
including an exact projective division-field comparison for
the high-conductor example. We do not assert global novelty
for the latter or for the complete classification.

See Poonen--Schaefer--Stoll (2007) for the established methods
of combining true/fake 2-descent, Chabauty, and Mordell--Weil
sieves on X(7) twists (arXiv:math/0508174, Table 2 covers other
twists). Cremona--Freitas (2022) and the associated congruence
lists provide a comparison for the known lower-conductor
examples. This independent proof is for the particular
92b1 pair of twists, not all rational elliptic curves or any
arbitrary compatible system in the generalized Eichler--Shimura
conjecture. The Gaussian Bianchi control is not yet classified.
