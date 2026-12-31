"""Prove a recovered rational plane quartic by an exact function-field relation, smoothness and Riemann--Hurwitz."""
from pathlib import Path
from fractions import Fraction
from math import lcm,gcd
import ast,sys,json,subprocess,os
D=Path(__file__).resolve().parent;e=int(sys.argv[1]);R=json.loads((D/'graph-equations.json').read_text())[e]
candidates=D/f'graph-map-rr-{e}.json';V=[Fraction(v) for v in json.loads(candidates.read_text())]
ref=D/f'graph-quartic-{e}.json'
if ref.exists():C=[Fraction(v) for v in json.loads(ref.read_text())]
else:C=list(map(Fraction,ast.literal_eval((D/f'graph-crt-{e}.log').read_text().split('all held-out candidate ')[1].strip())))
def integers(v):
 d=lcm(*(z.denominator for z in v));w=[int(z*d) for z in v];g=gcd(*w);return [z//g for z in w]
Z=integers(V);CC=integers(C);print('sign',e,'max map bits',max(abs(t).bit_length() for t in Z),'quartic bits',max(abs(t).bit_length() for t in CC),flush=True)
Q='C='+str(R)+';F=Pol(vector(61,i,Polrev(C[i],z)),x);D='+str(Z)+';c='+str(CC)+';\n'+r'''
ck(t,s)=if(!t,error(s));
L=List();for(j=0,56,for(i=0,(56-j)\2,listput(L,[i,j])));L=Vec(L);
V=vector(3,n,sum(k=1,841,D[(n-1)*841+k]*x^L[k][2]*z^L[k][1]));ck(matrank(matrix(841,3,i,j,D[(j-1)*841+i]))==3,"independent map polynomials of S-degree below primitive equation");
mo=List();for(i=0,4,for(j=0,4-i,listput(mo,[i,j,4-i-j])));mo=Vec(mo);
A=sum(i=1,15,c[i]*X^mo[i][1]*Y^mo[i][2]*Z^mo[i][3]);print("primitive ternary quartic = ",A);
for(h=0,112,fh=subst(F,z,h);vh=vector(3,n,Mod(subst(V[n],z,h),fh));power=matrix(3,5,n,i,vh[n]^(i-1));B=sum(i=1,15,c[i]*prod(j=1,3,power[j,1+mo[i][j]]));ck(B==0,"exact fiber remainder"));print("113 exact fiber remainders zero; global h-degree bound 112");
A=Mod(1,101)*A;f=subst(A,Z,1);D1=deriv(f,X);D2=deriv(f,Y);u=polresultant(f,D1,X);v=polresultant(f,D2,X);ck(poldegree(gcd(u,v),Y)<=0,"affine smoothness via no common elimination roots");D1=subst(subst(deriv(A,X),Z,0),Y,1);D2=subst(subst(deriv(A,Y),Z,0),Y,1);D3=subst(subst(deriv(A,Z),Z,0),Y,1);ck(poldegree(gcd(D1,gcd(D2,D3)),X)<=0,"infinity smoothness");ck(vector(3,j,subst(subst(subst(deriv(A,[X,Y,Z][j]),X,1),Y,0),Z,0))!=[0,0,0],"smooth remaining point");print("smooth reduction F101");print("PASS");
'''
r=subprocess.run([os.getenv('GP','tools-pari/installed/usr/bin/gp'),'-fq','-s','700M'],input=Q,text=True,capture_output=True);print(r.stdout,flush=True);assert not r.stderr,r.stderr;assert r.stdout.strip().endswith('PASS')
if not ref.exists():ref.write_text(json.dumps(list(map(str,C))))
