# Rank-four quaternionic K3s in the OpenAI quadratic locus (application note)

30 December 2026. This is a small classical quadratic-form observation
linking the project's rank-18 K3 method to OpenAI's
[September 30 manuscript](https://github.com/openai/math/tree/main/preprints/Algebraic-Kuga-Satake-correspondences-and-Hodge-conjectures-on-a-K3-quadratic-locus-September-30-2026),
not an assertion that the manuscript has been independently validated.
The proof below uses ordinary quaternion arithmetic, not the manuscript.

## Proposition

Every rational nondegenerate four-dimensional quadratic space T of
signature (2,2) and square discriminant embeds isometrically over Q
in U_Q^2 ⊥ <-1,-1,-1,-1>. In particular, all square-discriminant
Picard-18 K3 transcendental spaces in the present project satisfy
the quadratic-embedding hypothesis of the cited manuscript.

Proof. Diagonalization and the square-discriminant condition write T
as a scalar multiple of the norm form of a quaternion algebra B/Q.
Indeed, after dividing by the first diagonal coefficient, the form
is <1,x,y,z> with z/(xy) a square, hence isometric to
<1,x,y,xy>=Nrd_{(-x,-y)}.
The real signature implies B is indefinite, i.e. split at infinity.
Every nonzero rational number is a reduced norm from B, by the
Hasse–Schilling–Maass norm theorem (the only sign restrictions are
at ramified real places, of which there are none). Multiplication
by an element of given reduced norm gives a rational similarity,
so scalar multiplication of the norm form does not change its
isometry class. In particular T is isometric to -Nrd_B.

Choose a positive prime d ≡ 3 (mod 8) not among the finitely many
ramified finite primes of B, with (-d/p)=-1 at every odd ramified
prime p. These independent congruences have a solution prime by CRT
and Dirichlet's theorem. At 2, the discriminant -d≡5 (mod 8)
is nonsplit. Thus Q(sqrt(-d)) is nonsplit at every ramified place
of B and embeds in B by the quadratic embedding criterion.
Write B=(-d,a), with a∈Q_{>0}; positivity follows from B splitting
at the real place. Its negative norm is
    <-1,-d,a,da>.
By the three-square theorem d = x²+y²+z² for integers x,y,z,
since d≡3 (mod 8). In the four negative lines choose the orthogonal
vectors (1,0,0,0) and (0,x,y,z), of norms -1 and -d.
In the two orthogonal hyperbolic planes with basis e_i,f_i and
(e_i,f_i)=1, choose e_1+(a/2)f_1 and e_2+(da/2)f_2,
of norms a,da. These four vectors give the claimed embedding.
The split quaternion case also satisfies the argument, or T≅U².

For d=1,2,3 one can directly use a representation as a sum of
three squares, with (-d,a) from the explicit branch constructions,
without choosing an auxiliary prime. E.g. the v125 D14 norm
<-1,-1,7,7> embeds using e_1+(7/2)f_1, e_2+(7/2)f_2
and the first two negative coordinate vectors.

## Consequences and limitations

The September 30 preprint announces algebraic exact standard
Kuga–Satake tensors and rational/generalized Hodge conjectures
for powers of K3s satisfying this embedding. If its result is
accepted, the proposition places the entire square-discriminant
rank-four branch of our project in that locus, not only six-line
subfamilies. It does not supply an inverse period point over a
number field or establish an Asai/Galois comparison.

For the specific algebraicity of the rank-four Kuga–Satake
correspondence, the project already uses Floccari's published
[Theorem 5.11](https://msp.org/gt/2026/30-3/gt-v30-n3-p08-p.pdf),
independent of the OpenAI preprint: one can embed any rank-four
signature (2,2) space T into U³ ⊥ <-m> by taking T ⊥ (-T), a
hyperbolic rank-eight space, and removing one positive line
in -T; its complement has signature (3,4) and form U³ ⊥ <-m>
where m is the positive norm of that line after rational scaling to an integer.
The associated Hodge conjecture for self-powers is therefore
already available via this theorem. The additional generalized
Hodge assertion from the OpenAI preprint is distinct, conditional
on its verification, and not required by the current comparison.

The OpenAI repository's release history explicitly records the
October 7 withdrawal of the general Kuga–Satake manuscript;
the September 30 quadratic-locus paper is a separate manuscript.
No withdrawn result enters any theorem of this project.
This simple embedding is classical in its ingredients; no
global priority claim is made.

Classical references: John Voight, *Quaternion Algebras*,
[Chapter 14](https://jvoight.github.io/quat-book-v1.0.5.pdf),
Proposition 14.6.7 (quadratic embedding/local-global criterion),
Main Theorem 14.7.4 (reduced norms). The OpenAI
[release history](https://github.com/openai/math/blob/main/history.md)
distinguishes the withdrawn and surviving manuscripts.

## Computational addendum to v125

In the subfolder d14-lift, hensel.py performs the exact 80-digit p-adic lift of the p31 control at fixed node (1:20:30), keeping the first cubic coefficient 23. It independently checks the Jacobian by finite differences modulo 31², then lifts all 15 equations digit-by-digit modulo 31^80. The stored residues provide an explicit reproducible approximation to the uniquely selected étale solution from v125, not a guessed rational model. No low-degree global defining polynomial is claimed.
