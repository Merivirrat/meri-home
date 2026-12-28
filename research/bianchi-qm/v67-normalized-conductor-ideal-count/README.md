# A logarithmic saving for possible twist-normalized QM level ideals

This is a conductor restriction, not a count of automorphic forms
and not a proof of a density-one or reverse Eichler–Shimura conjecture.
It is an independent quantitative consequence of the earlier
principal-series-only Schur obstruction (v30). The statement below
also applies directly to any rational Bianchi form having only
principal-series finite components, regardless of geometry.

## Theorem

Fix an imaginary quadratic K and a finite set S of prime ideals
containing those over 2 and 3 and prime ideals whose classes
generate Cl(K)/2Cl(K). Let π be a cuspidal rational Hecke-field
Bianchi newform of parallel weight two and trivial central
character, with only principal-series local representations at finite
places (unramified principal series allowed). For each v not in S,
put v in T(π) if its projective inertial Weil action is nontrivial.
Then T(π) is invariant under quadratic twisting, and

    v ∈ T(π) => N(v) ≡ 1 (mod 3) or N(v) ≡ 1 (mod 4).

There is a quadratic Hecke character η and a twist π′=π⊗η whose
level is of the form

    N(π′) = a · product_{v in T(π)} v²,

where a is supported on S and ranges over a fixed finite set
depending only on K and S. In particular the prime-to-S part
is the square of a squarefree ideal and is a genuine invariant
of the quadratic twist class in this normalization. Here N(π′)
denotes the conductor ideal, not its absolute norm.

If K is neither Q(i) nor Q(sqrt(−3)), the number of possible ideals
of this displayed shape with norm ≤ X, even without restricting to
those that actually arise as levels, satisfies

    O_{K,S}( X^{1/2} / (log X)^{1/4} ).

For the two exceptional fields the same argument gives O_{K,S}(X^{1/2}).
If the original level norm is ≤X, the normalized level norm is
≤C_{K,S}X, and its prime-to-S part has norm ≤X. Thus the same bound
controls the distinct allowed normalized level ideals among
representatives of quadratic twist classes with original conductor
norm at most X.

Under the local trace-algebra/correspondence hypotheses in v30,
its principal-series-only theorem applies whenever the rational
compatible system has a nonsplit degree-two trace algebra at some
coefficient prime. This includes any non-CM genuine Bianchi system
with a division-QM abelian-surface realization of the indicated
kind, with all the quaternion endomorphisms defined over K.
The theorem makes no inverse geometric-realization assumption
for a rational form whose finite principal-series condition
is already known.

## 1. Rational inertial characters and tame restriction

At a finite v, since π_v is a principal series, its Frobenius-
semisimple Weil–Deligne parameter is a direct sum of two smooth
characters, with monodromy 0. On inertia these are θ_v and θ_v⁻¹:
the determinant is unramified because the central character is
trivial (the arithmetic/unitary normalization changes only an
unramified factor). Their images are finite by smoothness.

The rationality used here is over Q, not merely a rational
2-adic or other local trace. Clozel's Galois conjugation of
regular algebraic cuspidal automorphic representations, followed
by strong multiplicity one, gives σπ^∞ ≅ π^∞ for every coefficient
automorphism σ of C: in the algebraic normalization the rational
good Hecke eigenvalues and determinant are fixed. Hence σπ_v≅π_v.
The rational (unramified-twist-normalized) local Langlands
correspondence commutes with these coefficient automorphisms;
for principal series this also follows directly from the unique
unordered inducing-character pair, since the normalization by a
square root of q has only an unramified effect. Therefore all
inertial traces θ_v(g)+θ_v(g)⁻¹ are fixed by every σ. They are
rational algebraic integers in [−2,2]. The finite cyclic image
of θ_v thus has order

    n_v ∈ {1,2,3,4,6}.

Indeed, apply the trace condition to a preimage of a primitive
n_v-th root, and use the five possibilities for its integer
trace −2,−1,0,1,2. This does not assume a global Q-model of the
local two-dimensional representation.

If v has residue characteristic p≥5, the wild p-inertia maps
trivially into this finite group, hence θ_v is tame. It is the
restriction of a local character of K_v× by local class field
theory, so its value on tame inertia factors through k_v×.
Equivalently, conjugation by a Frobenius lift acts by q on tame
inertia, while the character is invariant. Thus n_v divides
q−1, with q=N(v).

Projective nontriviality is equivalent to θ_v²≠1, i.e.
n_v∈{3,4,6}. This implies q≡1 mod3 or q≡1 mod4. In every
such case both θ_v and its inverse are ramified, tame conductor
exponent1 each; the level exponent of a principal series is
their sum, exactly2. If n_v=2, inertia is a nontrivial scalar
of order2. If n_v=1, it is trivial. A quadratic twist does
not change the projective inertial action.

## 2. Remove all nontrivial scalar inertia simultaneously

Let U be the finite set of v not in S where n_v=2. Put
J=product_{v in U} v. Since the classes of primes in S generate
Cl(K)/2Cl(K), pick a squarefree product A of primes in S for
which [JA] becomes a square in Cl(K). Choose a fractional ideal
B so that [JAB²]=1. Thus JAB²=(δ) for some δ∈K×.
At odd primes outside S, v(δ) is odd exactly for v∈U and even
elsewhere. The quadratic extension K(sqrt(δ))/K, possibly the
trivial extension, gives a character η. At a finite odd place
with odd valuation it is ramified and its restriction to tame
inertia is the unique nontrivial order-two character; with even
valuation it is unramified. This follows immediately from
local Kummer theory over odd residue characteristic.

Consequently η_v cancels the scalar −1 action exactly at U.
At a prime outside S where inertia was non-scalar, η_v is
unramified, leaving its conductor exponent2 unchanged.
At any other prime outside S it stays trivial. Thus π′ has
precisely the displayed prime-to-S level. The global twist
preserves rational Hecke eigenvalues, weight, central character,
cuspidality and the finite principal-series condition.

There is also a uniform bound on levels at S. At each v, the
order of a character on units divides 12. Let p be its residue
characteristic and e=v(p); set m=floor(e/(p−1))+1. The p-adic
logarithm identifies U_m=1+𝔭^m with 𝔭^m additively, and
multiplication by 12 maps 𝔭^m onto 𝔭^{m+e v_p(12)}. Hence
every character of unit order dividing 12 is trivial on
U_{m+e v_p(12)}. Its conductor exponent is at most

    c_v = floor(e/(p−1))+1 + e v_p(12).

This is a uniform bound for π and π′ (quadratic twisting
preserves the rationality and order restriction); the level
exponent is twice the character conductor. It proves the finite
set assertion for a and a uniform constant C_{K,S}, for example
product_{v in S} N(v)^{2c_v}. No assumption is made about local
good reduction of a putative abelian surface.

## 3. Counting the permitted squarefree ideal supports

Suppose K≠Q(i),Q(sqrt(−3)). Then K is linearly disjoint from
Q(ζ12), whose only imaginary quadratic subfields are those two.
Let χ_3,χ_4 be the distinct nontrivial quadratic Hecke characters
of K obtained by base change of the rational characters of
discriminants −3 and −4, and χ_12 their product. Equivalently
they are the three nontrivial characters of Gal(K(ζ12)/K).
For p outside S the indicator that q=N(p) is allowed equals

    b(p) = [q≡1 mod3 or q≡1 mod4]
         = 3/4 + χ_3(p)/4 + χ_4(p)/4 − χ_12(p)/4.

Let B(Y) count squarefree integral ideals of norm≤Y supported
on these allowed primes outside S. Its Dirichlet series for
Re(s)>1 has nonnegative coefficients,

    F(s) = sum_{allowed squarefree ideals d} N(d)^(−s)
         = product_{allowed p outside S} (1+N(p)^(−s)).

Comparing first-order Euler-factor terms via b(p) gives

    F(s) = ζ_K(s)^(3/4) L_K(s,χ_3)^(1/4)
             L_K(s,χ_4)^(1/4) L_K(s,χ_12)^(−1/4) H(s),

where H is a product of local factors with logs O(N(p)^(−2σ))
after omitting finitely many primes, absolutely convergent and
holomorphic and nonzero for Re(s)>1/2. The omitted finite factors
are holomorphic and nonzero on Re(s)≥1. Powers are initially
defined for real s>1 with positive Euler products and continued
from the absolutely convergent logarithms. Dedekind zeta has a
simple pole at1 with positive residue, and it and the three
nontrivial finite-order Hecke L-functions have no zeros on
Re(s)=1 (classical prime ideal/Hecke nonvanishing theorem).
Thus after removing the known pole, (s−1)^(3/4)F(s) is
holomorphic in a neighborhood of each point of the closed
half-plane Re(s)≥1, and has a strictly positive value C at1.
Apply the Délange–Ikehara theorem for positive real fractional
pole orders (e.g. Agboola, *On counting rings of integers as Galois modules*,
Theorem5.1, quoting the standard Tauberian theorem):
    
    B(Y) ~ C/Γ(3/4) · Y (log Y)^(−1/4).

All hypotheses are explicit here: nonnegative Dirichlet
coefficients indexed by integer ideal norms, convergence for
Re(s)>1, algebraic pole of order3/4 only at1 on that line, and
the holomorphic factor nonzero there. The finitely many
auxiliary choices of a do not affect the order of growth.
Use Y=√X for squared supports to obtain the stated upper bound
for normalized ideals. If K contains i or ζ3, every prime
outside 2,3 is allowed, so the elementary squarefree-ideal
count O_K(Y) gives the asserted weaker bound.

## 4. Scope and numerical illustrations

The normalized conductor restriction has a true logarithmic saving
over the unrestricted collection of square ideals. It does **not**
bound multiplicity of rational eigensystems at any one ideal.
It also does not bound the number of quadratic twist classes with
the same projective-inertia support, and says nothing about
scalar twists at arbitrary new primes before normalization.

The arithmetic-geometric conductor restrictions for QM surfaces,
e.g. Guitart–Masdeu and the known squarefull-level restriction,
are related prior work. The current lmfdb-conjectures.org research
question *Elliptic realization of rational genuine Bianchi
newforms* points out that counting squarefull ideals alone does not
prove density zero of the QM-only forms. The stronger normalized
ideal count above still leaves that central multiplicity issue.
It is an elementary consequence of known local and analytic tools,
and no worldwide-priority claim is made.

count.py exactly counts all squarefree ideals prime to 6 and then
the permitted subset for small sample K (including i and ζ3 controls),
by multiplying the finite truncated ideal Euler factors. This
illustrates the support restriction, not the number of forms or
a test of the analytic asymptotic by itself.

## Sources

* Laurent Clozel, *Motifs et formes automorphes: applications du
  principe de fonctorialité*, 1990, Théorème3.13 (Galois conjugation).
* Michael Harris–Richard Taylor, *The Geometry and Cohomology of
  Some Simple Shimura Varieties*, 2001, Lemma VII.1.6.2, rational
  normalization of local Langlands. See also C. Breuil, *The
  emerging p-adic Langlands programme*, §1.2
  https://www.imo.universite-paris-saclay.fr/~christophe.breuil/PUBLICATIONS/Toronto.pdf
  and Kenta Suzuki, arXiv:2307.06039, Lemma4.0.3
  https://arxiv.org/abs/2307.06039.
* A. Agboola, *On counting rings of integers as Galois modules*,
  J. reine angew. Math. 663 (2012), Thm5.1, DOI 10.1515/CRELLE.2011.090
  https://web.math.ucsb.edu/~agboola/papers/bisi_crelle_2012.pdf.
* X. Guitart and M. Masdeu, *Periods of modular GL2-type abelian
  varieties and p-adic integration*, DOI 10.1080/10586458.2017.1284624.
* C. Schembri, *Examples of genuine QM abelian surfaces which are
  modular*, DOI 10.1007/s40993-018-0150-x.
* LMFDB-conjectures research question
  https://lmfdb-conjectures.org/conjectures/25/ (*Elliptic
  realization of rational genuine Bianchi newforms*).
* Earlier project v30: finite principal-series-only restriction
  for nonsplit rational Schur systems and square ideals.
