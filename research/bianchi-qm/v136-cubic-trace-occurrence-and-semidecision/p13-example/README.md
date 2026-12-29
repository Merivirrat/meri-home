# Worked p13 local test in the v134 conic-quartet family

This example is only an exact local factor computation, not new
global geometry. It uses v134's exhaustive regular local screen
of the fixed quartic Z(t) at the degree-one prime p=13,b=12 of F0
(the known v36 QM6 Asai+ reference has t1=11,t2=121,t3=−4246,
determinant −1). There are 233 configurations with the first three
rational cyclotomic-complement power-sum profiles.

The v135 exact orientation formula gives 66 with det(M)=-1
and 167 with det(M)=+1. Running the sign-corrected cubic trace
condition from v136 (epsilon=det(M)*det(W)) with either target
quadratic sign accepts all 233; it is not a sufficient global
test at one prime.

For the 66 det(M)=-1 configurations, the entire degree-eight
characteristic polynomial is determined by traces 1..3 because
orthogonal anti-reciprocity forces e4=0 and determines the
remaining coefficients. All 66 factor exactly as one of the
two signed target quartics times p-scaled cyclotomic factors
of degree four; there are eight distinct complete degree-eight
polynomials. This is an explicit demonstration both of the
availability of local candidates and why such complete local
factors alone cannot establish a global comparison.
The 167 det(M)=+1 configurations require fourth-power information
for the complete local polynomial; they are not certified as
full local matches here.

Replay orientation_filter_p13.py and anti_reciprocal_local_factor.py
on the local_p13_s3_survivors.txt supplied from v134. All character-
sum input is computed in the independent v134 finite-field scripts.
