"""Intersect canonical lines with the curve and descend their four points to the original h-coordinate."""
from pathlib import Path
from fractions import Fraction
from math import gcd,lcm
import sys,json,os,subprocess
D=Path(__file__).resolve().parent;e=int(sys.argv[1]);R=json.loads((D/'graph-equations.json').read_text())[e]
v=[Fraction(z) for z in json.loads((D/f'graph-map-rr-{e}.json').read_text())]
den=lcm(*(z.denominator for z in v));w=[int(z*den) for z in v];k=gcd(*w);w=[z//k for z in w]
code='e='+str(e)+';C='+str(R)+';F=Pol(vector(61,i,Polrev(C[i],z)),x);D='+str(w)+';\n'+r'''
ck(t,s)=if(!t,error(s));
L=List();for(j=0,56,for(i=0,(56-j)\2,listput(L,[i,j])));L=Vec(L);V=vector(3,n,sum(k=1,841,D[(n-1)*841+k]*x^L[k][2]*z^L[k][1]));
prim(v) = {v=v*denominator(v);v=v/content(v);if(v[1]<0,-v,v);};
point(h,s) = {my(v=vector(3,n,subst(subst(V[n],x,s),z,h)));if(v==[0,0,0],return(v));prim(v);};
if(e==1,for(i=1,3,h=[0,1/4,-9/28][i];s=[-680,-680,2820][i];print("original h,S and plane coordinates ",[h,s,point(h,s)])),print("known positive point P ",point(25/676,8660/13)));
normratio(line,denline)={my(a=sum(i=1,3,line[i]*V[i]),b=sum(i=1,3,denline[i]*V[i]),T=List(),S=List(),f,v,bb,u,mat,ker,rat,h,n,d);for(h=1,14,f=subst(F,z,h);bb=polresultant(f,subst(b,z,h),x);if(!bb,next);v=polresultant(f,subst(a,z,h),x)/bb;listput(S,v);listput(T,h);if(#S==10,break));ck(#S==10,"ten good h");mat=matrix(9,10,i,j,if(j<6,T[i]^(j-1),-S[i]*T[i]^(j-6)));ker=matker(mat);n=Polrev(Vec(ker[,1])[1..5],z);d=Polrev(Vec(ker[,1])[6..10],z);rat=n/d;ck(subst(rat,z,T[10])==S[10],"heldout rational norm");[factor(numerator(rat)),factor(denominator(rat))]};
q=normratio([0,0,1],[1,2,3]);print("h-divisor tangent ratio ",q);
for(i=1,matsize(q[1])[1],t=q[1][i,1];if(poldegree(t,z)!=1,next);h=-polcoef(t,0,z)/polcoef(t,1,z);T=factor(subst(F,z,h));for(j=1,matsize(T)[1],u=T[j,1];if(poldegree(u,x)!=1,next);s=-polcoef(u,0,x)/polcoef(u,1,x);v=point(h,s);if(v!=[0,0,0]&&v[3]==0,print("tangent rational smooth candidate ",[h,s,v,subst(subst(deriv(F,x),z,h),x,s)!=0]))));
print("PASS");
'''
res=subprocess.run([os.getenv('GP','tools-pari/installed/usr/bin/gp'),'-fq','-s','700M'],input=code,text=True,capture_output=True);print(res.stdout);assert not res.stderr,res.stderr
