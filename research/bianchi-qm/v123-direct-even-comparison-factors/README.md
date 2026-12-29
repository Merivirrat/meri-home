# v123 — Independent direct full factors for the entire even-depth comparison set

30 December 2026. Further audit of the candidate proof v121.
The abstract finite comparison argument of v122 emphasizes
that the equal-squared-trace test set E1 at p=101,137
suffices at **every** even depth, not merely depth P².
We therefore directly count the second-extension character
sums of the same v112 model at all six b-places of these
two primes. In v114 p101's full factor was deduced by the
spinor-norm square constraint and unique bounded
factorization; p137 was directly counted by the NTT
algorithm. This new direct calculation is independent of
both deductions/counting algorithms.

For each b root over p, reduce all 28 expanded homogeneous
sextic coefficients from global_models.json. Work in
Fp²=Fp[i], i²=2 at p101, i²=3 at p137 (nonsquares).
Compute the complete projective character sum using
straightforward exact Horner evaluation of the sextic,
enumerating every affine pair (X,Y) in Fp² with W=1
and both boundary charts. This is integer arithmetic:
quadratic character is the Legendre symbol of the
finite-field norm. OpenMP only changes the reduction
order of integer sums.

Results:
    p    b       S2          t2=S2−2 p²
    101  35      26963       6561
    101  79      26963       6561
    101  88      26963       6561
    137  84      37862       324
    137  91      37862       324
    137  99      37862       324

The v112 first trace equality after scalar twist is
t=121 at p101 and t=−256 at p137. The scalar twist
does not affect t2. Hence e2=(t²−t2)/2 is exactly
4040 and32606, respectively. The two spin trace
squares are the roots of
    X²−(e2/p+2p)X+t²,
namely (121,121), (256,256). This gives E1 by direct
extension-field counts, with no need to infer its
full factors using the Hasse-bounded factorization
lemma of v114. The integral divisor trace removal is
the same proven two-axis calculation as v112.
The six degree-one b-places times the two embeddings
of K yield the 12 exact rank7 rows in v121's compact
even Kummer certificate.

For every even discrepancy n=2k, the unordered
squared spin trace pair must be exactly the equal
target pair at every E1 place. Thus both individually
coincide without needing to choose between labels or
use the E2 valuation-one unequal traces. Since the
residual projective order is4, the trace derivative
on the tracezero even grade is injective; the rank7
rows kill the even discrepancy at all k. E2 remains
a separate check but is unnecessary. This simplifies
the proposed full proof and removes a possible label
concern. The candidate full comparison remains under
the further independent model review requested by
the owner; this direct calculation is already verified.
