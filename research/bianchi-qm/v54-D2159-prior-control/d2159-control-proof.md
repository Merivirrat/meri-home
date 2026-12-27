# D2159 control: independent strict Livné certification of prior v03/v04 results

This release is **not a new pair of missing-label constructions**. The
earlier project archive bianchi-research-v03.zip contains exact
2.0.2159.1-4.2-b/c models; its j-invariant list gives the same
j=−24543/4−112a as the independently rediscovered model here.
Those two labels were inadvertently included in the frozen v46
48-label scope and are therefore counted as prior-project controls,
not new results. This independent computation checks the rational
2-torsion construction path and supplies a full ordinary Livné
noncubic comparison with the currently pinned traces.

Let K=Q(a), a²−a+540=0 (disc −2159). The curve
  E:y²=x³+(945−13a)x²−(7456a+56160)x
has exact conductor (2), multiplicative at both split dyadic
places with minimal discriminant valuation2, and matches all25
stored signed traces of 4.2-c. Its twist by −a−27 matches
4.2-b. At good split3 traces are 0 and2, supersingular and
ordinary, proving geometric nonisogeny with conjugate. At good
prime over19 trace4, q19 gives discriminant −60=4(−15) square
in Q2 and hence rational 2-adic target trace algebra; ordinary
mod5 irreducibility also follows at trace0, q3, discriminant−12.
No recent p-adic-place compatibility preprint is used.

The certified sign/cubic ray enumeration rules out C3 and S3
residual groups independently for both targets, forcing their
traces everywhere even (their levels are supported only2 and
the Q2 form is proved by distinct rational Frobenius eigenvalues).
Use the exact K(S,2) basis
  (-1,83−7a,2,21678703a+437316942629),   S both dyadic primes.
The stored good odd Frobenius images give full noncubic evaluation
rank14. Equal traces and determinants on this set imply global
equality by the ordinary Livné comparison theorem. The replay
prints all 14 independent vectors, so no historical rational-list
or dimension-table comparison assumption is needed.

The rediscovery mechanism follows the rational 2-torsion branch:
η=z−4=±2^m(83−7a)^n, exact S-unit valuation matrix [15,1;0,1].
At each dyadic multiplicative place the relative root-difference
formula requires vη≤−5 or vη≥9. The bounded two-dimensional
sieve |m|≤1000,|n|≤100 finds two reciprocal/2-isogenous survivors
(− sign,m,n)=(-,-5,1) and (-,9,-1). Choose η=−(83−7a)/32,
z=(45+7a)/32. The expanded supported twist search gives
d=10342a−300510 for label c and the coordinate changes
[1/4,0,0,0], [7a−83,0,0,0] yield the small model above.
At the two dyadic places η has valuations10 and−5, predicting
D=2 in both cases, verified exactly. The discovery scan is
bounded and does not imply exhaustion of unbounded parameters.

Source: public `newforms.2159.1-11`, blob
08014b7620b5185379d8cf64217c0d2072343a51, lines2–3.
Run `python3 restore-input.py --manifest d2159-control-source-manifest.json`,
`gp -q -f d2159-residual-replay.gp`,
`gp -q -f d2159-control-replay.gp`; optional
`gp -q -f -s 150M d2159-rational2-sieve.gp`.
The generated d2159-data.gp is local restored source input,
not for publication. This reference control is included in
the frozen census's exact coverage table, but does not count
as a new missing-label result.

