# Conditional complete rational-point classification over Q(i)

For the genuine direct Gaussian Klein control C, **if
rank Jac(C)(Q(i))=2, then C(Q(i)) contains exactly the two
known points [0:1:0] and [-1:1:1].** The hypothesis is not
established here. We have unconditionally shown the rank is
at least 2 in the companion Gaussian-rank package. This is
a conditional point classification, not an unconditional
point count and not a proof of the rank hypothesis.

Use the explicit independent rational divisor classes G0,G1
from bianchi-klein-gaussian-rank. Our exact finite-layer
section-space arithmetic uses their globally defined degree
three residual R, with equation
 5x³+(2+i)x+4(1+i)=0, y=x².
At both p=13 completions this is an integral monic cubic,
and the 5P0 padding is disjoint. At p=5 use projective
R=[s:1:s²], 4(1+i)s³+(2+i)s²+5=0, which has unit leading
coefficient at both primes above5. The 5P1 padding is disjoint
because P1 is not on R modulo either prime (check the cubic).
The p5 companion folder swaps x,z so that the highest
monomial has unit coefficient in both charts (one unswapped
coefficient x⁴ is zero mod5 at i=3). Model and divisor
coordinates are swapped together. The two base points and
their intrinsically labelled divisor classes are unchanged.
See v430–v431 for exact KM group arithmetic and the joint
coefficient criterion.

For each of the two 13-adic places use actual tangent bases
and normalized logs of each generator multiplied by the
local reduction cardinality N: 2198 for i=5, 2744 for i=8.
(The common multiple is not needed, as the scalar changes
both sides of each local coefficient equality.) The two
local coordinate matrices are respectively
   (6,4,1),(5,5,2)
   (2,5,3),(11,5,3)    modulo 13.
They are independently rank two; sat13.py additionally checks
all nonzero combinations by exact group equality in the
formal kernel. Hence G0,G1 are 13-saturated without any rank
hypothesis. By smoothness and noncollinear tangent evaluations,
the 2197 actual formal kernel classes in formal.py enumerate
the entire rank-three finite kernel; coordinate matching
is unique. All 14 residue disks per place have exact affine
log data, recorded in formal13-5.log and formal13-8.log.

Under the rank-two hypothesis, G0,G1 have finite index
prime to13, and any rational point gives a common coefficient
pair modulo13 at the two completions. The joint first-layer
test (joint.py) leaves only three tuples:
  (0:1:0),(0:1:0)            pair (0,0)
  (1:11:6),(1:12:12)          pair (3,1)
  (1:12:12),(1:12:12)         pair (0,1).
Each permits exactly one joint parameter digit vector, which
proves transversality of the joint first-layer system, so
there is at most one rational point per joint tuple by the
integral log argument. The first and last are the reductions
of P0 and P1. This is a joint two-place statement; one local
embedding alone contains exceptional disks.

For the possible third point, its coefficient (3,1) modulo13
determines its projected Jacobian reduction at (5,i−2):
#J(F5)=156=12*13, so multiply classes by12 to project onto
the 13-primary subgroup of exponent13. The complete finite
point comparison remote.py finds that only (1:2:3) at that
place has this required reduction. In p5's swapped coordinates
that is (1:4:2). However the companion bianchi-klein-gaussian-p5
joint sieve, at the two primes above5 with orders156 and216,
has independently rank-two normalized logs at each prime
(hence 5-saturated). When the global rank is two, the joint
5-adic coefficient compatibility allows at i=2 only the
swapped residue points (0:1:0), (1:1:2), (1:1:4), (1:4:1).
None is (1:4:2). Thus all possible extra points are excluded
by these exact **cross-prime** conditions. cross.py asserts
the disjointness, and the known P0,P1 are unique in the
remaining 13-adic tuples. Both rank hypotheses are the same
rank-two assumption; nothing requires the full subgroup index
to be one.

The small-degree divisor experiments are distinct from this
conditional theorem: a bounded line search (140,041 distinct
lines) gives two quadratic factors from the line y=x+1+i,
and a quadratic residual to the tangent y=(1-x)/2 at P1.
Their normalized mod13 class coordinates do not yield a
third independent direction: (9,12) and (5,11), respectively,
at both embeddings, the latter explained by the tangent
divisor relationship H−2P1. No bound on higher-degree divisor
generation is claimed.
