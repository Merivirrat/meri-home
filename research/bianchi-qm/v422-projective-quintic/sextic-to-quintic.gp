read("bianchi-projective-quintic/pentads.gp");
valpen(v)=vector(6,k,sum(i=1,5,my(m=M[P[k][i]]);sum(j=1,3,v[m[j][1]]*v[m[j][2]])^3));
{
K=nfinit(y^2-y+1);ww=Mod(y,y^2-y+1);
P6=x^6+10*x^5+35*x^4+60*x^3+55*x^2+(-9*ww+27)*x+5;
B0=1+vecmax(vector(6,j,my(a=lift(polcoef(P6,j-1)));abs(polcoef(a,0,y))+abs(polcoef(a,1,y))));
Rv=135*B0^6;Bd=(1+Rv)^6;
print("root bound ",B0," pentad root bound ",Rv," coefficient bound ",Bd);
Md=1;W=Mod(0,1);C=vector(7,j,Mod(0,1));nps=0;
forprime(p=10^8,10^8+20000000,
 if(p%3!=1,next);
 wv=polrootsmod(x^2-x+1,p);
 for(i=1,#wv,
  wv0=wv[i];
  modP=Polrev(vector(7,j,subst(lift(polcoef(P6,j-1)),y,wv0)),x);
  roots=polrootsmod(modP,p);if(#roots!=6,next);
  rv=valpen(roots);
  Res=prod(j=1,6,x-rv[j]);
  W=chinese(W,wv0);for(j=1,7,C[j]=chinese(C[j],polcoef(Res,j-1)));
  Md*=p;nps++;
  print("prime ",p," w=",lift(wv0)," CRT logbits ",logint(Md,2)+1);
  break
 );
 if(Md>100*Bd^2,break);
);
if(Md<=100*Bd^2,error("CRT too few primes"));
wint=lift(W);L=[Md,-wint;0,1];L=L*qflll(L);
b1=L[,1];b2=L[,2];bst=b2-b1*(b1~*b2)/(b1~*b1);
vv=vector(7,j,
 my(r=lift(C[j]),u);u=[r,0]~;
 u-=round((bst~*u)/(bst~*bst))*b2;
 u-=round((b1~*u)/(b1~*b1))*b1;
 if((u[1]+wint*u[2]-r)%Md,error("CRT element mismatch"));
 if(u[1]^2+u[1]*u[2]+u[2]^2>Bd^2,error("reconstruction size"));
 u[1]+u[2]*ww
);
Res=Polrev(vv,x);print("raw=",Res," gcd=",gcd(Res,deriv(Res,x)));if(poldegree(Res)!=6 || pollead(Res)!=1 || gcd(Res,deriv(Res,x))!=1,error("resolvent not separable"));
print("resolvent=",Res);
cf=nffactor(K,Res);print("factorization ",cf);
deg=vecsort(vector(matsize(cf)[1],i,poldegree(cf[i,1])));
if(deg!=[1,5],error("bad pentad factors"));
Q5=select(q->poldegree(q)==5,Vec(cf[,1]))[1];
print("quintic ",Q5);
write("bianchi-projective-quintic/quintic-data.gp","Q5=",Q5,";");
print("PASS exact S6 outer pentad resolvent");
}
