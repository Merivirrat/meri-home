# v429: exact rank two on both level-7 Klein controls and four explicit curve points

Read [main proof and arithmetic report](bianchi-klein-q-chabauty/README.md). The v428 Q benchmark now has:
- [A local 7-adic quotient refinement](p7-refinement/P7.md) giving rank at most two for both paired Klein twists.
- [Exact independent divisor classes on the direct twist](bianchi-klein-q-generators/README.md) and [on the reverse twist](bianchi-klein-q-anti-generators/README.md), proving exact rank two on both. Clean independent replay checked nine generated files per orientation byte-for-byte.
- Torsion-freeness and a rigorous small-prime Chabauty/Strassmann upper bound of eleven Q-points each. Exhaustive primitive point search through small-model height 10000 finds precisely two points on each model. This is NOT a complete enumeration of all rational points.
- An explicit reverse 7-congruent partner of 92b1 with conductor 686519210084, verified both by the modular point and exact degree-eight projective field isomorphism and finite quadratic scalar character isolation. Independent j, conductor and lift audit supplied. We have not found a previous match in a limited literature search, but this is not an absolute priority claim.

## Replay

Place each named package as its own directory at the common workspace root. For p7-refinement, copy p7.gp to the existing v428 bianchi-klein-fano-selmer directory and replay after v428. Run the two generator scripts separately; run bianchi-klein-q-chabauty/run.sh after v424 has regenerated its degree-42 moment table. A clean independent replay of the entire chabauty package reproduced nineteen generated files byte-identically. The partner audit reads only the original source covariants and exact anti transformation and can run separately.

We use Q control curves here, not a new proof of general Bianchi occurrence. The high-conductor curve is a concrete large-conductor congruence example; the next work is actual p-adic rational-point classification and extension to the genuine Q(i) control.
