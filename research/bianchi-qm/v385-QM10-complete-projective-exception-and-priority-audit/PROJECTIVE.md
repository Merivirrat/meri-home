# The full projective rational exceptional set for the stated QM10 pencil

This is a corollary combining the point theorem with the separately certified marked mod-3 cover, finite-t fixed-root obstruction and genus-three ratio calculation. It is NOT a new general Eichler–Shimura theorem. For a rational point t of the pencil let K be its marked imaginary quadratic field and M=K(ζ₃). The joint projective images mentioned here are over M, on the two conjugate sets of four lines. For finite t use s²=−2(51t²−2t+26) and u₊=(−2t−1+s)/53, u₋=u₊^σ. The marks are A′=1+t/u, B′=1+1/u, with T=(4−B′²)/2=A′²+27. Over M the four-letter images H₊,H₋ lie in A₄. By the marked cubic-resolvent identity of v343, their respective V₄ quotients are measured by r₊,r₋ in M*/M*³, where

    r=(B′−2)/(B′+2)=(1−u)/(3u+1).
    r₊ r₋ = P/Q,           r₊/r₋=(R+2s)/(R−2s),
    P=t²+2t+28,             Q=9t²−6t+28,          R=3t²+2t−24.

The identities follow by substituting s² directly. P,Q are positive and s nonreal, so all ratios are defined. K≠Q(ζ₃) by the v316/343 local norm obstruction.

**First prove the individual projections, before Goursat.** The ratio result v357 proves that r₊/r₋ is not a cube in K for any finite rational t. A K element is a cube in M iff it is a cube in K: the degree divides two, and the norm back plus invertibility of 2 on K*/K*³ proves the assertion. If either r were a cube then its conjugate would be too, contradicting the ratio result. In particular neither H can lie in V₄: each image surjects onto the nontrivial order-three quotient. The only proper subgroup of A₄ containing a group element of order three is C₃, and its four-letter action fixes a root. The full fixed-root obstruction v351 excludes a fixed line over M for each finite rational t. Consequently both groups equal A₄. No use of the incorrect implication 'no fixed root ⇒ A₄' by itself.

**Then test joint independence.** Any proper subdirect subgroup of A₄² yields by Goursat a graph of a nontrivial common quotient. The only such quotients are A₄ and C₃. Any graph of A₄ also projects to a graph of C₃, because V₄ is characteristic. Hence a proper joint group implies equality of the two nonzero Kummer lines, i.e. either the ratio or the product r₊r₋ is a cube in M. The former was just excluded. The product lies in Q and [M:Q] divides four, so cubicality in M implies cubicality in Q, again by norm. The direct height theorem proves this happens for finite rational t precisely at 0 and 1. At both values T₊=T₋ (by the explicit mark or v351), so the defining quartics agree; both images individually equal A₄, and the joint group is a graph of an isomorphism, i.e. a diagonal copy up to relabelling.

**Infinity must be treated separately.** There B′=1, A′²=−51/2, K=Q(√−102), T=3/2. This is the same star parameter as the independent D408 inversion of v291; that numerical equality by itself does not identify a particular newform or twist. The two four-line quartics are the same rational polynomial

    f=x⁴+30x²−1088x+3489,

obtained with y=108/T−4=68. Its discriminant is −2²⁴ 3⁷ 17². Over M it is a square, so the image lies in A₄. The rational primes 37 and 61 split in both quadratic subfields K and Q(ζ₃); their factors of f are, respectively, x+3 and x³+34x²+2x+16 at 37, and x²+29x+22 and x²+32x+56 at 61. Thus the image contains a three-cycle and a double transposition; the only possible subgroup is A₄. The joint group at infinity is therefore another diagonal, not A₄².

In summary: on all of P¹(Q) the joint image is A₄² except exactly at **0,1,∞**. On the locally QM-descent-eligible locus only **0,∞** are exceptional: at 1 the rational prime 5 splits, while at 0 and infinity it does not. All modularity and full-QM geometry consequences require the original v316 hypotheses and theorem; a joint graph over M should not by itself be called a new isogeny or characteristic-zero identification.
