# v139 proposed strengthening — An intrinsic character-reciprocity bound on all local Schur indices

30 December 2026. This note is a proposed extension of v137–v138 from an **assumed QM abelian surface** to the automorphic/Galois system itself. Unlike v31's alternative finite-support argument, the new candidate-prime bound does not use Fontaine–Laffaille or the July 2026 local-global theorem at the coefficient characteristic. It does not assert any geometric realization, nor claim new global priority. The separate geometric supersingularity controls are classical.

## 1. Hypotheses and local character

Let K be imaginary quadratic, and let pi be a rational parallel-weight-two cuspidal Bianchi representation with trivial central character; its compatible Tate-normalized Galois system has rational integer good-prime Frobenius traces a_v, determinant cyclotomic, is semisimple, and satisfies the prime-to-coefficient local-global compatibility theorem of Varma (arXiv:1411.2520, Theorem 1). At every coefficient prime to which we apply the degree-two Schur criterion, assume absolute irreducibility, so the Q_ell-span C_ell of the Galois image is a central simple algebra of dimension four (v15). Assume at one comparison prime the connected projective monodromy is PGL2 for the effective termination statement. These hypotheses should be stated even when they follow from deep known theorems for specific systems.

Suppose C_ell is division, without assuming an abelian surface exists.

(a) The compact image in C_ell^× belongs to its unique maximal-order unit group: the discrete valuation on the division algebra is zero on every compact subgroup. Reduction modulo its radical gives a character theta:G_K→F_(ell²)^×, and the reduction of reduced norm is the finite-field norm, so theta^(ell+1)=chi_ell mod ell. For every good v not above ell the reduction of reduced trace is theta(v)+theta(v)^ell, hence

    a_v ≡ theta(v)+theta(v)^ell, Nv ≡ theta(v)^(ell+1) (mod ell).

(b) At v not above ell, Grothendieck quasi-unipotence on inertia and the absence of nontrivial unipotents in characteristic-zero division algebras imply the inertia image is finite. The Tate-normalized Weil trace of an inertial element is rational: fix any coefficient characteristic different from the residue characteristic, vary its embedding into C, and apply rational good-prime data, semisimplicity/Chebotarev and Varma local-global compatibility. This is the rationality argument already documented in v30 §2, and applies equally to reducible local Weil parameters. No residue-characteristic p-adic theorem is required. The inertial determinant is one, and its eigenvalues are roots of unity with rational sum. Thus their order is 1, 2, 3, 4 or 6. For the division system N=0, and every actual inertia element has order dividing 12. In particular theta^12 is unramified outside ell.

This replaces the geometric canonical-isogeny-character input of v137–v138 by an intrinsic Schur trace-algebra character. In the geometric situation it is the same residual reduced character.

## 2. Principal-idèle relation and candidate-prime bound

Fix a rational prime p ≠ ell where the system is good at every v|p. We use arithmetic Frobenius and the compatible reciprocity convention (inverting all reciprocity maps gives the same identities). Global reciprocity for the principal idèle p and theta^12 gives

    product_{v|p} theta(Frob_v)^(12 e_v) = p^12 in F_(ell²)^×.

Indeed at other finite v not above ell,p the local p is a unit and contributes trivially to theta^12. At v|ell restrict its local character to Q_ell^×; on Z_ell^× a prime-to-ell finite character factors through F_ell^× and takes values in F_ell^× (also for ell=2). The product eta of its values at the scalar p is therefore in F_ell^×. Its norm is eta², and the local cyclotomic character and local reciprocity/N_{K_v/Q_ell} give eta²=p^(±2), using the sum of local degrees 2. Thus eta^12=p^(±12), and the positive sign in the displayed identity comes from the arithmetic Frobenius convention. The complex place is trivial.

For U_n(a,q)=alpha^n+beta^n where alpha+beta=a and alpha beta=q, the residual trace relation and principal relation give exactly the three expressions in v137–v138:

* split p: U_12(a_v,p)-U_12(a_vbar,p) ≡ 0 mod ell;
* inert p: U_12(a_{v},p²)-2p^12 ≡ 0 mod ell;
* ramified p: U_24(a_v,p)-2p^12 ≡ 0 mod ell.

Multiply by p to include the coefficient prime ell=p without applying the argument there. In the ratio form all these expressions come by raising norm-one elements to the twelfth power. Hence for each candidate ell the exponent may be replaced by m=gcd(12,ell+1) as in the independent v137–v138 audit (in the ramified case use 2m). A good nonzero square discriminant a_v²-4Nv in Q_ell also rules out division, since an element of a division algebra cannot have two distinct central eigenvalues.

The radical of the nonzero gcd is therefore a **finite set containing every intrinsic nonsplit C_ell**. No geometric occurrence is assumed; unlike v31 §2, no enumeration of algebraic Hecke characters, Fontaine–Laffaille weights or p-adic local-global at ell is used. Inert-termination proof from v137–v138 depends only on projective PGL2 monodromy and finite restrictions (the graph or product coset argument), and so applies here too. If a nonzero gcd is already exhibited by a finite exact list, no monodromy claim is needed for that finite exclusion.

This is a finite superset, not necessarily equality: for each surviving ell use v31's finite quotient trace recovery / Hilbert symbol algorithm (that step only uses Hecke trace access, unramified-outside-S and absolute irreducibility), or an independent geometric exact witness.

## 3. Consequence for the pinned field-19 catalogue

The v137–v138 independent replay of the pinned JohnCremona/bianchi-data blob 7471bdf4e62a258a012d0d99c18905ea3de1d7f5 yields a nonzero gcd and **empty** final intrinsic candidate list for 3,638 of the 3,640 genuine non-CM rows (bc=0, cm=0). Neither has a hidden singleton candidate. The only nonempty lists are {2,3} for the two already-known v36 geometric QM6 systems 2.0.19.1-1849.1-a and 2.0.19.1-1849.3-a; their geometric exact comparisons identify those ramification primes. Under the compatible-system hypotheses above, this excludes all nonsplit local Schur algebras for 3,638 rows, and the two known examples have exactly {2,3}. This is an intrinsic Schur classification of that **finite pinned subcatalogue**, not a proof of reverse Eichler–Shimura or construction of elliptic curves. All claims of full classification presuppose absolute irreducibility for the tested systems at the relevant coefficient primes; the quadratic candidate sieve itself runs solely on the public good-prime traces. A row with zero gcd is inconclusive.

The additional classical field-splitting and supersingularity filters in `local_filters.py` are separate and optional: for an actual full-QM surface B acts on Lie(A) over K, so B⊗K splits and its ramified primes cannot split in K; at a good prime dividing disc B, a nonzero étale p-adic Tate module of the reduction would have dimension at most 2 and admit a unital division B_p action, impossible. Thus p-rank zero implies supersingular for an abelian surface, giving U_12(a_v,Nv)=2(Nv)^6. Intrinsically the analogous restrictions are already v15 and v29, which use distinct HT weights and p-adic compatibility for the Newton condition. The inexpensive filters alone (without square-discriminant tests) eliminate 3,566 of the 3,640 rows in the sense of no possible full division QM, compared with 3,018 after the reduced exponent, or 3,068 after also imposing K splitting; no improvement on the stronger final v138 list. They are not necessary for the intrinsic gcd/Schur result above.

## 4. Related latest result and its limits

Jiangwei Xue's recent preprint [Superspecial reduction of abelian surfaces with quaternion multiplication](https://hexagonmath.org/2612.05851v1), 22 December 2026, Theorems 1.1 and 1.3, uses rational antilinear symmetry, CM reductions and a sign-separation on a Shimura curve to establish infinitude in the real-embedding / isogenous-to-conjugate case, and in certain division cases impose quadratic nonresidue conditions. It explicitly acknowledges GPT-6.3 Astra assistance. Its identifier is **hexagon:2612.05851**, not arXiv:2612.05851 (that arXiv identifier is unrelated). It does not directly handle our strongly independent genuine Bianchi systems: joint projective PGL2×PGL2 forbids the necessary isogeny to the conjugate, and Weil restriction is dimension four, not in its theorem. The sign-separation and fixed imaginary splitting field ideas may be useful to investigate on a product of Shimura curves, but no extension is proved here.

Primary references: Varma, https://arxiv.org/abs/1411.2520 ; Arai, https://arxiv.org/abs/1409.3317 (geometric canonical-isogeny-character precedent); earlier project v15, v29–v31, v137–v138. Priority of the intrinsic reciprocity simplification and finite catalogue Schur classification requires external review.
