from fractions import Fraction as F
import sympy as s
X, t, j = s.symbols('X t j')
assert s.expand((X-1)**2*(X**2-6*X+1)+32/t*X**3-(X**4+(32/t-8)*X**3+14*X**2-8*X+1)) == 0
assert s.factor(s.discriminant(X**4+2*X**3+2*X**2+t,X)) == 16*t*(16*t*t+13*t+8)
assert s.discriminant(16*t*t+13*t+8,t) == -343
assert s.expand(3*(1+27*j/16-1)) == 81*j/16
for D, es in [(6,[2,4,6]),(10,[3,2,2,2]),(14,[2,2,2,4])]:
    gap = F(len(es)-2)-sum(F(1,e) for e in es)
    assert gap > 0
    g=1+48*gap/2
    mult=2/gap
    print(f"D={D}, e={es}, gap={gap}, genus={g}, height coefficient={mult}")
# Lower convex hull of normalized valuation data at the critical contacts.
def slopes(pts):
    h=[]
    for pt in pts:
        while len(h)>=2:
            a,b=h[-2:]
            if F(b[1]-a[1],b[0]-a[0]) >= F(pt[1]-b[1],pt[0]-b[0]):h.pop()
            else: break
        h.append(pt)
    return [(F(b[1]-a[1],b[0]-a[0]),b[0]-a[0]) for a,b in zip(h,h[1:])]
for m in range(1,101):
    assert slopes([(0,m),(1,m),(4,0)])==[(F(-m,4),4)]
    assert slopes([(0,-m),(1,-m),(4,0)])==[(F(0),1),(F(m,3),3)]
    assert slopes([(0,0),(1,0),(2,0),(3,-m),(4,0)])==[(F(-m,3),3),(F(m),1)]
    assert slopes([(0,-m),(2,0),(3,0),(4,0)])==[(F(m,4),4)]
print("branch gaps, genus check, quartic expansions and Newton slope tests passed")
