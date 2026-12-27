# Twenty exact CM Bianchi elliptic realizations

These 20 frozen v46 metadata labels have now all been reconstructed
and strictly compared. They previously lay outside the 48 genuine
labels because their catalogue CM indicators were nonzero. The
metadata alone is a finite heuristic; the proofs here do not assume
its correctness. The curves are CM twists of three explicit rational
elliptic models:
```
M=Q(sqrt(-2)):  [0,0,0,-30,56], j=8000, conductor 2304;
M=Q(sqrt(-7)):  [1,-1,0,-2,-1], j=-3375, conductor 49;
M=Q(sqrt(-11)): [0,-1,1,-7,10], j=-32768, conductor 121.
```
The generalized Weierstrass coefficient convention is
[a1,a2,a3,a4,a6]. The exact small K-quadratic twists are recorded
in models.json. All are automatically modular by rational elliptic
modularity, cyclic base change and quadratic twisting.

The direct theorem in [the v56 dihedral realization note](../v56-dihedral-geometric-realization/README.md) gives the mathematical
framework for rational weight-two dihedral forms: class number of
the inducing imaginary quadratic M at most two, and explicit
elliptic or restriction-surface realization. The current concrete
examples all have h(M)=1 and M-units {±1}. The theorem is a direct
derivation not assuming a specified classical J0(N) extra-twist
factor; related CM class-number-one/two results were already known
in Cremona's 1992 paper and subsequent work, so no worldwide
priority is claimed.

## Exact construction and comparisons

The source manifest is a subset of the pinned v46 source
manifest. model-replay.gp verifies all 20 explicit conductor
ideals and all stored good signed Hecke traces. The
twist-pairs.gp solver independently enumerates every
K(S',2) class supported on primes dividing the fixed rational
CM elliptic conductor and target level. Sign equations at
good odd primes with nonzero trace cut this finite vector
space to a list, after which exact conductor and all good
signed trace tests leave exactly two classes for each target.
Their ratio is M's discriminant squareclass, proved by an exact
square test, so their curves are isogenous via the ordinary
CM self-twist. No bounded height condition is placed on this
finite squareclass enumeration.

The 20 exact identification methods are as follows:

| Field / level tags | Count | Method |
|---|---:|---|
| D1727 9.1/9.3-b; D1991 9.1/9.3-a | 4 | Ordinary S3 Faltings–Serre norm-square kernel rank 2/2 |
| D56 529.1/529.3-a; D456 9.1-a/b | 4 | Standard even-residual Livné full rank 14/14 |
| D1032 9.1-a/b; D1608 9.1-a/b; D776 9.1/9.3-a; D959 16.1/16.5/64.1/64.7-b | 10 | Exact CM self-twist by augmented ordinary Livné and direct CM classification, then exhaustive unique CM-twist orbit |
| D616 49.1-d/e | 2 | Independent two-prime principal Hecke outer-space rank, then exact self-twist ambiguity |

All residual arithmetic is independently checked from the target
coefficients, not from assumptions that the target is geometric.
rays.gp exhausts the cyclic-three and S3 candidates unramified
outside 2 and the target level. In the odd-residual CM−11 cases
there is a unique S3 residual extension, and cyclic-three is
excluded. In every all-even case both cyclic-three and S3
extensions are excluded, forcing residual trace zero globally.
This follows for any rational-trace semisimple target: a split
degree-two trace algebra gives residual GL2(F2), a division
quaternion trace algebra has maximal-order unit residue F4,
and a reducible rational trace has character values in a field
of degree at most two, as in the previous exact comparison
proofs. These exhaust every way an odd residual trace could occur.
Livné's theorem is valid over a finite coefficient extension;
no split Q2-model hypothesis is needed once globally even
residual traces have been established.

### Self-twist augmentation using ordinary Livné

This is a general reusable comparison trick, not an additional
p-adic-place compatibility theorem. Let rho have globally even
residual trace and fixed determinant, and let χ be a nontrivial
quadratic character unramified outside the permitted set S.
The target of comparison rho⊗χ has identical determinant.
For every element of kerχ, the two traces are automatically
equal, with no computation. The elementary abelian quotient
G=Gal(K(S,2)/K) is a surjective quotient, so each vector of its
hyperplane kerχ has a Galois representative on which these traces
are equal. Choose one representative for every vector of the
hyperplane; this is an existence argument, not a claim to have
computed any unrecorded target Hecke coefficient.

Add the actual stored Frobenius vectors outside the hyperplane
whose trace is zero. If the combined evaluation matrix on all
squarefree monomials of degrees 1–3 on G has full rank, it is
an ordinary noncubic test set for the two representations
(the arbitrary-element formulation of Livné's theorem). Thus
rho has the self-twist χ. The same principle can compare two
known χ-self-twisted representations by adjoining the entire
coset χ=-1 (both traces there identically zero); we compute
this rank too but do not require it when the classification and
finite twist solution space already identify the form.

For all CM targets, selftwist.gp checks that the squareclass
of M belongs to the certified K(S,2) basis and is nontrivial,
verifies its Frobenius value exactly at each good odd stored
prime, and checks zero traces on the χ=-1 coset. For 14 of
the 16 even targets the self-twist augmented rank is 14/14;
four of those also have direct comparison rank 14/14 and are
counted in the simpler direct category. For the other ten,
strong multiplicity one gives the actual automorphic CM
self-twist, and the theorem in [the v56 dihedral realization note](../v56-dihedral-geometric-realization/README.md) proves
that the target is a CM quadratic twist of the fixed rational
origin. The exhaustive two-class solution space in
twist-pairs.gp then proves global labelled identification.
No recent local-global compatibility at the coefficient prime
is invoked. The only two even cases whose self-twist rank is
13/14 are handled independently below.

### D616 principal Hecke certificate

At level (7), compute full relative dual homology in
characteristics 1000003 and 1000033. Use the trivial central
character operators and the integral principal Hecke operators
of the pinned source eigenvalues. The exact sequential
outer-space dimension chain in either prime is
```
286 -> 177 -> 108 -> 10 -> 5 -> 5 -> 1.
```
For clarity, the outer-space method gives an upper bound on
the rational common eigenspace by reducing its saturated
integral dual-generator lattice (edge/face/Hecke equations).
At each step the prior modular basis S has identity pivot rows.
For a genuine common eigenvector Sv the necessary equation is
(P_piv T S−lambda I)v=0. This is the directly computed
projected Hecke matrix. The exported shifted matrices and kernel
bases independently certify the upper bound by exact modular
rank and nonzero minors, nullspace identity, and basis
composition checks. The final dimension one means that the
known modular candidate and target have the same entire
principal Hecke character.

Cremona–Thalagoda–Yasaki, arXiv:2502.00141v2 Theorem 3.1,
then implies that they differ by an unramified quadratic
character (their central characters are equal). Here the
nonzero-trace genus vectors span a subspace of dimension one
in the two-dimensional genus group; its annihilator has
dimension one. The exact biquadratic calculation shows
disc(K(sqrt(-2)))=disc(K)^2, so the nontrivial CM quadratic
character is unramified over K, and all nonzero target traces
are at primes where it is trivial. It is therefore exactly
the unique possible nontrivial ambiguity. The candidate CM
curve already has that self-twist, so it leaves the full
eigensystem unchanged. This proves the two remaining labels
without a dimension-table completeness assumption.
principal-groupcheck.gp proves the group assertions and
the two-prime rank metadata are in rank-certificates.json.

## Reproduction

Run with PARI/GP 2.17.2 or compatible:

```
python3 restore-input.py
gp -q -f -s 500000000 model-replay.gp
gp -q -f -s 500000000 twist-pairs.gp
gp -q -f -s 500000000 rays.gp
gp -q -f -s 500000000 s3.gp
gp -q -f -s 500000000 selftwist.gp
gp -q -f -s 500000000 principal-groupcheck.gp
```

For the two-prime principal calculation, compile
principal-restricted.cc with public bianchi-progs release
20261210 and eclib20261210. In the bianchi-progs code directory copy principal-restricted.cc and append a Makefile target (recipe starts with a tab):
```
principal-restricted: principal-restricted.o $(OBJS)
	$(CC) -o principal-restricted principal-restricted.o $(OBJS) $(LFLAGS)
```
Configure the arithmetic dependency paths via Makefile.local, then use `make SCALAR_OPTION=4 principal-restricted`, as for the upstream moreap target. Then run
```
python3 run-principal.py --exe /path/to/principal-restricted \
    --code-dir /path/to/bianchi-progs/code
```
The independent Python matrix verification uses NumPy.
The two raw principal matrices are intentionally regenerated
locally; compact rank metadata and logs are included.

Source handling: the original public pinned trace arrays are
not redistributed. A transient HTTPS raw-fetch error can be
handled by `restore-input.py --blob-dir DIRECTORY` with
local copies of the identified public Git blobs; the exact
SHA-1 object hashes and SHA-256 row trace digests are checked.
The files private-source.json, models-data.gp, rays-data.gp,
twist-data.gp, local-blobs/, and principal-local/ are generated
local inputs and not for publication.

References:
* The direct theorem and prior CM literature are cited in
  [the v56 dihedral realization note](../v56-dihedral-geometric-realization/README.md).
* Livné's comparison theorem, e.g. Kedlaya, Weil cohomology
  notes, theorem 10.2.4, arbitrary Galois-element formulation.
* Dieulefait–Guerberoff–Pacetti, Math. Comp. 79 (2010),
  1145–1170, Faltings–Serre comparisons.
* Cremona–Thalagoda–Yasaki, arXiv:2502.00141v2, Theorem 3.1.
