import sympy as S
a,x,y,z,u,T,P=S.symbols('a x y z u T P')
ss=u*u+3;n=(u*u-1)**2
for line in open('bianchi-v98/pentagon_coordinate.log'):
 cyc,s=line.split(' ',1);f=S.sympify(s,locals=locals()); num=S.fraction(f)[0]
 fac=S.factor_list(num)[1]
 # remove nonzero minor factors known; identify the remaining factor
 fs=[ff for ff,k in fac if ff not in [a-x,a-x*y,a-x*z,a-z,-a+x,-a+x*y,-a+x*z,-a+z,a,a**2-a*x-a*y-a*z+a+x*y*z]]
 if len(fs)!=1: print(cyc,'unexpected',fs);continue
 f=fs[0]
 # first try full sym
 sym,r,mp=S.symmetrize(f,[x,y,z],formal=True)
 if r==0:
  val=S.factor(sym.subs({mp[0][0]:ss,mp[1][0]:P,mp[2][0]:n,a:(u-1)**2}))
  print(cyc,'symmetric',val);continue
 for X,Y,Z in [(x,y,z),(y,x,z),(z,x,y)]:
  sym,r,mp=S.symmetrize(f,[Y,Z],formal=True)
  if r==0:
   val=S.factor(sym.subs({mp[0][0]:ss-X,mp[1][0]:n/X,a:(u-1)**2}))
   print(cyc,'var',X,val);break
 else:print(cyc,'no sym',f)
