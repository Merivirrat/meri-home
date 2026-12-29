# v142 — Exact rank one (and nontrivial Sha[2]) for the QM6 auxiliary elliptic factor

30 December 2026. This is an arithmetic computation for the explicit elliptic Weil-resolvent factor of the known v36 Bianchi QM6 inverse curve C_R, not the Mordell–Weil rank of the Bianchi QM surface itself. It is independent of new height conjectures, BSD, and finiteness of Sha.

Over the cyclic cubic L/K, K=Q(sqrt(-19)), z is a root of z³+4jz−4j². We verify that E0^(z) is isomorphic to E:y²=x(x−eps)(x+3eps), where eps is an exact unit and L is the sextic field given in the independent audit. Via v141, its Mordell–Weil rank equals rank Jac(C_R)(K).

1. PARI/GP 2.17.2 certifies the class group of L has order 3 (bnfcertify=1), so the five S-squareclass generators for S above 2,3 are complete. Local Kummer image dimensions 8 and 2 are certified by exact witnesses, independently with two distinct local squareclass computations. The exact full 2-Selmer dimension is 5.
2. Two independent Cassels pairing calculations produce a nonzero entry: the root full 3×3 matrix after modding out rational 2-torsion is [[0,0,0],[0,0,1],[0,1,0]], rank 2, and a separate deterministic norm-conic/Hensel verification certifies the nonzero pairing directly. The rank is therefore at most 1.
3. The known genus-three rational point maps through the explicit elliptic quotient and 2-isogeny to a point Q of infinite order. Exact coordinates and finite reduction orders at primes over 5,17,23 are printed; the torsion group is exactly the full rational 2-torsion, and Q has nonzero y. Thus **rank E(L)=rank Jac(C_R)(K)=1**, and the 2-torsion subgroup of Sha(E/L) has F2-dimension 2 by the Kummer exact sequence. No statement about the finiteness of its full Sha is needed.

See `independent-audit.md` for the proof and fixed coordinates. Reproduce from this directory using GP:

    gp -fq -s 150000000 selmer.gp
    gp -fq -s 150000000 known_point.gp
    gp -fq -s 150000000 cassels.gp
    gp -fq -s 150000000 independent_rank.gp

The search routines for local witnesses are seeded and checked by known local group dimensions; the independent rank script uses fixed explicit witnesses. Logs are included. Reference: Shukla–Stoll, [Cassels–Tate pairing on 2-Selmer groups](https://arxiv.org/abs/2302.01640), §3.2. This rank certificate enables a classical Chabauty calculation on the genus-three level-two curve; it is not an existence theorem for unrelated Bianchi forms.
