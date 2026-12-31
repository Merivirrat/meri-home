# A small independent finite-ring check of the generator claim.
# This is only a sanity test, not the proof in README.md.
from collections import deque
p=7
def check(name,add,mul,neg,one,zero,z):
    # Represent matrices rowwise. Multiply on the right by x(1), y(z),
    # or their inverses; four explicit elementary operations.
    start=(one,zero,zero,one)
    goal=(one,z,zero,one)
    seen={start}
    todo=deque([start])
    while todo:
        a,b,c,d=todo.popleft()
        for j in (one,neg(one)):
            M=(a,add(mul(j,a),b),c,add(mul(j,c),d))
            if M not in seen: seen.add(M); todo.append(M)
        for j in (z,neg(z)):
            M=(add(a,mul(j,b)),b,add(c,mul(j,d)),d)
            if M not in seen: seen.add(M); todo.append(M)
    assert goal in seen
    print(name, len(seen), "goal found")
    return len(seen)
def residue(n,z):
    return check('Z/'+str(n)+', z='+str(z),lambda a,b:(a+b)%n,lambda a,b:a*b%n,lambda a:-a%n,1,0,z)
assert residue(49,8)==115248
assert residue(49,7)>0
# F7[eps]/eps^2, encode a+b eps as a+7*b.
def add(a,b): return (a%7+b%7)%7+7*((a//7+b//7)%7)
def neg(a): return (-a%7)+7*((-(a//7))%7)
def mul(a,b): return (a%7*(b%7))%7+7*((a//7*(b%7)+a%7*(b//7))%7)
assert check('F7[eps], z=1+eps',add,mul,neg,1,0,8)==115248
# Product of two residue fields; z has distinct residues 1 and 2.
def prod(a,b): return (a%7*(b%7))%7+7*((a//7*(b//7))%7)
assert check('F7 x F7, z=(1,2)',add,prod,neg,8,0,15)==336**2
