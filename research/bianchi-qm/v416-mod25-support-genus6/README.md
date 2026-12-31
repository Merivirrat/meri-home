# A genus-six support obstruction for mod-25 occurrence

Let K be imaginary quadratic, fix a paired mod-5 target whose connected level-5 twist X has a K-point, and fix a rational parametrization X=P¹_K. The prescribed semistable local setting of the companion theorem ensures this rationality. Assume that the prescribed mod-25 lift is unramified outside a fixed finite set. Enlarge S once to contain those places, places over 2,3,5, the full residual bad support and all bad spread-out/cusp data. We do not require that the target mod-25 lift is already realized.

**Theorem.** The K-parameters of elliptic curves carrying the paired mod-5 target whose 25-torsion is unramified outside S lie in an explicitly given finite union of images of rational points on diagonal genus-six plane curves over a fixed finite extension M/K, restricted to parameters in K. In particular this set of parameters is finite by Faltings. The curves and their coefficients use only the labeled level-5 cusp divisor, the fixed S and finite S-unit/class-group data. The exact Kummer test of bianchi-mod25-kummer-inversion can then be applied to the candidates to impose the **whole** prescribed mod-25 module (for full residual image). This is a genuine lower-genus necessary support condition and finite candidate reduction, not an unconditional effective rational-point computation on all of the genus-six curves.

The reduction is elementary Kummer arithmetic of three marked cusps. Related finiteness from generalized Fermat equations and from the high genus of X(25) is classical; no priority claim is made. The point here is that even **unramifiedness alone outside fixed S at level 25**, instead of prescribing the entire mod-25 representation, already creates the following explicit finite low-genus set.

## 1. Local valuations outside S

Retain the degree-twelve cusp divisor Phi of the rational level-5 twist as in bianchi-mod5-conductor-interpolation. Outside S it has distinct good geometric reductions, the parameter model is smooth, and the j-map has pole order exactly five at every cusp, with coprime homogeneous numerator/denominator. At a place v outside S, write primitive local homogeneous coordinates for t. If t reduces to a cusp, E_t is potentially multiplicative and

    m_v=−v(j(E_t))=5 v(Phi(t))>0.

The residual modulo-5 inertia is trivial, so the quadratic character in the Tate uniformization must be unramified (a ramified sign would give a residual eigenvalue −1). Thus it is actual split/nonsplit multiplicative and its Tate inertia extension class, at coefficient 5, has valuation m_v. For residue characteristic different from 5 the unramified quotient of this Kummer class is the unit part and inertia is detected exactly by the Tate valuation: the pro-5 tame inertia character surjects onto Z_5, and inertia acts on the Tate module by the corresponding unipotent matrix with coefficient m_v. Equivalently, roots of the local uniformizer generate the ramified part of prime-to-residue-characteristic Kummer theory. Hence on the actual canonical elliptic 25-torsion unramifiedness implies

    25 | m_v,     i.e.   5 | v(Phi(t)).

No comparison of integral stable lattices is hidden here: the prescribed congruence is on actual E_t[25]. The same condition necessarily holds for every deeper level-five witness (indeed 5^(n−1) divides the cusp order for level 5^n).

After any extension M defining the cusps, at primes w of M above v not in S we can enlarge the fixed exceptional set to ensure the cusp reductions are distinct and the model good, and include all ramification of M/K. The original valuation is then unchanged at unramified places; even if a place were ramified, the resulting valuation multiplies by its ramification index and remains divisible by five. Thus at every w outside the fixed enlarged S_M, each nonzero local cusp intersection multiplicity of t is a multiple of five. If t has noncuspidal reduction, all such multiplicities are zero.

## 2. Three cusps and finite fifth-power classes

Choose any three distinct geometric cusps c1,c2,c3 of X and a field M defining these three points. In the full residual GL2(F5) case one may take M of degree at most 120 over K: choose c1,c2 from labels w,2w (distinct modulo ±) on one line and c3 from an independent line. The arithmetic action on labels is det(g)^(-1)g, an involutory automorphism of GL2(F5), as established in the exact Kummer inversion note. The stabilizer of two independent vectors modulo ± has four elements in that group, and the second scaled vector is then automatically fixed; hence the common defining field is the fixed field of a subgroup of order four in the degree-480 residual splitting field. The broader assertion does not require full image; taking any splitting field works.

Let x(t) be the M-Möbius cross-ratio normalized to take values 0, infinity, 1 at c1,c2,c3, respectively. Enlarge S_M to contain its coordinate scaling denominators, its inverse determinant and any places of coincident cusp reduction, and all the earlier exceptional places. At w not in S_M with t noncuspidal as a geometric point, valuations of x(t),1−x(t) are computed by the differences of intersection orders with these marked cusps:
     
    div(x)=(c1)−(c2),    div(1−x)=(c3)−(c2).

Because the relevant reductions are disjoint, either both valuations vanish or each nonzero valuation is the positive/negative order of contact with the corresponding single cusp. These are multiples of five under the previous lemma. This can also be checked directly using the ratios of primitive linear forms representing the three cusps, with unit determinants outside S_M.

Define the finite group

    M(S_M,5) = {d in M^*: v_w(d) congruent 0 mod5 for every w outside S_M}
                    / M^{*5}.

It is effectively given by the usual exact sequence from S-units modulo fifth powers to the five-torsion of the S-ideal class group. Number-field class/unit algorithms supply a finite set of representatives, with certification if needed. Hence x(t),1−x(t) must have representatives A,B in that set and satisfy

    x(t)=A u⁵,     1−x(t)=B v⁵,

for u,v in M^*. Adding these equations gives the diagonal curve

    A u⁵+B v⁵=1.                                         (1)

Its smooth projective completion is a plane quintic of genus (5−1)(5−2)/2=6 (all coefficients nonzero, characteristic zero). The map back to t is explicit: t=x^(-1)(A u⁵), where x^(-1) means the inverse Möbius transformation of the cross-ratio. Exclude points where u=0 or v=0 or the projective point is at infinity, and discard images not in K or cusps.

There are finitely many (A,B), and Faltings makes M-rational points of each (1) finite. This proves finiteness of the parameter set satisfying mod-25 unramifiedness outside S, independent of the detailed lift class. More concretely it gives an exact finite *rational-point problem* on a list of diagonal genus-six curves. For any actual target, further require t in K and use the single relative Kummer equation over degree twelve (or the full residual field with several characters) from the mod-25 inversion note to impose precisely the target lift. These extra tests are algebraic and effective for each candidate. Enumerating all the points of (1), however, is not known effectively in general; this note does not substitute an unjustified height search for that missing step.

This construction distinguishes two sources of arithmetic conditions: ramification support imposes the finite S-Kummer representatives A,B in (1), whereas the relative full-image Kummer test imposes the actual lift class D, even when different lifts have the same support. One should not conflate the two.

## 3. Fixed-good-support case and comparison with the previous interpolation

If one requires the elliptic curve itself to be unramified/good outside S, then the same cross-ratios x and 1−x are S_M-units, not just fifth powers outside S_M. Thus ordinary effective S-unit equations on the at least three marked cusps give a targeted finite enumeration of these mod-5-congruent possibilities, with a subsequent exact finite compatible-system comparison (when the necessary Hecke/ramification inputs are computable). This is a more explicit version in this particular family of effective Shafarevich enumeration; no claim that general elliptic fixed-support enumeration is new.

For the weaker mod-25 support requirement, the diagonal genus-six reduction is unconditional, but does not prove effectivity of the finite point set. In contrast, at mod 5 arbitrary finite exact Hecke interpolation could be achieved with a uniformly bounded *number* of new bad primes by the almost-prime sieve. That result controls neither their valuations nor the fifth-power shape required in (1). It therefore cannot be iterated to mod 25. The finite set just proved explains a genuine gap between first-level approximation and deeper occurrence.

As a conditional quantitative supplement only, an appropriate effective Szpiro/abc-type height bound could bound this candidate set by height. Indeed future extra bad places have m_v≥25 while conductor exponent one, so h(j)≥25 log(N new_support)/[K:Q]. A conjectural inequality of the form h(j)≤(6+epsilon) log(N cond E)/[K:Q]+C_{K,epsilon}, together with the fixed local S conductor bounds, would bound the extra-support radical and then h(j) for epsilon<19. The effective version of such an inequality would give an explicit cutoff. We do not invoke it or assume its effectivity; finiteness above already follows unconditionally from the genus-six curves (or abstractly from a fixed high-level twist when the entire mod-25 lift is fixed). The contribution of this note is the explicit lower-genus support test and its precise limitations.
