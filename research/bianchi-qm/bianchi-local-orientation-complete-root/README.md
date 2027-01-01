# Complete two-way orientation verdict for the 332 pinned models

The scope is exactly the 232 D31 and 100 D59 **already realized** genuine rational weight-two Bianchi forms from the earlier pinned catalogue (the ordered source equations are in `bianchi-dyadic-A4-screen/scope-models.gp`). This is not a universal generalized Eichler–Shimura theorem, nor a classification of all points on the full-level modular curves.

For each model E/K, at full mod 7^4=2401 there is an anti-oriented K-elliptic curve if and only if the model is one of the 24 rows listed in `bianchi-local-orientation-isogeny/data.gp`. Indeed:

* 308 labels (212 D31, 96 D59) have explicit local impossibility witnesses, hence no global anti point at this or any deeper level. Certified cumulative exclusion counts at levels 7,49,343,2401 are 206,266,300,308. These counts need not be optimal at the smaller levels.
* Each of the remaining 24 labels (20 D31, 4 D59) has a K-rational cyclic isogeny of degree 3 or 5, both nonsquares modulo 7, providing an anti point at **every** level 7^n. This does not classify other anti points. The direct orientation always has E itself.

The scalar-depth refinement to the preceding ordinary criterion is as follows. Let F be a finite extension of Q_l, p>=5 distinct from l, E/F good ordinary, M its integral p-adic Frobenius, q residue cardinality, t trace, D=t²−4q. Suppose M≡aI (mod p^k), 0<=k<=n. A mod p^n representation conjugacy to E' lets us lift a conjugation over Z_p and write M'=M+p^nY; here Frobenius determinants are exactly q even if the candidate E' has bad reduction. If k>=1, a is a unit because M invertible. Equality of determinants gives

    0 = tr(adj(M)Y)+p^n det Y ≡ a tr Y (mod p^k).

Thus the traces agree modulo p^(n+k), also trivially for k=0. Replace the v437 depth conditions by n+k>v_p(D) and p^(n+k)>2 sqrt(q)+|t|. This excludes potentially multiplicative candidates (discriminant valuation parity), and good candidates have exact equal integer trace. If C is a lift of the given level isomorphism, X=2M−tI is divisible by p^k; the previous exact interpolant C0=(C+D^(-1)X'CX)/2 differs from C by a matrix in p^(n+k−v_p(D))M₂(Z_p). The Tate-Hom and isogeny degree proof from v437 therefore applies unchanged. The sharper Hasse inequality is sufficient (not necessary). A simultaneous quadratic twist preserves the mod-p^n alternating pairing up to its canonical identification, so the criterion also applies to a local good quadratic twist, with no need to find a globally good twist.

This refinement builds on the prior local first-level criteria of Freitas–Mocanu, *Local points on twists of X(p) with applications*, arXiv:2509.04294, and Tate's finite-field Hom theorem; no absolute priority assertion is made. The complete finite-scope certificate is the new result of this run.

Independent verification: `check.gp` starts from the pinned equations and selected witness tables, verifies all 110 witnesses not already covered by the original 198 first-level certificates, including 8 actual quadratic good twists and 4 scalar refinements. The trace is computed from exact finite-field point counts, not from the search's ellap. Scalar is verified independently using x^(q^3)=x in the 7-division polynomial quotient for a repeated mod-7 eigenvalue, since all scalar actions on nonzero x-coordinates have order dividing 3 and a nontrivial unipotent has order 7. For each of 24 remaining labels, an independent factorization of the 3/5-division polynomial produces a Galois-stable cyclic kernel (for degree 5, direct x(2P) stability); Vélu gives a nonsingular quotient. An independent fresh replay of the explicit maps in the companion isogeny directory gave byte-identical data, with the rational equation identities, degree, and origin conditions checked. The root script assumes the v435/v436 first-level proofs for rows whose witness is inherited without a local tuple; those were separately verified in the earlier releases.

Reproduce from the research directory with PARI/GP:
    gp -q -f -s 500M bianchi-local-orientation-complete-root/check.gp
