lagrange(v,seq,zz)=sum(i=1,5,zz^(i-1)*v[seq[i]])^5;
{
read("bianchi-projective-quintic/quintic-blind.gp");
K=nfinit(y^2-y+1);ww=Mod(y,y^2-y+1);
if(P5!=x^5+polcoef(P5,1)*x+polcoef(P5,0),error("not in depressed family"));
a=lift(polcoef(P5,1));b=lift(polcoef(P5,0));aa=abs(polcoef(a,0,y))+abs(polcoef(a,1,y));bb=abs(polcoef(b,0,y))+abs(polcoef(b,1,y));
B0=1;while(B0^5<=aa*B0+bb,B0++);
Zb=6*(5*B0)^5;Bd=(1+Zb)^24;
print("root bound ",B0," vector root bound ",Zb," coeff bound bits ",logint(Bd,2)+1);
Seq=vector(24,k,concat([1],vector(4,i,numtoperm(4,k-1)[i]+1)));
if(#Set(Seq)!=24,error("cycle enumeration"));
Md=1;W=Mod(0,1);C=vector(25,j,Mod(0,1));nps=0;
forprime(p=10^8,10^8+30000000,
 if(p%15!=1,next);
 wv=polrootsmod(x^2-x+1,p);
 for(i=1,#wv,
  wv0=wv[i];mp=Polrev(vector(6,j,subst(lift(polcoef(P5,j-1)),y,wv0)),x);
  roots=polrootsmod(mp,p);if(#roots!=5,next);
  zz=znprimroot(p)^((p-1)/5);if(zz==1 || zz^5!=1,error("zeta"));
  sq=zz+zz^-1-zz^2-zz^-2;if(sq^2!=5,error("sqrt5"));
  rv=vector(24,k,my(s=Seq[k],ss=concat([1],Vecrev(s[2..5])));sq*(lagrange(roots,s,zz)-lagrange(roots,ss,zz)));
  Res=prod(j=1,24,x-rv[j]);
  W=chinese(W,wv0);for(j=1,25,C[j]=chinese(C[j],polcoef(Res,j-1)));
  Md*=p;nps++;print("prime ",p," w=",lift(wv0)," CRT bits ",logint(Md,2)+1);
  break
 );
 if(Md>100*Bd^2,break);
);
if(Md<=100*Bd^2,error("too few primes"));
wint=lift(W);L=[Md,-wint;0,1];L=L*qflll(L);b1=L[,1];b2=L[,2];bst=b2-b1*(b1~*b2)/(b1~*b1);
vv=vector(25,j,my(r=lift(C[j]),u);u=[r,0]~;
 u-=round((bst~*u)/(bst~*bst))*b2;
 u-=round((b1~*u)/(b1~*b1))*b1;
 if((u[1]+wint*u[2]-r)%Md,error("CRT element mismatch"));
 if(u[1]^2+u[1]*u[2]+u[2]^2>Bd^2,error("size"));
 u[1]+u[2]*ww
);
Res=Polrev(vv,x);
if(poldegree(Res)!=24 || pollead(Res)!=1 || poldegree(gcd(Res,deriv(Res,x)))!=0 || subst(Res,x,-x)!=Res,error("resolvent not even squarefree"));
print("exact resolvent degree24; factor start");
cf=nffactor(K,Res);deg=vecsort(vector(matsize(cf)[1],i,poldegree(cf[i,1])));
print("vector resolvent factors ",deg);
if(deg!=[12,12],error("unexpected factorization"));
Q1=cf[1,1];Q2=cf[2,1];if(subst(Q1,x,-x)!=Q1 || subst(Q2,x,-x)!=Q2,error("doubling involution"));
write("bianchi-projective-quintic/vector-data.gp","Q1=",Q1,";");
write("bianchi-projective-quintic/vector-data.gp","Q2=",Q2,";");
print("PASS exact cyclic Lagrange vector-class resolvent");
}
