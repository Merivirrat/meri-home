# Eight strict elliptic realizations correcting the D903 level (9) fake-curve labels

Let K=Q(a), a²−a+226=0, of fundamental discriminant −903. Define two rational elliptic base curves using their rational j:

    j_A = 110592, k_A = j_A/(1728−j_A) = −64/63,
    j_B = 27,     k_B = j_B/(1728−j_B) = 1/63,
    E_{k,d}: y²=x³+3k d² x+2k d³.

The following eight exact equations have conductor ideal (9) of norm 81, and the entire compatible Galois representations of the named source forms agree with these elliptic curves.

| 2.0.903.1-81.1 suffix | k | d |
|---|---:|---|
| a | −64/63 | −10a−562 |
| b | −64/63 | 6a−66 |
| i | −64/63 | −2a+22 |
| j | −64/63 | 30a+1686 |
| c | 1/63 | −a+11 |
| d | 1/63 | 15a+843 |
| g | 1/63 | −5a−281 |
| h | 1/63 | 3a−33 |

These eight non-CM rational rows are bc=-1 (twists of rational classical base-change forms), and each is listed among fake curves/status −1 in the pinned and current default John Cremona `bianchi-data/missing_curves.txt` (default blob a964907680bac2b277128d5a7b50dc37caf551cb). The connected current ecnf-data file `IQF/curves.2.0.903.1` at blob 44a5801387997beee1fc5a56b2206edd7cd35da7 contains only the distinct labels 81.1-e/f, not the eight here. The present strict comparisons correct that specific catalogue classification. No claim of worldwide priority or external catalogue modification is made.

## Discovery and exact model data

The intrinsic source Schur test eliminated the division-QM possibility. As for D915, the rational twist flag led to a rational-j screen from trace squares. We used the split rational prime traces, good ramified traces at 7 and 43, inert rational prime 5 where the degree-two trace −1 implies a rational elliptic trace of absolute value 3, and the split dyadic parity of j. For good elliptic curves j is integral outside the bad rational prime 3; we tested m/3^n with |m|<=10^10 and 0<=n<=13. For the first group the non-CM integral hit is 110592; the second group's unique integral hit is 27. The CRT screen is a finite discovery procedure only. The base curves are non-CM, witnessed by distinct ordinary quadratic Frobenius fields at 17 and 19.

Put S={two primes above 2, one above 3, one above 7}. PARI certifies the ordinary class group [8,2] and trivial S-class group; the S-unit generators are a+5, 2, 3, a−11, together with −1. Enumerating the 32 squareclasses yields precisely four conductor-(9) twists for each of the two j values. We verify every signed source Hecke entry (26 for each target), with exact source prime order by norm and HNF upper-right entry. All eight distinct signed trace matches are shown in `twists.log`. Classical modularity, cyclic base change and quadratic twisting give modularity of the displayed curves; their exact equalities to the specified sources are proved below, rather than deduced from merely these finite trace matches.

## 1. Common residual S3 field in each of the two groups

Work at coefficient 2, using Mok's local-global and Hodge–Tate compatibility, cyclotomic determinant and the usual semisimplified residual classification over F2. The source has a Q2 model because 2 splits K (intrinsic Schur theorem). Every source here has odd good traces, so its residual semisimplification is either cyclic order three or S3. The cyclic cubic case is impossible: the exact ray group modulo (6) has invariants [24,2], cubic rank one. On a good place of norm 17 in group A, and norm 19 in group B, the ray coordinate in the cubic quotient is 0 but the trace parity is odd. This excludes all such cubic characters, in the precise conductor bound as in the independent D915 proof. The traces are thus absolutely irreducible with S3 residual image.

The four source labels a,b,i,j have identical parity, and the four labels c,d,g,h have identical parity (separate exact check). The two actual rational elliptic 2-division cubic fields are:

| j group | rational cubic | discriminant | sign squareclass in K |
|---|---|---:|---|
| 110592 | X³−6X−2 |756|−43|
| 27 | X³−6X−12 |−3024|43|

The exact root embeddings of the actual 2-division polynomials into these cubics are checked in `actual.gp/log`; both cubics remain irreducible over K and their discriminants are nonsquares in K. Thus their residual splitting fields over K are S3, invariant under quadratic twisting.

For a target sign character unramified outside places over 2 and 3, the certified K(S,2) dimension is four (S now consists only of the two dyadic primes and the prime over 3). It is constrained by odd Hecke traces to vanish at residual rotations. The independently checked residue rows have rank 3 in both groups, leaving precisely the squareclass −43 in group A and 43 in group B (explicit square relations in the arithmetic log). As the sign is nontrivial these are the unique sign extensions.

Over each sign field the cyclic cubic character is unramified outside the places over 2 and 3. At 2 use tame exponent one; at 3 use the safe depth e+floor(e/2)+1 at ramification index e, by the local logarithm on principal units. The two resulting certified ray groups have invariants [48,6,3,3,3,3] and [48,6,6,3,3,3], each cubic rank 6. Enumerate all 364 nontrivial inverse-pairs of cubic characters; the explicit odd/even Frobenius constraints, including the trivial Frobenius square over each sign-inert prime, leave exactly one line in each case. The exact arithmetic is recorded in `residual.log`. Therefore the target source and the actual curves have the same residual splitting field, and the matrix representations are conjugate since Aut(S3)=Inn(S3).

## 2. Strict characteristic-zero comparison

The first-discrepancy (Faltings–Serre) criterion from v218 applies to both groups, with common S3 reduction, equal determinant, and ramification restricted to the primes over 2 and 3. The cubic line fields' absolute class groups and S-class groups are independently certified by `bnfcertify`. In the two groups:
- base K class [8,2] and S-class trivial, squareclass dimension 4;
- group A cubic line field class [216,2], S-class [9], squareclass dimension 6;
- group B cubic line field class [24,2], S-class trivial, squareclass dimension 8.

The independent S-squareclass dimension/valuation checks are in `basis-audit.gp/log`. Since both cubic S-class groups are odd, the actual S-units and fundamental units plus torsion generate the whole squareclass space.

Using all good source primes of nonidentity residual type, compute the exact lifted squareclass residue rows. The scalar K rank from the residual order-three primes is 3/4 for each group with sole sign kernel as above. The augmentation Shapiro line-field ranks are **6/6 and 8/8**. These kill the first possible trace-equal discrepancy modulo all higher powers of 2: the augmentation cocycle is a coboundary and the scalar sign is itself an inner coboundary, as proved in v218. Hence the two 2-adic representations are conjugate in characteristic zero for every one of the eight signed labels. Compatibility and Chebotarev identify their entire compatible Galois systems, not merely the stored traces.

This exact proof does not require completeness of the rational newform enumeration at level (9), does not assume the generalized Eichler–Shimura conjecture, and is not a finite trace-recognition argument.

## Replay

Use the pinned bianchi-data commit 73d00de01edf963b8ed144f0ac8a9f9460155a96 at the indicated path. Source SHA 934a9b720c111c34db7395963e85b6caee183510 is verified before extracting the eight rows.

    python bianchi-D903-twisted-elliptic/source.py
    python bianchi-D903-twisted-elliptic/jsearch-a.py
    python bianchi-D903-twisted-elliptic/jsearch-c.py
    python bianchi-D903-twisted-elliptic/check-groups.py
    gp -q -f bianchi-D903-twisted-elliptic/twists.gp
    gp -q -f bianchi-D903-twisted-elliptic/actual.gp
    gp -q -f bianchi-D903-twisted-elliptic/c3.gp
    gp -q -f bianchi-D903-twisted-elliptic/residual.gp
    gp -q -f bianchi-D903-twisted-elliptic/basis-audit.gp
    gp -q -f bianchi-D903-twisted-elliptic/discrepancy.gp

Related rigorous comparison proof: [D915 v445](../bianchi-D915-twisted-elliptic/README.md), [v218 comparison theorem](../v218-line-field-Shapiro-effective-comparison/README.md), [intrinsic source Schur theorem v444](../bianchi-intrinsic-schur-gcd/README.md). No raw source rows are republished.
