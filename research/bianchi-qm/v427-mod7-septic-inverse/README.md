# Explicit septic-to-octic inverse without a projective splitting field

v426 developed the classical mixed-degree PSL2(7) search route over the determinant-sign field, with exact sibling polynomials. This note completes the practical reverse stage for the Q and genuine Q(i) controls. Only one unmarked degree-seven field over K'=K(sqrt(-7)) is supplied to the inverse. It recovers a degree-eight field over the original K without building the degree336 projective splitting field. This is not an actual exhaustive Hecke-only enumeration, and it does not prove rational points for arbitrary residual systems.

Prior art: Jones–Roberts [Mixed degree number field computations](https://arxiv.org/abs/1602.09119), 2018, [DOI](https://doi.org/10.1007/s11139-018-0024-9), systematically reconstruct octic PSL2(7) fields from septics. Our specific algorithm uses a source-only Fano marking certificate, low-degree oriented Sylow-7 resolvent and explicit arithmetic sign descent, integrated with v424–426.

## 1. Unmarked Fano design, then relative octic

Label seven positions by the nonzero vectors of F2³. The Fano triples are those with sum zero. Their stabilizer in S7 is GL3(F2)=PSL2(7), and there are 30 images of the Fano design in S7. Enumerate them exactly. For a compatible labeling of the septic roots b_i, the invariant
    h = sum_{Fano triples T} product_{i in T} b_i
is an algebraic integer in K'. Its complex absolute value is at most 7R³ if |b_i|≤R at every embedding. The true Fano design is among the 30 candidates in every completely split, separable prime reduction. By bounding h in the ring of integers, computing all possible modular residues and checking CRT, one can recover its exact value. Distinct design values at a good split prime establish a unique compatible labeling there (skip ties). If the invariant does collide identically in a different example, finite-group invariant separation using other polynomial functions of the seven roots is available; we need no such replacement in these two controls.

Let r be a selected order-seven element in GL3(F2). Its normalizer of order21 acts on generators via exponents {1,2,4}; consequently the eight conjugate oriented triples of generators give eight labels. For each label define
    theta_r = sum_i b_i² (b_{r(i)}+b_{r²(i)}+b_{r⁴(i)}).
This is invariant under the normalizer. If the eight values are distinct, verified at a good split prime, their orbits have exactly eight elements. Their polynomial is integral over K', has the desired relative degree8 fixed field, and has coefficient bound (1+21R³)^8 at every complex embedding. The two orientation choices can give different generator polynomials for the same transitive degree8 field. The stabilizer is the order21 Sylow normalizer by the verified orbit size.

In the Q case K'=Q(q), q²=-7, use the integer basis 1,tau=(1+q)/2. Each rational prime split in K' and M yields two evaluations at q=±sqrt(-7) modulo p. If h=a+b tau, norm a²+ab+2b²≤(7R³)² implies coefficient bounds |a|,|b|≤2·7R³. Reconstruct the two rational integer coordinates using paired modular residues and CRT. In the Gaussian case K'=Q(i,q), the quadratic discriminants -4 and -7 are coprime, so O_K'=Z[i,tau]. Write h=A+B tau. From its two q-conjugate complex values of absolute value≤Z one has |B|≤2Z/sqrt(7), |A|≤2sqrt(2)Z/sqrt(7), so both Gaussian coordinate moduli≤2Z. Each split Gaussian prime ideal supplies the paired q residues, giving A and B modulo that ideal. Gaussian CRT with modulus norm greater than four times the squared coordinate disk bound uniquely recovers each. The same reasoning applies to every octic resolvent coefficient. All computations use exact integer and finite-field arithmetic.

## 2. Sign descent over K without normal closure

Let M/K be the actual full PGL projective splitting field, N=Gal(M/K'). The relative degree8 field F'=M^H with H a Sylow7 normalizer in N of order21 has a K-automorphism of order2, induced by the quotient of its normalizer in PGL (order42) by H. It fixes K and flips q. Its fixed subfield F/K has degree8 and is the desired stem field. The field F'/K' has no nontrivial automorphism because H is self-normalizing in N. Hence the sign-flipping involution on F' fixing K is unique.

Computationally form only the degree16 or degree32 absolute field F' by rnfequation, not M. Obtain its exact field automorphisms; choose the one fixing K (including i for the Gaussian control), sending q to -q, and check it squares to identity. Use the trace of an explicit generator and its conjugate. If that trace does not generate an octic, use traces of powers or a general linear combination; the fixed subfield is spanned by such traces in characteristic zero. The polynomial obtained from the trace (degree8 over K) is reduced by polredbest/rnfpolredbest. The Gaussian implementation extracts the relative polynomial by factoring the absolute polynomial over Q(i) and exactly identifying the factor vanishing for the chosen i embedding. Only after this inverse is completed do the comparison scripts read the original P8.

## 3. Two exact controls

The Q input is one reduced degree7 sibling from v426, over Q(sqrt(-7)). The first rational split prime, using both q embeddings, reduces the 30 Fano markings to exact invariant 13−3 tau. Four CRT primes reconstruct the relative octic; 16 held-out primes verify every coefficient. The absolute stem field degree16 has exactly2 automorphisms. The sign-fixed field has reduced polynomial
    x^8−2x^7−14x^6+56x^5+280x^4−2044x^3+5068x²−5632x+2304.
Posthoc nfisisom and polredbest verify exact agreement with the original Q octic.

The genuine Q(i) input is one sparse septic from v426, over Q(i,q), converted from the w=i+q basis to 1,i,tau,i*tau. The first split Gaussian ideal with paired q embeddings determines the Fano invariant 0 uniquely. Six prime ideals reconstruct its relative octic by Gaussian ideal CRT; 29 held-out ideals verify every coefficient. The absolute degree32 stem has exactly2 automorphisms. The unique sign involution fixes i and flips q. Its fixed degree-eight field over Q(i) reduces exactly to
    x^8+2ix^7+14x^6+(28i−42)x^5+(−63i+7)x^4
      +(14i+84)x^3+(42i+56)x²+(40i−54)x−3i−52,
which is exactly the independently computed rnfpolredbest of the original Gaussian octic.

This verifies the arithmetic bridge septic→relative octic→original base. The previously existing P8→Klein trace quartic algorithm applies once that field is known, using any separating marking invariant. Thus the finite septic Hecke search theorem can now feed the full inverse at this stage. No claim is made that the search for arbitrary inputs is fast or that the higher-genus rational-point problem has been solved.

## Replay

Copy v424, v425, v426 to bianchi-mod7-axis-quartic, bianchi-mod7-gaussian, bianchi-mod7-septic and this release's inverse files into bianchi-mod7-septic-inverse. Run v426 or use its verified reduced-septics.gp. Install Python 3/SymPy and PARI/GP. Set GP to your executable. Then run

    bash bianchi-mod7-septic-inverse/run.sh

The original octic files are used only in the two terminal comparisons.

The independent clean replay recovered all fifteen inverse outputs byte-identically. Both sign-descent proofs and numerical/CRT bounds were reviewed independently. The optional subdirectory gaussian-jmap-addendum contains an independent checked normalized j-map on the v425 Gaussian quartics and its posthoc reference-j fiber. To replay it, copy those files into the v425 working directory bianchi-mod7-gaussian after regenerating compact-data.gp, and follow JMAP.md. The exact primitive covariants and complete degree168 field-rational fibers were independently replayed byte-for-byte. The reference j is used only in the final validation, not to construct the maps or in the actual septic-to-octic inverse.
