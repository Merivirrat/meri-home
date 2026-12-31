# Sharp finite-level local occurrence threshold for forbidden inert traces

This strengthens v262's trace-only sharpness to a full integral mod-2^n assertion for its *unramified forbidden* cases. It is a consequence of Waterhouse's theorem and the elementary cyclic-matrix criterion, not a new finite-field classification.

Let F/Q_p be unramified quadratic, p odd. Let R:G_F→GL₂(Z₂) be unramified, with cyclotomic determinant and Frobenius S having polynomial X²-aX+p². Suppose a is a forbidden elliptic trace: a=0 and p≡1 mod4, or a=±p and p≡1 mod3. For all n≥1,

- when a=0, R modulo 2^n is a local elliptic representation iff 2^n≤2p;
- when a=±p, R modulo 2^n is a local elliptic representation iff 2^n≤3p.

For the 'only if' directions, the proof of v262 applies. At and beyond the respective threshold n≥2, potentially good inertia trivial modulo 2^n must be trivial integrally, so an elliptic realization has good reduction, whereas potentially multiplicative trace ±(p²+1) is incompatible with the target trace class. The Hasse interval then contains no allowed trace congruent to a.

For the converse it matters that S is cyclic modulo 2. If a is odd, the residual characteristic polynomial is X²+X+1 and the reduction is automatically cyclic. If a=0, Cayley–Hamilton gives S²=−p²I. Were S=I modulo 2, its square would be I modulo 4, contradicting −p²≡−1 modulo 4. Thus its mod-2 reduction is the nontrivial unipotent with characteristic polynomial (X+1)², also cyclic. In both cases choose a vector v mod2 with v,Sv a basis and lift it to Z₂; Nakayama implies that the lifts give an integral basis. Hence S has the unique companion form for its trace and determinant on this lattice. This is independent of the isomorphism class of the initial stable lattice.

If 2^n≤2p for a=0, choose a'=2^n. If 2^n≤3p for a=p, choose a'=p−2^n (and negate when a=−p). Then |a'|≤2p, a'≡a mod 2^n, and p does not divide a' (p odd). Waterhouse guarantees an ordinary elliptic curve over F_{p²} with trace a'. Its rational Frobenius is semisimple, and the Z₂ companion matrix for X²−a'X+p² defines a stable lattice in that rational representation (take a cyclic vector and its Frobenius image). By the finite stable subgroup / isogeny / good lift construction of v262 this lattice is realized by an actual elliptic curve over F with good reduction. The two companion matrices are identical modulo 2^n, so the full unramified local representations agree at that level. This supplies the missing sufficiency, not just a coincidental equality of traces.

For the 16 p=5, a=0 flagged catalogue entries of v262, **the local occurrence threshold is exactly mod8 versus mod16**. At that one bad-for-elliptic *good automorphic* place, every integral unramified representation with this Frobenius polynomial is locally elliptic modulo2,4,8 (ordinary comparison trace 2,4,8 respectively), and none is elliptic modulo16. This result does not establish global mod-8 realization for those forms. In contrast, v263 shows that potential-good *ramified* types may already obstruct mod8 even when a trace alone would be allowable.

The short `threshold.py` script checks the finite trace conditions, cyclic reduction possibilities, and equality of companion reductions for p≤199 and n≤12. The statement for all primes and n follows from the proof above. No new Bianchi forms are claimed.
