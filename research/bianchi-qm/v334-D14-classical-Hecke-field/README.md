# Exact Hecke field and classical modular eightfold for the D14 exceptional surface

Let pi be the rational Bianchi system of the gamma-twisted QM surface A/K, K=Q(sqrt(-29)), from v330–332. The specified order-eight character xi makes pi tensor xi invariant under conjugation, and cyclic base change gives a classical weight-two newform g (two choices differing by the quadratic character of K). Its exact level and central character conductor from v332 are 2637376 and 116. We now determine the full Hecke field:

    Q(a_n(g)) = Q(zeta_8, sqrt(21)),   [Q(a_n):Q]=8.

No classical database search or assertion of a new label enters this proof.

At a rational split prime p, if v is either place above p, the Hecke coefficient a_p(g) equals xi(v) a_v(pi). At a rational inert prime with norm p², the standard Frobenius-square trace identity is

    a_p(g)^2 - 2p omega(p) = xi(v) a_v(pi),

where omega is the central Dirichlet character of g. The calculations in field-cert.gp, with independent finite-field point counts, give

    p=11 split: a_v(pi)=-3, xi(v)=zeta_8, so a_11(g)=-3 zeta_8;
    p=17 inert: a_v(pi)=13, xi(v)=i, omega(17)=-i,
                so a_17(g)^2=-21 i.

Thus Q(zeta_8,sqrt(21)) is a subfield of the Hecke field; it has degree eight because 21 is not a square in Q(zeta_8) (also directly tested). For an embedding of the Hecke field fixing Q(zeta_8), the conjugated form g^tau has the same K-base change as g: pi has rational Hecke coefficients and xi's values are all in Q(zeta_8). By the fiber description of cyclic quadratic base change (the non-dihedral case; see v298), there are at most two such distinct forms, namely g and its K-character twist. Hence the Hecke field has degree at most two over Q(zeta_8), proving equality. The proof determines the field, without requiring a choice of sign of a_17 or of all the inert coefficients.

Consequently the rational GL2-type modular abelian variety A_g/Q associated with g has dimension eight. Let L/K be the cyclic degree-eight field cut out by xi. On G_L every conjugate of the K-base-change representation pi tensor xi is precisely the Morita representation rho of A (pi is rational and all conjugates of xi vanish there). Thus

    V_l(A_g)|G_L ≅ rho_l^{⊕8} ≅ V_l(A^4)|G_L,

after algebraic coefficient extension and semisimplification. Faltings's isogeny theorem gives A_g,L ~ A_L^4. In particular End^0_L(A_g) ≅ Mat_4(B_14); the indicated degree-eight Hecke field is a maximal commutative subfield of this central simple algebra. This is an explicit arithmetic instance of the high-dimensional classical modular construction producing a dimension-two quaternionic building block. It does not yield the forward occurrence of all genuine Bianchi forms.

## Audit and reproducibility

The direct GP script verifies the two decisive split/inert point counts, exact ray values and field-degree certificate using the compact model of v328a. The broader optional Python script computes Morita traces and xi and omega values at good rational primes 11≤p≤300; the inert coefficients' squares divided by omega are explicitly determined without attempting to choose their signs. In the sample all nonzero such inert squares have squareclass 21, consistent with the exact field. This last squareclass observation is a finite computation, not a separate claim of an all-primes theorem.

Run from this directory:

    gp -fq field-cert.gp
    gp -fq characters.gp > characters.log
    python traces.py > traces.log
