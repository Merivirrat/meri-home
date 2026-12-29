f=y^3+y^2+15*y-1;nf=nfinit(f);d=Mod(y,f);q=-53*d;
Q=[212,371*d^2-1060*d+3233];E=ellinit([0,-3*q,0,4*q^2,0],nf);
if(!ellisoncurve(E,Q),error("Q"));
p=31;prec=8;ds=lift(polrootsmod(f,p));dc0=polrootspadic(f,p,prec);dc=vector(3,k,select(v->lift(Mod(v,p))==ds[k],dc0)[1]);
subd(v,u)=subst(lift(v),y,u);
E0=vector(3,k,ellinit(apply(v->subd(v,Mod(ds[k],p)),E[1..5])));
Es=vector(3,k,ellinit(apply(v->subd(v,dc[k]),E[1..5])));
M=apply(ellcard,E0); print("p=",p," d=",ds," #E=",M);
if(gcd(prod(k=1,3,M[k]),p)!=1,error("anomalous"));
flog(E0,P0,N)={my(Q0=ellmul(E0,P0,N),z);if(#Q0==1,return(0));z=-Q0[1]/(N*Q0[2]);if(valuation(z,p)<1,error("not formal"));lift(Mod(z/p,p))};
lQ=vector(3,k,flog(Es[k],apply(v->subd(v,dc[k]),Q),M[k]));print("Q log/p=",lQ);
if(lQ[1]==0,error("choose first nonzero"));
clift(t0,u0,k,yy0)= {my(uu=polrootspadic(x*(x+2)^2+4*t0*(x+1)^2,p,prec-2),U,Y,X);uu=select(v->lift(Mod(v,p))==u0,uu);if(#uu!=1,error("ambig U"));U=uu[1]; X=-4*subd(q,dc[k])*(1+U); Y=sqrt(X*(X^2+Es[k].a2*X+Es[k].a4));if(lift(Mod(Y,p))!=yy0,Y=-Y);if(lift(Mod(Y,p))!=yy0,error("Y sign"));return(flog(Es[k],[X,Y],M[k]))};
ok(x,p)=if(x%p==0,1,kronecker(x,p)==1);
rows=List();
{for(tt=0,p-1,
 if(!ok(-tt,p)||!ok(-(16*tt^2+13*tt+8),p),next);
 zz=lift(polrootsmod(x^3+x^2-(4*tt+1)*x-1,p));if(#zz!=3,next);
 forperm(3,perm,
  us=vector(3,j,lift(Mod((1-zz[perm[j]])/zz[perm[j]],p)));
  if(!prod(j=1,3,ok(us[j],p)&&ok(ds[j]*(1+us[j]),p)&&ok(-(4*us[j]^2+11*us[j]+8),p)),next);
  xs=vector(3,j,lift(Mod(-4*subd(q,Mod(ds[j],p))*(1+Mod(us[j],p)),p)));
  ys=vector(3,j, lift(sqrt(Mod(xs[j]*(xs[j]^2+E0[j].a2*xs[j]+E0[j].a4),p))));
  if(vecmin(ys)==0,error("branch"));
  for(m=0,7,ss=vector(3,j,if(bittest(m,j-1),p-ys[j],ys[j]));
   ff=vector(2,h,my(t0=tt+p*(h+1),ls=vector(3,k,clift(t0,us[k],k,ss[k])));vector(2,k,lift(Mod(ls[k+1]*lQ[1]-ls[1]*lQ[k+1],p))));
   slopes=lift(Mod(ff[2]-ff[1],p));co=lift(Mod(ff[1]-2*slopes,p));
   poss=select(k->lift(Mod(co+k*slopes,p))==[0,0],vector(p,k,k-1));
   if(#poss,listput(rows,[tt,us,xs,ss,poss,slopes]));
  )
 )
)}
print("compatible rows=",#rows);for(i=1,#rows,print("ROW ",rows[i]));
\\ Additional exact checks: good split prime, all marked t allowed have distinct cubic roots.
if(kronecker(-53,p)!=1||kronecker(-1,p)!=-1,error("infinity check"));
{for(tt=0,p-1,if(ok(-tt,p)&&ok(-(16*tt^2+13*tt+8),p),
 if(tt==0||((16*tt^2+13*tt+8)%p)==0,error("marked branch survivor"));
 if(poldisc(x^3+x^2-(4*tt+1)*x-1)%p==0,error("multiple cubic root"))
))}
knownU=vector(3,k,lift(Mod((4/(Mod(ds[k],p)+1))^2,p)));
knownP=vector(3,k,apply(v->subd(v,Mod(ds[k],p)),Q));
print("known t=-4, U=",knownU," Q reduction=",knownP);
if(#rows!=2||rows[1][1]!=27||rows[2][1]!=27,error("count"));
Q0=vector(3,k,apply(v->subd(v,Mod(ds[k],p)),Q));T0=[0,0];
ord2=vector(3,k,2^valuation(M[k],2));odd=vector(3,k,M[k]/ord2[k]);NN=vecmax(ord2);Q2=vector(3,k,ellmul(E0[k],Q0[k],odd[k]));
coeff=Map();
{for(a=0,NN-1,for(e=0,1,
 kp=vector(3,k,elladd(E0[k],ellmul(E0[k],Q2[k],a),ellmul(E0[k],T0,e)));
 if(mapisdefined(coeff,kp,&v),mapput(coeff,kp,concat(v,[[a,e]])),mapput(coeff,kp,[[a,e]]));
))}
ssrows=List();
{for(i=1,#rows,rec=rows[i];kp=vector(3,k,ellmul(E0[k],[Mod(rec[3][k],p),Mod(rec[4][k],p)],odd[k]));
 if(mapisdefined(coeff,kp,&v),print("SIEVEROW ",rec," coeff ",v);listput(ssrows,rec));
)}
print("2-primary sieve rows=",#ssrows);
