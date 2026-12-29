import json,pathlib,sympy as S
here=pathlib.Path(__file__).resolve().parent
b,x=S.symbols('b x')
f=b**3+172*b-516
data=json.loads((here/'partition_orbit_relations.json').read_text())
polys=[]
for rr in data:
 vals=[S.Integer(1)]+[-sum(S.Rational(c,row[0])*b**i for i,c in enumerate(row[1:]))for row in rr]
 d=len(vals)-1;P=S.Poly(sum((-1)**i*e*x**(d-i)for i,e in enumerate(vals)),x)
 polys.append(P.as_expr());print('degree',d,'polynomial',P.as_expr(),flush=True)
def red(z):return S.rem(z,f,b)
P,Q=polys
print('sum total traces',red(-S.Poly(P+Q,x).nth(3)-S.Poly(Q,x).nth(5))) # corrected below
p=S.Poly(P,x);q=S.Poly(Q,x)
assert red(-p.nth(3)-q.nth(5))==393396
disc=red(S.discriminant(P,x));print('quartic discriminant in F0',S.factor(disc),flush=True)
# resolvent with roots products pair sums
a,B,c,d=[p.nth(i)for i in [3,2,1,0]]
res=x**3-B*x*x+(a*c-4*d)*x+4*B*d-a*a*d-c*c
res=sum(red(S.Poly(res,x).nth(i))*x**i for i in range(4))
print('cubic resolvent',res,flush=True)
(here/'orbit_polynomials.json').write_text(json.dumps({'b_poly':str(f),'scale':393396,'quartic':str(P),'sextic':str(Q),'resolvent':str(res),'quartic_disc':str(disc)},indent=2)+'\n')
