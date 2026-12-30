from pathlib import Path
import sympy as s
x,a=s.symbols('x a')
families={8:([1153153189,414452520,1418822671,-246368998],[1044699336,-1015408674,-608066859,259032825],3445712201),7:([-192582563480,255109369806,-93857771582,287804324518,-150400870896,-246290604339],[-38207310291,175460034173,-260357038343,68646704763,-249224026564,114209763078],593187541171)}
from math import gcd
for m,(A,B,M) in families.items():
 P=s.cyclotomic_poly(m,a);d=s.degree(P,a)
 A=sum(c*a**j for j,c in enumerate(A));B=sum(c*a**j for j,c in enumerate(B))
 # n=0 genus certificate in number field handled independently in GP.
 u=s.symbols('u0:'+str(d));n=s.symbols('n')
 Y=sum(u[j]*a**j for j in range(d));rhs=x**3+A*x+B+M*n
 pol=s.rem(s.expand(Y**2-rhs),P,a)
 print('m',m,'degree',d,'genus',1+2**(d-2)*(3*d-3),'equations:')
 for j in range(d):print(s.expand(pol.coeff(a,j)),'=0')
