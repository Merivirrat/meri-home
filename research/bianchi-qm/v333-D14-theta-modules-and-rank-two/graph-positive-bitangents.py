"""Compute individual Galois-orbit degrees of bitangents of C+ using its certified rational quartic."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd,lcm
import json,os,subprocess
D=Path(__file__).resolve().parent
cc=list(map(F,json.loads((D/'graph-quartic-0.json').read_text())));d=lcm(*(a.denominator for a in cc));c=[int(a*d) for a in cc]
g='g(X,Y,Z)='+('+'.join(f'{v}*X^{i}*Y^{j}*Z^{4-i-j}' for v,(i,j) in zip(c,[(i,j) for i in range(5) for j in range(5-i)])))+';\n'
g+=r'''
ck(v,s)=if(!v,error(s));
F=g(x,1,a*x+b);c=vector(5,i,polcoef(F,i-1,x));r=4*c[5]*c[3]-c[4]^2;u=8*c[5]^2*c[2]-c[4]*r;v=64*c[5]^3*c[1]-r^2;fac=factor(polresultant(u,v,b));print("slope degrees powers ",vector(matsize(fac)[1],i,[poldegree(fac[i,1],a),fac[i,2]]));total=0;
for(i=1,matsize(fac)[1],if(fac[i,2]!=1,next);A=Mod(y,subst(fac[i,1],a,y));C0=vector(5,j,subst(subst(c[j],b,x),a,A));R0=4*C0[5]*C0[3]-C0[4]^2;U0=8*C0[5]^2*C0[2]-C0[4]*R0;V0=64*C0[5]^3*C0[1]-R0^2;G=gcd(U0,V0);ck(poldegree(G,x)==1,"one intercept");B=-polcoef(G,0,x)/polcoef(G,1,x);cc=vector(5,j,subst(C0[j],x,B));ck(cc[5]!=0,"no chart degeneration");sq=x^2+cc[4]*x/(2*cc[5])+(4*cc[5]*cc[3]-cc[4]^2)/(8*cc[5]^2);ck(Polrev(cc,x)==cc[5]*sq^2,"bitangent");d=poldegree(fac[i,1],a);total+=d;print("verified orbit ",d);if(d==1,di=polcoef(liftall(poldisc(sq,x)),0,y);print("rational slope/intercept ",[liftall(A),liftall(B)]," contact quadratic ",liftall(sq)," discriminant class ",core(numerator(di)*denominator(di))));if(d<16,pr=polredbest(subst(fac[i,1],a,x));print("reduced ",pr);if(d==12,fs=nfsubfields(pr);for(k=1,#fs,m=poldegree(fs[k][1]);if(m<12,print("subfield ",m," ",polredabs(fs[k][1])))));if(d==15,L=polredabs((1+16*x^2)*(1+3*x)^4+20*(1-x+17*x^2-13*x^3)^2);ss=factor(polresultant(subst(L,x,y),subst(L,x,x-y),y));for(k=1,matsize(ss)[1],if(poldegree(ss[k,1],x)==15,print("same Tu pair field ",nfisisom(pr,ss[k,1])!=0))))));
print("total ",total);
'''
r=subprocess.run([os.getenv('GP','tools-pari/installed/usr/bin/gp'),'-fq','-s','900M'],input=g,text=True,capture_output=True);print(r.stdout,flush=True);assert not r.stderr,r.stderr
