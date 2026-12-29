"""Independent exact recurrence replay of known v36 QM6 control."""
from math import gcd

def U(a,q,n):
    if n==0:return 2
    u,v=2,a
    for _ in range(2,n+1):u,v=v,a*v-q*u
    return v

G=0
for p,a,b,expected in [(199,-10,4,-27415928040480),(947,-16,-10,-897132800889468000),(73,-4,-5,-12438017856)]:
    delta=U(a,p,12)-U(b,p,12)
    assert delta==expected
    G=gcd(G,p*delta)
    print('p,a,b,delta,running gcd',p,a,b,delta,G)
assert G==864
for ell in (2,3):
    d=gcd(12,ell+1)
    for p,a,b in [(199,-10,4),(947,-16,-10),(73,-4,-5)]:
        assert (U(a,p,d)-U(b,p,d))%ell==0
print('gcd',G,'radical 6; candidate-specific reduced exponents at 2 and 3 pass')
