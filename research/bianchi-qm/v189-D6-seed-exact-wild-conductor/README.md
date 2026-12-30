# v189 — Exact dyadic conductor of the D6 genuine Bianchi seed by the odd-ramified residue character

This completes the seed level in v188, without relying on a dyadic stable reduction chart or an unproved conductor guess. The seed is the explicit v186 curve at m=1+i, whose automorphy was proved in v188. Its rank-two conductor has exact dyadic exponent14 and total norm 2,959,360,000. More generally the argument provides a finite ray-character method for residue-detected wild conductor in full rational quaternionic division settings. No claim of worldwide priority or a named catalogue label.

## 1. Odd-prime conductor

Use the precise odd-prime local charts in v188. At both split primes of 5 and at i=13 over17, two separated triple clusters each of depth1/2 yield two smooth elliptic components after the tame extension lambda^4=p. The inertia generator lambda→i lambda sends the scaled cubic coordinate z→−z and Y→iY (up to the analogous inverse sign), no invariant H^1. So for the rank2 system the conductor exponent is2 at each of the three primes. At split 17 i=4 smooth, both split primes at13 have good Jacobian after the explicit twist/model normalization, all remaining odd primes good including3. Odd conductor norm5^4*17²=180625. Exact finite local data in v188 odd.gp. These are not inferred from discriminant valuation alone.

## 2. The mod-3 division residue character

At the ramified coefficient place 3, full B6 and full K-defined endomorphisms mean the rank4 Q3 Tate representation is a rank-one module over the quaternion division algebra B6⊗Q3; its commuting Galois action lies in the opposite division algebra's multiplicative group. The determinant of the rank2 constituent after a quadratic splitting extension is the reduced norm, cyclotomic (same polarized multiplicity argument as v188). The compact Galois image lies in the units of the unique maximal local order. Reducing modulo its radical gives a continuous **abelian character**
 theta:G_K→F9^*.
At a good place away from3, Tr_{F9/F3}(theta(Frob))=a_v mod3 and Norm_{F9/F3}(theta(Frob))=Nv mod3, by reduction of reduced trace/norm. Fix gamma=1+i in F9 with i²=−1, of order8; its successive traces for gamma^k, k=0,...,7, are [2,2,0,2,1,1,0,1], norm=(-1)^k.

There are only finite possibilities for theta by class field theory. At the dyadic prime P2 of Q(i), cyclotomic mod3 is unramified, so theta on inertia has values in norm-one group of order4. The fourth-power map on units U3 (p-adic log on Q2(i), v_{1+i}(2)=2) has image U7; hence its conductor exponent is at most7. At3 and at the odd bad primes5 and17(i13) theta is tame, since its entire image has order dividing8 and those residue characteristics are odd; exponent≤1. It is unramified elsewhere. Thus theta factors through the ray modulo
  m=P2^7*(3)*(5)*P17(i=13),
HNF [4080,2520;0,120]. This is a **bound** initially, not an assumption on the true conductor.

## 3. Exact ray-character exhaustion, independent trace generation

GP certifies the Gaussian base class group and ray group
  R.cyc=[16,8,4,4,4,4].
The order-dividing-eight characters are vectors v modulo8 with v_j R.cyc_j≡0 mod8, so exactly 16384. From the actual compact descended sextic, traces.py independently counts all smooth split good finite-field reductions p<700, omitting coefficient place3 and odd bad support 5,13,17 conservatively. This uses only the v186 seed formula, not any catalogue coefficients or a presumed conductor. There are 112 split-prime data rows. For each prime ideal selected by the actual root i modulo p, GP computes ray logarithm ell=bnrisprincipal(R,prime,0). If k=v·ell mod8 the necessary trace/norm tests above are exact F3 congruences. First twelve row count sequence:
 4096,1024,256,64,32,16,8,8,4,4,4,2.
The remaining100 rows preserve exactly two characters:
 v=[2,1,2,2,6,2],
 v^3=[6,3,6,6,2,6].
They are the same residue character up to automorphism of F9. HNF of their common integral kernel is
 [4,3,3,3,1,3; 0,2,0,0,0,0; 0,0,1,0,0,0; 0,0,0,1,0,0; 0,0,0,0,1,0; 0,0,0,0,0,1].
PARI bnrconductor applied to this exact kernel returns the full modulus m, in particular idealval at P2 is **7 exactly**. Since the actual residue character had to appear among these finitely many candidates, this is a proof of its exact conductor, not an inference that finite Frobenius matches establish an arbitrary characteristic-zero representation. Native and root computations use independent exact finite point counts and norm/trace ray filtering.

## 4. Exact rank2 wild conductor and level

At dyadic place A has potentially good reduction by the full division QM toric-rank obstruction used in v188, so the 3-adic inertia image is finite. Every strictly positive ramification subgroup has finite 2-group image in the local division-order units. The kernel of reduction to F9^* is pro-3, so restriction of theta to such a 2-group is faithful. In particular the rank2 representation is nontrivial on a positive ramification subgroup iff theta is nontrivial. For any nonidentity element g of the division algebra, g−1 is invertible, including after splitting the algebra; hence any subgroup containing such an element fixes no nonzero vector of the two-dimensional constituent. Thus for each positive upper ramification level its codimension of fixed vectors is **twice** the one-dimensional character's. The same holds for inertia itself, since theta is ramified. Swan(r)=2 Swan(theta) and Artin conductor a(r)=2+2(a(theta)−1)=2a(theta). This conclusion works regardless of whether a tame 3-group is lost in the residue map, because the character is already nontrivially ramified. Consequently at P2, **a(r)=14 exactly**. No classification of dyadic stable reduction or scalar twist assumption is needed.

The rank-two conductor ideal is P2^14 times the squares of the two primes over5 and P17 with i=13. Its norm is
 2^14 * 5^4 * 17² = **2,959,360,000**.
For the automorphic representation of v188, this is the geometric rank-two conductor, and with the usual proven GL2 local-global compatibility at distinct residue characteristic (purity) the corresponding automorphic level; if discussing a database level label, verify that normalization and availability separately. It is far beyond the sole pinned Q(i) newform file newforms.1.1-100000. We do not claim absence from every other source.

The oracle generalizes when a full rational division QM system has potentially good reduction at a place of residue characteristic p and a different ramified coefficient place ell, so reduction's pro-ell kernel detects finite wild p-groups faithfully. A finite ray search may pin the reduced abelian residue character and thereby the exact wild Artin conductor; if inertia residue is trivial other arguments may be needed for the tame term.

Reproduce: `python traces.py > rows.json`; `gp -q ray.gp` (actual seed-generated traces, no copied external Hecke array). See v188 odd.gp and v186 descent.py. Independent root and native 6.2 exact results.