# v140 addendum — The genus-three reverse curve has an explicit elliptic Weil-restriction Jacobian

Independent native audit, 30 December 2026. In the full $A_4$ residual case the proposed decomposition is correct, and the elliptic twist can be determined from the quartic étale algebra *before* finding a moduli parameter. This does not determine all rational points of the genus-three curve, but replaces its rank calculation by one elliptic-curve rank calculation over a cubic field. In particular a certified rank-zero case permits a finite, unconditional rational-point enumeration. No claim that every target has such rank or that a surviving point realizes the full compatible system.

## 1. Geometry and the three elliptic quotients

Let $R/K$ be the four-dimensional étale algebra, with full $A_4$ permutation group of its four geometric embeddings, and $S$ its splitting field. The genus-three curve of v140 is

$$C_R:\quad\operatorname{Tr}(r)=\operatorname{Tr}(r^2)=0,\qquad v^2=-\operatorname{N}(r),$$

with weights one on $r$ and weight two on $v$. Over $S$, order the four coordinates $r_i$ and use the invertible Hadamard parametrization of the trace-zero space

$$r=(x+y+z,\ x-y-z,\ -x+y-z,\ -x-y+z).$$

Their sum is zero, their sum of squares is $4(x^2+y^2+z^2)$, and their product is $(x^2-y^2-z^2)^2-4y^2z^2=2(x^4+y^4+z^4)$ on the conic. Thus over $S$ the curve is

$$x^2+y^2+z^2=0,\qquad v^2=-2(x^4+y^4+z^4).$$

The Klein four group $V_4$ of double transpositions in $A_4$ acts by sign changes of two of $x,y,z$, equivalently of one sign projectively, and fixes $v$. For example $i=(12)(34)$ fixes $x$ and negates $y,z$, which is the same weighted-projective action as negating $x$ only. On the affine chart $z=1$, its quotient is precisely the genus-one curve

$$D_0:\quad v^2=-4(y^4+y^2+1)$$

because $x^2=-y^2-1$. The other two nonidentity involutions give identical quotient models by permuting $x,y,z$.

After replacing $v$ by $2w$, the binary quartic $w^2=-(y^4+y^2+1)$ has classical invariants $I=13,J=-70$ (in the usual conventions $I=12ae-3bd+c^2$, $J=72ace+9bcd-27ad^2-27b^2e-2c^3$). Its Jacobian is $Y^2=X^3-351X+1890$ by the standard binary-quartic Jacobian formula $Y^2=X^3-27IX-27J$ (see T. Fisher, [*On binary quartics and the Cassels–Tate pairing*](https://doi.org/10.1007/s40993-022-00376-z), §2). Shifting/scaling gives the rational elliptic curve

$$E_0:\quad Y^2=X(X^2+2X-3).$$

Indeed the shift $X=u-2/3$ yields short coefficients $-13/3,70/27$, and scaling by 3 gives the preceding short equation. Its $j$-invariant is $35152/9$, not an algebraic integer, so it is non-CM. These are exact rational-coordinate identifications, not just matching $j$-invariants up to an unspecified twist.

## 2. Determine the twisting character already from the quartic field

Fix the involution $i=(12)(34)$, and let $L=S^{V_4}$ be the cyclic cubic resolvent field. The involution $i$ is defined over $L$ (its conjugation stabilizer in $A_4$ is exactly $V_4$), and its quotient $D_i=C_R/\langle i\rangle$ is defined over $L$. Over $S$ the above coordinates identify its Jacobian with $E_0$. Of the four elements of $V_4$, the element $i$ acts trivially on the quotient, while either other nonidentity element acts on $D_0$ by

$$(y,v)\longmapsto(-y,v)$$

on the chart $z=1$ (normalize the new $z$ by common sign). This involution is nonidentity and has fixed points at $y=0$ over the algebraic closure. Its action on the Jacobian is therefore $[-1]$: an involution inducing the identity on the Jacobian would be a translation by a nonzero 2-torsion point (after a choice of origin), which has no fixed points. Thus the descent character of the quotient Jacobian is the unique quadratic character on $\operatorname{Gal}(S/L)=V_4$ with kernel $\langle i\rangle$. There is no residual choice of sign from the hyperelliptic coordinate, which was fixed in the coordinate permutation construction.

This character has an explicit squareclass. Choose **any** primitive generator of the quartic field, subtract a quarter of its trace, and write its four conjugates $\alpha_1,\ldots,\alpha_4$ with sum zero. Put $s=\alpha_1+\alpha_2$, $z_*=s^2$. The element $s$ is nonzero: if a pair sum vanished, the other pair sum would also vanish, the depressed quartic would be even and its root permutation group would preserve the opposite-root pairing, incompatible with full $A_4$. On $s$ the elements of $V_4$ fixing it are exactly $1,i$; the other double transpositions exchange the pair with its complement and negate it. Consequently $S^{\langle i\rangle}=L(\sqrt{z_*})$ and the descent character just found is $\chi_{z_*}$. Any other primitive trace-zero generator produces the same squareclass in $L$ for this chosen partition, because the ratio of its pair sum to $s$ is fixed by $V_4$.

For a general depressed monic quartic $X^4+bX^2+cX+d$, the three pair-sum squares are the roots of

$$z^3+2bz^2+(b^2-4d)z-c^2=0.$$

To check, factor $(X^2-sX+u)(X^2+sX+w)$, obtaining $b=u+w-s^2$, $c=s(u-w)$, and $d=uw$; square the middle formula. The squares are distinct for a separable quartic with $A_4$ splitting group and their cyclic permutations are the usual cubic resolvent. For the particular QM6 polynomial $X^4+2jX-j$, the resolvent is $z^3+4jz-4j^2$. But the preceding general formula makes clear that $z_*$ is computable directly from the known quartic étale algebra, **not** only after finding the special $j$ value.

The twist of the quotient Jacobian over $L$ is therefore exactly

$$\operatorname{Jac}(D_i)\simeq E_0^{(z_*)}:\quad Y^2=X(X^2+2z_*X-3z_*^2).$$

After adjoining $\sqrt{z_*}$ this model becomes $E_0$ by dividing $X$ by $z_*$ and $Y$ by $z_*^{3/2}$. The above descent cocycle is precisely the required $[-1]$ sign. This argument fixes the quadratic twist, which is stronger than identifying a rational $j$-invariant.

## 3. Isogeny and rank

For each nonidentity $i$ of the geometric $V_4$ the quotient morphism $C_R\to D_i$ induces a pullback on Jacobians, defining over the corresponding field an abelian subvariety of $J=\operatorname{Jac}(C_R)$ up to finite kernel. Pullback identifies $H^1(D_i,\mathbf Q_\ell)$ with the invariant subspace $H^1(C_R,\mathbf Q_\ell)^{i=1}$ by pullback/trace (one may choose any characteristic-zero cohomology here). Let the multiplicities of the trivial and three nontrivial $V_4$ characters in $H^1(C_R)$ be $m_0,m_1,m_2,m_3$. Each quotient has genus one, so the three fixed subspaces each have dimension two, giving $m_0+m_i=2$ for each $i$. The total dimension is six, hence $m_0=0$ and $m_i=2$. The three pullback subspaces are complementary. Therefore the sum of quotient pullbacks from the product of the three elliptic Jacobians over $S$ is an isogeny onto $J_S$.

The three quotients form a single orbit under the cyclic cubic $\operatorname{Gal}(L/K)$. The sum morphism descends to the Weil restriction, by the trace/addition construction on morphisms of abelian varieties. We obtain a genuine $K$-defined isogeny

$$\boxed{\operatorname{Res}_{L/K}E_0^{(z_*)}\longrightarrow\operatorname{Jac}(C_R).}$$

Its degree need not be specified for the following conclusion. Weil restriction and isogeny invariance of Mordell–Weil rank imply

$$\operatorname{rank}\operatorname{Jac}(C_R)(K)=\operatorname{rank}E_0^{(z_*)}(L).$$

The weaker residue groups fit the same geometric construction. If the residue image is contained in $V_4$, all three involutions are individually defined over $K$ and the Jacobian is $K$-isogenous to the product of three quadratic twists of $E_0$ given by their corresponding characters restricted to the residue group (some twists may be trivial). If the image is $C_3$, the quotient orbit has cubic field $L=S$ and trivial stabilizer action, so the Weil restriction is of $E_0/L$ itself. The character description avoids a possible zero pair-sum for a poorly chosen generator in a reducible four-point algebra. The full-$A_4$ case above has no such degeneracy.

## 4. An unconditional effective rank-zero route

The elliptic twist has full rational 2-torsion over $L$, with $X=0,z_*,-3z_*$. Hence full 2-descent over $L$ is directly applicable. If one obtains an unconditional proof that $E_0^{(z_*)}(L)$ has rank zero, there is an effective finite search for all $C_R(K)$, without any effective-Mordell conjecture and without needing to know an initial point on $C_R$.

Indeed choose any explicitly defined effective divisor class $D$ of positive degree $m$ on the projective genus-one quotient $D_i/L$, obtained for example by a suitable hyperplane section of an explicit projective model (or a degree-four divisor by pulling back a line divisor of the degree-two cover's base conic). This does not require an $L$-rational point. The map

$$D_i\longrightarrow\operatorname{Jac}(D_i)=E_0^{(z_*)},\qquad P\longmapsto m[P]-D$$

for such a class of degree $m>0$ is a finite morphism (over the algebraic closure it is a translation of multiplication by $m$ after the Abel–Jacobi isomorphism). Compose it with $C_R\to D_i$. Every $K$-rational point of $C_R$ maps to an $L$-rational point on the rank-zero elliptic curve, hence to a member of its finite torsion group. A computable exponent bound for that torsion group follows by injecting prime-to-residue-characteristic torsion at two good primes of distinct residue characteristics. Enumerate all points of the resulting finite division scheme over $L$, solve the finite fibers of the composite morphism over $L$, then retain their $K$-rational coordinates. The morphisms, group scheme and fibers are explicitly computable by the usual algebraic curve/Jacobian arithmetic; the argument establishes finiteness and termination irrespective of rational solubility of the genus-one quotient. Rank-zero itself must be certified, not assumed from small numerical searches. A low nonzero rank can make Chabauty useful, but it does not automatically guarantee a complete practical enumeration.

Parent `check_jacobian.py` computes exact projective point counts for a known v36 control over the good degree-one places of $K$. Its comparison uses the correct formula for the Weil restriction: if the cubic resolvent has no degree-one root (inert cubic), the trace of Frobenius on the three permuted elliptic summands is zero; if it has three roots, sum the three traces of the displayed twists. This is consistent with the proved global isogeny. The isogeny proof itself is by the explicit geometric quotient/descent, not by a finite trace match.

This reduction does not prove the desired field has a $K$-rational moduli point. Any surviving point must still be checked against the full characteristic-zero Bianchi system. No general effective Mordell or generalized Eichler–Shimura theorem is being claimed.
