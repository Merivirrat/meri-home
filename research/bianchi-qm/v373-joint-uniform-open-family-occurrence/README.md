# A general fixed-family occurrence bridge via the joint Cadoret–Tamagawa theorem

The explicit Lefschetz criteria can be strengthened in a noneffective form by applying an established uniform open image theorem to the **joint** representation of the geometric family and the constant Bianchi target. No specific geometric full-monodromy hypothesis, local Steinberg direction, large p, or branch count is needed in this version. The bounded-degree assumption on the parameters remains essential to this argument.

Let K be a number field, U/K a smooth geometrically connected curve, and A->U an abelian scheme. Fix a coefficient prime l and a rational weight-two Bianchi target as in v359: strongly absolutely irreducible, with pure integral Frobenius traces, determinant cyclotomic and projective algebraic monodromy PGL2. Write W=Ad^0 rho over Q_l with stable lattice, and let L_n/K be its mod-l^n splitting field. For a closed point x of U let F_x=k(x), M_x=F_x(A_x[l^infty]) and

    I_{x,n}=[F_x L_n intersect M_x:F_x].

**Theorem.** Either the target potentially occurs in every specialization A_x, or, for each integer D>=1, there is a finite set X_D of closed points of degree <=D and a uniform constant B_D such that I_{x,n}<=B_D for every n and every degree <=D point outside X_D. In the second case, if the I_{x,n} are unbounded for degree <=D points (as n may tend to infinity), the target occurs in one of the finitely many exceptional fibers.

In particular, if one can construct arbitrarily deep target overlaps in individual fibers over varying fields of bounded degree, within any fixed family over a curve, then the existence of a Bianchi elliptic/full-QM realization follows (with the usual rational-weight-two descent conditions of v359). Uniform heights and bad-place support of the candidate fibers are not required. The theorem is not asserting that a suitable family or overlaps exist.

## Joint representation and the uniform theorem

Take the direct sum representation of pi_1(U) on the generic integral l-adic Tate module of A and the fixed lattice of W pulled back from G_K. Write its compact image Gamma inside Gamma_A × Gamma_W. The geometric fundamental group acts trivially on W, and its Lie algebra on the abelian scheme's Tate module is semisimple by the standard geometric monodromy theorem. In particular the joint representation is geometrically Lie perfect (GLP). This is precisely the standard abelian-scheme example in [Cadoret–Tamagawa, Uniform open image I, §5.1](https://webusers.imj-prg.fr/~anna.cadoret/UOI1.pdf); the addition of a constant representation does not change its geometric image at all.

For any fixed D, [Cadoret–Tamagawa, Uniform open image II](https://webusers.imj-prg.fr/~anna.cadoret/UOI2.pdf) gives a finite exceptional set X_D of closed points of degree at most D with specialized joint image Gamma_x not open in Gamma, and a uniform integer B such that [Gamma:Gamma_x]<=B for all remaining closed points of degree at most D. In contrast to a uniform open-image theorem applied just to A, this includes the arithmetic relations with the target, which is the relevant missing ingredient.

## Exact kernel dichotomy

Let J=ker(Gamma->Gamma_A) and C=pr_W J. The latter is a closed normal subgroup of Gamma_W because the projection of Gamma onto the constant target is surjective. Since Gamma_W has dense projective monodromy SO3, its Lie algebra is absolutely simple (as in v359). A closed normal C is either trivial or open: a nonzero Lie ideal gives openness; a finite normal subgroup centralizes a Zariski-dense subgroup of the connected SO3 and lies in its trivial center.

If C=1, the generic projective target factors through the generic Tate image. This factorization restricts to every specialization, so W|G_{F_x} factors through the actual p-adic Tate image of A_x. By v359, rho|G_{F_x} potentially occurs in A_x. A single closed point is enough to obtain occurrence over K by Weil restriction and descent. This is the first alternative.

Suppose C is open. For a closed point x choose its joint specialization image Gamma_x and define

    C_x=pr_W(Gamma_x intersect J).

It is exactly the image of the kernel of G_{F_x}->Aut(T_l A_x) on W. The groups are well-defined up to the appropriate conjugation from choices of etale paths, which does not affect indices. For any nonexceptional degree <=D point, the injection

    J/(J intersect Gamma_x) -> Gamma/Gamma_x

of coset sets gives [C:C_x]<=[Gamma:Gamma_x]<=B. Thus [Gamma_W:C_x]<=[Gamma_W:C]B. At finite target level n, the image of C_x is the relative Galois group over the intersection field, while the image of G_{F_x} on W at level n describes the full mod-l^n field over F_x. Therefore

    I_{x,n} = [Gamma_{W,x} mod l^n : C_x mod l^n]
            <= [Gamma_W:C_x]
            <= [Gamma_W:C] B.

No estimate involving the dimension of A, the discriminant of F_x or the heights of its fibers appears. This proves the uniform bound.

If the I_{x,n} are unbounded in degree <=D, they must be unbounded on the finite exceptional set, hence for some single fixed x_0. Apply the same normal subgroup dichotomy inside the constant target's restriction to G_{F_{x_0}}, whose algebraic monodromy remains SO3 after finite extension. An open C_{x_0} would bound I_{x_0,n} by its fixed index, a contradiction. Thus C_{x_0}=1. By v359 the target appears potentially in this fixed A_{x_0}; Weil restriction and its descent argument give occurrence over K.

One can also work over arbitrary auxiliary fields of degree <=D containing x, instead of just F_x. Such further base change increases an intersection degree by at most [F:F_x]<=D. To see this, for two Galois extensions L/F_x and M/F_x, one finite, put N=F L intersect F M. Then [F L:F M intersect F L] is at least [L:L intersect M]/[F:F_x], from the degree formula after adjoining F to L M over M. Thus [N:F] <= [F:F_x] [L intersect M:F_x]. This proves the same qualitative conclusion for individual fibers over varying bounded-degree auxiliary extensions.

## Relation to current research and limits

The new input here is not another uniform open-image theorem; it is its application to the joint constant-target/family system together with the absolute-simple adjoint kernel dichotomy. The closely related [Cadoret–Tamagawa, Ghosts and families of abelian varieties with a common isogeny factor (JEMS, online 2025)](https://ems.press/journals/jems/articles/14298533) studies common isogeny factors of specializations, especially over finite fields where unexpected ghost motives can obstruct descent. Our argument is in characteristic zero and begins with a target representation, not an already-existing common abelian isogeny factor, so it does not use or assume the finite-field ghost theory. Its uniform inputs are precisely the classical characteristic-zero GLP theorems cited above.

This general fixed-family bridge supersedes the branch count and full-Sp assumptions of v371–372 for qualitative bounded-degree finiteness of *unbounded individual overlaps*, but it does not say all nontrivial residual intersections form a finite set. Nor does it combine arbitrary infinitely many weak overlaps from distinct fibers into one strong overlap: an infinite compositum of finite pro-l pieces can behave differently. It gives no effective list of the exceptional closed points and no positive construction of particular Bianchi overlaps. No universal occurrence or priority claim is made.
