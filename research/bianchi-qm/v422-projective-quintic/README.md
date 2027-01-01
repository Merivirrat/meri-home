# Source-Hecke reconstruction of the projective quintic and the degree-twelve vector-class field

This adds the missing source-field stage to the verified level-5 Paley
construction and the D3 end-to-end mod-25 inversion. In the actual
control, the signed Hecke coefficients alone select a quintic in a
bounded polynomial box, and a cyclic Lagrange resolvent reconstructs
the exact vector-class field required by the later inverse calculations,
**without ever constructing a projective or linear division splitting
field**. The recovered compact field input is byte-identical to the
previously supplied D3 input. Together the three packages therefore
give a genuine, complete Hecke-only benchmark from residual traces to
an actual level-25 parameter and curve.

Classical ingredients include the exceptional isomorphism PGL2(F5)=S5,
the outer permutation action on six synthematic totals (pentads), and
Lagrange resolvents. We give explicit finite arithmetic and a general
trace separation statement, not a claim of priority for these
classical constructions, nor a proof of occurrence at arbitrary depth.

## 1. Exact projective cycle data from normalized signed traces

Suppose r:G_K→GL2(F5) has full image and cyclotomic determinant,
where K is imaginary quadratic (so the determinant has full image).
The action on the six lines is the transitive S5 subgroup of S6.
On a set of six letters there are fifteen unordered perfect matchings
(three disjoint pairs), and six ways to partition all fifteen edges
of the complete graph into five perfect matchings. These six
partitions are the pentads. The ordinary action on pentads is the
outer degree-six permutation representation; restricted to the
transitive PGL2(F5) line action, it fixes one pentad and is faithful
on the remaining five. The companion group.py independently verifies
this by enumerating **all 480 matrices** of GL2(F5); the induced
permutation image has exactly 120 elements.

For a matrix M let tau=tr(M)^2/det(M) in F5 and epsilon=Legendre(det(M)).
Its degree-five projective cycle type is as follows (verified by the
same complete finite group calculation):
```
tau   epsilon     cycle lengths
0        −        1,1,1,2
0        +        1,2,2
1        +        1,1,3
2        −        1,4
3        −        2,3
4        +        1,1,1,1,1 OR 5.
```
Only scalar versus nontrivial repeated-eigenvalue unipotent is
ambiguous. For a good degree-one prime of K, tau and epsilon are
available from signed Hecke trace mod5 and norm. A squarefree
polynomial reduction gives the cycle lengths through its irreducible
factor degrees. If a model has repeated roots modulo a prime, we
conservatively do not use that reduction (its index may be divisible
by the prime, even if the field is unramified).

## 2. General exact trace-only elimination of distinct S5 fields

There is a useful finite termination statement independent of the
polynomial boxes. Let a target and a finite set of candidate projective
representations have full S5 image, with the same prescribed sign
character (the quadratic cyclotomic character at 5). If any two
have distinct kernels, Goursat's lemma and the normal subgroups of S5
show their joint image is exactly S5×_(C2)S5: the only other subdirect
possibilities are the full product (excluded by sign) or the graph of
an automorphism (same kernel; all automorphisms of S5 are inner).
Over the common sign kernel their images are independent A5².
For a finite family of pairwise distinct kernel fields the same
independence is joint: a subdirect product of nonabelian simple factors
whose pairwise projections are full is the full product, by the
inductive Goursat argument (any new nontrivial simple quotient of the
earlier product factors through one simple factor).

Consequently there is a Chebotarev prime with projective Frobenius a
3-cycle for the target and identity for every wrong candidate. Its
normalized trace-square is 1 on the target and 4 on every other
candidate. This test has no scalar/unipotent ambiguity. In particular
enumeration of good source traces terminates in a distinguishing
set for a *complete finite candidate list* (one common prime may
suffice existentially). We may restrict to absolute-degree-one
primes of K: positive Chebotarev density is unchanged by omitting
the higher absolute residue-degree primes, whose counting function
is O(sqrt(X)) for this quadratic base. Existing finite initial
Hecke samples do not by themselves certify that the list is complete.

An effective finite list exists under known finite ramification
support. Indeed the projective S5 splitting field determines its
unique isomorphism class of natural quintic subfield; outside S
that field is unramified. At a finite K-place v, any local étale
factor of relative degree ef≤5 has discriminant exponent bounded
by f(e−1+e v_K(e)). To see the local different bound, first remove
the unramified extension, and write the totally ramified extension
using an Eisenstein uniformizer polynomial. In its derivative at
that uniformizer different powers give distinct valuations modulo e,
so the different exponent is at most the leading derivative term
e−1+e v_K(e). Sum across factors. This bounds the norm of the
quintic discriminant in terms of finite S. At a semistable place
v not dividing 5 projective inertia is either trivial or order 5
unipotent (including scalar-twisted Tate type); in the latter case
tame inertia on the quintic is a 5-cycle, so its discriminant exponent
is exactly 4, otherwise 0. Effective Hermite enumeration of degree-five
relative fields with this finite discriminant bound, group S5 and
the prescribed sign field therefore gives a complete finite candidate
list in principle. Apply the trace separation above. The bound and
enumeration may be impractically large; the small depressed-polynomial
box below is explicitly not such an exhaustive all-field enumeration.

## 3. Actual blind quintic-box inversion over Q(w), w²−w+1=0

Input only the 412 signed source Hecke traces and conductor norm
145543303171453 of the genuine synthetic target E1 (source-signed.gp
from bianchi-from-hecke-mod25). Neither the
old residual field nor the target curve equation is read. They
are used later only for independent posthoc comparison.

For every split rational p≤127 in that source list, factor each
of the p² polynomials X^5+A X+B over F_p, recording its exact
(tau,epsilon) code from the table in §1, or wildcard for a repeated
polynomial. The table generator checks this via polynomial gcd
degree, not whether the returned constant gcd happens to be the
integer 1. Each table has at most 5p wildcard entries, also
checked by the compiled search. The actual chosen rows comprise
26 K-primes over 13 rational primes.

Exhaust the box
```
X^5+(a+b*w)X+c+d*w,   a,b,c,d in [-64,64].
```
Exactly 276,922,881 tuples are tested against the labels w mod p.
The number surviving the final 26 tests is 11. The full counts
of the successive filters are in search64.log. Of the eleven,
nine are **exactly singular** (zero characteristic-zero
discriminant), rather than alternative nonsingular quintic fields.
The two nonsingular polynomials differ by the sign of the constant
term and hence x→−x. Their exact relative reduction is the same
quintic
```
P5 = X^5−(5w+40)X−41w−36.
```
They are irreducible over K by exact factorization. Their degree-five
Galois group is S5: transitivity forces factor 5 in its order,
and squarefree reductions exhibit orders 4 and 6, so its order
is divisible by 60; nonsquare discriminant excludes A5. The
polynomial discriminant has squareclass 5, exactly verified.
The maximal-order relative discriminant ideal is
```
[88744503125, 70199790625; 0, 3125], norm 5^10*73^4.
```
The blind check only imposes the target E1 source support
(5,11,73,17599,936259) and conservative local bounds (norm
exponents ≤18 at 5 and ≤8 at the other primes), not this posthoc
exact discriminant or the historical E0 conductor. At 5, K/Q is
unramified inert and the local quintic different bound in §2 gives
exponent at most 9, hence norm exponent 18. At the other primes
the quintic local ramification is tame since the residue prime is
greater than 5; the exponent at each K-place is at most 4, hence
its total rational-prime norm exponent at most 8. The field's polynomial model has
an index at one additional source prime, so it is skipped at that
reduction: all **411** usable source Hecke rows through 3000
agree. The two relative reduction isomorphisms are checked by
actual root substitution.

This is a genuine source-Hecke finite-box control, not a claim
that every possible quintic field of this support admits a
depressed polynomial of height 64. The field will be compared
exactly (not just by traces) with an independently computed
projective field below.

## 4. The vector-class field directly from the quintic

This is a second finite-field/CRT construction. Let β_1,...,β_5
be the five roots of the blind quintic in an algebraic closure,
and choose a primitive fifth root ζ. For each oriented 5-cycle
sigma on these roots define
```
L_sigma = (sum_{j=0}^4 ζ^j β_{sigma^j(a)})^5,
Z_sigma = sqrt(5) (L_sigma−L_(sigma^-1)).
```
Here a may be any starting letter: cyclic shift multiplies the
inner sum by a fifth root, leaving its fifth power unchanged.
Take sqrt(5)=ζ+ζ^-1−ζ²−ζ^-2. In particular
Z_(sigma^-1)=−Z_sigma.

Why this gives the desired **vector-class**, not merely line,
field: a Sylow-5 subgroup in projective S5 corresponds to a
line in F5²; its normalizer is the Borel. In a frame of that
line write the residual Borel matrix as [[a,b],[0,c]], determinant
d=ac. Conjugation multiplies a generator of its unipotent group
by alpha=a/c. An arithmetic element also sends ζ→ζ^d. Thus
on L_sigma in the fixed line fiber the label is changed to
sigma^(alpha/d). Here alpha/d=c^-2∈{±1}; it cannot send the
pair {sigma,sigma^-1} to the other generator pair. The sign on
the Lagrange difference is alpha/d, and the additional sign on
sqrt(5) is Legendre(d)=d². Their product is
```
Legendre(d) * alpha/d = alpha*d = a² in {±1}.
```
This is exactly the character of the two primitive ±vector
classes above that line (multiplying the line by a). Thus the
stabilizer of the chosen Z label is the stabilizer of a vector
class, provided the 24 Z values are distinct. There are two
orbits of size twelve, one for each cyclic-generator-pair choice.
The product over all 24 cycles is symmetric in the five β
roots and invariant under conjugation of ζ: relabeling cycles
permutes the values including their signs. Therefore it is an
even monic degree-24 polynomial with coefficients in O_K.
This proof uses no choice of full splitting-field generator.

### Rigorous modular CRT

The algorithm reconstructs this polynomial over the fixed K
without the degree-120 or 480 splitting field. Since the
coefficients of P5 satisfy |A|≤45, |B|≤77 in both embeddings,
every root has absolute value <3: for r≥3, r^5>45r+77.
Each Lagrange sum then has magnitude ≤15, and |sqrt(5)|<3.
Therefore |Z_sigma|≤6*15^5=4556250, and every coefficient of
their product is bounded in complex absolute value by
Bd=(1+4556250)^24 (531 bits). This follows directly from the
elementary symmetric functions or the product of (1+absolute
root) bounds.

Choose distinct split rational primes p≡1 mod15 at which P5
has five distinct roots in one specified embedding of K.
At each such prime the primitive fifth root in F_p and the five
roots give all 24 Z labels by enumerating the 24 cyclic
orderings starting at the first root. Arbitrary root ordering
does not affect the product. For each coefficient and chosen
embedding w=wr, compute its residue and also store wr. Continue
CRT until the product M of the distinct rational primes
exceeds 100 Bd². Let W and R be the resulting rational CRT
values for w and the coefficient. The coefficient is an
element a+bw, with a+bW=R mod M. The kernel lattice
generated by (M,0),(-W,1) is an O_K ideal of norm M. Exact
two-dimensional LLL/nearest-plane gives a candidate which is
checked by the congruences and exact a²+ab+b²≤Bd². Uniqueness
against the actual coefficient follows: a difference of two such
elements is in the ideal and has norm ≤4Bd²<M, impossible
unless zero. LLL is only a way to find a candidate; the
final exact membership and norm checks prove it is the
coefficient. Individual reductions ensure all selected primes
have distinct roots and the chosen ζ is primitive. This is a
rigorous reconstruction, not numerical root recognition.

The actual replay uses 41 primes near 10^8 (CRT modulus 1090
bits). The reconstructed polynomial is exactly squarefree and
even, and factors over K into degrees [12,12]. Both factors
are even and separately reduce by exact relative polynomial
isomorphisms to
```
P12=X^12+10X^10+35X^8+60X^6+55X^4+(27−9w)X²+5.
```
This verifies the distinctness/stabilizer hypothesis above and
the relative field degree. The norm over K gives the exact
irreducible absolute degree-24 polynomial
```
z^24+20z^22+170z^20+820z^18+2535z^16+5345z^14+7910z^12
+8275z^10+6075z^8+3075z^6+1117z^4+225z²+25.
```
Its specified K embedding is recovered algebraically from P12:
w=(z^12+10z^10+35z^8+60z^6+55z^4+27z²+5)/(9z²),
reduced modulo the absolute polynomial. It satisfies the
original quadratic and relative-polynomial identities exactly.
The only nontrivial K-automorphism is z→−z (doubling), and the
maximal-order discriminant is 3^12*5^22*73^8, as independently
computed. The resulting file field-input-from-hecke.gp is
**byte-identical** to the compact field input of v420.
No old residual field or target x-coordinate was read to
construct it.

## 5. Independent outer-pentad posthoc comparison

The old D3 residual field, independently obtained from an actual
curve, has six-line field polynomial
x^6+10x^5+35x^4+60x^3+55x²+(27−9w)x+5
(fixed field of doubling). For its six roots α_i, form the six
pentad invariant values
```
U_P = sum_{matching m in P} (sum_{(i,j) in m} α_i α_j)^3.
```
Each pentad is a partition of all fifteen edges into five matchings.
The cube is essential: the corresponding sum of squares is
symmetric and does not distinguish the pentads. Since the
six-line Galois action sits in the transitive PGL2(F5) subgroup of
S6, their resolvent must factor into one fixed value and a
natural quintic orbit when the six values are distinct.

Use the same exact CRT method with Cauchy root bound B=61,
pentad root bound 135B^6 and coefficient bound (1+135B^6)^6.
At 20 distinct split primes near 10^8 the product M exceeds
the square-bound threshold. The resolved polynomial is
squarefree; exact factor degrees [1,5]. The quintic factor
reduces by an independent exact isomorphism to
x^5−(5w+40)x−41w−36, the very same polynomial obtained by
the blind trace search. This establishes the true projective
field in this control, rather than using the finite box
matches as a substitute for representation equality. A separate
posthoc comparison verifies that all 412 signed residual rows of
the historical norm-73 source E0 and the true target E1 are identical,
as expected from the direct 5-congruence. Only E1’s conductor and
signed rows were used in the blind trace search.

## 6. Scope and composition

The complete arithmetic chain is now:
```
signed source Hecke traces → projective quintic (finite box in this control)
→ vector-class field (exact resolvent, no full splitting field)
→ Paley conic and classical j-map (v420)
→ signed quadratic twist and actual elliptic reference E2
→ source mod25 traces and exact relative Kummer class
→ finite parameter search and actual E1 curve (bianchi-from-hecke-mod25).
```
The last package independently recovers the target model,
conductor, 804 exact integer source Hecke values, and its K-isomorphism
to the known synthetic target posthoc. In this benchmark **no supplied
elliptic reference or residual field remains as an input**; the
synthetic target equation is used only to generate the source
trace packets and to independently check the result at the end.
The exact byte equality of field input permits direct composition
of the frozen packages. The general finite S5 enumeration and
Goursat trace-separation argument provide a terminating first stage
in principle. The subsequent higher-level rational-point stage
remains the real global obstacle, and no general solution is claimed.

## Replay

From common workspace root: bash bianchi-projective-quintic/run.sh.
It runs the all-480 group check, source-only trace box, relative
field reconstruction and exact field-input generation before
comparing the independent old-field posthoc branch. The previous
v420 and bianchi-from-hecke-mod25 replays then consume the exact same
field input. The scripts reject all GP errors and require explicit
PASS markers. Compiled temporary search executables are removed.
