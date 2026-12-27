# v20 — Direct discriminant-10 Shimura descent, with two exact inverse reconstructions

**27 December 2026. Classification:** this extends the independently derived method in [v19](../v19-shimura-net/) to another quaternion discriminant. The original Baba–Granath family, the conic, and the two modular curves of Schembri are prior mathematics. The direct quadratic net, its discriminant factorization and finite-field reverse implementation are method development whose literature priority is not established. No new modular isogeny class or general Eichler–Shimura proof is claimed.

## 1. Direct descent of the Baba–Granath family

For discriminant 10, [Baba–Granath, Genus 2 Curves with Quaternionic Multiplication (2008), Theorems 4.7, 4.8, 4.10 and Proposition 4.12](https://doi.org/10.4153/CJM-2008-033-7) provide the conic

$$
X_{10}:\quad a^2+2b^2+c^2=0.
$$

In their normalization, at a generic point with $ac\ne0$,

$$
j=(a^2-25b^2)/(4a^2),\quad z^2=-10,\quad s=zb/a,\quad L=c/a,\quad t=5L^2.
$$

Their sextic $F_s(X,Z)$ has ascending coefficients

$$
\big(-(s^2-2s-10),-4t(3s-4),15t(-3s^2+2s-2),-40t^2s,
15t^2(3s^2+2s+2),-4t^3(3s+4),t^3(s^2+2s-10)\big).
$$

It obeys the reciprocity relation

$$
F_s(Z/t,X)=-t^{-3}F_{-s}(X,Z).
$$

Let $h$ have norm $1/5$ in $K(z)/K$, so $\lambda=h/L$ has norm $1/t$. As in v19 take

$$
P=\begin{pmatrix}\lambda&-\lambda z\\1&z\end{pmatrix}.
$$

Then $\sigma(P)=\begin{pmatrix}0&1/t\\1&0\end{pmatrix}P/\lambda$. The reciprocity identity gives conjugation of $F_s(P)$ by the factor $-(\bar\lambda/\lambda)^3$. The extra minus sign is canceled by the conjugation of $z$, so the sextic

$$
z\lambda^{-3}F_s(P(X,Z))
$$

is defined over $K$. Multiplication by $a^2/L^3$ (a possible quadratic twist) gives an explicit homogeneous **quadratic net** in $a,b,c$. In particular the descent is exact, not an application of a generic Mestre inversion for every parameter.

For clarity, let $m=(0,1,1,2,2,3,3)$ and write

$$
\begin{aligned}
\ell_0&=10(a^2+b^2)+2abz,& \ell_1&=16ac-12bcz,\\
\ell_2&=-30a^2+450b^2+30abz,& \ell_3&=-40bcz,\\
\ell_4&=30a^2-450b^2+30abz,& \ell_5&=-16ac-12bcz,\\
\ell_6&=-10(a^2+b^2)+2abz.
\end{aligned}
$$

The net is then

$$
G=z\sum_{k=0}^6 5^{m_k}h^{k-3}\ell_k(X-zZ)^k(X+zZ)^{6-k}.
$$

Here $\overline\ell_k=-\ell_{6-k}$; together with $h\bar h=1/5$, this checks the field-of-definition identity directly. The above construction assumes the generic smooth Baba–Granath case; exceptional automorphism or CM points must be handled separately.

### 1.1 Explicit coefficients over the Eisenstein field

Let $K=\mathbf Q(w)$, $w^2=-3$. A norm solution is

$$
h=\frac{10+5w+(5-w)z}{35},\qquad h\bar h=1/5,
$$

since $(10+5w)^2+10(5-w)^2=245$. Multiply $G$ by $7^3$ to clear denominators and remove the common content $16000$ (up to a scalar twist). The resulting polynomial $g$ is explicitly evaluated by the five homogeneous monomials $a^2,b^2,ab,ac,bc$. Exact coefficients, in increasing powers of $x$, are in [result.json](result.json); each pair denotes $(r,s)=r+sw$. The code expands them directly from the formula and checks that all $z$ components vanish.

A rational point of the full conic gives $\sqrt{1-4j}=5b/a$ and $\sqrt{8j-27}=5c/a$, precisely the endomorphism-field conditions of Baba–Granath Theorem 4.10 in the generic case. The inverse reconstructions below certify genuine geometric division QM by exact comparison to already proven examples.

## 2. Factored discriminant identity

For this particular normalized quadratic net over $\mathbf Q(w)$,

$$
\boxed{\operatorname{disc}(g)=2^{24}5^{10}7^{30}a^{12}(a^2-25b^2)^4.}
$$

To prove it, parameterize the conic by

$$
(a,b,c)=(-wu^2-4uv+2wv^2,\ u^2-2wuv-2v^2,\ u^2+2v^2).
$$

The sextic is quadratic in $a,b,c$ and hence each coefficient is homogeneous of degree four in $u,v$. Both sides of the identity are homogeneous binary forms of degree 40 in $u,v$. Evaluate with $v=1$ at $u=0,1,\ldots,40$. All 41 evaluations, using Gaussian-style exact arithmetic in $\mathbf Z[\sqrt{-3}]$, the Sylvester determinant, fraction-free Bareiss elimination and exact division checks, give equality. Consequently the difference, of degree at most 40, vanishes identically. Homogenization proves the full formula. The 41 values are recorded in the certificate. This is a polynomial identity proof, not a heuristic observed factorization.

This complements the D=6 discriminant identity of v19. For example when $S$ includes the primes above $2,5,7$, the factorization gives a cheap sufficient condition for a displayed integral model to have good **curve** reduction outside $S$. With primitive integral conic coordinates, require $a,\ a-5b,\ a+5b$ to be $S$-units. These yield the two-variable $S$-unit equation

$$
\frac{a+5b}{2a}+\frac{a-5b}{2a}=1
$$

with the additional conic square condition for $c/a$. This is potentially useful for a conductor-aware search. As in v19, good curve reduction is stronger than good Jacobian reduction, so this restriction is not an exhaustive classification of all abelian varieties of prescribed conductor.

## 3. Two reverse reconstructions from Hecke data

The genuine discriminant-10 division-QM examples 2.0.3.1-61009.1-a and 2.0.3.1-67081.3-a are Theorem 1.1, cases 2 and 3, of [Schembri (2019)](https://doi.org/10.1007/s40993-018-0150-x). We use them as known benchmarks, not new discoveries. Their equations were used only after the Hecke-driven parameter search, for exact independent geometric verification. The input traces are two pinned rows of [Cremona's bianchi-data](https://github.com/JohnCremona/bianchi-data); file IDs, lines and prime conventions are in [sources.json](sources.json). No input dataset is republished.

For each target, precompute its squared adjoint trace test over projective residue parameters at split good primes up to 251, omitting 2,3,5,7 and the other rational primes dividing the target level; singular displayed models are treated as unknown. Using the integral conic parameterization above, scan numerators and denominators $\mathbf Z[w]$ with coordinates of absolute value at most 20, taking $\operatorname{Re}(v)>0,\operatorname{Im}(v)\ge0$ (a convenient representative restriction; no complete enumeration of all projective $\mathcal O_K$ parameters is claimed). This gives 705,600 pairs per form. Local comparisons are the same exact squared trace criterion $(p+1-\#C(\mathbf F_p))^2=4a_{\mathfrak p}^2$ as in v19.

| Target | Parameter pairs | Actual final residue matches | Distinct affine parameters | Distinct $j$ |
|---|---:|---:|---:|---:|
| 61009.1-a | 705,600 | 154 | 4 | 1 |
| 67081.3-a | 705,600 | 81 | 4 | 1 |

Final matches require at least 20 actually smooth matching local comparisons (not just survival as unknown). The four parameters for the first recover

$$
j=(10+7w)/3;
$$

those for the second recover

$$
j=(19+22w)/3.
$$

The recorded smallest representatives used for exact equations are respectively $(u,v)=(w,1+w)$ and $(-3+3w,1+3w)$. Their actual smooth local comparisons are 44 and 46, respectively. After clearing the common integer content of the displayed model, we get the following sextics in increasing degree, pairs representing $r+sw$:

| degree | first | second |
|---|---|---|
|0|(-20250000,-7500000)|(1142640,-164016)|
|1|(3000000,-2700000)|(-37344,306912)|
|2|(-6900000,-650000)|(86160,-173584)|
|3|(1016000,-1326000)|(80096,47552)|
|4|(-95400,387700)|(-21636,-10300)|
|5|(-104190,-49260)|(5058,-642)|
|6|(10919,5848)|(-649,1)|

Call these $F_2,F_3$. They are not asserted to be minimal.

## 4. Global exact identification and twist checks

We now compare the recovered equations with Schembri's known curves $C_2,C_3$ (CC BY 4.0; attribution: Ciaran Schembri, *Examples of genuine QM abelian surfaces which are modular*, 2019). For each, enumerate projective linear changes of variables over both primes above 31, 43, and 61. Some reductions can have additional automorphisms; we retain all residue matches consistent with the chosen projective normalization. Reconstruct rational matrix entries via CRT and bounded rational reconstruction, then check every coefficient over $K$ using exact integer arithmetic. Precisely one rational candidate survives for each given normalization.

The exact identities over $K$, viewing both sides as homogeneous binary sextics, are

$$
F_2(30Z,(3+2w)X+(-3-5w)Z)=s_2 C_2(X,Z),
$$

$$
s_2=-187535250000+69457500000w
=31500^2\cdot 7(-27+10w).
$$

For the second,

$$
F_3(8X+(-6-2w)Z,(-1-w)X+(-2+2w)Z)=s_3 C_3(X,Z),
$$

$$
s_3=(-49523712+8780800w)/111
=(224/111)^2\cdot 777(-141+25w).
$$

Both matrices have nonzero determinant. Thus the explicit twist classes $d_2=7(-27+10w)$ and $d_3=777(-141+25w)$ give isomorphisms over $K$ from the recovered models $y^2=d_iF_i(x)$ to the previously proven $C_i$, since $s_i d_i$ is a square. These twist classes are obtained from the exact algebraic comparison; we do not pretend the squared trace sieve alone can fix signs. The exact transformation and coefficients, not just the invariant ratios, are included in [result.json](result.json).

As a further separate check, directly count the signed traces of the twisted sextics at the listed split and inert places through norm 997, omitting the known excluded primes and the primes used to clear the models. All **158** and **160** comparisons, respectively, agree with their target Hecke rows. This proves neither modularity nor the full newspace comparison by finite traces alone. The exact isomorphisms to Schembri's already certified curves supply the global identification. Their Jacobian Kummer surfaces now provide actual rank-19 geometric adjoint realizations of genuinely division-QM Bianchi forms, in addition to v19's discriminant-6 realization.

## 5. Reproduction and next step

Run [recover10.mjs](recover10.mjs) with Node.js 18+, from the directory containing [sources.json](sources.json):

    node recover10.mjs > replay.json

The program reads pinned data, verifies Git blob identities, constructs the descended net from the norm solution, performs the finite-field filters, reconstructs the exact matrices, checks the 41-value discriminant proof, and independently compares the signed traces.

This is the first checkpoint in this project with the same **direct inverse algorithm** successfully applied at two different non-split quaternion discriminants (6 and 10); it is not a claim that no one previously implemented such an algorithm. For new modular isogeny classes, the next step requires choosing genuinely unresolved targets, expanding the Shimura-curve models to larger discriminants, and certifying quaternion endomorphisms, conductor and global Galois comparison without relying on a previously published curve. The general existence step remains open.
