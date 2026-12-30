import sympy as s,json
u=s.symbols('u');d=json.load(open('family.json'));f={tuple(c['monomial']):s.sympify(c['polynomial']) for c in d['coefficients']}
def mons(n): return [(i,j,n-i-j) for i in range(n+1) for j in range(n-i+1)]
def gp(p):return str(s.expand(p)).replace('**','^')
M=mons(7);der=[]
for i in range(3):
 der.append({tuple(x-int(k==i) for k,x in enumerate(m)):m[i]*f[m] for m in f if m[i]})
rows=[]
for m in M:
 i=next(i for i in range(3) if m[i]>=3)
 extra=tuple(x-3*int(k==i) for k,x in enumerate(m))
 rows.append([der[i].get(tuple(x-y for x,y in zip(n,extra)),0) for n in M])
idx=[i+1 for i,m in enumerate(M) if sum(x>=3 for x in m)>1]
print(len(M),idx)
with open('disc-interp.gp','w') as out:
 out.write('allocatemem(1000000000);\n')
 out.write('M=['+';'.join(','.join(gp(v) for v in row) for row in rows)+'];\n')
 out.write('idx='+str(idx)+';\n')
 out.write('N=matrix(#idx,#idx,i,j,M[idx[i],idx[j]]);\n')
 out.write('print("den degree ",poldegree(d=matdet(N)));\n')
 out.write('xs=vector(253,i,i-127); ys=vector(253,i,matdet(subst(M,u,xs[i])));\n')
 out.write('n=polinterpolate(xs,ys,u);print("num degree ",poldegree(n));\n')
 out.write('if(n%d!=0,error("not divisible"));r=n/d;print("resultant fact ",factor(r));\n')
 out.write('write("resultant-interp.txt",r);quit;\n')
