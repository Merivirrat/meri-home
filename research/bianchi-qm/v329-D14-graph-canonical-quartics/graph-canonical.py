"""Modular canonical forms for the genus-three graph normalization via its 838 finite double singularities."""
import json,subprocess,os,sys
from pathlib import Path
D=Path(__file__).resolve().parent;P=json.loads((D/'graph-equations.json').read_text())
p=int(sys.argv[1]);e=int(sys.argv[2]);v=[[n%p for n in row] for row in P[e]]
gp="p="+str(p)+";C="+str(v)+";F=Pol(vector(61,i,Mod(1,p)*Polrev(C[i],z)),x);\n"+r"""
ck(t,s)=if(!t,error(s));
L=List();for(j=0,56,for(i=0,(56-j)\2,listput(L,[i,j])));L=Vec(L);ck(#L==841,"interior");
dd=poldisc(F,x);ck(poldegree(dd,z)==1770,"toric infinity distinct");aa=factor(dd);Dx=deriv(F,x);Dz=deriv(F,z);ALL=List();total=0;
for(i=1,matsize(aa)[1],tt=ffgen(aa[i,1],y);d=poldegree(aa[i,1],z);f=subst(F,z,tt)*tt^0;g=gcd(f,gcd(deriv(f,x),subst(Dz,z,tt)*tt^0));k=poldegree(g,x);if(k==0,next);ck(poldegree(gcd(g,deriv(g,x)),x)==0,"singular centers distinct");total+=d*k;xp=vector(57,j,lift(Mod(x,g)^(j-1)));yp=vector(29,j,tt^(j-1));cols=vector(#L,j,vector(k,l,lift((tt^0*polcoef(xp[L[j][2]+1],l-1,x)*yp[L[j][1]+1]).pol)));m=matrix(k*d,#L,r,j,polcoef(cols[j][(r-1)\d+1],(r-1)%d,y));listput(ALL,m));
ck(total==838,"total singular centers 838 equals total toric delta");A=Mod(1,p)*matconcat(Col(Vec(ALL)));B=matker(A);ck(matsize(A)==[838,841]&&matsize(B)==[841,3],"canonical kernel dimension three");print("canonical rank = 3, singular orbit degree sum = ",total);
Q=vector(3,j,sum(n=1,#L,B[n,j]*x^L[n][2]*z^L[n][1]));
rel(d)={my(T=List(),L2=List(),P,U);for(i=0,d,for(j=0,d-i,listput(T,lift(Mod(Q[1],F)^i*Mod(Q[2],F)^j*Mod(Q[3],F)^(d-i-j)));listput(L2,[i,j,d-i-j])));T=Vec(T);P=matrix(60*(28*d+1),#T,a,b,polcoef(polcoef(T[b],(a-1)%(60),x),(a-1)\60,z));U=matker(P);[Vec(L2),U]};
r2=rel(2);print("quadric nullity ",matsize(r2[2])[2]);if(matsize(r2[2])[2],print("canonical conic monomials ",r2[1]," coeff ",lift(r2[2][,1])),r4=rel(4);ck(matsize(r4[2])[2]==1,"unique plane quartic");print("canonical quartic monomials ",r4[1]," coeff ",lift(r4[2][,1])));
print("PASS");
"""
r=subprocess.run([os.getenv("GP","tools-pari/installed/usr/bin/gp"),"-fq","-s","800M"],input=gp,text=True,capture_output=True)
print(r.stdout,flush=True);assert not r.stderr,r.stderr
assert r.stdout.strip().endswith("PASS")
