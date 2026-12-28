# Density zero for rational-source elliptic base-change twists

## Statement

Let K be any fixed imaginary quadratic field. Consider all cuspidal
parallel-weight-two rational Hecke eigensystems F over K with trivial
central character of the form

    F = BC_{K/Q}(f_E) tensor chi,

where E is a non-CM elliptic curve over Q, f_E its classical modular
form, and chi is any finite-order Hecke character of K. Since
f_E and its base change have trivial central character, chi^2=1.
Thus this family is exactly the one obtained from quadratic twists
over K of base changes of non-CM rational elliptic curves. These
are actual elliptic realizations; in particular they include all
non-CM E'/K with rational j-invariant, because any such E' is a
quadratic twist over K of a model over Q with the same j.

**Theorem.** For every epsilon>0, the number L_K^rat(X) of these
distinct eigensystems of conductor norm <=X satisfies

    L_K^rat(X) <<_{K,epsilon} X^(1/2+epsilon).

Together with the denominator lower bound of v70, this implies

    L_K^rat(X) / #R_K(X)
      <<_{K,epsilon} X^(-1/3+epsilon)(log X)^4 -> 0   (epsilon<1/3),

where R_K(X) is all non-CM rational Bianchi forms of parallel weight
two and trivial central character ordered by level norm. Similarly
the number of non-CM K-isogeny classes containing an elliptic curve
with rational j-invariant has density zero among all non-CM elliptic
K-isogeny classes.

This is **not** a statement about all twisted base changes from
classical forms with nonrational Hecke field, nor about all strict
quadratic Q-curves. It gives a conductor-aspect upper bound for a
specified rational-source subfamily relevant to Conjectures 17 and 36.

## Proof

### 1. Choose locally quadratic-twist-minimal rational seeds

Let S_Q consist of 2 and the rational primes dividing disc(K).
Enlarging this fixed finite set would not affect the argument.
For E/Q, at each odd rational prime p outside S_Q, there are
two possibilities for the restriction of a local quadratic
character to inertia: trivial or the unique nontrivial quadratic
character of tame inertia. Twisting by an unramified character
does not alter the Artin conductor. Choose the inertial quadratic
type minimizing the conductor exponent of E. Only finitely many
primes require a ramified twist, because good reduction is already
minimal. Their product, a squarefree rational integer d, gives a
global quadratic twist E_0=E^d realizing all these local minimizing
choices. At other odd primes d is a unit and has unramified
quadratic character. This construction works also at p=3 when it
lies outside S_Q: a quadratic character is tame at every odd p,
even when the elliptic representation itself has wild inertia.

Any twist over K of E restricted to K is also a twist of E_0
restricted to K. For each rational quadratic twist class choose
one such E_0 (no uniqueness needed). Define

    R = product_{p notin S_Q} p^{a_p(E_0)}.

Thus R divides its rational conductor N(E_0).
At the fixed primes in S_Q the conductor exponents of an elliptic
curve over Q are uniformly bounded (e.g. Serre/Ogg/Silverman);
hence there is a constant C_K with N(E_0)<=C_K R for all seeds.
This is a bound independent of the seed.

### 2. Local conductor monotonicity on unramified base change

If p is outside S_Q, the extension K_P/Q_p is either trivial or
unramified quadratic, so the inertia groups are identified (with
their ramification filtrations). Under restriction an Artin conductor
exponent is unchanged. More explicitly the good-prime conductor
calculation can use an auxiliary ell-adic representation with
ell different from p, and the same inertia action and monodromy.
A quadratic character of K_P restricts to either the trivial or
the unique nontrivial quadratic character of tame inertia. Both
possibilities arise from local quadratic characters of Q_p, by
restriction to the identical inertia. Consequently, by the local
minimality of E_0, every quadratic twist of E_0 restricted to K_P
has conductor exponent at least a_p(E_0). This includes wild
elliptic reduction, since the comparison uses exact inertial types
and all quadratic characters of odd residue characteristic are tame.

Let S_0 be the primes of K above S_Q or dividing R O_K. Outside S_0
the rank-two elliptic compatible system of E_0 has good reduction;
a nontrivial ramified quadratic twist there has conductor exponent
exactly 2, and an unramified twist has exponent 0.

Let f_out(chi) be the part of the character conductor outside S_0.
The level norm of the Bianchi form corresponding to the twist
is therefore bounded below by

    N(level of F) >= R^2 * N(f_out(chi))^2.                 (1)

Indeed the product of N(P)^{a_p(E_0)} over all P|p is p^{2a_p(E_0)}
for p unramified in K, both in the split and inert cases. The
remaining factors above the fixed S_Q can only increase norm.
For the given bound X write Y=sqrt(X). Equation (1) implies

    R<=Y,              N(f_out(chi))<=Y/R.                 (2)

At the exceptional primes we need no control of conductor cancellation.

### 3. Count quadratic characters for a fixed seed

At an odd prime the quadratic-character conductor has exponent
1 precisely when the underlying squareclass has odd valuation and
exponent 0 otherwise. At fixed dyadic primes the choices of local
quadratic characters are finite. More globally, the squareclass
parity map

    K^*/K^{*2} -> direct sum_{P not above 2} Z/2

has finite kernel, independent of E_0, by the unit group and class
group argument in v70. A specified odd ramification support
determines at most a K-dependent constant many quadratic characters.

The odd-prime support outside S_0 is a squarefree ideal of norm
<=Y/R, so there are O_K(Y/R) possible supports. At each of the at
most 2 omega(R) primes of K over rational primes dividing R we
can allow either parity freely, plus a bounded number of choices
over S_Q. Hence the number of chi satisfying (2) for a fixed E_0 is
at most

    O_K( 2^{2 omega(R)} Y/R ).

For every delta>0, 2^{2 omega(R)} <<_delta R^delta.

### 4. Sum over seeds

Duke–Kowalski, Invent. Math. 139 (2000), Proposition 1, proves
that the number of Q-isomorphism classes of elliptic curves over Q
of conductor <=T is O_delta(T^{1+delta}) for every delta>0.
The same upper bound applies to our chosen seeds with R<=T since
N(E_0)<=C_K R. We bound the number of possible pairs (E_0,chi)
from above, so multiplicity of pairs representing the same form
cannot hurt.

On a dyadic shell T<=R<2T<=2Y there are O_{K,delta}(T^{1+delta})
seeds, and each contributes O_{K,delta}(Y T^{-1+delta})
quadratic characters (say 0<delta<1). Summing shells gives

    L_K^rat(X)
      <<_{K,delta} Y sum_{T dyadic <= Y} T^{2delta}
      <<_{K,delta} Y^{1+2delta}=X^{1/2+delta}.

This proves the stated theorem after choosing delta=epsilon.
The exact same pairs bound actual elliptic rational-source
twists over K, so also their K-isogeny classes.

All inputs are unconditional apart from relying on the stated
theorems of modularity and class field theory; no comparison of
conductor and naive height is assumed for the numerator. The
denominator is the independently proved local-congruence height-box
bound in v70. No new priority claim is made here without an
independent literature review.

## References

- W. Duke and E. Kowalski, *A problem of Linnik for elliptic curves
  and mean-value estimates for automorphic representations*,
  Inventiones Mathematicae 139 (2000), 1–39, Proposition 1.
  [Primary author copy](https://people.math.ethz.ch/~kowalski/linnik.pdf).
- J. H. Silverman, *Advanced Topics in the Arithmetic of Elliptic
  Curves*, GTM 151, chapter IV (conductor and reduction).
- [v70 density theorem](../v70-realized-QM-density/README.md);
  the argument of section 2 there proves the denominator bound
  for every imaginary quadratic K.
- [Conjecture 17, Genuine rational Bianchi newforms in the level
  aspect](https://lmfdb-conjectures.org/conjectures/17/).
- [Conjecture 36, Density of Q-curves over a fixed quadratic
  field](https://lmfdb-conjectures.org/conjectures/36/).
