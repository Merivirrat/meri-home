# Variable extension-field carriers: no discriminant penalty in stable height

The partial-overlap theorem allows the auxiliary geometric construction over a varying extension rather than the original number field. Weil restriction transfers it back while retaining the rank-one degeneration, provided one specifies the local splitting at the Steinberg place. This is a useful interface for geometric or local-to-global construction methods over extensions; it does not assert that those methods supply the required bounds.

Fix the target rho over K with the rational integral weight-one Frobenius traces, cyclotomic determinant, strong residual irreducibility and primitive unipotent inertia at v not over p, as in v364. Let L_n be its projective mod-p^n splitting field; do not confuse this with the varying auxiliary K-extension F.

## Extension-field criterion

Let F/K be any finite extension, unramified at v. Suppose it has a place w_0 above v with F_{w_0}=K_v. Let X/F be a positive-dimensional abelian variety, semistable of toric rank one at w_0 and having good reduction at all other places of F over v. There are no assumptions on its other bad places or on the absolute discriminant of F. Define

    d'_n = [F L_n : F L_n intersect F(X[p^infty])].

Let A=Res_{F/K} X and m=[F:K], g_X=dim X. Then

    dim A=m g_X,
    h_F(A)=m h_F(X),
    d_n=[L_n:L_n intersect K(A[p^infty])] <= d'_n,

where h_F means stable Faltings height of the indicated abelian variety, not the subscript field F.

Indeed A over an algebraic closure is the product of the m conjugates of X. Stable height is invariant under finite base extension and under field conjugation, and additive in products, giving the equality. In particular there is no discriminant term as there would be in a relative (nonstable) height. Over K_v, the local Weil restriction is the product over places w above v of Res_{F_w/K_v} X_w. Because the extension is unramified, inertia acts separately on the cosets in the induced Tate representations; each X_w has semistable reduction, and the monodromy rank of its summand is [F_w:K_v] times the original toric rank. Only w_0 contributes, at degree one. Thus A is semistable at v of toric rank one.

The induced Tate representation has m nonzero direct-sum blocks. If a Galois element is the identity on it, its permutation of blocks is trivial, so it lies in the kernel of the faithful coset action and in G_F; on the distinguished block it kills the Tate module of X. Consequently K(A[p^infty]) contains the field F(X[p^infty]). In particular M=K(A[p^infty]) contains F, and by base change

    [L_n:L_n intersect M] = [F L_n M:M]
       <= [F L_n:F L_n intersect F(X[p^infty])].

Suppose there is an integer 1<=k<=n such that d'_n<=p^(3(n−k)). The intersection over K must be nonabelian: an abelian quotient of the projective target has relative degree at least |PSL2(F_p)| p^(3(n−1)), strictly bigger than p^(3(n−1)). The partial-overlap classification therefore yields a full captured depth at least k, i.e. L_k subset K(A[p^infty]). Apply the explicit v364 threshold with the above dimension and height. If

    p^k > B(K,S,p,m g_X,m h_F(X)),

then there is an elliptic curve E/K realizing rho. Here B is the maximum of the explicit isogeny bound, stable denominator-height bound, and uniform finite Frobenius bound in v364. It depends on the original K, not on the discriminant of F.

In particular let F_n,X_n vary with n and suppose k_n tends to infinity, d'_n<=p^(3(n−k_n)), and

    (m_n g_{X_n})^5 log(2 m_n g_{X_n})
      + (m_n g_{X_n})^3 log max{2,m_n h_F(X_n)} = o(k_n).

Then this construction forces occurrence. For example a fixed-dimensional X_n and a bounded-degree extension, with subexponential stable height relative to k_n, suffice. Unlike a construction requiring F_n to belong to a fixed finite list of number fields, this criterion does not require their absolute discriminants to be bounded at all. It also allows one to capture only a shorter part of the tower over F_n.

## Why this is not a trivial construction

Obtaining an auxiliary abelian variety over a finite extension with prescribed mod-p^n behavior by a level-structure moduli cover does not itself solve the problem: the extension degree might be exponential in n. Similarly, a local primitive unipotent on a curve with one nonseparating node can be arranged independently, but that does not enforce the requested target splitting-field containment. The required quantitative construction is a *simultaneous* low-degree global point on a suitable twisted moduli space, with controlled stable height and this particular local degeneration. Unramified splitting with a single degree-one bad place is a meaningful additional condition: total toric rank of a Weil restriction can be higher if several local places degenerate, and a ramified local Weil restriction of a semistable variety need not be semistable at all. These hypotheses are not silently discarded.

The result uses only the preceding occurrence theorem, formal Weil restriction and stable heights. It is not a universal Eichler–Shimura proof, nor a priority claim.
