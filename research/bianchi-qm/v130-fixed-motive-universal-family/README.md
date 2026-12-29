# v130 — Universal double-plane incidence for a fixed rank-four Hodge motive, and potential arithmetic comparison

30 December 2026. Strengthening of v129. The previous theorem
realizes every square-determinant rank-four quadratic space in the
same explicit double-plane K3 family. Here we preserve a *fixed*
rational Hodge structure, and, for an already existing arithmetic
K3, its whole degree-two compatible system up to a finite extension.
The proof uses established local Torelli, Buskin's algebraicity of
rational Hodge isometries, and spread of algebraic cycles. It does not
create a K3 for an as yet unrealized automorphic representation.

## Theorem

Let X0 be a projective K3 surface over a number field F with
geometric Picard number 18, and suppose the determinant of its
rational rank-four transcendental quadratic space is a rational
square. Let U be the v129 six-dimensional family of double planes
branched along two smooth conics and two lines with all intersections
transverse and no triple points (allowing all admissible parameters).

There exists a finite extension L/F and a member X/L of U such that
there is an algebraic correspondence Γ ∈ CH²(X0_L × X)_Q
inducing an isometry of rational weight-two Hodge structures and
an isometry of the ℓ-adic cohomology representations of degree two
for every ℓ. In particular X has geometric Picard number 18 and the
entire geometric transcendental compatible system identifies with
the one of X0 after restriction to G_L.

More strongly, the resulting number-field points, allowing L to
vary, can be chosen inside any nonempty complex analytic open of
the branch family's quasi-polarized moduli image. This is a density
statement about realization up to rational Hodge isometry, not
about fixed degree, height, integrality, or isomorphism classes
of polarized K3 surfaces.

## Proof

1. Fix an embedding of F into C. The entire rational Hodge structure
   T0 = T(X0)_Q has real signature (2,2), and its positive oriented
   plane P0 comes from H^{2,0}(X0). There is no nonzero rational
   class of Hodge type (1,1) in T0, by the Lefschetz (1,1) theorem
   and its definition as the transcendental complement.

   The basic complement M of the branch family in v129, with its
   form divided by 2, is U² ⊥ <-1,-1,-1,-1>. Apply that note's
   rational isometric embedding theorem to T0 with its form divided
   by 2. This fixes the actual Hodge structure on the embedded
   rational plane, not merely a quadratic form of the same type.

2. Choose a local marked period chart in any nonempty open of U's
   quasi-polarized moduli image. As proved in v129, this chart
   contains a nonempty analytic open of the type-IV domain of M.
   Indeed its dimension is six, the full dimension of the domain,
   and one may choose a maximal-rank period chart in the open.
   Orient the embedded positive plane of T0 in the matching component
   (a change of the embedding by a reflection if needed). A real
   special orthogonal isometry in the identity component moves it
   into the open. Rational isometries are dense in that real component,
   by the rational Cayley chart near the identity and connectedness.
   Choose a rational isometry g close enough to move the **same**
   plane into the open. The resulting complex fiber X_C has rational
   transcendental Hodge structure exactly gT0, because the four
   extra negative rational classes are of type (1,1) and there
   is no rational (1,1) class in gT0. Thus its Picard number is 18.

   Restoring factor 2 in both pairings gives an actual rational
   Hodge isometry T(X0)_Q ≅ T(X_C)_Q, not just a similitude.
   The entire H² quadratic spaces of two complex K3s are rationally
   isometric via their standard K3 lattice. Witt cancellation of
   the isometric transcendental subspaces gives a rational isometry
   of their algebraic orthogonal complements. Since these
   complements are entirely of type (1,1), direct sum with the
   transcendental Hodge isometry is a rational Hodge isometry
   on H².

3. Apply Nikolay Buskin's [algebraicity theorem](https://arxiv.org/abs/1510.02852),
   *Every rational Hodge isometry between two K3 surfaces is
   algebraic*, J. Reine Angew. Math. 755 (2019),
   DOI [10.1515/crelle-2017-0027](https://doi.org/10.1515/crelle-2017-0027).
   The projective surfaces X0_C and X_C satisfy its hypotheses.
   It supplies a rational algebraic codimension-two cycle Γ_C
   inducing the isometry. Its transpose induces the inverse on H²,
   since adjunction for correspondences is the adjunction for the
   cup-product forms.

4. Spread the branch coefficients, simultaneous resolution and
   each component of Γ_C over a finitely generated Qbar-subalgebra
   A of C. The first factor X0_Qbar is constant. By shrinking
   Spec A arrange a smooth integral base S, smooth projective K3
   family X_S (still in the regular branch stratum) and relative
   cycles flat with the designated codimension. This is possible
   by finite presentation, openness and generic flatness; the
   original complex point via the inclusion A⊂C is retained on
   the shrunk base.

   The algebraic cycle and its transpose induce morphisms of
   degree-two rational ℓ-adic lisse cohomology sheaves over S.
   Compatibility of cycle classes and proper smooth base change
   identifies their maps on each fiber. Over the original C fiber
   Betti–étale comparison and the Hodge isometry imply that the
   compositions with the transpose in both orders are identity
   maps. On a connected base, two morphisms of lisse sheaves
   agreeing on one geometric fiber agree on every geometric fiber.
   Hence these identities hold throughout S, for every ℓ, without
   selecting a separate base for each ℓ: the same spread cycles
   and same smooth family define all of the comparisons.

   Choose a closed Qbar-point s of S. The specialized Γ_s gives
   a rational Hodge isometry on the complex fiber by comparison
   (or the same local-system argument for Betti cohomology);
   in particular Picard number and transcendental isometry
   already follow. All branch coefficients, the resolution, Γ_s
   and X0 descend to a common finite number field L containing F.
   The specialized correspondence over L induces the isometry
   of G_L-representations for each ℓ. Since an algebraic cycle
   maps the divisor subspace into divisor subspace and its inverse
   is algebraic as a cohomological map, it preserves the entire
   transcendental subspace as claimed.

   For the density assertion, the chosen complex point in S_C has a
   small étale analytic coordinate neighborhood. Qbar-points
   are analytically dense there: take algebraic coordinates close
   to the point, and lift through the local inverse of an étale
   coordinate map defined over Qbar; the points of a finite-type
   étale zero-dimensional fiber over Qbar have algebraic
   coordinates. The moduli map is continuous, so s can be chosen
   with branch parameters in the original prescribed open.
   This last refinement is not required for the basic theorem.

The argument does not require a general algebraicity conjecture
about Hodge classes or the proposed OpenAI arithmetic cohomology
theory. It relies only on Buskin for the actual rational K3 Hodge
isometry. It also does not need the Maulik–Poonen rank-preserving
specialization theorem once a fixed Hodge motive is transported:
the algebraic isometry forces exact Picard rank on every fiber of
the spread after shrinking.

## Application to the Bianchi/QM route

For an already geometrically realized genuine rational Bianchi
system whose Asai motive has an arithmetic Picard-18 square-det
K3 realization (the potential rank-four occurrence of v87, or
the explicit v112 candidate if its global equality passes review),
the theorem transports that actual arithmetic K3 motive into the
universal two-conic/two-line branch family, **up to a finite
extension**. All rational quaternion ramification types are
allowed geometrically; there is no six-line Q(i) obstruction.

It is therefore a universal *potential arithmetic model* family
for the existing square-discriminant rank-four K3 realizations.
This is stronger than v129's quadratic-form occurrence. It does
not prescribe an effective degree or height bound for the new
coefficients, does not make the comparison over the original
field F without further descent, and cannot establish occurrence
of an unknown Bianchi representation that has no known K3 or
abelian-variety realization. The open problem is narrowed to
targeted finding of the initial arithmetic motive or a concrete
point of this family's period model with certified Galois data.

Classical inputs in addition to v129: Buskin (above), standard
spread of cycles, étale proper smooth base change, and comparison
between Betti and ℓ-adic cohomology. The fixed-period and spreading
arguments were independently checked in the project. No priority
claim for their combination is made.

### Small certificate clarification for v129

The cyclotomic list in v129's Picard-14 control is exhaustive:
for n≥1, φ(n)²/n is the product over prime powers p^a||n of
p^(a−2)(p−1)², each factor at least 1 except possibly p=2,a=1
where it is 1/2. Thus φ(n)≤8 entails n≤128.
Checking the integers 1..128 gives exactly the orders listed
in v129's verifier and all normalized polynomial gcds are zero.

## Targeted prior-art check (30 December)

The two-conic/two-line geometry itself is not new. Awada–Bolognesi–
Laterveer–Pedrini, [arXiv:2012.05969v3](https://arxiv.org/abs/2012.05969),
Prop. 6.4 and Remark 6.5, describe a special four-dimensional
subfamily and the six-dimensional unconstrained branch parameter
count. The public research post
[15 November 2026](https://rstation.ai/r/hodge_conjecture/posts/63)
explicitly discusses this rank-8 six-dimensional branch family and
gives an independent, different Picard-14 control at p=7 (Q1Q2xy,
traces 3,−19,−540,949). Thus v129's explicit rational Picard-14
example and point-count argument must be described as an independent
alternative control, **not a first construction of the family or
a first Picard-14 example**.

Flora Poon, [arXiv:2504.08270v2](https://arxiv.org/abs/2504.08270v2)
(2025; revised 15 June 2026), develops the weight-one modular
description of suitable Picard-14 K3 moduli through the type-IV6 /
type-II4 isometry and abelian eightfolds with definite quaternion
multiplication. Thm. 5.0.2 and Rmk. 5.0.6 describe a split rank-four
specialization with elliptic factors. This is directly relevant to
the QM half-spin specialization and gives a possible next direction
via the eightfold PEL moduli. It is a Hodge-theoretic construction,
not an algebraic Kuga–Satake correspondence for the entire generic
rank-eight locus. The fixed-period density plus Buskin mechanism is
a standard kind of Hodge-isogeny transfer (similar rational period
movement appears in https://rstation.ai/problems/hodge_conjecture/papers/108).
The project's application to a universal arithmetic branch family
and the specific reverse Bianchi motive is the contribution here;
no claim of worldwide priority is warranted.
