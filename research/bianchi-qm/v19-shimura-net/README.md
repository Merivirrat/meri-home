# v19 — A direct linear sextic model for the discriminant-6 Shimura curve, with inverse Hecke sieve

**27 December 2026. Classification:** known inputs are Baba–Granath's 2008 family and Schembri's 2019 modular genuine QM examples. An independently derived method improvement, **possible original contribution (priority not established)**, is the explicit norm/Hilbert-90 descent, linear net of binary sextics, factored discriminant, and projective finite-field inversion algorithm below. Searches found the underlying family and earlier conic searches, but not this particular net and implementation; this is not a claim of worldwide priority. We independently reconstruct and exactly identify a known modular surface. No new isogeny class or general solution of Eichler–Shimura is claimed.

## 1. Known theory and direct descent

The v18 product-Kummer approach cannot solve genuine non-CM division-QM cases. [Schembri, Examples of genuine QM abelian surfaces which are modular (2019), Theorem 1.1 and Section 2](https://doi.org/10.1007/s40993-018-0150-x), searches points on Shimura conics and reconstructs genus-two equations with Magma. In particular the Gaussian form 2.0.4.1-34225.3-a has division QM of discriminant 6. This is already a theorem. [Cremona–Dembélé–Pacetti–Şengün–Voight, Section 2](https://jvoight.github.io/articles/Example.pdf) records its related quadratic twist 34225.3-b and their conjugates.

[Baba–Granath, Genus 2 Curves with Quaternionic Multiplication (2008), Theorems 3.10 and 3.14, Propositions 3.13 and 3.18](https://doi.org/10.4153/CJM-2008-033-7) give the canonical conic and the arithmetic family. We use their equations but derive a direct model over the ground field, without a separate Igusa/Mestre reconstruction for every moduli point.

The discriminant-6 Shimura conic is

$$
X_6:\ a^2+3b^2+c^2=0.
$$

For a generic point $(a:b:c)$ over a characteristic-zero number field $K$, set

$$
j=(4b/3a)^2,\qquad s=(4b/3a)z,\qquad L=4c/a,\qquad t=-2(27j+16)=2L^2,\quad z^2=-6.
$$

The involution $\sigma$ sends $z$ to $-z$. Work where $abc\ne0$ and the generic family defines a smooth curve with no extra automorphisms; exceptional CM parameters can be treated separately. Assume $K$ splits the quaternion algebra $(-6,2)$, equivalently, in the nonsplit quadratic-extension case, some $h\in K(z)^\times$ has $h\bar h=2$. Over $\mathbf Q(i)$ use $h=2i+z,\ \bar h=2i-z$.

The Baba–Granath sextic $F_s(X,Z)$ has affine coefficients in increasing degree

$$
(-t^3(4+3s),6t^3,3t^2(28-9s),-4t^2,3t(28+9s),6t,-4+3s).
$$

It obeys $F_s(tZ,X)=t^3 F_{-s}(X,Z)$.

Set $\lambda=Lh$, so $\lambda\bar\lambda=t$, and

$$
P=\begin{pmatrix}\lambda&-\lambda z\\1&z\end{pmatrix},\qquad
M=\begin{pmatrix}0&t\\1&0\end{pmatrix}.
$$

Then $\sigma(P)=MP/\lambda$. The polynomial $\lambda^{-3}F_s(P(X,Z))$ is fixed by $\sigma$: conjugation of the sextic replaces it by $(\bar\lambda/\lambda)^3$ times itself, canceled by the scalar factor. This is an explicit descent over $K$.

There is a useful simplification. Multiply by $a/L^3$ (a possibly nontrivial quadratic twist), so the denominators of $s,L$ cancel. Write $m=(3,3,2,2,1,1,0)$ and

$$
(\ell_0,\ldots,\ell_6)=(-4a-4bz,\ 24c,\ 84a-36bz,\ -16c,\ 84a+36bz,\ 24c,\ -4a+4bz).
$$

The resulting binary form is

$$
G=\sum_{k=0}^6 2^{m_k}h^{k-3}\ell_k(X-zZ)^k(X+zZ)^{6-k}.
$$

When $k<3$, the prefactor is $2^{m_k+k-3}\bar h^{3-k}$, with no division. Directly, the terms $k$ and $6-k$ are conjugate, so $G$ is defined over $K$. This is a **linear net** of binary sextic equations restricted to a conic of projective parameters, not three independent families. The moduli equivalence follows by the explicit change of variables above.

### 1.1 Gaussian net

For $h=2i+z$ expansion gives a common factor $1024=32^2$, removable by a square change of $y$. The resulting polynomial $g_{a,b,c}(x)=aA(x)+bB(x)+cC(x)$ has these coefficients:

| | $1$ | $x$ | $x^2$ | $x^3$ | $x^4$ | $x^5$ | $x^6$ |
|---|---|---|---|---|---|---|---|
| $A$ | $-216i$ | 324 | $162i$ | -54 | $-27i$ | 9 | $i$ |
| $B$ | 0 | $-324i$ | 486 | $288i$ | -81 | $-9i$ | 0 |
| $C$ | -216 | $-324i$ | 162 | 0 | 27 | $9i$ | -1 |

The replay expands all coefficients and checks they are in $K$. On the full conic both $\sqrt j$ and $\sqrt{-(27j+16)}$ lie in $K$. Baba–Granath Theorem 3.17 and Proposition 3.18 give the field-of-definition conditions for the endomorphisms: for generic curves with geometric endomorphism order $\mathcal O_6$, all QM is defined over $K$ when the curve is defined there and those two quantities are in $K$. The norm descent supplies the model. We do not assert that every specialization is geometrically simple. Our benchmark establishes its exact isomorphism to Schembri's established division-QM example.

## 2. Discriminant and conductor-aware filter

A useful exact homogeneous identity on $X_6$ for this net is

$$
\boxed{\operatorname{disc}(g_{a,b,c})=2^{14}3^{24}a^4b^6.}
$$

Proof: use the parameterization $(a,b,c)=(i(3v^2-u^2),-2iuv,u^2+3v^2)$. Both sides are homogeneous polynomials in $u,v$ of degree 20. On $v=1$ the leading coefficient of the sextic is identically $-6$. Evaluate both polynomials at integers $u=0,1,\ldots,20$ using the exact Gaussian-integer Sylvester determinant of the sextic and derivative, with Bareiss elimination and exact division checks. All 21 values agree. The difference has degree at most 20 and 21 distinct roots, proving the identity on $v=1$ and hence by homogenization. This is an exact finite polynomial proof, not a numerical guess at factorization. Baba–Granath Proposition 3.19 already studies discriminants and potential good reduction for a different model; the formula here is for the explicitly descended linear net.

If $S$ includes primes above 6, a cheap sufficient way to find integral models with good **curve** reduction outside $S$ is to take coprime $u,v$ with $uv(3v^2-u^2)$ an $S$-unit. In the affine coordinate $\tau=u/v$,

$$
j=64\tau^2/(9(3-\tau^2)^2).
$$

At primes not in $S$, a positive or negative valuation of $\tau$ gives nonzero valuation of $j$, and for $\tau$ a unit the valuation of $j$ is minus twice that of $3-\tau^2$. Thus the condition that $j$ is an $S$-unit is equivalent to both $\tau$ and $3-\tau^2$ being $S$-units. This reduces to the classical two-variable $S$-unit equation $x+(1-x)=1$, with $x=\tau^2/3$ and the extra square condition that $3x$ be square. Effective $S$-unit algorithms could replace bounded height enumeration for this restricted locus.

**Important limitation:** potential good reduction of a curve and of its Jacobian are not equivalent (compact-type degeneration is possible). Baba–Granath Proposition 3.19 is about the curve, not an equivalence with the conductor of its Jacobian. Therefore an $S$-unit restriction is not an exhaustive search of all abelian realizations of a specified conductor. Our broad projective Hecke sieve, below, allows singular reductions to be unknown.

## 3. The inverse Hecke sieve

Use the published Hecke traces of 2.0.4.1-34225.3-a, in the pinned repository [Cremona's bianchi-data](https://github.com/JohnCremona/bianchi-data) and its prime ordering. The known genus-two equation is **not** used to derive the net, select parameters, or fit the twists. It is used afterwards for exact independent algebraic verification. See [sources.json](sources.json) for source SHA hashes and precise input rows. No original Hecke data file is redistributed.

At a split prime $p$, reduce $\tau=u/v$ into $\mathbf P^1(\mathbf F_p)$. Use the polynomial $g$ and direct point count. When the sextic has smooth reduction (check gcd with its derivative and check infinity), the two-dimensional QM trace $a_{\mathfrak p}$ must satisfy the twist-insensitive comparison

$$
(p+1-\#C(\mathbf F_p))^2=4a_{\mathfrak p}^2.
$$

An unknown quadratic twist changes only the sign. A singular local model is treated as unknown, not automatically rejected. Precompute this lookup over all $p+1$ projective residue parameters; the main sieve now needs only modular reduction of $\tau$ and table lookup, not genus-two reconstruction or point counting for each candidate. This is also an adjoint/weight-two K3 filter by v17.

### 3.1 Exact Gaussian parameter search

Use both ideals above split primes through 197, excluding primes above 2,3,5,37, for a total of 38 prime ideals. Search $\mathbf Z[i]$ numerators and denominators with both coordinates of absolute value at most 20, normalizing $v$ by a unit ($\operatorname{Re}(v)>0,\operatorname{Im}(v)\ge0$). There are 705,600 candidate pairs. Successive residue filters leave 404,512; 231,494; 76,636; 25,692; 8,442; 2,820; 982; 172; 104; 98; and 96 survivors. The 96 survive every remaining filter with at least 20 actual smooth comparisons. All reduce to four distinct affine parameters:

$$
\tau=\pm(2+i)/3,\qquad \tau=\pm(18-9i)/5.
$$

They are interchanged by $\tau\mapsto-\tau$ and $\tau\mapsto3/\tau$, and have a single moduli parameter

$$
j=(228+704i)/1369.
$$

The smallest representative $u=2+i,v=3$ matches all 38 smooth comparisons. Independently enumerate the four Gaussian prime generators $1+i,3,2+i,1+6i$ for the primes above 6 and the two primes of the target level, with each exponent in $[-6,6]$, times the four units. This gives 114,244 $S$-unit parameter tests; only 24 pass the $3-\tau^2$ unit condition, and the modular filters leave the same four $\tau$. This is an exponent-bounded calculation, not the complete solution of the $S$-unit equation.

### 3.2 Exact signed twists and algebraic identification

At the smallest parameter, the conic coordinates are $(4+24i,6-12i,30+4i)$. Divide $g$ by $-54$ (a permissible quadratic twist) to obtain

$$
F(x)=x^6+(2-8i)x^5+(-18-18i)x^4+(-60-8i)x^3
+(-72+84i)x^2+(24+72i)x+(24+32i).
$$

For the two target labels 34225.3-a and 34225.3-b, compute exact signed genus-two point-count traces at all 161 listed places of norm at most 997 not above 2,3,5,37. Enumerate the sixteen Gaussian quadratic squareclasses generated by $i,1+i,2+i,1+6i$. The uniquely matching twist multipliers of $F$ are

$$
d_a=i,\qquad d_b=(2+i)(1+6i)=-4+13i.
$$

We now certify the first identification algebraically. Take the known equation $C_1$ from Schembri, Theorem 1.1 (CC BY 4.0; attribution: Ciaran Schembri, *Examples of genuine QM abelian surfaces which are modular*, 2019). Solve the projective linear change of variables between $F$ and $C_1$ modulo both primes above 13, 17 and 29. At all six prime ideals there is a unique normalized matrix. Combining conjugate residues and reconstructing rational entries modulo $6409=13\cdot17\cdot29$ gives

$$
M=\begin{pmatrix}2&1+3i\\-i&1\end{pmatrix}.
$$

Then direct exact multiplication of binary sextics in $\mathbf Z[i]$ verifies

$$
F(2X+(1+3i)Z,-iX+Z)=-8C_1(X,Z).
$$

The sextics are homogenized here. The determinant is nonzero, and $-8i=(2-2i)^2$. Hence the recovered equation $y^2=iF(x)$ is **exactly isomorphic over $\mathbf Q(i)$** to Schembri's curve. Its Jacobian is the genuine modular division-QM surface of discriminant 6 by the existing theorem, and its Kummer resolution realizes the rank-19 adjoint K3 system of v17.

For the second label we use the published fact (Cremona et al., Section 2) that it is a quadratic twist of the first. Any character relating the two representations must be unramified outside the union of the conductors (twisting an unramified invertible representation by a ramified character makes it ramified). Incorporating the recovered twist by $i$, every candidate character is among the sixteen classes used, since the Gaussian field has class number one and the relevant prime support is above 2 and the two stated odd ideals. Our finite comparisons distinguish every other class. Therefore the recovered equation $y^2=(-4+13i)F(x)$ is the identified quadratic twist; relative to $C_1$ the class is $13+4i$. Conjugation gives their conjugate forms. The comparisons exclude the rational prime 3 for simplicity; this does not enlarge the ramification set because the published conductors and the exact first isomorphism already give good reduction there.

This demonstrates a complete inverse path **Hecke data → moduli parameter → explicit sextic → exact verification**, not a new modularity theorem or an inference from finitely many unqualified trace matches.

## 4. Reproduction and follow-up

[recover.mjs](recover.mjs) is a standalone Node.js 18+ replay. It downloads the pinned inputs and checks their Git blob SHA before parsing. [result.json](result.json) records the coefficients of the net, grid and S-unit results, recovered parameters, residue matrices, exact transformation, twist checks and the 21 discriminant evaluations. The integer calculations have been run independently in JavaScript in this checkpoint.

The natural extension is to derive an equally direct model at quaternion discriminant 10 and further discriminants (14,15), and target genuinely non-CM systems without a known geometric realization. For new targets one cannot compare equations with a previously published curve; one must instead certify endomorphisms, conductor and a global Galois comparison, e.g. Faltings–Serre–Livné. The linear net, explicit discriminant and residue-based inverse algorithm are the parts worth comparing carefully against other existing explicit Shimura-curve constructions. They represent method development rather than a declared first discovery.
