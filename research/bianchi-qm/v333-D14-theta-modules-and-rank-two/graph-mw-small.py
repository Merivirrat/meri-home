"""Exact finite-reduction test for three rational classes by section-space arithmetic on the smooth quartic."""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
from math import lcm
import sys,json,subprocess,os,random
p=int(sys.argv[1]); ell=int(sys.argv[2]); D=Path(__file__).resolve().parent
orders={11:1040,13:1568,17:7576,19:6320,23:9480,29:32440,31:32200,37:65480}
N=orders[p];assert N%ell==0 and p>7 and ell%2
cc=[F(a) for a in json.loads((D/'graph-quartic-1.json').read_text())]
m=lcm(*(a.denominator for a in cc));form={(i,j,4-i-j):int(m*cc[k])%p for k,(i,j) in enumerate([(i,j) for i in range(5) for j in range(5-i)])};form={k:v for k,v in form.items() if v}
def val(exp,point):return (pow(point[0],exp[0],p)*pow(point[1],exp[1],p)*pow(point[2],exp[2],p))%p
def linearpoint(pnt):
 ii=next(i for i,c in enumerate(pnt) if c%p)
 return tuple(x*pow(pnt[ii],-1,p)%p for x in pnt)
P=[linearpoint(pt) for pt in [(33773936,-15838431,777600),(33741302,-15829359,777600),(1,0,0),(133,-40,0)]]
points=[linearpoint(pt) for pt in [(i,j,1) for i in range(p) for j in range(p)]+[(i,1,0) for i in range(p)]+[(1,0,0)] if sum(c*val(a,pt) for a,c in form.items())%p==0]
assert all(pt in points for pt in P)
Paux=[pt for pt in points if pt not in P][:7]
assert len(set(Paux))>=4
lm=max(form);C0=pow(form[lm],-1,p);red={k:(-c*C0)%p for k,c in form.items() if k!=lm}
def plus(a,b):return tuple(i+j for i,j in zip(a,b))
def minus(a,b):return tuple(i-j for i,j in zip(a,b))
@lru_cache(None)
def reduce(k):
 v=minus(k,lm)
 if min(v)<0:return {k:1}
 out={}
 for i,c in red.items():
  for j,d in reduce(plus(i,v)).items():out[j]=(out.get(j,0)+c*d)%p
 return out
V=[None]+[[a for i in range(2*n+1) for j in range(2*n-i+1) if min(minus(a:=(i,j,2*n-i-j),lm))<0] for n in range(1,6)]
def mult(n,m):
 tar=V[n+m];data=[]
 for a in V[n]:
  for b in V[m]:
   x=reduce(plus(a,b));data.append([x.get(j,0) for j in tar])
 return data
gt='p='+str(p)+';el='+str(ell)+';N='+str(N)+';sz='+str([len(v) for v in V[1:]])+';\n'
for n,m in [(1,1),(2,2),(1,3),(2,3)]:
 # GP stores coeff-target rows, col=v_i*w_j, product matrix p-ints.
 gt+=f'C={mult(n,m)}; T{n}{m}=Mod(1,p)*matrix(sz[{n+m}],#C,i,j,C[j][i]);\n'
for i,pt in enumerate(P):
 pts=[pt]+Paux
 E=[[val(a,u) for a in V[2]] for u in pts]
 def derivative(a,u,j):
  if not a[j]:return 0
  return a[j]*val(tuple(k-(n==j) for n,k in enumerate(a)),u)%p
 for uu in Paux[:8-len(E)]:
  grad=[sum(c*derivative(a,uu,j) for a,c in form.items())%p for j in range(3)]
  tang=next(v for v in [(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)] if sum(a*b for a,b in zip(v,grad))%p==0 and linearpoint(v)!=uu)
  E.append([sum(derivative(a,uu,j)*tang[j] for j in range(3))%p for a in V[2]])
 assert len(E)==8
 gt+=f'C={E}; W{i}=matker(Mod(1,p)*matrix(8,sz[2],i,j,C[i][j]));\n'
# identity representative H² uses section any fixed nonzero in V1
gt+=r'''
ck(t,s)=if(!t,error(s));
tens(a,b)=vector(#a*#b,i,a[(i-1)\#b+1]*b[(i-1)%#b+1])~;
mul(a,b,T)=T*tens(a,b);
prodspace(A,B,T)={my(n=matsize(A)[2],m=matsize(B)[2]);matimage(matrix(matsize(T)[1],n*m,i,j,0)+matconcat(vector(n*m,j,mul(A[,(j-1)\m+1],B[,(j-1)%m+1],T))));};
pre(n,B,C,T,left)={my(U=matker(C~)~,M=List(),Tb=if(left,matsize(T)[2]/n,n));for(j=1,matsize(B)[2],my(b=B[,j]);if(left,listput(M,U*matrix(matsize(T)[1],n,i,k,sum(r=1,#b,T[i,(k-1)*#b+r]*b[r]))),listput(M,U*matrix(matsize(T)[1],n,i,k,sum(r=1,#b,T[i,(r-1)*n+k]*b[r])))));matker(matconcat(Col(Vec(M))));};
I1=Mod(1,p)*matid(sz[1]);I2=Mod(1,p)*matid(sz[2]);Wzero=prodspace(I1[,1..1],I1,T11);
zero(A)={my(J=pre(sz[1],I1,A,T11,1));ck(matsize(J)[2]<=1,"zero test dimension");matsize(J)[2]==1;};
flip(A,B)={my(W=prodspace(A,B,T22),U,u,uv,R);ck(matsize(W)[2]==14,"product dimension 14");U=pre(sz[3],I1,W,T13,0);ck(matsize(U)[2]==6,"degree8 U");u=U[,1..1];uv=prodspace(I2,u,T23);R=pre(sz[2],U,uv,T23,1);ck(matsize(R)[2]==6,"new divisor W");R;};
neg(A)=flip(A,Wzero);
add(A,B)=neg(flip(A,B));
sub(A,B)=neg(flip(A,neg(B)));
times(A,n)={my(B=Wzero);while(n,if(n%2,B=add(A,B));n=n\2;if(n,A=neg(flip(A,A))));B;};
ck(zero(Wzero),"identity");G=[sub(W0,W2),sub(W1,W2),sub(W3,W2)];H=vector(3,i,times(G[i],N/el));
for(i=1,3,ck(zero(times(H[i],el)),"order divides ell"));
h0=0;for(i=1,3,if(!zero(H[i]),h0=i;break));
if(h0,ht=vector(el,k,times(H[h0],k-1));row=vector(3,i,-1);for(i=1,3,for(k=1,el,if(zero(sub(H[i],ht[k])),row[i]=k-1;break)));ck(vecmin(row)>=0,"generators mapped to same cyclic subgroup"),row=[0,0,0]);print("p,ell,Jorder,component ",[p,el,N,row]);print("PASS");
'''
r=subprocess.run([os.getenv('GP','tools-pari/installed/usr/bin/gp'),'-fq','-s','700M'],input=gt,text=True,capture_output=True);print(r.stdout,flush=True);assert not r.stderr,r.stderr
