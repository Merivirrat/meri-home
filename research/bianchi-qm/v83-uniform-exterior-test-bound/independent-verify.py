"""Independent finite F2 replay of the invariant test-set construction."""
import itertools

def rank_add(rows, v):
    while v:
        k = v.bit_length() - 1
        if k not in rows:
            rows[k] = v
            return True
        v ^= rows[k]
    return False

def verify(a,b):
    n = a+2*b
    mons = [m for m in range(1,1<<n) if m.bit_count()<=3]
    mons.sort(key=lambda m: (m.bit_count(),m))
    q = sum(m.bit_count()<=2 for m in mons)
    msk = (1<<q)-1
    fixed = (1<<a)-1
    def ev(v):
        return sum(1<<i for i,m in enumerate(mons) if v&m==m)
    def act(v):
        w=v&fixed
        for j in range(b):
            z=(v>>(a+2*j))&3
            x,y=z&1,z>>1
            w|=(y+2*(x^y))<<(a+2*j)
        return w
    def orb(v):
        return sorted({v,act(v),act(act(v))})
    def in_Z(v):
        if not v&fixed:
            return True
        nonzero={(v>>(a+2*j))&3 for j in range(b)}-{0}
        return len(nonzero)<=1
    full,inv,quad={}, {}, {}
    points=[]
    for v in range(1,1<<n):
        if not in_Z(v): continue
        rank_add(full,ev(v))
        row=0
        for w in orb(v): row^=ev(w)
        if rank_add(inv,row): points.append(v)
    for v in points:
        for w in orb(v): rank_add(quad,ev(w)&msk)
    from math import comb
    C=lambda n,k:comb(n,k) if n>=k else 0
    d=a+C(a,2)+C(a,3)+(a+1)*b*b+2*C(b,3)
    k=a*C(b,2)
    assert len(full)==len(mons)-k
    assert len(inv)==d-k
    assert len(quad)==q
    return n,a,b,len(mons),len(full),q,len(inv),len(quad)

if __name__=="__main__":
    print("n,a,b,ordinary_cubic,zero_set_cubic_rank,ordinary_quadratic,selected_K_orbits,quadratic_rank")
    for a,b in [(3,2),(4,2),(2,3),(1,4),(2,4),(0,3),(3,1)]:
        print(*verify(a,b),sep=",")
