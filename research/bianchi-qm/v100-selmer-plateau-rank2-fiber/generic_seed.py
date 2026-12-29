import sympy as S
n=S.symbols('n',nonzero=True);c=-3;t0=n/2;D=lambda t:n+6*t-8*t**3
G=S.factor(6*c*D(t0));gA=S.factor(6*c*(6-24*t0**2));gB=S.factor(-144*c*G*t0);gC=S.factor(-48*c*G**2)
m=S.cancel(gB/(24*G));X2=S.factor(m*m-gA);Z2=S.factor(-m*X2-12*G)
z=18/n;tv=n/3;lam=(12-3*tv*tv)/tv**3;t=S.factor((9-z*z)/(6*lam))
X=S.factor(G/(t-t0));Z=S.factor(G*z*D(t)/(t-t0)**2)
assert S.simplify(X-X2)==0 and S.simplify(Z-Z2)==0
assert S.simplify(Z**2-X**3-gA*X**2-gB*X-gC)==0
print('G,gA,gB,gC:',G,gA,gB,gC)
print('generic P0=(0,12G), double / v91 seed:',X,Z)
