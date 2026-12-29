# v122 — A portable finite comparison theorem for quaternionic half-spin representations (draft)

This is an abstract version of the proposed v121 comparison.
It remains subject to the same independent red-team review;
do not present as settled before that review.

## Setting

Let l be an odd rational prime, D the quaternion division
algebra over Q_l, O its maximal order, P its radical,
E/Q_l its unramified quadratic subfield, Pi a pure
uniformizer satisfying Pi²=l·e for e∈Z_l^*, and
Pi a=bar(a) Pi for a∈E. Let F/F0 be quadratic with an
involution c of order2 on G_F0/G_F (and choose an actual
order-two lift if available, e.g. complex conjugation).
Consider two pairs of l-adic Galois representations
in D^* of cyclotomic reduced norm, with projective unit
images, stable outside a known finite set S containing the places over l
and stable under c, and exchanged
within each pair by c. The goal is to compare the first
projective representation with either target conjugate.

Assume:
1. The common residue character psi:G_{F,S}→F_(l²)^*/F_l^*
   is cyclic of order m>2, and psi^c=psi^(-1).
   Let L be its kernel field, and s generate Gal(L/F).
   Assume the c action on L gives the expected dihedral
   group (if only working up to finite extension, adjust
   the initial extension to this setting). The residual
   action on P/P² is multiplication by a norm-one
   character ζ of order m, with ζ outside F_l.
2. Let V be the **ζ-isotypic** maximal elementary abelian-l
   Galois quotient of G_{L,S_L}, for all primes S_L over S. (Equivalently, take the
   sum of the 2-dimensional simple representation of C_m
   with eigenvalues ζ,ζ^l.) On this module s gives the
   F_(l²) structure and c acts semilinearly by field
   conjugation. Write V^+ for its fixed F_l-space, so
   V=F_(l²)⊗V^+. Suppose the target first radical
   hom f_A:V→F_(l²) is surjective already on V^+.
3. There is a finite set of exact **inert-square trace
   tests** for Frobenii outside G_F whose images after
   squaring lie in V^+. Their homogeneous quadratic
   evaluation rows span Sym²((V^+)^*) and at all these
   tests the traces of the two first spin factors, made
   norm1 and residue1 (so trace≡2 mod l), agree exactly.
   In the concrete Asai comparison, equality of exact
   rank-four traces at inert Frobs determines this.
4. There is a finite set of exact **split tests** whose
   residue order is >2, both individual residual traces
   are nonzero, and whose evaluations span the dual of
   Hom(G_{F,S},F_l). At these tests the two unordered
   pairs of squared traces of the source/target spin
   factors agree. Moreover:
   (a) a spanning test set has equal squared traces of
       the two target factors exactly; OR
   (b) for every k≥1 one of a **fixed finite collection**
       of spanning test sets has the target trace squares
       either equal exactly or distinct modulo l^k (so
       congruence modulo l^k fixes assignment).
   Option (a) alone is sufficient for all k.

All evaluations are on finite-dimensional class-field
spaces. The key is that these *same finite test sets*
detect arbitrarily deep first differences, rather than
requiring a tower growing with the precision.

## Conclusion

Up to exchanging the target factors, the projective
representations on G_F are isomorphic. Their actual
determinant-normalized rank-two representations then
differ by at most quadratic twists. Their rank-four
tensor-induced or cross-Hom systems are potentially
isomorphic, and an additional finite scalar-character
test can remove any remaining global quadratic twist.

## Proof sketch with all depth estimates

The normalized 1+P^n projective filtration has odd graded
pieces F_(l²) with C_m action ζ (for each odd n), and
even graded pieces its tracezero line with trivial action.
This follows from dividing by central scalar principal
units and the ramified quaternion conjugation relation.

Initial first radical matching: on the common
residue kernel, normalize representatives to norm1,
residue1: the residue is a scalar r∈F_l^*, and choose the
unique square root of the reduced norm with residue r (the
reduced norm has residue r²), not necessarily the root with
residue1. For relative errors already in 1+P^n use instead
the principal-unit square root, which keeps the depth.
For u=1+Pi a+l b, the determinant condition
implies tr(u)≡2+l·e·N_F_(l²)/F_l(a) mod l².
Thus (3) gives equality of norm pullbacks on V^+.
Anisotropy and Witt extension give a norm-one scalar
or that followed by field conjugation, and extending
F_(l²)-linearly gives a global identification of
one source first radical with the target or its
c-conjugate. Norm-one scalars are achieved by unit
conjugation (r↦bar(r)/r is surjective by finite-field
Hilbert90); Pi conjugation exchanges residue orientation.
A discrepancy on C_m itself is a 1-cocycle, and H¹(C_m,
F_(l²))=0 since m is prime to l. Thus a fixed conjugation
matches both mod P².

Suppose matched mod P^n, and take the first graded
discrepancy cocycle delta. Use norm-one representatives
for the relative projective error, which exist uniquely
congruent1 because l is odd.

If n=2k, delta is an additive G_F→F_l character. At
split tests with residue r outside F_l and trace nonzero,
a tracezero even coefficient B changes the trace by
l^k Tr(rB) mod l^(k+1). The trace pairing with r is
injective on the tracezero line, because r is noncentral.
On squared traces the derivative is multiplied by
2 Tr(r), still a unit. The exact unordered squared
trace data and assumption4 force the corresponding
squares equal individually, using previous congruence
to label in case (b). Thus the discrepancy vanishes at
the spanning evaluation set and is identically zero.

If n=2k+1≥3, the cocycle on the residue kernel is an
F_(l²)-linear map on V, with the same ζ-action as
the target radical f. The normalized target unit has
u−1≡Pi f modP², the norm-one error h has
h−1≡l^k Pi delta modP^(2k+2). Its reduced trace equals
−Nrd(h−1), divisible by l^(2k+1), which is contained in
l^(k+2) Z_l since k≥1. Therefore the leading difference
of the two traces is
    l^(k+1)e·Tr_F_(l²)/F_l(bar(f)delta) mod l^(k+2).
The higher terms are in P^(2k+3) and have trace
divisible by l^(k+2). The exact inert-square data
and the full quadratic rank force the bilinear norm
pairing of f and delta to vanish identically on V^+.
Since f|V^+ is surjective, polarization shows
delta kills ker f. The resulting linear map on the
two-dimensional anisotropic norm plane is skew,
hence multiplication by a tracezero scalar. By
F_(l²)-linearity the relation holds on V.
Conjugate by 1+l^k C with C in the unramified quadratic
order whose residue satisfies bar(C)−C equal to the
negative skew scalar (adjust sign for cocycle convention).
Its commutator with all residue Teich units is trivial,
with the radical begins at P^n, and cancels the
discrepancy on G_L. The remaining cocycle factors
through C_m, H¹=0, and a conjugator in 1+P^n removes it.
This matches modP^(n+1).

Induction and convergence of conjugators with depths
n−1,n→∞ give a global projective conjugacy. The
determinant constraint gives the quadratic twist
assertion. This argument uses no effective exponential
Lie-group interpolation or unbounded higher ray classes.

## Specific case

For the D6 quaternion at l=3 in v121, m=4,
the ζ-isotypic Kummer-space c-fixed dimension is6;
v119 gives 21/21 quadratic evaluation rank and
onto target norm plane. The even discrepancy space
has dimension7, and the equal-squared-traces
E1 data p101,137 (twelve rows) alone spans both for
k=1 and for every larger k; E2 is an additional
independent check (different squared traces already
mod9). This emphasizes that the equal-trace E1 set
suffices at *all* even depths, not just the first.
The v121 proof gives the concrete geometric target
and final scalar-character exclusion at F0.

## Scope and next use

The theorem applies to a candidate already having
appropriate projective residue and exact trace data.
It is a **certificate**, not an existence theorem
for arbitrary Bianchi eigensystems. In a search from
a rational Bianchi system one would seek K3 candidates
with the correct rank-four Asai factors and residual
arithmetic, then use the theorem to upgrade finite
tests into a global comparison. Relative Kummer
dimension and unit computations must be redone for
the chosen field and support; if they or the
finite tests fail to span, there is no conclusion.
The core quaternion filtration is classical. In a focused
literature check, [Schembri arXiv:1804.07225v2](https://arxiv.org/abs/1804.07225)
§§3–4, especially Theorem 5, uses the residue filtration
at a ramified prime of a quaternion algebra, then a
conventional l=2 Faltings–Serre test. [Mattia Sanna,
On the equivalence of 3-adic Galois representations](https://wrap.warwick.ac.uk/id/eprint/156281/1/WRAP_Theses_Sanna_2020.pdf)
(2020 PhD, Ch.5 §§5.1–5.3) studies first discrepancy
obstruction functions for usual 3-adic matrix representations.
[Nigel Boston, A refinement of the Faltings–Serre
method](https://doi.org/10.1017/CBO9780511661990.004),
Number Theory, Paris 1992–3 (1995), treats early
odd-prime deformation refinements, and Duan's later
selfdual comparison theorem provides an alternative
finite tower method. The searched results did not
identify an exact predecessor of the parity-specific
norm/skew test presented here, but this is not a comprehensive
priority audit. Frame this as a concrete ramified-quaternion
specialization/adaptation of Faltings–Serre, not absolute
first discovery.
