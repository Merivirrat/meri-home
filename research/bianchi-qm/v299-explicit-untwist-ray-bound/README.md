# v299 — A one-ray effective conductor bound for untwisting invariant quadratic characters

This refines the finite-order character lemma in v298. Instead of enumerating stable ray moduli until an untwist exists, one explicitly bounded ray class group suffices. The underlying Hilbert 90 and finite-abelian-group argument is classical; this is a useful explicit uniform bound and computational certificate, not a claim of first discovery of untwisting. Related construction of Hecke characters for Q-curves and their conductors appears in Pacetti–Villagra Torcomian, [Q-curves, Hecke characters and some Diophantine equations](https://sweet.ua.pt/apacetti/papers/Q-curves.pdf), especially their specific quadratic-character twist equations. The geometric recognition and occurrence are restricted to the twisted-base-change branch of v298.

## Explicit theorem

Let K be an imaginary quadratic field, σ its nontrivial rational automorphism, and η a finite quadratic Hecke character with η^σ=η. Let S be a finite σ-stable set of finite places containing the support of cond(η), all places ramified in K/Q and all dyadic places. For v∈S write p for the residue characteristic, e_v=v(p) the absolute ramification index, and c_v=a(η_v) the conductor exponent (zero for unramified). Set

    r_v=max(c_v, floor(e_v/(p−1))+1),    m_v=r_v+v(2).

Then there exists a finite-order character ξ with ξ^σ/ξ=η whose conductor divides M=∏_{v∈S} v^{m_v}. In particular the bound introduces **no additional primes** beyond the indicated S. We can take the 2-primary part of ξ without increasing its conductor. This is a bound for at least one solution, not a statement that every minimum-order solution has this conductor.

### Proof

Write P=C_K/C_K^0 for the profinite component group of the idèle class group. Since K is imaginary quadratic its connected component is the embedded archimedean C*, so P=A_{K,f}*/K*, with the diagonal global principal idèles factored out. By the lemma in v298, η annihilates P^σ: η is the norm pullback of a quadratic character of Q (extend it across complex conjugation, whose order is two); moreover fixed classes in P lift to fixed classes of C_K by Hilbert 90 for C*, and fixed classes of C_K are embedded from C_Q. The norm there is a square.

Let U_M be the product of U_v^{m_v}=1+P_v^{m_v} over S and O_v* outside S. Its map to P is injective. Indeed an idèle in the kernel is a global unit, necessarily a root of unity in an imaginary quadratic field, and every U_v^{m_v} at a dyadic place is torsion-free by the strict logarithm bound. The quotient P/U_M is the finite ray class group Cl_M.

Take a class b∈P mapping to a σ-fixed class of Cl_M. Then z=σ(b)/b lies in U_M and zσ(z)=1 in P, which by injectivity is a literal idèle identity. We can solve σ(w)/w=z in finite idèles w with η(w)=1, locally:

* At split pairs, choose one component 1 and the other dictated by z. The norm identity guarantees compatibility; w is as deep in the filtration as z at places in S.
* At nonsplit v outside S the extension is unramified. Local Hilbert 90 gives a solution; adjust by a uniformizer of Q_p to make it a unit, since e(K_v/Q_p)=1. The character η is unramified here.
* At nonsplit v∈S, m_v>e_v/(p−1), so log(z_v) is defined, additive and anti-invariant. Choose log(w_v)=−log(z_v)/2. Its valuation is at least r_v by the definition of m_v, and r_v>e_v/(p−1), so exp converges and σ(w_v)/w_v=z_v. Since w_v∈U_v^{r_v}, η_v(w_v)=1.

Thus w defines an idèle with η(w)=1 and b/w is fixed in P. Therefore η(b)=1. It follows that η annihilates the fixed subgroup of Cl_M. The formula ξ(σg/g)=η(g) defines a character on the image of σ−1 in the finite abelian group Cl_M; extend it to Cl_M by the elementary character-extension property. Pulling back proves the stated conductor bound. No search over arbitrary moduli is necessary.

## Exact computational examples

Apply the bound to the following abstract invariant quadratic norm-pullback characters. The quadratic radicand d indicates η from K(√d), not a field discriminant. The chosen support includes all the primes required by the theorem. PARI computations are exact: relative discriminant gives the local conductor exponents; the ray class action of σ is computed by conjugating ideal HNF bases and evaluating bnrisprincipal. We verify its involutivity and the character equations on every generator. We cross-check the bnrchar solution set by exhaustive enumeration of the finite dual group. The raw Bianchi traces are not used in this packet; identification of these characters with specified Bianchi targets is a separate comparison.

| K | d | Norm(M) | ray class invariants | solution count | lowest order in this ray |
|---|---:|---:|---|---:|---:|
| Q(√−43) | −1 | 2752 | (84,6,2) | 84 | 2 |
| Q(√−57) | −3 | 5472 | (72,12,2,2) | 72 | 4 |
| Q(√−102) | −3 | 4896 | (96,4,4,2) | 128 | 32 |
| Q(√−7) | 5 | 11200 | (24,6,2,2,2) | 48 | 8 |

In the final three rows the ray-minimum is also the **absolute minimum over all finite conductor characters**, not just over the displayed modulus. To see this, let ξ₀ be the displayed solution of order 2^k. If another solution has smaller 2-part, passing to its 2-primary part gives ξ of order dividing 2^{k−1}. The quotient ξ/ξ₀ is invariant and extends to a finite-order Dirichlet character λ of Q (the quadratic Galois exact sequence splits at complex conjugation). Consequently the unique even extension to Q of ξ₀^{2^{k−1}} must be a 2^{k−1}th power of a Dirichlet character, allowing inversion. Here it is quadratic. The finite ray checks (including exact divisibility of the restriction conductor by M) identify these even extensions:
 
* K=Q(√−57): χ_19 with positive quadratic discriminant 76. At 19 its restriction to the order-two root-of-unity subgroup is nontrivial, so it cannot be a square.
* K=Q(√−102): χ_17 of discriminant 17. On the cyclic order-16 root subgroup at 17 it is nontrivial, so it cannot be a sixteenth power.
* K=Q(√−7): χ_5 of discriminant 5 is nontrivial on the order-4 root subgroup at 5, so it cannot be a fourth power. This also follows from v298's tame inert-prime formula and agrees with the CDPSV example. 

The first row has η≠1, excluding order one. For all rows, removal of the odd component of any candidate solution preserves the twist equation because η has order two. This proves the stated global minima 2,4,32,8. These are assertions about the displayed characters and do not by themselves identify a particular Bianchi eigenpacket or its classical descent.

Replay with PARI/GP 2.17.2, `gp -s 512M -fq bound.gp`. All fields are class-certified, both the character-equation solution and the independent exact cyclic direct enumeration are checked, and the three even-extension tests are included. The proof improves the effective recognition workflow in v298 by replacing a terminating but unbounded enumeration with an explicit one-ray bound.
