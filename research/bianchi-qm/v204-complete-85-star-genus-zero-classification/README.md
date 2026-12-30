# v204 — Full classification within the 85 level-one genus-zero-star discriminants

The last four rank-zero intermediate quotients, D1938,1974,2010,2130, have been independently replayed. This completes the finite **85** candidate set of level-one Shimura curves whose full star quotient has genus zero, as classified in the primary [Padurariu–Saia list](https://api.github.com/repos/fsaia/GenusAtMost2/git/blobs/07020081f41db3288adb7dec5d1646b954a49e19). Within this set, **exactly 81** have the property that every non-CM point defined over an imaginary quadratic field has rational full star image. The four exceptions are D6,10,14,22. This is a geometric property/classification in the indicated subset, not a theorem about every rational quaternion discriminant, nor a proof of generalized Eichler–Shimura. The pinned candidate-list completeness is the identified source result; each positive star-genus-zero check in our equation-free batches was also independently checked via invariant differentials.

## Last four proofs

Using the v198 Jacquet–Langlands exact sign method, and targeted sign eigenspace kernels on the level D new modular symbols (rather than decomposing the entire space), we obtain:
|D|sign (in increasing prime order)|g(Y)|J(Q) torsion upper|Ogg branch lower 2-rank|
|---:|---|---:|---:|---:|
|1938|−,−,+,−|2|2|1|
|1974|+,−,−,−|2|2|1|
|2010|+,−,−,−|3|4|2|
|2130|−,+,+,+|3|4|2|
All four selected sign components have nonzero exact central periods (logged), hence the quotient Jacobians have rank zero. The all-plus differential subspace vanishes, so each intermediate quotient is hyperelliptic with the residual Atkin–Lehner involution. For the upper bound use exact good Hecke determinants with prime-specific torsion correction, and for the lower rank use disjoint stable Ogg branch blocks. In particular D2010 has blocks (10,1),(67,1),(1005,2),(2010,4) and D2130 (10,1),(30,1),(142,2),(2130,4), yielding two rational 2-torsion directions that saturate the upper bound4. Thus J(Q) is killed by2 for each. v198's effective degree-two trace divisor argument gives the property, and v195 converts it to the exclusion of a genuinely independent full QM geometric realization even with arbitrary original integral order and polarization. The targeted GP replay last.gp/log contains each exact period, branch size, good-point order and rigorous bound.

## Ledger and scope

The 81 positive cases are exactly:
```
15, 21, 26, 33, 34, 35, 38, 39, 46, 51, 55, 57, 58, 62, 65, 69, 74, 77, 82, 85, 86, 87, 93, 94, 95, 106, 111, 115, 118, 119, 122, 129, 134, 143, 146, 159, 161, 166, 178, 183, 194, 202, 206, 210, 215, 237, 314, 330, 390, 462, 510, 546, 570, 690, 714, 770, 798, 858, 870, 910, 930, 966, 1110, 1122, 1190, 1218, 1230, 1254, 1290, 1302, 1326, 1410, 1590, 1722, 1770, 1794, 1914, 1938, 1974, 2010, 2130
```
The exact original 85 list and positive ledger are included in ledger.json. Additions were:
- 24 (v187,v192,v193), the original geometrically hyperelliptic genus≥2 level-one list;
- 16 v196, 13 v197, 14 v198, 6 v200, 4 v201, 4 here.
All sets disjoint. The geometric property therefore covers 81/85, not 81/85 of all indefinite quaternion algebras. Some of the intermediate quotient models in earlier batches use the stated Padurariu–Saia preprint results; the arithmetic certificates on those models are independently verified. Classical Ogg, Ribet/JL, CM reciprocity and prior curve-model work are credited. No world-first priority claim.

## Why the remaining four are true geometric exceptions, not merely unprocessed

For D=6,10,22 the level-one X_D has genus zero and no real points. It is a smooth conic over Q. A rational hyperplane cuts a closed degree-two point, whose field is imaginary quadratic; over that field K the conic is P¹. Compose the full star quotient with any nonconstant rational function defined over Q on the quotient. In the chosen K-parameter this is a nonconstant rational function f(T)∈K(T). It cannot take rational values on all but finitely many K-points: evaluating at infinitely many rational a forces f=f^c; evaluating along two distinct rational-centered imaginary translates a+b sqrt(d) and comparing conjugates then forces invariance under two distinct reflections, hence a nonzero translation, impossible for a nonconstant rational function in characteristic zero. Thus there are infinitely many K-points with nonrational star image. Only finitely many CM points have bounded degree (by ring-class-field reciprocity, bounded degree bounds the class number, and there are finitely many imaginary quadratic orders of bounded class number). Consequently there are non-CM nonrational-star points. Prior examples and explicit actual modular QM6 and QM22 families are in v186/v188/v190; no assertion that every such point is modular is needed here.

For D=14 genus one, the actual rational degree-two line-bundle classification of v196 has three classes H and H±T3, where T3 is nontrivial rational 3-torsion. The last two pencils have reflections not in the AL group (composition with a nontrivial order-three translation). Each actual degree-two line bundle on the genus-one curve has a basepoint-free degree-two map to P¹ over Q by Riemann–Roch. Since X14 has no real points, rational fibers are imaginary quadratic points. For either of the non-AL reflections, the finitely many points at which conjugation by that reflection can also equal an AL involution are among the fixed points of the nonidentity products of those automorphisms. Thus outside finitely many points these pencils produce nonrational-star quadratic points. CM points of degree two are finite as above. This explains the D14 exception without assuming universal modularity.

Therefore the property is genuinely false on these four curves and established on the other 81. This does not imply an arbitrary *automorphic* system with one of the four discriminants has a geometric realization. The next stage extends the obstruction to positive-genus star quotients via anti-invariant Pryms, rather than treating this finite 85 list as the whole problem.
