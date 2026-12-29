import sympy as S,json,math
T,x=S.symbols('T x')
P=T**6+2*T**5+T**4-188*T**3-169*T**2+190*T+9311
r=S.CRootOf(P,0);F=S.QQ.algebraic_field(r);rr=F.from_sympy(r);a=(rr**3+rr**2+rr-89)/(2*rr+10);w=2*a-1
assert a*a-a+5==F.zero
pairs=[(1434672,618192),(-4424544,1096416),(-6065280,-622080),(600480,-846720),(1162080,-15120),(45126,42786),(-12657,973)]
poly=S.Poly.from_list([F(aa)+F(bb)*w for aa,bb in pairs][::-1],gens=x,domain=F)
factors=[g.monic() for g,m in poly.factor_list()[1]]
assert len(factors)==3 and all(g.degree()==2 for g in factors)
prodpoly=S.Poly(1,x,domain=F)
for g in factors:prodpoly*=g
assert prodpoly==poly.monic()
def asc(v):return [str(c) for c in ([F.dom.zero]*(6-len(v.to_list()))+list(v.to_list()))[::-1]]
rows=[];disc=[]
for g in factors:
 b,c=g.rep.to_list()[1:];d=b*b-4*c;disc.append(d)
 # Reduce rational scaling to compact primitive integer polynomial
 vv=[S.Rational(k) for k in asc(d)]
 denom=S.ilcm(*[k.q for k in vv]);num=[int(k*denom) for k in vv]
 gcd=math.gcd(*num);sq=math.prod(p**(v//2) for p,v in S.factorint(gcd).items())
 den_sf=math.prod(p for p,v in S.factorint(int(denom)).items() if v%2)
 rad=[int(k//(sq*sq)*den_sf) for k in num]
 # d / rad is a rational square
 radv=F.zero
 for k in rad[::-1]:radv=radv*rr+k
 ratio=d/radv;assert len(ratio.to_list())==1
 q=S.Rational(ratio.to_list()[0]);assert q>0 and S.integer_nthroot(q.p,2)[1] and S.integer_nthroot(q.q,2)[1]
 rows.append({'b_ascending':asc(b),'c_ascending':asc(c),'disc_ascending':asc(d),'squareclass_integer_ascending':rad})
# Product of the three discr's is a square in L; factor square polynomial.
d=disc[0]*disc[1]*disc[2]
Q=S.Poly.from_list([F.one,F.zero,-d],gens=x,domain=F)
fac=Q.factor_list()[1];assert len(fac)==2 and all(g.degree()==1 for g,m in fac)
print('three irreducible quadratics, product discriminants square; radicands ascending:',[row['squareclass_integer_ascending'] for row in rows])
print('a(T)',asc(a))
open('bianchi-v103/radicands.json','w').write(json.dumps(rows,indent=2))
