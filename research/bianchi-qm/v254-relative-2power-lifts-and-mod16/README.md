# v254 — Uniform relative 2-adic lifting from Hecke traces; independent mod-16 controls and a compactness criterion

## Scope

Let K be a number field of characteristic zero. Let U be a residual two-dimensional representation over F₂ with image S₃=GL₂(F₂), and T/K its cubic field (the stabilizer field of one nonzero vector). Let ρ and σ be continuous representations modulo 2^(n+1), n≥2, with equal determinant and an identified reduction modulo 2^n, and with residual U. In the elliptic inverse application, σ comes from a reference elliptic curve, and ρ is the automorphic system. This statement assumes a genuine integral two-dimensional 2-adic system; it does not establish that a rational Bianchi form has such a realization when its local Schur index obstructs it.

### Theorem 1 (one lift, uniform in n)

The relative lift, with its lower-level frame fixed, is a class in

    H¹(G_K, sl₂(F₂)(Ad U)) ≅ T*/T*².

At all primes outside the ramification support, its trace difference divided by 2^n determines this squareclass up to multiplication by the discriminant squareclass d of T/K. This ambiguity is precisely a change of GL₂ frame inducing the identity modulo 2^n. It must not be confused with a symplectic frame; the remaining GL change has determinant 1+2^n mod 2^(n+1). A fixed finite ramification support gives a finite explicitly computable squareclass space. With source traces for arbitrarily many good primes, linear algebra terminates in a unique GL lift. No unknown elliptic curve is required to find the class, only the known lower-level reference representation.

**Proof.** Write ρ(g)σ(g)^−1=1+2^n X_g modulo 2^(n+1). Equal determinants force tr(X_g)=0, and multiplication gives X_gh=X_g+U(g)X_hU(g)^−1. Changing the frame by 1+2^nY adds the corresponding coboundary. For X=[[a,b],[c,a]] define λ=a+b+c. With the natural alternating pairing ⟨ , ⟩ on U, map X to the three coordinates m_P=λ+⟨XP,P⟩, indexed by nonzero P∈U. These are (a+b,a+c,a) in the standard basis. They give a G-equivariant permutation module isomorphism with norm coordinate Σ m_P=λ. In particular sl₂(F₂)≅F₂⊕U (the scalar submodule and the augmentation module). Shapiro and Kummer theory identify its H¹ with a cubic squareclass D. The scalar class is Norm(D), the augmentation class is D/Norm(D) (the latter quotient has square norm since [T:K]=3). For h=U(g),

    tr(X_g h) = 0,                       h=1;
                 λ(X_g),                 h a three cycle;
                 λ(X_g)+m_P(X_g),        h a transposition fixing P.

At a good v these are precisely the bit (a_v−tr σ(Frob_v))/2^n. Thus the 3-cycle row is the quadratic symbol of Norm(D) and the transposition row is the sum of its norm bit and the symbol of D at the unique degree-one prime of T above v.

For injectivity modulo d, suppose a squareclass D produces zero bits at every good prime. Pass to a common finite Galois extension on which all residual and cohomological data are defined, then use Chebotarev. The norm character is trivial on every residual 3-cycle coset. Fix one such coset and compare its products by elements of ker U; this shows triviality on ker U. The norm is therefore either trivial or the residual sign. Multiplication by d changes this sign and no trace bit. Arrange that the norm class is trivial. The fixed-point coordinate now vanishes on each transposition fixing the chosen nonzero vector, i.e. the entire nontrivial coset of G_L in G_T, where L is the residual S₃ normal closure of T (equivalently, the preimage of the unique nonidentity element of Gal(L/T)). Comparing products in this coset shows that the character is zero on all of G_T. By Kummer theory D is trivial. Hence the kernel is exactly {1,d}.

Finally, if R=[[0,1],[1,1]], its trace is one, and R+hRh^−1 equals sign(h)I over F₂: check the six matrices or use the action on the nonsplit Cartan algebra. Thus d precisely gives the coboundary of R in End(U), not in sl₂(U); 1+2^nR conjugates the two lifts as GL matrices, changing the determinant of the frame. The centralizer of the residual image in M₂(F₂) is scalar, and induction proves the same scalar centralizer modulo every 2^n. Consequently there is no further frame ambiguity when the lower-level reduction is held fixed. This proves the result.

For finite reconstruction use the S-squareclass group of T (include the 2-torsion S-class contribution if its order is even), with S containing all primes above 2 and all places where either finite representation is ramified. It is finite. The character formulas give linear equations, and the injectivity argument guarantees that a finite selection of primes has rank dim−1; hence sequential enumeration of good source primes eventually reaches that rank. Choose either representative of the kernel quotient, take square roots of the three conjugates of D, and compute the signs with which Galois permutes their chosen square roots. These give a permutation-module cocycle; invert the explicit m_P map to recover X_g and multiply it by σ as above. All the data are defined over a finite Galois extension computed from the radical field and the reference division field. There is an exact finite descent algorithm for the modular curve at the next level: the symplectic cover of X_E(2^n) has deck group sl₂(F₂) for n≥2, via 1+2^nX in SL₂ modulo ±I. Twist that cover by the reconstructed class (for all relevant multiplier components). Standard descent of the finite cover gives a curve over K. This is a finite representation reconstruction, **not** a theorem that the twisted curve has a K-point. At n=2 explicit equations are supplied in v253 by Chen; at n≥3 we are not asserting small explicit equations.

### Corollary 2 (finite-level occurrence versus characteristic zero)

Let ρ: G_K→GL₂(Z₂) have cyclotomic determinant, absolutely irreducible S₃ residual image and finite ramification set, and suppose it is a member of the compatible system in the question. Then the following are equivalent:

1. There is an elliptic curve E/K whose 2-adic Tate representation realizes ρ.
2. For arbitrarily large m there is an elliptic curve E_m/K with E_m[2^m] isomorphic to ρ mod 2^m.

**Proof.** The forward implication is immediate for the Tate lattice; if the starting isomorphism is over Q₂ then residual irreducibility implies all invariant lattices are homothetic, by reduction modulo 2 and Nakayama's lemma. For the converse, all E_m for m≥3 have their j-invariants in a finite set: for fixed ρ mod8 the finitely many symplectic-multiplier moduli curves are twists of X(8), which is smooth projective genus 5. Faltings's theorem gives finitely many K-points on each. Forgetting the marking yields only finitely many j-values.

For a fixed such value choose an elliptic representative E₀ over K. Every curve with that j is classified by H¹(G_K,Aut(E₀ over the algebraic closure)); this is a finite group of coefficients (order at most 6). Enlarge a finite support to include 2,3, bad reduction of E₀, ramification of ρ and the field defining its automorphisms. At a place outside that support, both E₀[8] and ρ mod8 have trivial inertia. The twisting cocycle must likewise be trivial on inertia because Aut(E₀) acts faithfully on E₀[8]; a nonidentity automorphism minus the identity has degree at most 4 and cannot kill all of E₀[8]. There are finitely many such bounded-order cohomology classes unramified outside the fixed support (Hermite–Minkowski, with uniform local discriminant bounds for bounded-degree extensions). Thus there are finitely many E_m up to K-isomorphism, including exceptional j=0,1728 if present. One fixed elliptic curve occurs at arbitrarily large levels. The sets of conjugating matrices modulo 2^m lift to nested nonempty closed subsets of compact GL₂(Z₂); their intersection supplies the integral 2-adic isomorphism. At good places the compatible characteristic polynomials agree, giving the desired compatible-system elliptic occurrence.

The contrapositive is useful: if elliptic occurrence fails, there must be a finite 2-power level at which it already fails. This is not a uniform bound on that level and not an effective enumeration of the full rational points on X(8). It does not resolve the quaternionic surface branch of generalized Eichler–Shimura.

## Explicit independent controls at level 16

To establish that the same relative equation really detects nontrivial higher lift defects, use Chen's Example 7.6, directly 8-congruent curves 129a1, 645e1, 23349a1 over Q, from [Chen, arXiv:1405.6385v3](https://arxiv.org/abs/1405.6385v3). Source equations are independently obtained from the immutable JohnCremona/ecdata commit 6fedd3ab463a70e52061ebc0b04832ad19fd2e01; the three short records and provenance are in chen-controls-source.json. These are known curves, used only as controls, not Bianchi-newform discoveries.

Using the compact map of v253 on the reference 129a1, verify the direct-8 congruences exactly with Chen parameters 31/18 and 109/126, explicit cubic square roots, and K-defined isomorphism of the resulting curves to the given comparison models (chen-controls.gp). This independently establishes the prerequisite equal mod8 representation without assuming it from a finite trace test.

Over Q the residual cubic is r³−2r²−76r+314 with discriminant field −43, absolute field discriminant −172 and class group trivial. Source traces of the two comparison curves are recovered from their explicit equations to simulate a higher-level Hecke system; only polynomial point counts enter the relative-class solver. For level16 use 299 good prime rows per comparison. The systems have rank8/9 and rank9/10, kernel exactly the discriminant, and actual mod16 disagreements at 127 and 136 primes. The resulting relative class representatives are

    D_645 = (2/3)r²+2r−101/3,     Norm D=45;
    D_23349 = −(11/3)r²−12r+611/3,  Norm D=−4887.

Neither is trivial, even modulo the discriminant.

Next base-change the curves to K=Q(sqrt(−31)), as a number-field control for the Bianchi setting. This is intentionally a base-change control, not a genuine non-base-change Bianchi target. The absolute sextic and both class groups are certified; using a separate squareclass basis and only degree-one K-prime Frobenius, the two systems have 354 and 356 rows, ranks14/15 and13/14, respectively, with 162 and164 actual mod16 trace disagreements. Each uniquely recovered class agrees with the base-changed Q-class up to the exact discriminant ambiguity, by square-root tests in the sextic. No target equations were used in the relative squareclass equations other than to generate the synthetic source trace rows. This tests both directions of the uniform formula rather than relying on the (n=2) control alone.

The files are runnable with GP 2.17. trace-defect-audit.py exhausts the residual formulas and tests determinant/trace identities for successive levels 2³ through 2⁷. chen-controls.gp, level16-controls.gp, level16-basechange.gp give exact certificates; logs include the small known control calculations, not copied catalogue data.

## Priority and limits

The level-eight permutation-module identification is already explicit in Chen Lemma 5.4; general absolute-irreducibility trace-characterization is classical (Carayol, *Formes modulaires et représentations galoisiennes à valeurs dans un anneau local complet*, 1994; [Serre's exposition](https://www.numdam.org/item/CJPS_1993__14_/)). Faltings and Hermite–Minkowski are classical too. We claim no priority for these general results. The useful specialization is the explicit uniform residual-S3 trace defect formulas, their class-field reconstruction and demonstrable mod16 arithmetic over Q and K, together with the finite-level occurrence formulation. The universal elliptic occurrence remains open as part of generalized Eichler–Shimura. In particular this method cannot infer that a given finite-level modular twist has a rational point from a cyclotomic determinant alone (see v250 and Holden).
