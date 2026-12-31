# A genus-two equation over Q(sqrt(-5)) from the uniform all-field construction

Let s²=-5. The previous fixed rational QM10 pencil does not represent this field: 5 is inert in Q(sqrt(-53)), contrary to the local criterion of v387. The full marked conic construction v390 does. This note realizes its concrete n=5 trial rotation as an actual curve, not merely a coarse moduli point. No exact conductor, new Hecke database label, or global priority claim is made.

The three-square vector is u=(0,1,2), and a conjugate pair on X²+Y²+Z'²=0 is (±s,2,-1). Use the quaternion (0,1,0,2), whose rotation matrix (up to scalar) is

    [-3 0 4; 0 -5 0; 4 0 3].

Returning to the marked B²+2A²+50Z²=0 coordinates with Z=1 gives

    A=(55−400s)/129, B=(880+50s)/129,
    T=A²+27=(-347668−44000s)/16641.

The four-line cover at the two places over 223 with s=21 and s=202 has projective cycle types (1,3) and (2,2) as independently certified in v390. This forces joint A4² over K(zeta_3), so the marked point is non-CM, genuine and free, and K splits B10 (2 and 5 are ramified). In particular the previously established geometric and Caraiani–Newton modularity result applies.

For the actual equation use [Baba–Granath, Genus 2 curves with quaternionic multiplication, Theorem 4.8](https://doi.org/10.4153/CJM-2008-033-7) and the explicit descent in v306. Put δ²=-10, L=K(δ), σ(δ)=-δ, b=s+δ, so bσ(b)=5 exactly. Set s0=Bδ/10, t0=A²/5 and use the Baba–Granath sextic f_{s0}. Its reciprocal identity is f_{-s0}(x)=-t0³x⁶f_{s0}(1/(t0 x)). With r=A/b,c=5b/A³,h=cr³,w=-t0³c²,e=1+1/w,k=1+h, the norm identities and Hilbert 90 verified in construct.gp give the fixed sextic

    F(X)=k²e/(2δ)^6 * (δ-X)^6 f_{s0}((δ+X)/(r(δ-X))).

All coefficients are in K; multiplying by a rational square gives the actual nonsingular integral equation Y²=G(X) with

    G(X)=(4427−5423s) X⁶
        +(409728−142356s) X⁵
        +(3324090+867570s) X⁴
        +(2780800+5968160s) X³
        +(-21504900+12846900s) X²
        +(-46252800+3409200s) X
        -39771000−9682200s.

Baba–Granath Theorem 4.10 identifies the full endomorphism-definition field in the D=10 family by the roots √(1−4j)=B/2 and √(8j−27)=A, j=T/8; both belong to K. Their D10 extension of Proposition 3.18 identifies these fields for a model over K. The full quaternion division algebra is therefore defined on this curve's Jacobian over K, not merely on a geometric model; the projective cover is the marking's Morita line action. The free non-CM locus also excludes extra automorphisms (BG 4.11, independently see v306). The field K itself was already in the eligible class for the general theory, but it is not from the narrower v316 pencil.

Two independent counts, PARI and pure Python finite-field arithmetic, reproduce the following integral reduced traces and counts, including counts over F_{p²}; every good local factor is the square of X²−aX+p at these primes. At p=223 the unequal squared traces 784 and 729 imply the representation is not conjugate up to any quadratic twist independently of the cover proof. At s=202 a=-27 gives projective order 2 mod 3; at s=21 order 3 is checked using the four-line cover rather than inferring it solely from a repeated characteristic root.

| p | s mod p | C(Fp) | C(Fp²) | a |
|---:|---:|---:|---:|---:|
|23|8|30|604|-3|
|23|15|14|572|5|
|29|13|24|940|3|
|29|16|44|860|-7|
|41|6|36|1828|3|
|41|35|24|1684|9|
|223|21|168|49054|28|
|223|202|278|49164|-27|

The norm of the polynomial discriminant has prime support 2,3,5,7,43,181 with exponents recorded in construct.log. This is the discriminant of the displayed model, **not** its minimal conductor. A modularity theorem, not the finite trace comparison, supplies existence of the genuine rational Bianchi packet. Independently red-teamed the norm witness, Baba–Granath coefficients and endomorphism-field statement, the semilinear transformation, and the projective/Frobenius tests. Replay `gp -fq construct.gp` and `python verify.py` from this directory.
