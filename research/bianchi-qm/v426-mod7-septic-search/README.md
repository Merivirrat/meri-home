# Degree-seven search reduction for full projective level-7 Bianchi systems

1 January 2027. This note joins the full-PGL2(F7) source-projective field stage of v424/v425 to the classical mixed-degree number-field method. It supplies exact relative septic sibling fields in both controls, using a small matching resolvent of the unmarked octic. It does **not** claim a novel general degree-change method or that arbitrary twists have rational points.

Prior art: [J.W. Jones and D.P. Roberts, Mixed degree number field computations, 2018, §§2–4](https://arxiv.org/abs/1602.09119), [published version](https://doi.org/10.1007/s11139-018-0024-9), already develop systematic PSL2(7) septic-to-octic searches, with discriminant divisibility including wild primes (see §3.2 and the paragraph preceding it). Their principle motivates this construction. The specific contribution here is an exact P8-only matching-resolvent implementation over the prescribed determinant-sign field and its integration with the Bianchi Hecke-only finite enumeration criterion. The inequalities below are a direct permutation-character proof of the standard mixed-degree bound, not a new-priority claim.

## 1. The sign field and the two smaller search spaces

Let K be a number field; let r be a continuous full projective residual representation G_K→PGL2(F7) with determinant-sign character from the cyclotomic determinant. Put K'=K(sqrt(-7)), so [K':K]=2, and let M be the projective splitting field. Over K' the group is PSL2(F7)≅GL3(F2), of order168. Over K' it has transitive permutation actions of degree7 on Fano points and Fano lines, interchanged by the nontrivial outer automorphism. Both are faithful. It also has the transitive degree8 action on P¹(F7). A degree7 sibling field F7/K' therefore determines M as its Galois closure. The two siblings are distinct up to K'-isomorphism but arithmetically equivalent.

Let F8/K be the octic line field, so F8K'/K' is the degree8 sibling. The permutation characters on elements of orders 1,2,3,4,7 (either order-seven class) are respectively
    chi7=(7,3,1,1,0), chi8=(8,0,2,0,1).
For every element chi8−chi7≤1, and the two degree7 characters agree. For every subgroup H of PSL2(7), averaging these identities shows dim(V8^H)−dim(V7^H)≤1, so codim(V7^H)≤codim(V8^H). The same argument with 2(7−chi7)≥8−chi8 elementwise gives the reverse bound with factor2. Apply these inequalities to all inertia and higher ramification groups with their positive Artin conductor weights. By the conductor–discriminant formula for permutation representations, including wild ramification,
    disc(F7/K') | disc(F8K'/K') | disc(F7/K')².
The two septic discriminants coincide. Moreover disc(F8K'/K') divides the extension to O_K' of disc(F8/K), by the ordinary discriminant base-change bound. Thus relative degree is reduced from8 to7 at the expense of the quadratic sign base-field extension; this does not prove a uniform runtime improvement.

If the target has a specified finite ramification support S and local conductor constraints, run Hermite/targeted searches for septic fields over K' with suitable bounded relative discriminant, unramified outside S'. Retain PSL2(7) Galois closures. The target M occurs in that finite list. Distinct closures over K' have joint image PSL2(7)² by Goursat and simplicity. For a finite list of distinct fields, the subdirect product argument gives independent factors. A good absolutely degree-one prime of K' with target order3 and all incorrect closures identity exists by Chebotarev; its restriction to K is a degree-one split prime. The normalized target trace square mod7 is1, versus4 for those identities. Adaptive Hecke tests separate the Galois closures, despite scalar/unipotent ambiguity in other Frobenii. The two degree-seven sibling representations have identical Frobenius partitions, so there is no need to distinguish siblings for closure recovery.

Once M/K' is identified, the target ensures M is already stable under the nontrivial element of Gal(K'/K) and the induced outer action is nontrivial. Thus M/K is Galois with group PGL2(7). These conditions can also be checked directly. The degree8 stem field is fixed by the normalizer of a Sylow7 group (a Borel of order42), unique up to conjugacy. A finite elementary splitting-field algorithm recovers it; a lower-degree explicit reverse resolvent is a further practical step, not part of this note. This provides an alternate finite source-projective-field stage for v424/v425. We have not yet performed a complete practical Hecke-only septic search for either control.

## 2. Exact matching resolvent, from the unmarked octic

There are 105 perfect matchings of the eight rational projective lines. Enumerating the PSL group in its eight-point action gives orbit sizes 7,7,21,21,21,28. The two size-seven orbits are exchanged by every determinant-nonsquare element of PGL2(7); the two point-permutation characters agree exactly. The certificate independently checks all168 PSL and 336 PGL elements. The size-seven actions are the usual two faithful septic actions: their stabilizers have order24, the two conjugacy classes of S4 in PSL2(7).

For the labeled eight roots beta_i of P8 and a matching m use theta_m=sum_{(i,j) in m} beta_i beta_j. For the two seven-element orbits O+,O− define Q±(X)=prod_{m in O±}(X−theta_m). If the fourteen values are distinct (verified for both controls in good split reduction), these are precisely sibling polynomials over K'. A=Q++Q− and B=q(Q+−Q−), q=sqrt(-7), descend integrally to K, since the outer action swaps the orbits and negates q. Their coefficients satisfy |A_j|,|B_j|≤6(1+4R²)^7 if all |beta_i|≤R at each complex embedding.

Using the v424/425 source-only PGL marking at split primes (no elliptic data), compute A,B modulo each chosen prime. Integer CRT over Q or Gaussian ideal CRT over Q(i) with modulus larger than the coefficient bound gives unique integral lifts. In the Gaussian case the norm of the modulus exceeds four times the square of the coefficient disk bound. Recover
    Q±=(A∓q B/7)/2.
Changing a marking changes the signs of both q and the ordered orbits; an overall sign convention may switch the polynomials, without affecting the unordered pair. Separate held-out primes replay the reconstructed coefficients.

Q control: R=128 gives matching bound65536 and coefficient bound115 bits. Five split rational primes suffice, with 15 held-out primes. Q(i) control: R=256 gives matching bound262144 and coefficient bound129 bits. Seven split prime ideals suffice, with 33 held-out primes. Each relative degree7 polynomial is irreducible. Neither full projective splitting field is constructed. The input is the same supplied unmarked P8 as in v424 or v425.

## 3. Exact discriminant and polynomial data

Over Q(sqrt(-7)): sibling discriminants equal the octic base-change discriminant; their absolute ideal norm is 13469955394887882424576. Reduced degree7 models are conjugates under sqrt(-7)→−sqrt(-7).

For the genuine Q(i) control, K'=Q(i,sqrt(-7))=Q(w), w=i+sqrt(-7), with w⁴+16w²+36=0, i=−(w³+10w)/12 and sqrt(-7)=(w³+22w)/12. Its field discriminant is784. The two sibling relative discriminant norms are
    12580410627151847698843971466589787652096,
while the degree8 base-changed field norm is
    824469790861023490791438514034428323567763456.
The quotient is exactly65536=2^16. The two primes above2 have discriminant exponents12 and12 in either septic, versus20 and20 in the octic; exponents at primes above7 and41 are the same. This is exact wild-ramification savings in the Bianchi control. Both reduced septics have the form X⁷+c₃X³+c₂X²+c₁X+c₀ (see reduced-septics.gp). These sparse models suggest subsequent practical bounded searches but do not assert a generic sparse form.

## Replay

Make v424 and v425 available as working directories bianchi-mod7-axis-quartic and bianchi-mod7-gaussian, with their generated line-data.gp and block-data.gp and v425 quartic-primes.txt. Copy this package as bianchi-mod7-septic. At the common root run

    gp -fq bianchi-mod7-septic/q-split.gp > bianchi-mod7-septic/q-split.txt
    python bianchi-mod7-septic/matching-resolvent.py
    gp -fq -s 800000000 bianchi-mod7-septic/septic-disc.gp

Check for PASS and absence of GP errors. The sibling field/discriminant computation and group-character justification were independently reviewed; the theoretical claim is intentionally limited to explicit integration of classical mixed degrees with this source-field pipeline.
