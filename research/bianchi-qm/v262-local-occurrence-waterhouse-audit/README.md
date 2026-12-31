# v262 — good-place and Steinberg local occurrence tests for rational Bianchi systems

The point of this note is to distinguish **local** elliptic occurrence from the global mod-8 and characteristic-zero occurrence problems. Its good-place argument uses the classical Honda–Tate/Waterhouse classification, not a new classification of finite-field elliptic curves. Neither this note nor the finite dataset establishes generalized Eichler–Shimura.

## 1. Good-place criterion, including the lattice

Let F be a finite extension of Q_p, p odd, with residue field of size q. Let rho:G_F -> GL_2(Z_2) be unramified, with cyclotomic determinant, semisimple Q_2 Frobenius and characteristic polynomial X²-aX+q. Assume a is an integer, |a|≤2 sqrt(q). Then rho is isomorphic over Z_2 to the Tate module of some elliptic curve over F with good reduction iff a occurs as the trace of an elliptic curve over F_q.

Necessity follows from good reduction. For sufficiency, take E_0/F_q in the Waterhouse isogeny class for a. By semisimplicity, its rational Tate module and rho⊗Q_2 are isomorphic, including the scalar case of repeated eigenvalue. Under this identification rho's stable lattice L is commensurable with T_2(E_0). After a scalar rescaling, assume T_2(E_0)⊆L⊆2^{-m}T_2(E_0). The Frobenius-stable subgroup L/T_2(E_0) is a finite subgroup of E_0[2^m] defined over F_q; quotient by it to realize L as the Tate module of the isogenous E_1/F_q. Lift a nonsingular Weierstrass model of E_1 to the ring of integers of F. Prime-to-p étale torsion specializes, giving the claimed integral representation, not just matching trace polynomials.

For an imaginary quadratic field, at an odd inert good prime q=p², [Waterhouse, Theorem 4.1](https://archive.numdam.org/item/10.24033/asens.1183.pdf) says the allowable integers a in [-2p,2p] are exactly

- p does not divide a;
- a=±2p;
- a=±p if p is not 1 mod 3;
- a=0 if p is not 1 mod 4.

At odd residue-degree-one places all integers in the Hasse interval are allowable (including the exceptional p=3 traces). Thus the only excluded odd good-place traces for rational weight-two systems over quadratic fields are a=0 at inert p≡1 mod4, and a=±p at inert p≡1 mod3.

## 2. Explicit finite-level obstruction thresholds

Suppose the target unramified rho modulo 2^n at p odd has forbidden a. A local E whose Tate representation agrees modulo 2^n has either potentially good or potentially multiplicative reduction. In the former case inertia has finite image, which must be trivial when n≥2: the kernel of GL_2(Z_2) -> GL_2(Z/4) is torsion-free. The Néron–Ogg–Shafarevich criterion then implies good reduction. In the latter case E is a quadratic twist of a Tate curve and the local Frobenius trace is ±(q+1), including a potentially ramified quadratic twist (whose sign on a chosen Frobenius lift is ±1). For q=p² odd, these traces are even and 2 modulo 4. This excludes them for forbidden a=0 (n≥2) and odd a=±p (n≥1).

For a=0, if 2^n>2p, the only Hasse-allowable integer with trace congruent to zero is zero itself, which is forbidden. For a=±p, if 2^n>3p, the only Hasse-interval integer congruent to the target is the target. The resulting local exclusions are rigorous at finite level; no period inversion is needed. These thresholds are sharp **at the level of trace residues**, not necessarily full matrices: below the respective bounds ±2^n or ±(p-2^n) lies in the Hasse interval, is ordinary, and shares the trace residue. Full matrix congruence may give earlier obstructions.

## 3. Consequence for the quaternionic branch

Suppose a full K-defined QM abelian surface A (End^0_K A contains an indefinite quaternion division algebra B/Q) has good reduction at such a forbidden odd inert prime, with Frobenius polynomial (X²-aX+p²)². Put M=Q(i) for a=0, and M=Q(sqrt(-3)) for a=±p. In both cases p splits in M and the Weil p²-number pi has slope 1/2 at both p-adic places of M. Honda–Tate gives a **simple** abelian surface over F_{p²}, with endomorphism algebra D central division quaternion over M, ramified at both places above p and nowhere else. Specialization embeds B in End^0_{F_{p²}}(A_bar). Since the center M commutes with B, the resulting map B⊗M -> D is an isomorphism (both central simple algebras have dimension four over M). At either split p-place, this forces B to be ramified at p. Therefore a forbidden trace not only excludes the elliptic branch but specifies an actual prime in the QM discriminant under the full-QM realization hypothesis.

## 4. Steinberg-place lattice occurrence is automatic away from 2

A separate elementary local observation is useful when screening Bianchi conductor exponents one. Suppose rho has a saturated rank-one filtration on its Z_2 lattice with characters eta*chi_2 and eta, eta quadratic (in particular eta may be unramified in the Steinberg/trivial-central-character case), and nonzero monodromy after twisting by eta. Its extension class after the twist belongs to H¹(F,Z_2(1)) = lim F^*/F^{* 2^r}, by Kummer theory; since p is odd this is Z_2 (valuation) times the finite 2-primary part of the residue-unit group. Nonzero monodromy means the valuation coordinate v is nonzero. A unit scaling of one of the rank-one bases changes the extension class by any element of Z_2^*. Choose a unit scaling sending v to the positive integer 2^{v_2(v)}; the other coordinate is still a member of the finite residue-unit subgroup. Choose a Tate parameter q_T in F^* with that positive integral valuation and the prescribed unit class. The Kummer extension of the Tate module of the Tate elliptic curve is now precisely the scaled extension, so its full Z_2 representation, after the eta twist, realizes rho. No assumption that the original 2-adic valuation coordinate was a rational integer is needed. If only a finite truncation is wanted, even a zero valuation class allows a lift to positive valuation by adding a multiple of 2^n in the valuation coordinate. This observation is classical Tate uniformization plus local Kummer theory, not a global construction.

Together these criteria reduce the prospective local obstructions for rational Bianchi representations: unramified places with an allowed trace and semisimple Frobenius do not obstruct any level; (potentially) multiplicative places away from 2 with the indicated local filtration do not obstruct any level. Remaining bad potentially good places and the places above 2 require separate treatment, and local occurrence everywhere does NOT imply a global point on a genus-five modular twist.

## 5. Pinned data audit

The supplied manifest is the 520 nonempty files under newforms/ (519 aggregate files and schema.txt) of JohnCremona/bianchi-data, commit 73d00de01edf963b8ed144f0ac8a9f9460155a96. The scan verifies size and git blob SHA-1 on all files. The schema is [here](https://github.com/JohnCremona/bianchi-data/blob/73d00de01edf963b8ed144f0ac8a9f9460155a96/newforms/schema.txt). A rational form is a row with Hecke field generator polynomial x and integral coefficient list; genuine non-CM is the narrower source-flag condition bc=cm=0. Inert primes are unique at norm p², so ordering among conjugate degree-one primes cannot affect the inert positions. We generate all primes up to a proven sufficient range for the entire stored coefficient list, and discard positions above p dividing the level norm (at an inert prime this is exactly the bad-place condition). The independent prime-order script in PARI agrees for all three positive fields. No raw data rows or full coefficient vectors are distributed; the source manifest and exact indices are enough for replay.


Results of the full replay:

- 233,674 distinct rational weight-two source labels, of which 215,166 have flags bc=cm=0.
- 1,145,225 odd inert good-prime coefficient checks, of which 1,091,488 belong to the bc=cm=0 rows.
- Zero Hasse-bound failures. Exactly 16 Waterhouse-forbidden rows, all a=0 at inert p=5 and all bc=-10, cm=0 (twists of base-change eigenforms with Hecke field Q(sqrt(10))). D43 contributes 8, D228 contributes 4, D408 contributes 4. No forbidden values among the 215,166 genuine non-CM flag rows. The listed 16 are a necessary local exclusion of an elliptic realization and, if a full-QM realization exists, their QM discriminant must be divisible by 5. This does not establish new existence or worldwide priority; it is a complete check of this particular pinned catalogue and its finite published coefficients.

A second integer parser with an independently generated prime sequence (SymPy Kronecker symbol plus a heap for inert norms) rechecked the whole manifest and matched the exact 16 labels and indices. It caught an initially insufficient rational-prime enumeration for eight unusually long coefficient lists; both final scripts assert the entire range is covered, and the final corrected count above includes those rows. Do not infer that an uncomputed good prime never gives an obstruction. No form from outside the pinned catalogue is covered.

Replay with Python 3 and SymPy: `python fullscan.py` fetches the immutable source blobs into cache/ (about 145 MB) or uses already verified local cache files. Then `python audit.py` checks all blob hashes, independent parsing, norm indexing, counts and exact exceptional labels; `gp -fq prime-order.gp` gives PARI verification in the three flagged fields. Files scan-full-fixed.log and audit-fixed.log preserve the output.
