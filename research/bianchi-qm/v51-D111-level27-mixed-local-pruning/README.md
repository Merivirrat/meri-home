# v51 — D111 level 27: four genuine realizations, mixed ordinary/supersingular dyadic index constraints

28 December 2026 (UTC+8). Independent arithmetic, residual-ray and bounded discovery replays succeeded. The four pinned source rows were independently checked as part of v46.

## Result

Let K=Q(a), a²−a+28=0 (discriminant −111). The curve

  E: y²−(a+1)y=x³−3x+5

has conductor P₃³=[9,3;0,3] at the ramified prime over 3,
Kodaira type IV*, local minimal discriminant exponent 9,
and good reduction everywhere else. It realizes
2.0.111.1-27.1-d. Its twist by 3a+1 realizes a;
conjugate E^sigma realizes c, and the conjugate twist by
4−3a realizes b. The exact conductor and all100 signed
Hecke entries for every one are verified, with strict global
Faltings–Serre comparison below.

At the two split dyadic places, good reduction traces 1 and2
give ordinary and supersingular reduction, respectively.
Thus E and its conjugate are not geometrically isogenous,
so these are genuine non-base-change elliptic realizations.
At a good ordinary dyadic prime, characteristic discriminant
−7 is nonsquare mod5, giving irreducible E[5] and independent
forward modularity by Caraiani–Newton, arXiv:2301.10509v4,
Theorem 7.1. At a good prime of norm7 with trace0, the
Frobenius discriminant −28 is a square in Q2, giving a split
rational trace algebra for the target's 2-adic representation
(as in D183d and D18327). This supplies the Q2-valued target
representation without a p-adic-place local-global preprint.

Source rows for a,b,c,d: John Cremona's `newforms.111.1-1000`,
blob 528b37d988d4994209d994e4f9d3667197de88cf, lines27–30.
All four are in the pinned missing_curves catalogue status −1.
This is a construction of the four indicated missing geometric
objects, not a universal conjecture proof.

## Residual field and local normalization

Exact sign/cubic-ray enumeration for each target supplies one
S3 field, no cyclic C3 possibility. The sign field for a,d has
δ=11a+89; conjugate for b,c. The relative residual cubic is

  f=x³−(a+1)x²+(a−5)x−a+5,

absolute polynomial P=x^6−3x^5+21x^4−33x³+90x²−96x+48
with embedding
  a=(-6α^5+13α^4−110α³+96α²−336α+203)/31.
Its class number is 8 and absolute discriminant −590816592,
relative discriminant norm 432. The exact sign identity is
  disc(f)=(11a+89)(a/4+1)^2.
All 97 stored good odd-prime parities are checked in both
embeddings; uniqueness from the complete ray enumeration
identifies the actual residual S3 representation, not just a
hypothetical elliptic possibility. The ray modulus at 3 uses
the complete cubic-character upper bound from unit logarithms;
no geometric dyadic pruning is needed for uniqueness.

Write β=uα+vα². Now Tr(α)=a+1, so the relative index factor is
  γ=u+v(a+1−α).
S consists of primes of C over 2,3; both C and K have
trivial S-class groups. For the local calculations label the
four C primes S1..S4, with (p,e,f, a residue, α residue):
  (2,3,1,0,1), (2,2,1,1,0), (2,1,1,1,0), (3,6,1,2,0).

At a≡1 dyadic prime the local α cubic has a rational singleton
and a ramified conjugate pair, but all three α roots reduce
to zero: a simple-root/double-root mod2 test alone would not
give the index distances. Here is a certified Hensel calculation.
The chosen root a≡85 mod2^10, since
  85²−85+28=7168
and derivative 169 is odd. Evaluating f at2 gives
f(2)=−3a−1 of valuation8, and f′(2)=3−3a of valuation2.
By the strong Hensel lemma there is the singleton root r with
v2(r−2)≥6 and v2(f′(r))=2. The two other roots are locally
conjugate, hence the cross distances from r have equal valuation
κ. Their product is f′(r), so 2κ=2, κ=1.
Since the discriminant valuation is8, the pair distance λ
satisfies 4κ+2λ=8, hence λ=2. At good ordinary β the cross
distances have valuation −2 and pair distance 2; in the
relative ramified quadratic C prime the cross index factor
therefore has valuation 2(-2−1)=−6, and at the singleton
the pair index factor has valuation 2−2=0. Up to common
base scaling this yields v₂(γ)−2v₃(γ)=−6, where subscripts
here denote C-prime indices.

At a≡0 dyadic prime the cubic C/K is totally ramified of
degree3, so all α root-pair differences have equal valuation
4/6=2/3 (disc valuation4). The good supersingular β has
completed-square cubic Newton slope −2/3, as the base dyadic
field is unramified, and minimal discriminant unit (cubic
disc valuation −4). Transitivity makes all pair distances
−2/3. Consequently γ has normalized C-valuation
3((-2/3)−(2/3))=−4, which is congruent to2 modulo3.
A base scalar shifts this by a multiple of3, so normalize
v₁(γ)=2. This constraint is exact, not just a bound.

At P₃, the local cubic is totally ramified degree3 and
disc(f) has valuation3. The additive exponent-three lemma
of [v50 D18327](../v50-D183-level27-additive-pruning/) applies: potential multiplicative odd-prime
conductor exponent cannot be3 (quadratic ramification tame),
and Ogg + potentially good Kodaira component counts give
D∈{3,4,5,7,9,10,11}. Transitivity gives
v₄(γ)=(D−3)/2 before base scalar shifts, forcing D odd.
Thus t=v₄ mod3 gives t0→D3/9, t1→D5/11, t2→D7.
The actual curve below has D9, IV*, in the predicted t0 branch.

The certified base S-unit valuation HNF in order
(a≡1 dyadic, a≡0 dyadic, P₃) is [8,1,4;0,1,0;0,0,1].
After normalizing v₁=2, v₄=t∈{0,1,2}, v₃=r∈[0,7],
the indices satisfy v₂=2r−6. The C S-unit matrix is
[8,1,1,4;0,1,0,0;0,0,1,0;0,0,0,1]. The first unit exponent
is (8−3r−4t)/8, forcing exactly three normalized cosets:

| t | r | S-unit exponents |
|---:|---:|---|
|0|0|(1,−6,0,0)|
|1|4|(−1,2,4,1)|
|2|0|(0,−6,0,2)|

The modular linear condition γ∈K+Kα, unit exponents
[-100,100] each in the three cosets, gives exactly one
modular and exact hit among 121203 combinations:
  γ=(-8+2a+(-4−a)α)/16.
Taking u=16−4a, v=4+a after multiplying by16 gives β and
cubic coefficients
  (4a−32, −128a+256, 256a+1024).
Exact 16-class quadratic twist enumeration gives d=5−a for
the d target, and the integral CRT Weierstrass coordinate
change [u,r,s,t]=[8,16−16a,0,−256a−256] yields the displayed
small model. This is a coordinate transformation, not another
twist. The bounded discovery search does not prove completeness
for unbounded S-unit exponents; the found model is proved
by the exact arithmetic and global comparison.

## Strict global comparison

The split-Q2 Frobenius witness, rational traces and standard
trace algebra argument provide rank2 representations over Q2.
The exact complete S3 residual fields are common to the
candidate and target at each K embedding. In C with primes over
2,3 the S-class group is trivial and Kummer dimension 7 (two
fundamental units, −1, four S-prime generators). In K the
dimension is4. The exact relative norm squareclass matrix has
rank4, so the norm-square kernel has dimension3.

The first embedding has linearly independent degree-two
prime quadratic residue rows on that kernel at
(p,a residue)=(5,4),(7,0),(17,3); the conjugate embedding at
(5,2),(7,1),(17,15). Both have rank3. All corresponding signed
Hecke values, and all100 entries at both embeddings and twists,
have been checked. Apply the S3 Faltings–Serre discrepancy
argument furnished in the [v49 D183 second-orbit proof](../v49-D183-second-level61-orbit/):
scalar discrepancy trivial/sign is removable, W discrepancy
factoring S3 is a coboundary, and a nontrivial W image on the
residual kernel produces an S4 extension. Its norm-square
quadratic character over C must have a nonzero bit on one of
the full-rank degree-two tests. Such a bit forces a trace
difference at the underlying transposition Frobenius by
δ(g²)=cU and tr(δ(g)U)=c for the residual transposition U,
contradicting exact signed trace agreement. Hence no
discrepancy persists at any precision, yielding globally equal
characters. No Bianchi dimension assumption and no July2026
p-adic-place compatibility preprint is used.

## Reproduction

Run from this directory (PARI/GP 2.17.2):
  python3 restore-input.py --manifest d11127-source-manifest.json
  gp -q -f d11127-residual-replay.gp
  gp -q -f d11127-replay.gp
  gp -q -f -s 100M d11127-index-local-sieve.gp
The generated d11127-data.gp is a private local restored source
input, not a distributed file. The source metadata pins and
per-row cryptographic digests permit full reproducibility from
the public Git blob without publishing bulk upstream traces.
The key reusable improvement is the local derivative-based
correction when an integral cubic is not maximal at an
ordinary dyadic place, combined with the exact SS and
additive conductor constraints.


The derivative-based correction for a nonmaximal cubic with all residue roots coincident is the additional local practical step; Hensel's lemma itself is classical. No global priority or general Eichler–Shimura proof is asserted. Independent replay verified all four exact residual alternatives and both norm-kernel rank-three tests, and the unique 121203-tuple discovery hit. The four missing level-27 labels were absent from the earlier 61+10 project-priority comparison.
