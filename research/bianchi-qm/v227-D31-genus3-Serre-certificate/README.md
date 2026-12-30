# v227 — D31 5058.1-a: genus three proved by an exact Serre-obstruction certificate

The remaining three cases in v224/v225 had minimum curve genus 3 or 4. This resolves one of them: label 2.0.31.1-5058.1-a has **minimum genus 3**. The proof constructs a principally polarized abelian threefold over Q isogenous to the designated Weil restriction times an elliptic curve, then certifies that its Serre obstruction is trivial via a rigorous integer enclosure of the weight-18 Siegel modular form.

This is an existence proof over Q, not yet an explicit plane-quartic equation. The isogeny to the original Bianchi spin motive follows from the earlier strict source-model identification. v223 independently ruled out all genus-two Jacobians. The earlier classical gluing and Serre-obstruction theory is not claimed as novel; the specific certified specialization is a project result pending external review. Total 192 classes: 65 minimum genus 2, 58 minimum genus 3, 67 minimum genus 4, 2 remaining uncertain.

## 1. Exact elliptic data and cubic Kummer classes

Let K=Q(a), a²-a+8=0, theta=2a-1=sqrt(-31). The elliptic model for this label is

E: y²=x³+(-3645a+3861)x+(48114a+457758).

The rational 3-torsion line has x-coordinate r=-27a+51. In fact f(r)=d=-104976a-734832=(324-324a)², so it has a K-rational point. Exact polynomial and field-square tests are in kummer.gp.

For any short curve with a point of order 3 at x=r, twist by d=f(r) (which is a square in this case). The new point is (dr,d²) and translating to the point and its tangent gives Tate normal form y²+a1 xy+a3 y=x³ with a1=3r²+A, a3=2d² where A is the original short-cubic coefficient. Here

a1=-9720a-5832, a3=330598817280a+903636767232,
delta1=a1³-27a3=-5142648268800a-4025958930432,
N_(K/Q)(delta1)=2^32 * 3^30 * 281.

The rational complement F is the Tate curve with u=-73/281, delta3=2/281, b=(u³-delta3)/27:
F: y²+u xy+b y=x³.
It has the rational 3-point (0,0). Scaling by M=3*281=843 gives the integral Tate equation with a1=-219,a3=-546939. Its short Weierstrass model has A_F=7092023/299272297008, B_F=-43722452411/425355117192876384, and rational 3-line x=u²/12. Its Kummer parameter is delta3; N(delta1)*delta3=(120932352)³ exactly.

The Tate normal form with rational 3-point P=(0,0) has the cubic of the other three order-three lines
x³+a1² x²/3+a1 a3 x+a3²=0.
Let t³=delta=a1³-27a3 and zeta primitive cube root of unity. Then
Q(t)=(-(a1²+a1 t+t²)/9, (a1-zeta t)(a1²+a1 t+t²)/27).
The identities Q(t) on the curve, its x in the cubic, and Q(t)+P=Q(zeta²t) are verified symbolically in cardano.py. Hence the extension of the cyclotomic character by the trivial rational 3-line has Kummer class [delta] up to the fixed sign from the common Weil-pairing convention. Over K(zeta3) the addition identity determines the root-of-unity Kummer cocycle, and restriction from K to K(zeta3) on H^1(K,mu3) is injective since the degree divides two. This sign is uniform: on the connected generic parameter open over Qbar(zeta), the nontrivial Weil pairing e(P,Q(t)) in mu3 is constant, and changing the cube-root choice translates Q by P. Twisting E by the square d used above makes no change to its K-Galois module.

## 2. Galois-stable 3-gluing

Set A0=Res E x F over Q, with the product principal polarization (after K the factors are E1=E,E2=E^c,F). Choose symplectic 3-torsion bases (P_i,Q_i) relative to the same Weil-pairing convention, P1 and P2 K-rational and P3 Q-rational. Choose P2=cP1, Q2=-cQ1, and choose Q3 with cQ3=-Q3; such a choice of Q3 exists over F3 by changing it by an integer multiple of P3. These conditions are verified for the analytic period bases used below. At level 3 consider

H = span_{F3}(P1-P3, P2-P3, Q1+Q2+Q3).

It is maximal isotropic and intersects each coordinate factor trivially. It is stable under complex conjugation. To see stability under G_K write g P_i=P_i and g Q_i=chi(g) Q_i+c_i(g)P_i, with cyclotomic chi. The normalized cocycles c_i(g)/chi(g) have classes of the three Kummer parameters (up to the common sign above). The second is the conjugate of the first. Their sum is zero because N(delta1)*delta3 is a cube. Thus the sum is a coboundary, of form (chi(g)-1) times a constant, invariant under g -> cgc. On the other hand the specified bases give c_2(g)=-c_1(cgc) and c_3(cgc)=-c_3(g), so the sum is anti-invariant. Characteristic 3 is odd, so the actual sum vanishes, not just its class. This proves H stable and hence a Q subgroup scheme. The quotient A=A0/H has the descended principal polarization with pullback three times the product. The embedded elliptic factors are pairwise geometrically nonisogenous: E,E^c by the v219/v220 reduction witness; F cannot be isogenous to either conjugate because it is defined over Q, which would make it isogenous to both. Each embedded factor in A has polarization degree 3, so the geometric ppav cannot be a product principal polarization (a decomposition in dimension 3 would give an elliptic factor of degree 1). In particular A is geometrically a Jacobian; the remaining issue is the Serre twist over Q.

## 3. Serre's obstruction and exact integrality

Lachaud–Ritzenthaler–Zykin, Theorem 4.2.1(iii), proves that for the raw product of the 36 even theta constants, when nonzero, the number

X=-chi18(A,omega)=(2*pi)^54 product_even theta_m(tau) / det(Omega_A)^18

is a square in Q exactly when the principally polarized A/Q is a Jacobian over Q. Here Omega_A is the first (a-cycle) period block for the rational differential basis, with tau the usual normalized upper-half-space matrix. The sign is positive (2*pi)^54 in the displayed expression for -chi18, not (2*pi*i)^54. A power-of-two normalization is not needed (and 2^28 is a square).

The key point making rigorous numerical evaluation decisive is an **a priori integer**, not a heuristic rational approximation. The raw geometric chi18 is defined over Z: de Jong, §8, precisely defines the same product, applies the integral q-expansion principle, and observes that even chi18'=2^-28 chi18 is integral. His Proposition 9.3 proves chi18' is a global section of the 18th power of the dualizing Hodge line on a stable non-hyperelliptic genus-three curve over a DVR.

Let omega1,omega2 be the standard short Weierstrass differentials of E and its conjugate, and omegaF the standard Tate (equivalently short) differential of F. Use the rational differential basis on A whose pullback under q:A0->A is
(omega1+omega2)/2, (omega1-omega2)/theta, omegaF/M.
The first two are conjugation invariant; the third is the invariant differential of the integral scaled F model. For each rational prime, take a finite extension of the local field splitting K and over which E,E^c,F acquire semistable reduction, and A is identified with a Jacobian of a stable genus-three curve (possibly over a further extension). Existence of a geometric genus-three curve follows from indecomposable ppav, and the nonzero interval evaluation below rules out the hyperelliptic locus, before integrality is used. The stable curve's dualizing Hodge lattice equals the invariant differential lattice of its Jacobian's Néron identity component (standard semistable Picard/Néron comparison). Therefore chi18 is integral in any generator of that lattice by de Jong Prop. 9.3.

For each elliptic factor our integral equation differential, relative to a minimal Néron invariant form over this local extension, has coefficient of valuation <=0: a change from integral to minimal equation has scale u with valuation >=0 by the discriminant relation, and the original differential is u^-1 times the minimal one. The first two short equations are integral over O_K; the F differential omegaF/M comes from the integral equation above. The determinant of the two chosen conjugation-invariant linear combinations relative to omega1,omega2 is -1/theta, also of valuation <=0. Hence the determinant coefficient of the chosen pulled-back 3-form relative to the A0 Néron differential lattice has valuation <=0. The isogeny q extends between Néron models, so the determinant of its pullback on the invariant lattices has valuation >=0 (it may fail to be a unit at 3, which strengthens the inequality). The determinant of the chosen rational basis relative to A's invariant lattice therefore has valuation <=0. A weight-18 form evaluated in that basis scales by the inverse 18th power of this determinant. As a result X is locally integral at every prime. Since it is rational, X is an integer. This argument does not assume the genus-three curve descends to Q: it uses stable reduction of the known geometric Jacobian in some finite local extension, and valuation sign descends to Q.

## 4. Certified computation of that integer

For the original rational basis omega1+omega2, theta(omega1-omega2),omegaF, the determinant of the first period block is -2 theta A1 A2 A3 /9, where (Ai,Bi) are oriented elliptic lattice bases with Ai/3 spanning P_i, Bi/3=Q_i. The scaled basis above multiplies the resulting scalar X by (2D M)^18, D=31.

In normalized product elliptic period coordinates with t_i=B_i/A_i, the quotient lattice has a-cycle columns U=[(e1-e3)/3,(e2-e3)/3,e3], det U=1/9, and b-cycle columns diag(t_i)U^-T/3. Under three times the product alternating form these are a symplectic basis; the added thirds span exactly H. Its normalized tau is

[3t1,0,t1; 0,3t2,t2; t1,t2,(t1+t2+t3)/3].

For a,b in {0,1}³ even characteristic, insert this matrix into the theta sum and split the third integer index into n3=3k+r for r=0,1,2. Completing squares separates the other two indices, leaving three products of one-dimensional theta sums. The powers of i in the formula arise directly from the characteristic phase. The code evaluates this separated expression.

We independently implemented interval arithmetic with MPFI 1.5.4 and MPFR 4.2.2 at **900 binary bits**. The source mpfi_interval.py uses native directed interval arithmetic; mpmath only proposes approximate roots and provides exact-dyadic endpoint conversion at higher precision (the MPFR endpoint is exported in base two with more digits than its native 900-bit precision, so no rounding is needed). No proposed root, period or square decision is accepted without interval checks:

- Cubic root proposals define exact decimal centers. A Rouché inequality (linear term vs constant, quadratic and cubic terms) certifies each root in a disjoint disk of radius 10^-205. The disks enclose all roots.
- Cremona–Thongjunthug, Theorem 19 and Algorithm 20, gives primitive periods from good complex AGM pairs. Every sign comparison is checked by strict interval separation. Once d=|a-b|<min(|a|,|b|)/4, the next difference is <=d²/(4|a'|), by the good sign condition and (a'-b')(a'+b')=(a-b)^2/4. Thus the remaining total distance of a to the AGM limit is <=d, and the interval is enlarged by d. Integer basis changes preserve oriented primitive lattices.
- The standard Fourier formula for Weierstrass wp at the four possible order-three lines identifies Ai/3: tails after N=200 terms are bounded by 16*pi²*r^(N+1)((N+1)-N*r)/((1-|q|)(1-r)^2), with r=exp(-2*pi*(Im tau-|Im z|))<1. Three of the four lines are rigorously incompatible with the known 3-division x-coordinate; the remaining line must be correct. For F, conjugate pairs are identified by integral coordinates in the exact lattice (intervals of radius <1/4 determine the integers), and shifting Bi by a multiple of Ai ensures Q3 is anti-invariant.
- Every separated theta sum uses indices -N..N, N=24 here. If its shift is A and c=3*pi*Im t>0, the tail is bounded by 2exp(-c*(N+1-|A|)^2)/(1-exp(-c*(2*(N+1-|A|)+1))). Every bound is checked to be <10^-180, and added to real and imaginary interval components. All 36 sums and their product, period determinant and scaling are propagated by directed interval arithmetic.

The independent MPFI replay gives real error in [-4.012e-87,+4.012e-87] around the exact integer

1404117670165702336467784884192497636937230699926929204017925060639171667645108240962562252575558598656000000

and imaginary interval containing zero of similarly tiny radius. The exact arithmetic check gives integer square root

1184954712284694168289333793009357696829577249161216000.

Because X is a priori an integer, the certified interval of radius <1/2 proves equality, and the integer square-root check proves a nonzero rational square. LRZ Theorem 4.2.1 now supplies a smooth non-hyperelliptic genus-three curve over Q with the actual A as Jacobian, not merely its unknown quadratic twist. Hence this Bianchi spin class has minimum curve genus 3. The construction does not yet give an explicit plane quartic.

Reproduce with Python 3, mpmath 1.3, SymPy and installed libmpfi/libmpfr on x86_64 Linux: python cardano.py; gp -q kummer.gp; python serre-mpfi.py. All inputs are exact rational algebraic data. MPFI/MPFR replay was independent of the initial mpmath.iv computation and agreed with its certified interval.

## References

- G. Lachaud, C. Ritzenthaler, A. Zykin, *Jacobian varieties among abelian threefolds: a geometric approach*, Theorems 4.1.1, 4.2.1, https://arxiv.org/abs/0802.4017.
- R. de Jong, *On the height of Gross–Schoen cycles in genus three*, §8 and Proposition 9.3, https://arxiv.org/abs/1711.02990.
- J. Cremona, T. Thongjunthug, *The complex AGM, periods of elliptic curves over C and complex elliptic logarithms*, Theorem 19 and Algorithm 20, https://arxiv.org/abs/1011.0914.
- Standard semistable Picard/Néron comparison: Bosch–Lütkebohmert–Raynaud, *Néron Models*, §9.5, relative Picard functor and Jacobian Néron models.
