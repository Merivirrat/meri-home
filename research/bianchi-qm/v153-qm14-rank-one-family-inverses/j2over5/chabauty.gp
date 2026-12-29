f=y^3+25*y^2-225*y-15625;nf=nfinit(f);z=Mod(y,f);d=z/25;q=-989*z;
ss0=4/(5*(d+1));ww=nfroots(nf,x^2+q*(1+ss0^2)*(4*ss0^4+11*ss0^2+8));if(#ww!=2,error("seed sqrt"));Q=[-4*q*(1+ss0^2),4*q*ww[1]];
E=ellinit([0,-3*q,0,4*q^2,0],nf);
if(!ellisoncurve(E,Q),error("point"));
p=479;prec=8;ds=lift(polrootsmod(f,p));dc0=polrootspadic(f,p,prec);dc=vector(3,k,select(v->lift(Mod(v,p))==ds[k],dc0)[1]);
subd(v,u)=subst(lift(v),y,u);
E0=vector(3,k,ellinit(apply(v->subd(v,Mod(ds[k],p)),E[1..5])));
Es=vector(3,k,ellinit(apply(v->subd(v,dc[k]),E[1..5])));
if(!prod(k=1,3,E0[k].disc!=0),error("bad reduction"));
M=apply(ellcard,E0);
print("p=",p," z=",ds," d=",apply(k->lift(Mod(k,p)/25),ds)," #E=",M);
if(gcd(prod(k=1,3,M[k]),p)!=1,error("anomalous"));
flog(E0,P0,N)={my(Q0=ellmul(E0,P0,N),z);if(#Q0==1,return(0));z=-Q0[1]/(N*Q0[2]);if(valuation(z,p)<1,error("not formal"));lift(Mod(z/p,p))};
lQ=vector(3,k,flog(Es[k],apply(v->subd(v,dc[k]),Q),M[k]));
if(lQ==[0,0,0],error("log zero"));
ix=select(k->lQ[k]!=0,[1,2,3])[1];iy=select(k->k!=ix,[1,2,3]);
lf=matrix(2,3,i,j,if(j==ix,lQ[iy[i]],if(j==iy[i],-lQ[ix],0)));
print("Q log/p=",lQ," normal=",lf);
clift(t0,u0,k,yy0)= {my(uu=polrootspadic(x*(x+2)^2+4*t0*(x+1)^2,p,prec-2),U,Y,X);uu=select(v->lift(Mod(v,p))==u0,uu);if(#uu!=1,error("ambig U"));U=uu[1]; X=-4*subd(q,dc[k])*(1+U); Y=sqrt(X*(X^2+Es[k].a2*X+Es[k].a4));if(lift(Mod(Y,p))!=yy0,Y=-Y);if(lift(Mod(Y,p))!=yy0,error("Y sign"));return(flog(Es[k],[X,Y],M[k]))};
ok(x,p)=if(x%p==0,1,kronecker(x,p)==1);
rows=List();
if(kronecker(-989,p)!=1||kronecker(-1,p)!=-1||kronecker(-7,p)!=-1,error("boundary prime"));
if(kronecker(-8,p)!=-1,error("t=0 not excluded"));
ttests=List(); cnt=0;
{for(tt=0,p-1,
 if(!ok(-tt,p)||!ok(-(16*tt^2+13*tt+8),p),next);
 ff=Mod(1,p)*(x^3+x^2-(4*tt+1)*x-1);
 if(poldisc(ff)==0,error("repeated resolvent at allowable t"));
 zz=lift(polrootsmod(ff,p));if(#zz!=3,if(#zz!=0,error("partially split"));next);
 listput(ttests,tt);
 forperm(3,perm,
  us=vector(3,j,lift(Mod((1-zz[perm[j]])/zz[perm[j]],p)));
  if(!prod(j=1,3,ok(us[j],p)&&ok(lift(Mod(ds[j],p)/25)*(1+us[j]),p)&&ok(-(4*us[j]^2+11*us[j]+8),p)),next);
  xs=vector(3,j,lift(Mod(-4*subd(q,Mod(ds[j],p))*(1+us[j]),p)));
  ys=vector(3,j, lift(sqrt(Mod(xs[j]*(xs[j]^2+E0[j].a2*xs[j]+E0[j].a4),p))));
  if(vecmin(ys)==0,error("branch"));
  for(m=0,7,cnt++;ss=vector(3,j,if(bittest(m,j-1),p-ys[j],ys[j]));
   ff=vector(2,h,my(t0=tt+p*(h+1),ls=vector(3,k,clift(t0,us[k],k,ss[k])));lift(Mod(lf*Col(ls),p)));
   slope=lift(Mod(ff[2]-ff[1],p));co=lift(Mod(ff[1]-2*slope,p));
   slope=lift(Mod(ff[2]-ff[1],p));co=lift(Mod(ff[1]-2*slope,p));
   offs=select(k->lift(Mod(co+k*slope,p))==[0,0]~,vector(p,i,i-1));
   if(#offs,listput(rows,[tt,us,xs,ss,offs,slope]));
  )
 )
)}
print("fully split t tests=",Vec(ttests)," total sign charts=",cnt);
print("nonempty affine rows=",#rows);
for(i=1,#rows,print("ROW ",rows[i]));
Uknown=-Q[1]/(4*q)-1;
if(-Uknown*(Uknown+2)^2/(4*(Uknown+1)^2)!=-4/25,error("known t"));
if(Vec(rows)!=[[19,[165,154,80],[226,226,226],[139,219,121],[364],[160,414]~],[19,[165,154,80],[226,226,226],[340,260,358],[364],[319,65]~]],error("chart mismatch"));
if(lift(Mod((-4/25-19)/p,p))!=364,error("seed offset"));
print("known Q has t=-4/25, U modp=",vector(3,k,lift(Mod(subd(Uknown,Mod(ds[k],p)),p)))," Q reduction=",vector(3,k,apply(v->subd(v,Mod(ds[k],p)),Q)));

