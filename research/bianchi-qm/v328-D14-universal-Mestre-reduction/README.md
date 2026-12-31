# Explicit Mestre-conic reduction on the D=14 Shimura family

This note supplies a short, independently checkable rational-function identity and a concrete genus-two realization of the exceptional point found in v326. It does not claim a new Bianchi newform or a general forward Eichler–Shimura theorem.

For the D=14 family use the parameter (t) of Lin–Yang, [Quaternionic loci in Siegel's modular threefold, Example 30, equation (17)](https://arxiv.org/abs/1807.00466). Write

    q=t(t-1),
    g=3t^6-6t^5+4t^4+4t^3+t^2-6t+3,
    h=36t^8+48t^7-29t^6-34t^5+233t^4+120t^3-138t^2-80t+100.

The absolute Igusa invariant ratios are 8192g^5/q^12, 512g^3(3t+5)^2/q^8 and 128g^2h/q^8. With the same normalization of the Mestre conic as in v154, let L(t) be its three-by-three matrix (explicitly given in reconstruct.gp). On the open locus where the formula and the Mestre reconstruction are nonsingular, the following is an **exact universal identity over Q(t)**:

    H(t)^T L(t) H(t) = c(t) diag(1,14,91(16t^4-13t^2+8)),

where H is the explicit polynomial matrix in reconstruct.gp, det(H) != 0, and c is the first diagonal coefficient of the left side. The script checks the full matrix equality. We found H by removing squared prime-polynomial factors of the determinant locally, then using rational-polynomial Gram reduction at infinity; only the small final polynomial matrix and directly verifiable identity are needed for the proof.

In particular, on the marked curve X14 with coordinates X=4t and Y satisfying Y^2=-X^4+13X^2-128, the last coefficient is -91(Y/4)^2. After rescaling the last coordinate, this is the fixed ternary norm conic U^2+14V^2=91W^2. The associated quaternion (-14,91) is indefinite of discriminant 14: Hilbert symbols at 2 and 7 are -1, the symbols at 13 and the real place are +1, and every other finite prime is unramified. The formula gives a direct constructive implementation on the indicated open locus of the splitting obstruction, not a new statement that the Shimura moduli problem has that obstruction. The marked curve model is due to [González–Rotger, Theorem 3.4](https://arxiv.org/abs/math/0612732); the genus-two reconstruction is the classical Mestre method. In the non-CM marked setting, existence of a rational point of the norm conic supplies a representative of the desired genus-two geometric class when the reconstruction is nondegenerate.

## The exceptional 3-Hecke pair

For K=Q(s), s^2=-29, set t=(105+11s)/169. Direct arithmetic gives

    16t^4-13t^2+8 = -r^2,  r=(16485+9163s)/28561.
    (-77/5)^2+14(3s/5)^2=91.

Hence the vector (-77r/5,3rs/5,1) is a K-point of the small diagonal conic. H transports it to Mestre's conic. The code uses its line parametrization and the cubic covariant to produce the explicit squarefree sextic whose seven coefficient pairs are in v328-model-coefficients.txt, in increasing powers of the variable. Pair (a,b) means a+bs. The resulting curve C/K is w^2=f(z). The program checks the conic identity, degree 6 and nonzero discriminant. An entirely different BigInt binary-sextic transvectant calculation independently recomputes the three invariant ratios, nonzero discriminant and covariant determinant. These agree exactly with the prescribed t. Thus the exceptional geometric class of v326 has an explicit nonsingular genus-two model over K, and conjugating coefficients gives the other class. The marking and standard isogeny results are as in v326; the choice of scalar twist of the displayed sextic is not claimed to be minimal. In particular no conductor, exact classical newform label or globally minimal model is claimed.

The large coefficients reflect an unoptimized parametrization and integral rescaling, not an obstruction to existence. The generic matrix certificate also applies to all eligible nonsingular t-specializations, without solving a separate high-discriminant extension for each. This is different from guessing a sextic by trace matching.

## Replay

Run from this directory with PARI/GP and Node:

    gp -fq -s 256M reconstruct.gp
    node verify-invariants.js

The first script regenerates v328-model-coefficients.txt. The second contains the frozen coefficient data (checked identical at release) and independently verifies absolute invariants using integer arithmetic. The companion logs record the exact checks. No priority claim.
