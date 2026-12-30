import sympy as s,json
u=s.symbols('u');d=json.load(open('family.json'));f={tuple(c['monomial']):s.sympify(c['polynomial']) for c in d['coefficients']}
P=10077696000000*u**9-80705548800000*u**8+156399543360000*u**7-96960150738000*u**6-32349474144000*u**5+69265755212400*u**4-28534081960800*u**3-13464936180*u**2+2659075544880*u-489014528231
C=-63388556343971886730928011617825573802019262947079730997261319122045647912916745414175164038480016703488000000000000000000000000
M=[(i,j,7-i-j) for i in range(7,-1,-1) for j in range(7-i,-1,-1)]
idx=[i for i,m in enumerate(M) if sum(x>=3 for x in m)>1]
for t in [s.Rational(1,7),s.Rational(-5,13),s.Integer(159)]:
 fv={m:p.subs(u,t) for m,p in f.items()}
 der=[{tuple(x-int(k==i) for k,x in enumerate(m)):m[i]*fv[m] for m in fv if m[i]} for i in range(3)]
 rows=[]
 for m in M:
  i=max(i for i in range(3) if m[i]>=3)
  extra=tuple(x-3*int(k==i) for k,x in enumerate(m))
  rows.append([der[i].get(tuple(x-y for x,y in zip(n,extra)),0) for n in M])
 mat=s.Matrix(rows)
 lhs=mat.det(method='domain-ge')/mat.extract(idx,idx).det(method='domain-ge')
 assert lhs==C*((10*u**3-1)*P**14).subs(u,t)
 print('independent ordering exact',t,flush=True)
