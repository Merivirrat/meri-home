# Global elliptic realization modulo 5, with arbitrary finite exact Hecke interpolation

Let K be an imaginary quadratic field. Suppose a prescribed integral rational two-dimensional compatible system has the semistable local compatibility hypotheses in bianchi-local-semistable-occurrence: actual good crystalline representations with integral elliptic Weil polynomials, matching semisimple unramified representations at the other coefficient primes, and actual Tate-type local representations at Steinberg places. In particular assume an integral rank-two 5-adic lattice T_5 with cyclotomic determinant, and choose an integral perfect alternating pairing with values in Z_5(1).

**Theorem.** For every finite set S of places, there exist infinitely many mutually distinct K-isogeny classes of genuine, non-CM modular elliptic curves E/K satisfying:

1. The paired G_K-modules E[5] and T_5/5T_5 are isomorphic.
2. At every prescribed good finite place v in S, E has good reduction and exactly the target Frobenius polynomial X²−a_v X+Nv, not merely a congruence of traces.
3. At every prescribed Steinberg place in S, E has multiplicative reduction of the target split or nonsplit type.

More generally, at every finite place the point on the target full-level twist may be constrained to lie in any specified nonempty local open subset, finitely many such constraints at a time. Every curve obtained after the additional split-place test below is actually Bianchi modular by Caraiani–Newton; its form is genuine in the strong sense of not even being a finite-character twist of base change from Q.

This is a concrete global positive realization theorem at the first 5-adic layer, together with arbitrary finite exact trace interpolation. It does **not** prove that any of the infinitely many resulting modular systems equals the prescribed full system, and it does **not** give a fixed conductor or bounded bad-prime set.

## 1. A connected rational twist, not an unoriented union

The symplectic paired mod-5 target defines the standard twist X of the complete full-level modular curve. Its smooth elliptic locus represents elliptic curves with a symplectic isomorphism from the given paired finite Galois module. The alternating pairing takes values in the cyclotomic mu_5 over K, so this moduli formulation includes arithmetic descent even when K does not contain a primitive fifth root of unity. Level 5 is fine on the elliptic locus: there is no nonidentity automorphism of an elliptic curve preserving the full level structure. A K-rational noncuspidal point therefore gives an actual E/K with the required paired torsion module.

After an algebraic closure X is X(5), which has genus zero: the projective principal congruence subgroup is torsion-free, of index 60, with 12 cusps of width 5, giving g=1+60/12−12/2=0. It is connected; the Weil pairing determines the geometric component.

Since 5≡1 mod4, the exact local symplectic occurrence theorem in bianchi-local-symplectic-occurrence supplies a point on this very X over every completion K_v (in its elliptic locus). A smooth projective geometrically connected genus-zero curve over a number field is a smooth conic via its anticanonical embedding. The Hasse–Minkowski theorem now implies X(K) is nonempty. Hence X is K-isomorphic to P¹ and satisfies weak approximation. In particular one can find infinitely many distinct K-points in any product of finitely many prescribed nonempty local open sets, avoiding the finitely many cusps.

The local symplectic witnesses have the target Frobenius polynomial at good finite places and the target Tate type at Steinberg places. These conditions are stable in a sufficiently small local analytic neighborhood of the witness: good reduction with given special fiber follows from a smooth integral Weierstrass equation and sufficiently close coefficients; multiplicative reduction type is similarly determined by a finite-depth valuation/reduction test on a local minimal model (or by the split or quadratic-twisted Tate description). Over a local field of characteristic zero one may use local Weierstrass charts of the universal elliptic scheme, or choose a local algebraic trivialization of its differential line to make these coefficient neighborhoods explicit. Thus the required conditions at the prescribed S are nonempty open constraints on X.

These arguments apply to all imaginary quadratic K, including those containing small roots of unity. No extra rationality hypothesis on the mod-5 image is needed.

## 2. Two auxiliary good places force genuine modularity

We give an elementary explicit finite-field existence argument to ensure the global witnesses really produce modular rational Bianchi packets without appealing to unproved general elliptic modularity.

Choose a sufficiently large rational prime p splitting completely in a fixed normal closure over Q of K, the field cut out by T_5/5T_5, and Q(mu_15). Avoid S and any bad places. Such primes exist by Chebotarev. Write v,v^c for the two places of K over p. At both places the target mod-5 module is trivial, and p≡1 modulo 15.

Choose ordinary nonzero integers a,b in the Hasse interval at p with
     
    a≡b≡p+1 (mod 25),
    a≡0 (mod 3),
    v3(b²−4p)=1 and b not divisible by 3.

To see existence, choose b≡1 mod9 unless 4p≡1 mod9, in which case take b≡2 mod9. Because p≡1 mod3, the valuation requirement holds. Together with the first congruence these prescribe residue classes modulo the fixed modulus 225 (or 75 for a). The Hasse interval grows with p and contains nonzero representatives of these classes, which are prime to p once p is large. Their trace squares are distinct modulo 3. By the ordinary case of [Waterhouse, Abelian varieties over finite fields, Theorem 4.1](https://archive.numdam.org/item/10.24033/asens.1183.pdf), there exist E_a,E_b over F_p with these two Frobenius traces.

For either of these finite-field isogeny classes, we may insist that **all its 5-torsion is rational over F_p**, without changing its trace or its mod-3 projective order. Indeed let pi denote Frobenius acting on its rational 5-adic Tate module. The operator M=(pi−1)/5 has characteristic polynomial
     
    X²−((a−2)/5)X+(p+1−a)/25

(and likewise for b), with coefficients in Z_5. Thus there exists a full invariant Z_5-lattice for M: for example adjoin the image under M to any full lattice, and use Cayley–Hamilton. On this lattice pi=1+5M is invertible (determinant p) and reduces to the identity. Scale it by a 5-power to become a superlattice of the original Tate module. The corresponding G_(F_p)-stable finite 5-power subgroup of the original elliptic curve defines an isogeny to an elliptic curve with this new Tate lattice, and all its 5-torsion is rational. This uses only finite subgroup quotients over F_p, not any lifting theorem. The 5-power isogeny is an isomorphism on 3-torsion.

Lift these two resulting elliptic curves by any smooth integral equations over K_v and K_(v^c), respectively. Their mod-5 representations are trivial, because they are unramified with identity Frobenius. Any paired orientation can be matched with the target (choose a symplectic basis of the trivial two-dimensional module). We have therefore produced two nonempty local open conditions on X with these respective special traces. Add them to the previously prescribed local open constraints. Weak approximation on P¹ produces infinitely many noncuspidal K-points satisfying all conditions.

For each resulting E the two projective mod-3 Frobenius orders are respectively 2 and 3. In fact determinant is 1 mod3 at both places. Trace zero mod3 gives the order-two projective class, whereas the repeated eigenvalues mod3 in the b-case are non-scalar, since a scalar mod3 matrix would have trace-discriminant divisible by 9, contrary to v3(b²−4p)=1. The latter projective class has order three. Both witnesses occur over K(mu_3), as p splits there. The projective image over K(mu_3) is a subgroup of PSL2(F3)=A4 containing elements of orders 2 and 3, therefore it is all A4. In particular E is non-CM, since a CM curve's projective torsion image is abelian on a subgroup of index at most two (the subgroup defining its geometric endomorphisms), impossible for A4. The full mod-3 representation is irreducible and its image is not contained in the normalizer of a split Cartan. [Caraiani–Newton, On the modularity of elliptic curves over imaginary quadratic fields, Theorem 7.1(2)](https://arxiv.org/abs/2301.10509) then gives actual modularity, with rational weight-two Hecke system and trivial central character.

Finally a and b have different trace squares, already modulo 3. For a finite-character twist of a base change to K, the projective Frobenius conjugacy class at conjugate good places is unchanged by the twist; in particular (tr²/det) is equal at these places. For the current elliptic curve both determinants are p and the trace squares are unequal. Thus its Bianchi packet is genuine, not even twisted base change. (One can equivalently use the paired residual A4×A4 image with ordered projective orders (2,3) and (3,2).)

## 3. Infinitude and an effective finite-input version

The map X→P¹_j is finite, so infinitely many permitted K-points give infinitely many distinct j-invariants. Every K-isogeny class of elliptic curves contains only finitely many K-isomorphism classes by Faltings' finiteness theorem. Hence there are infinitely many distinct genuine modular elliptic packets as asserted.

The construction also gives a terminating finite-input search, though not a useful small height bound. Suppose the finite target T_5/5T_5, its action and Weil pairing are computable (the separate Hecke representation reconstruction note explains one possible way of obtaining these from computable Hecke data under its hypotheses). Over a splitting field for this module and mu_5 one may construct the standard level-5 modular curve via the projective frame of the 5-torsion of the universal j-family. The paired target gives the explicit descent datum. Its anticanonical linear system is three-dimensional; taking invariants of the semilinear descent action on it gives the K-conic equation by ordinary finite Galois descent/linear algebra. Alternatively one may compute the twist by finite-level modular equations. Genus-zero Hasse–Minkowski ensures that conic solving (or plain enumerating K-rational projective triples) terminates in a K-point. This yields a rational parameter. The two auxiliary finite reductions can be found by the above congruence choices, finite-field curves and subgroup quotients; the remaining prescribed local open tests follow from exact finite reduction data. Enumerating K-parameters then terminates at solutions of every prescribed finite collection of nonempty local open tests by weak approximation. There is no need to guess a globally bounded conductor or to find a K-point on a higher-genus full-level twist.

All such algorithmic assertions are relative to the computability of the finite representation, chosen level descent and finite local tests; they are not a claim that the higher-level inverse Eichler–Shimura problem is decidable by a practical version of this procedure.

## 4. Why this is not the forward generalized Eichler–Shimura theorem

For the prescribed semistable system, choose any enumeration of its good primes. Applying the result with the first m places for each m gives a sequence of actual genuine rational elliptic Bianchi forms, all sharing its global paired mod-5 representation and eventually **every specified finite list of exact Hecke coefficients**. This is a closure statement in the finite-coordinate Hecke topology, not equality of full compatible systems. The witnesses can, and in a nonoccurring case must, acquire uncontrolled additional bad primes or grow without bound in height. Without a fixed bad-support or bounded-degree/higher-level hypothesis, a finite list of exact Hecke traces cannot bridge this gap.

The higher tower X(T_5/5^n T_5) for n>1 is no longer genus zero. The preceding local theorem still puts points on the connected symplectic twist over every completion, but there is no Hasse–Minkowski step for those curves. Their global rational points, not any local orientation, form the remaining obstruction. No worldwide priority claim is made for the genus-zero argument: the use of X(5) twists and local-global principles in residual modularity is classical. The specific conclusion here is the finite-coordinate genuine Bianchi elliptic realization under the stated semistable hypotheses, using published modularity rather than assuming ES.
