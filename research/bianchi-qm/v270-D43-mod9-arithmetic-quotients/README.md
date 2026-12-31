# v270 — arithmetic factors of the D43 level-nine twist: a soluble genus-one quotient, and a simple genus-two quotient

This is a continuation of the **actual** Hecke-only inverse for 2.0.43.1-256.1-e in [v268](../v268-D43-Hecke-only-mod9-inversion/README.md) and its local/height search in v269. The target is a known QM control. The level-nine twist has local points everywhere, but the previous bounded search found no K-point. Neither fact settles the global question. The purpose of this step is to analyze the *arithmetic*, rather than just geometric, factors of its genus-ten Jacobian.

## 1. The genus-one quotient has an actual point

Work over K=Q(a), a²−a+11=0. Use the cusp quartic

    f(t)=t⁴−(18a+84)t²−(144a+344)t−279a−291.

The degree-eight cusp field F, its embedding of K, the cusp θ and the relative lift class D are exactly those reconstructed in v268. Because Norm_(F/K)(D)=−1 and the reference parameter is infinity, the omitted-cusp character gives the genus-one quotient

    C: W³ = g(t,z),  g(t,1)=−f(t)/((t−θ)D).

All equations in this note are the actual descended quotient; arbitrary geometric rescaling of D is not used. The standalone point-direct.gp verifies the explicit pair (t,W) in the original coordinates. The number t has degree **8** over Q, so this is a point of C(F), not a K-point of the genus-ten X(9) twist. It shows, nevertheless, that this quotient's genus-one torsor is not the obstruction to occurrence.

The Jacobian of a binary cubic cover W³=g(t,z) is the j=0 curve E:y²=x³+b, b=16 disc(g). Its degree-three isogeny partner is E':y²=x³−27b; the kernel of E→E' is of cyclotomic type and E' has a constant kernel in the reverse direction. Here −27b is a square. These formulas follow either from the standard binary cubic covariants or, for this actual split-Hessian case, from the following elementary covering map.

Write g=A L³+B M³ for independent linear forms L,M, with determinant Δ. Put s=108ABΔ³. Then s²=−27b. The map

    X=−36ABΔ² LM/W²,
    Y=s (A L³−B M³)/W³

satisfies Y²=X³+s² by direct expansion, and Y−s=−2s B(M/W)³. This gives the cubic Kummer class −2sB for the degree-three isogeny cover, up to choice of sign of the generator. In particular the exact point certifies that class is in the actual Mordell–Weil image. Choosing s with the opposite sign inverts the Kummer convention; dimensions and independence are invariant.

## 2. Exact rank interval, via 3-isogeny descent

The field F has degree 8, signature (0,4), and certified class number one. The 3-Kummer ambient space for the cyclotomic kernel has dimension seven (three fundamental units and four primes above 2 and 3); the actual local isogeny images have dimensions 1,1,3,1. At good primes outside 2 and 3 the local condition is unramified. The local ratio c_v=|coker φ_v|/|ker φ_v| is 1,1,27,3 at the four bad places. Explicit local point witnesses, tested in exact local cubic residue coordinates, span the corresponding images. Imposing these four conditions gives global dimensions 7→7→7→2→2. Cassels' isogeny formula has finite valuation 4, four complex factors of valuation −1, and global kernel ratio valuation −1, so dim Sel_φ−dim Sel_dual=−1. Consequently the two 3-isogeny Selmer dimensions are 2 and 3 respectively. E has no rational 3-torsion, and E' has rational 3-torsion of order three. Thus rank E(F) ≤ 2+3−1=4.

The field F has its exact involution σ:r↦1/r and quartic fixed field

    F0 = Q(z), z⁴−3z³+3z²+15z−18=0, z=r+r⁻¹.

Over F the curve E' has each of the two quartic models

    E_+: y²=x³+(165z³−812z²+2071z−1537),
    E_-: y²=x³+(−1308z³+6973z²−18391z+16439)²

through explicit scaling factors whose ratio is anti-invariant under σ. The standalone script gives exact non-torsion points on both, and verifies the scaling identity. Their images in E'(F) lie in complementary rational eigenspaces for the corresponding involution on E'(F) after transporting by either scaling. Thus they are independent, and

    2 ≤ rank E(F)=rank E'(F) ≤ 4.

The independent cubic-class audit of σ on the two φ-Selmer generators, with the minus sign from the anti-invariant square root of the isogeny partner coefficient, yields −I. Since [F:F0]=2 is prime to 3, restriction/corestriction splits the two Selmer eigenspaces. Recomputing the Cassels ratios over F0 gives Selmer dimension pairs (0,2) and (2,1), hence rank ≤2 on each component. Together with the explicit non-torsion points, each component has rank in [1,2]. The labels + and − denote the two eigenspaces with respect to this transported choice (not an assertion that either scaling is σ-invariant as an element of F). This rank bound is enough for a dimensional opportunity for relative Chabauty: rank ≤4 is smaller than the expected codimension 8−2=6, since the parameter has only two Q-adic dimensions. It is **not** by itself a proof of finiteness or an exhaustive Chabauty computation: the actual derivative rank, coset data and all residue disks must be checked.

The cover class and rational 3-torsion class form independent classes in the two-dimensional φ-Selmer group. Since the cover has an exact F-point, both classes are realized; hence Sha(E/F)[φ]=0. The dual Selmer group can still contain a nontrivial Sha contribution.

## 3. The genus-two quotient is geometrically split, but arithmetically simple

The three genus-two factors of the geometric Jacobian are indexed by partitions of the four cusps into two pairs; their Weil restriction descends over the cubic resolvent in v266. Pass to the degree-six **ordered** pair field over K, denoted W0. Here the quartic factors as

    (t²+u t+v)(t²−u t+w).

An exact primitive element is u, with absolute degree-12 polynomial

    u^12−372u^10+62304u^8−5917760u^6+335847936u^4−10811876352u²+156790657024.

The resultant from the depressed quartic is irreducible. The actual cubic quotient is y³=c(t²+u t+v)/(t²−u t+w), where c is the ratio of the two pair norms of D. Solving for t gives the hyperelliptic model

    Z²=α y⁶+β y³+γ,
    α=u²−4w, β=c(2u²+4(v+w)), γ=c²(u²−4v).

In this field, direct polynomial arithmetic, using the reconstructed D9 in the cusp basis, proves

    β²/(αγ)=−12, R=γ/α=−3 (β/(6α))².

The independent SymPy script genus2-exact.py certifies W0 does not contain ζ3 (a degree-one place at 11), and R is not a cube (the degree-one place at 109 with u=76 has R=15, whose 36th power is 45, not 1). Hence L=W0(ζ3,r0), r0³=R, has degree six over W0 and Galois group S3. The reduction witnesses are at separable primes of the displayed integral polynomial.

By [v266](../v266-mod9-kummer-and-jacobian-splitting/README.md), geometrically J(C2) is isogenous to E_nc², where E_nc has the non-CM j-invariant (7317±18981√−3)/2. Hence End^0 over the algebraic closure is M2(Q). On the hyperelliptic model the automorphisms

    a:(y,Z) ↦ (ζ3 y,Z),
    b:(y,Z) ↦ (r0/y, sqrt(R) Z/y³)

satisfy a³=b²=1, bab=a⁻¹. The quotient by a has genus zero, so a²+a+1=0 on the Jacobian. The algebra generated by a,b is the full M2(Q): Q[a] is quadratic, and b conjugates a nontrivially. All these endomorphisms are defined over L since sqrt(R)=±sqrt(−3) β/(6α). A generator of Gal(L/W0(ζ3)) sends b to ab and fixes a; on M2(Q) this is conjugation by a². Its invariant subalgebra is Q(a). A cyclotomic involution sends a to a⁻¹, so the entire invariant algebra is Q. Moreover the Galois action on these generators is faithful. Therefore

    End^0_(W0)(J(C2))=Q,
    End^0_(L)(J(C2))=M2(Q),

and L is the minimal field of definition of all geometric rational endomorphisms over W0. J(C2) is W0-simple and thus also simple over the smaller unordered-pair resolvent. This rules out an arithmetic elliptic-factor reduction over those base fields, despite the geometric elliptic square.

This argument is an application of the classical dihedral genus-two descent framework, e.g. Cardona–Quer, [Curves of genus 2 with group of automorphisms isomorphic to D8 or D12](https://arxiv.org/abs/math/0203165), to an explicitly reconstructed Bianchi level-nine inverse; no priority claim for the dihedral endomorphism argument is made.

## 4. What remains

Continue with the full product of genus-one and genus-two constraints, including signed isogeny Kummer values, Mordell–Weil sieving and/or relative Chabauty. This step narrows a real inverse problem, gives two independent points on its genus-one Jacobian, and excludes one tempting arithmetic factorization of a genus-two Jacobian. It produces **no new elliptic realization of the Bianchi control**, does not prove a Hasse-principle failure of X(9), and does not prove generalized Eichler–Shimura.

Reproduction (PARI/GP and Python/SymPy): run `gp -fq point-direct.gp`, `gp -fq torsor.gp` (loads local.gp and fast.gp), `gp -fq audit.gp`, `gp -fq components.gp`, and `python genus2-exact.py`. All calculations use the fixed v268 input rather than starting from a future elliptic realization.
