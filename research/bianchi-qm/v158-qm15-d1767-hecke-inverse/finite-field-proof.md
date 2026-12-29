# Hecke-only recovery of the full ramified level-three field, D1767 QM15

**Main result:** the 26 originally stored catalogue Hecke coefficients
for 2.0.1767.1-9.1-a alone recover the full degree-18 projective
mod-3 field over K(zeta_3), and then the explicit unit inverse recovers
j=225 and four full marked K-points. No model-derived traces, new
mixed-operator probes or previously known moduli parameter are
needed for this computation. Section 5 is the strongest certificate;
sections 1–4 give an independent point-count control and the proof
of the field-extraction principle.

This is an independent field-reconstruction control, **not** a new Bianchi
realization. The four D1767 labels in v68 already have verified full-QM15
genus-two models and global Hecke comparison. We use one of those exact
sextics solely as an oracle for good Hecke traces. None of the Shimura
coordinates or geometric level-three fields are used in the calculation.
The geometric realization from v68 supplies the rational trace and
division-at-3 inputs; the same field algorithm then works from Hecke
coefficients alone when these properties and the ramification support are
known independently.

## 1. Group and Hecke tests

Work over K=Q(sqrt(-1767)) and k=K(zeta_3)=Q(sqrt(-3),sqrt(589)). Let C_3
be the division trace algebra at the coefficient prime 3. Its unique
maximal order O has radical P with O/P=F9, P^2=3O. The projective
full mod-3 image modulo {±1} of the norm-one group (norm one **mod 3**)
is the semidirect product V⋊C2 where V=(F9,+), and C2 acts by -1.
The actual image may be a proper subgroup. Over k the norm is one mod 3
by the cyclotomic determinant.

For a good place with residue norm q≡1 (mod 3) and rank-two trace a,
the image in the sign quotient C2 is nontrivial exactly when a≡0 (mod 3):
the norm-one F9 residues are ±1,±sqrt(-1), and reduced trace mod 3
is zero exactly for the latter two. Let M/k be the sign field.
For any place of M above an unramified good place of k with residue
degree one, the full projective Frobenius splits if and only if

    1 + q - a ≡ 0 (mod 9), or 1 + q + a ≡ 0 (mod 9).

Indeed these are the reduced norms of g-1 and g+1, respectively.
In a local quaternion division algebra, valuation of reduced norm
equals the P-adic valuation normalized by v_P(P)=1; hence divisibility
by 9 detects congruence to one of ±1 modulo P^2. These tests use only
good Tate traces and norms.

Here the v68 level and coefficient prime give the ramification support
S={primes above 2 or 3} over k, and the same support above M: the
representation, and therefore its finite quotient, is unramified
outside S. The tested places all have rational residue degree one,
lie outside S, and are good directly on the given model (squarefree
polynomial of degree five or six). This avoids any dependence on a
bad model's singular point count. The arithmetic trace is (q+1-#C)/2,
as usual for the full-QM surface.

## 2. Exact sign field from six squareclasses

The script sign.gp takes the quartic field

    y^4-y^3+148 y^2+147 y+21609 = 0.

It has discriminant 3122289, contains roots of both X^2+3 and X^2+1767,
and thus is the required biquadratic k. PARI/GP 2.17.2 bnfinit followed
by bnfcertify certifies class group [8,2]. Localizing at the four primes
over 2,3 gives trivial S-class group. Consequently all quadratic
extensions unramified outside S are represented by S-unit squareclasses,
of dimension 6 (one torsion, one fundamental unit, four additional
S-units). Exact generators and their S-valuations are printed.

For every degree-one good prime over rational p≤1800 the evaluation
row consists of six Legendre symbols, written additively in F2.
The right-hand bit is one precisely when the good trace is zero
modulo 3. There are 240 rows; their rank is 6 and every equation is
consistent with the same unique nonzero solution

    [0,1,0,0,1,0] (basis order: torsion, fundamental unit, S-units).

Thus the sign field is exactly M=k(sqrt(d)), with

    d=(427 y^3+861229)/148.

This is an exact global character identification by full squareclass
rank, not a probabilistic match of finitely many primes.

## 3. Exact anti-invariant cubic space

The reduced absolute defining polynomial for M is

    x^8-17 x^6+364 x^4+1275 x^2+5625.

The script cubic.gp independently checks the relative quadratic
equation and the inclusion of k, certifies the class group [4,2],
discriminant 9748688599521, and trivial S-class group. The involution
tau of M/k sends x to -x. The cubic S-unit class space has dimension
10: root-of-unity part, three fundamental units, six added S-units.
The exact basis G, and its tau action C, are printed. To compute C
we first recover S-exponents from valuations, then use bnfisunit to
recover the ordinary unit; all coordinates are verified by
multiplication in M and C^2=1 modulo 3.

Over M the projective mod-3 extension L/M has elementary abelian
3-group of rank at most two. Since M contains mu_3 and the involution
tau fixes it, Kummer theory identifies the extension with a subspace W
of the cubic S-unit classes. More precisely the radicand valuations
outside S are multiples of 3; trivial S-class group permits changing
each radicand by a cube to an S-unit. Inversion conjugacy on the
elementary abelian subgroup forces W into the **minus** eigenspace
for tau (the Kummer pairing with mu_3 is perfect). This minus
eigenspace has dimension four, with basis columns

    (2,1,0,0,0,0,0,0,0,0),
    (0,0,1,0,0,0,0,0,0,0),
    (0,0,0,0,0,0,2,0,1,0),
    (0,0,0,0,0,0,0,2,0,1)

in the order (torsion, ordinary units, six S-units) printed in the log.

Each degree-one good M-prime tested gives a linear form on this
four-dimensional space: the cubic residue characters of the four
radicands, normalized using the same reduced zeta_3. A prime splits
completely in L iff all classes of W have zero value. The actual
split/nonsplit bit comes exclusively from the mod-9 norm criterion
of section 1. Among tested places p≤1800 there are 24 splitting rows,
of rank 2. Their common nullspace is exactly the span of the first
two anti-basis vectors. The 208 non-splitting rows are all nonzero
on this two-dimensional nullspace.

It is essential to prove that W is not a line. A zero space is
excluded by any non-splitting prime. Each of the four projective
lines in the remaining two-dimensional space is excluded by a
non-splitting row that would *vanish* on that line. The certificate is:

    line     rational p  sqrt(-1767) mod p  a    full anti-space row
    [1,0]       157              66          10    [0,2,0,0]
    [0,1]       157              91          10    [1,0,0,0]
    [1,1]        13               1           2    [2,1,0,2]
    [1,2]        13              12           2    [1,1,1,0]

The precise M-prime evaluation is retained in the calculation (the
row above specifies the valuation values; there are several M-primes
over each given K-prime). Hence W is **exactly** two-dimensional.

The final extension is

    L=M(cuberoot(e1),cuberoot(e2)),

where e1=mu6^2·fu1 and e2=fu2 for the printed certified BNF basis.
In the usual BNF coordinate order (fu1,fu2,fu3,mu6) the two
exponent columns are (1,0,0,2) and (0,1,0,0). These happen to be
ordinary units. Their exact polynomial expressions are printed
in the final radicands line of cubic.log. This determines the
projective full level-three field over k, of degree 18; the
identification uses no preselected geometric field or modular
parameter and reconstructs the cubic space itself, not just the
quadratic sign.

## 4. Reproducibility and limitations

Run replay.sh with GP set to a PARI/GP 2.17.2 executable if needed.
Both logs replay byte-for-byte in a clean temporary directory.
The sextic coefficients and twist are from the project's own v68
verified model, reproduced here just to obtain exact good-prime
traces. All auxiliary number-field arithmetic is unconditional
(bnfcertify for the BNF computations). No geometry-based
class filtering, unproven GRH class certificate, or unknown
Hecke values are substituted.

For a different compatible target with the same division-at-3
hypothesis and known finite ramification support, one can make
the analogous process terminating in principle: enumerate finite
S-squareclasses, determine the quadratic sign via splitting
tests, then enumerate cubic subspaces of dimension ≤2 in the
anti-invariant Kummer group (including S-class 3-torsion, if
present). One always includes the actual image. Distinct finite
normal fields have different completely splitting prime sets by
Chebotarev; one can keep adding genuine good Hecke probes until
all incorrect subspaces are eliminated. Degree-one primes over
Q suffice because places of higher residue degree have density
zero. This is an exact finite-level reconstruction, not a
solution of reverse Eichler–Shimura; the subsequent search in
the prescribed Shimura twist is a separate arithmetic problem.


## 5. Stronger certificate using only the stored Hecke row

The point-count oracle was unnecessary. We reran the entire field
reconstruction from the original catalogue record of the a-label
at level 9.1, using all good places in the stored list (there are
26 entries including the two dyadic and one triadic places, which
we omit). The exact source pin is:

* JohnCremona/bianchi-data commit
  73d00de01edf963b8ed144f0ac8a9f9460155a96,
  path newforms/newforms.1767.1-15, Git blob
  00b47fa611191f0402dd58e6e6e91314d62ee1d7.
* Line 5, label components 2.0.1767.1 9.1 a, SHA256 of this line
  (excluding its newline):
  5d33309f08b3523027820c2144429dcb445151739a2d30de90939d1ec8678756.

restore_source.py fetches or reads a local copy of the pinned blob,
checks both hashes and the exact label, and writes temporary
numerical input. We do not reproduce the upstream row here. In
source_only.gp, the K-primes are ordered by (norm, HNF b) using
the integral basis (1,(1+sqrt(-1767))/2), with HNF non-diagonal
entry b and hence residue of the integral generator -b. The
ordering includes primes of residue degree >1. To use a Frobenius
at a prime in a larger field, restrict the prime to K and compute
the relative residue degree r. The required trace and norm are
T_r and q^r, where

    T_0=2, T_1=a, T_r=a T_(r-1)-q T_(r-2).

This is the elementary power-trace recurrence for a 2-by-2 matrix
with trace a and determinant q, not a new Hecke data assumption.
All finite residue fields (including degree >1) are handled
directly by finite-field powering.

The stored data alone give the following exact ranks:

    sign equations       34 rows, rank 6, unique vector as above
    anti cubic dimension 4
    split equations      28 rows, rank 2, same kernel
    nonsplit tests       16 rows, all consistent
    remaining lines      all four excluded

The two independent split rows already arise at the inert
rational prime 5, norm 25, on distinct M-primes: the trace is
-10, and the evaluation rows are [0,0,2,0] and [0,0,0,2].
The four lines are excluded by actual nonsplitting places
at 19 (HNF b=9) and 13 (HNF b=0), as recorded in source_26.log.
The six sign-pivot rows and all decisive cubic witnesses are
printed there; no bulk array is printed. Four independently
acquired exact scalar Hecke probes from v68 can optionally
be included as a check (source_only.log); they reproduce the
same field but are not necessary.

Finally, source_inverse.gp runs the bounded unit inverse from
the independently identified field M and cubic subspace W.
In the explicit full level-three moduli presentation of v157,
a permissible pair of cubic classes t,t' spanning W must satisfy

    (t-1)^2 (t'-1)^2 = 25 t t'.

The search merely enumerates ordinary units with fundamental
exponents -1,0,1 and all roots of unity. It filters their
cubic classes into W, and pairs them with rank-two class span
satisfying this exact equation. There are 17 surviving units
and eight ordered pairs. Using the explicit base projection
and the inverse change of variables from v157, all eight give
the signed marked base points

    (s,y)=(±45, ±84 sqrt(-1767)),  j=s²/9=225.

Every step is exact number-field arithmetic, including the
check that s,y belong to K, and verification of the full
marked equation y²=-(3s²+1)(s²+27). The unit search is a bounded
discovery method; it does not assert that these exhaust the
rational points of the twisted curve or that every possible
inverse has ordinary-unit coordinates.

Run replay_source.sh with an optional path to the exact pinned
source blob to reproduce all three logs in a clean temporary
directory. source_26.log and source_inverse.log use only the
stored 26 traces; source_only.log uses these together with
the optional four v68 probes. The source_inverse script reads
source_only.gp (not cubic.gp), so this entire inverse computation
does not even load the explicit sextic coefficients in sign.gp.
The arithmetic normalization of the full level-three cover is
proved separately in v157, using the marked moduli structure
and its calibration. We distinguish this prior identification
of the modular map from the actual inverse search, which was
performed solely with the catalogue coefficients.

