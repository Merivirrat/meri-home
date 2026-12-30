# Supplement: exact three-marker control on D19 (previously verified v36)

The conjugate-bearing sextic over K=Q(w), w²=-19, is y²=2F(x), with F coefficients in ascending order given as pairs (a,b) for a+bw:

    (1434672,618192),(-4424544,1096416),(-6065280,-622080),
    (600480,-846720),(1162080,-15120),(45126,42786),(-12657,973).

For inert good p=13,29,31, direct finite-field count on p² elements of F_p[w]/(w²+19), including the even-degree points at infinity, yields #C=(148,928,976), hence rank-two Hecke a=(11,-43,-7) and good polynomial X²-aX+p² from the already certified QM comparison. The N=12 marker differences are

    (-23053423979520, -1292975814318935040, -1242216314608389120),

gcd 138240=2^10*3^3*5. These are three genuinely nonzero markers. Both root and reviewer separately computed exact finite-field counts and recurrence, see replay.js. This serves as an independent numerical control of the general three-marker method, rather than the economical two-prime control of the v166 main note.

## Logarithmic precision

For lambda=2: all three root discriminants -555,-1515,-3795 have squareclass 5 in Q₂. Use the unramified quadratic E'=Q₂(w'), w'²=-555, A=(1+w')/2, A²-A+139=0; all delta_i=0. q'=4, R=252 and v₂(R)=2. v₂(log 13)=2, v₂(log 31)=5. The two z13 roots are 5+A,6-A; for z31 use (-7±v w')/2 where v²=253/37, v≡53 mod128 (Hensel: 37·53²−253=256·405, derivative valuation1). Mod64 the z31 roots are (34,53),(23,11) in the (1,A) basis; direct powering verifies z13^12−1≡16 mod64 for either sign, z31^12−1≡32 mod64. Hence v₂(log z13)=2 and v₂(log z31)=3, so the cross C13,31 has valuation5 for every choice of signs. Take h=6, m=6, n=10 in the main theorem.

For lambda=3: use E'=Q₃(i,Pi), i²=-1, Pi²=-555; ramification index2, residue size9. Root discriminant square roots lie here: sqrt(-1515)=i u Pi for u²=-101/37, u≡1 mod3, and sqrt(-3795)=v Pi, v²=253/37, v≡1. All delta_i=1 in Pi valuation. The log p13, p29 have valuation2. The reductions z13^8−1 and z29^8−1 modulo Pi² are cPi with c=±1 and c=±i respectively. Only terms n=1,3 of log(1+cPi+...) can contribute at valuation1; Pi²/3=-185≡1, so log leading coefficient is c+c³. Therefore log z13 has valuation1 and log z29 valuation≥2; cross C13,29 val3, independently of signs. R=1344, v_Pi(R)=2. The bound gives h=4, m=5; with g13 delta1, n=5.

For lambda=5: E'=Q₅(j,Pi), j²=2, Pi²=-555, ramification index2, residue F25. sqrt(-1515)=j u Pi, u²=101/74,u≡2 mod5; sqrt(-3795)=v Pi, v²=253/37,v≡2. All delta_i=1. log p13 and log p29 have Pi valuation2. The leading terms of log z13, log z29 modulo Pi² are respectively nonzero F5 and nonzero jF5 multiples of Pi: raise to the Teichmüller exponent24 and use the first log term (all higher terms have val≥2). The two coefficients are in distinct F5-lines, so C13,29 has val3 in all sign choices. R=8064, v_Pi(R)=0, h=2, m=3, n=4. The reviewer also independently checked the log valuations in finite algebraic rings at two higher precisions for each coefficient prime. The root replay covers the finite-field counts, marker recurrence, and dyadic modular powers; the leading-valuation arguments above are exact.

Hence the general three-marker formula yields precomputed sufficient trace precisions 2^10,3^5,5^4 for the three finite candidate primes. The earlier dedicated two-marker controls yield smaller sufficient exponents 2^9,3^3 at the first two. No enumeration of the huge nonabelian representation spaces at these precisions is claimed. The existing v36/v139 certificate already identifies 2 and 3 as division and 5 as split. This is a check of the new precomputed-depth theorem on the same prior example, not novel curve occurrence.
