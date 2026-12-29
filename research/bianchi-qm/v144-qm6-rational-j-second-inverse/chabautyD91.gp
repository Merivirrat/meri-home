\\ Classical rank-one Chabauty through three explicit quotient maps at a split prime.
\\ Intended as certifiable local congruence/slope computation, not automatic proof unless all discs close.
p=59; prec=50; Delta=-91; j=1/4+O(p^prec);vr=1/2+O(p^prec);w=sqrt(Delta+O(p^prec));wres=lift(Mod(lift(w),p));
Pg=y^3+4*y-2; nfglob=nfinit(Pg); zglob=Mod(y/2,Pg);
m0glob=nfroots(nfglob,x^2-(-3*zglob^2-16/4)/Delta);if(#m0glob!=2,error("coherent m0 not found"));m0glob=m0glob[1];
ee=polrootspadic(Pg,p,prec);if(#ee!=3,error("not split cubic"));
zs=vector(3,i,subst(lift(zglob),y,ee[i]));ms=vector(3,i,w*subst(lift(m0glob),y,ee[i]));
for(i=1,3,if(valuation(zs[i]^3+4*j*zs[i]-4*j*j,p)<prec-5||valuation(ms[i]^2+3*zs[i]^2+16*j,p)<prec-5,error("embedding inconsistency")));
Es=vector(3,i,ellinit([0,2*zs[i],0,-3*zs[i]^2,0])); Ms=vector(3,i,ellcard(Es[i],p));
if(prod(i=1,3,Ms[i])%p==0,error("anomalous quotient"));
modp(a)=lift(Mod(lift(a),p));
normneg(b,c,d)= j*(16*b^4+48*b^3*d*j-32*b^2*d^2*j-32*b*c^3*j+64*b*c^2*d*j+72*b*c*d^2*j^2-32*b*d^3*j^2-16*c^4*j-96*c^3*d*j^2+120*c^2*d^2*j^2-64*c*d^3*j^2+3*d^4*j^3+16*d^4*j^2)/16;
conic(u,t)=[4*u^2+3*j*t^2,4*u*(3*u-2*t),4*t*(3*u-2*t)];
Fh(u,t)={my(bcd=conic(u,t));return(normneg(bcd[1],bcd[2],bcd[3]))};
f1=Fh(x,1);f2=Fh(1,x);df1=deriv(f1);df2=deriv(f2);
fp=Mod(1,p)*lift(f1); if(poldegree(fp)!=8||poldegree(gcd(fp,deriv(fp)))!=0,error("bad smooth hyperelliptic reduction")); print("good reduction: degree=",poldegree(fp)," gcd degree=",poldegree(gcd(fp,deriv(fp))));
phi(i,bcd,v)={
 my(z=zs[i],m=ms[i],A=bcd[1]+bcd[3]*z/2,B=bcd[2]-bcd[3]*j/z,den,U,V,X,Y,Q);
 den=-2*z*(A^2+z*B^2)-16*j*A*B-2*m*(A^2-z*B^2);
 U=(-4*z^2*A*B-8*j*(A^2+z*B^2))/den;V=8*z*v/den;
 if(valuation(V^2+U^4+z*U^2+z^2,p)<8,error("quartic map precision"));
 X=-U^2;Y=-U*V;
 Q=[X-z+z^2/X,Y*(1-z^2/X^2)];
 if(padicprec(Q[1],p)<8||padicprec(Q[2],p)<8,error("map precision"));
 return(Q);
};
\\ In the kernel of reduction the formal logarithm is congruent to its parameter -X/Y mod p²
\\ (integral invariant differential and odd p). No numerical integration is required.
elog(i,Q)={my(T=ellmul(Es[i],Q,Ms[i]),l,formal);if(#T==1,return(0+O(p^15)));formal=-T[1]/T[2]/Ms[i];if(padicprec(formal,p)<3||valuation(formal,p)<1,error("formal precision"));l=ellpadiclog(Es[i],p,8,T)/Ms[i];if(valuation(formal-l,p)<2,error("formal log conflict"));return(formal)};
logs(uu,tt,vv)= {my(bcd=conic(uu,tt));return(vector(3,i,elog(i,phi(i,bcd,vv))))};
b0=conic(2/3,1)[1]; qlogs=logs(2/3,1,b0^2*vr);minv=vecmin(vector(3,i,valuation(qlogs[i],p)));if(minv==oo,error("all logs zero")); qvec=vector(3,i,modp(qlogs[i]/p^minv));if(qvec==[0,0,0],error("zero qvec"));print("p=",p," w=",wres," z residues=",vector(3,i,modp(zs[i]))," m residues=",vector(3,i,modp(ms[i]))," M=",Ms);
print("q valuations=",vector(3,i,valuation(qlogs[i],p))," normalized MW log line=",qvec);
jp=0;for(i=1,3,if(qvec[i],jp=i;break));if(!jp,error("no pivot"));
in_line(vec)={for(i=1,3,if((vec[i]*qvec[jp]-vec[jp]*qvec[i])%p,return(0)));return(1)};
\\ Construct lift for given residue chart, coordinate, sign, offset e in local parameter.
liftlogs(chart,t0,v0,k)={
 my(f=if(chart==1,f1,f2),df=if(chart==1,df1,df2),t,vv);
 if(v0,
   t=t0+k*p+O(p^prec);vv=sqrt(subst(f,x,t));if(modp(vv)!=v0,vv=-vv);if(modp(vv)!=v0,error("sqrt sign")),
   vv=k*p+O(p^prec);t=t0+O(p^prec);for(i=1,7,t=t-(subst(f,x,t)-vv^2)/subst(df,x,t));
   if(valuation(subst(f,x,t)-vv^2,p)<prec-3,error("branch lift precision"));
 );
 return(if(chart==1,logs(t,1,vv),logs(1,t,vv)));
};
\\ For each residue disc, get two close lifts, evaluate affine log congruence / p.
do_disc(ch,t0,v0)={
 my(ks=List(),ls=List(),ll,der,a,sol=List(),diff,res,nq);
 for(k=3,10,
  iferr(ll=liftlogs(ch,t0,v0,k),er,next);
  if(vecmin(vector(3,i,padicprec(ll[i],p)))<2||vecmin(vector(3,i,valuation(ll[i],p)))<1,next);
  listput(ks,k);listput(ls,vector(3,i,modp(ll[i]/p)));if(#ks==2,break);
 );
 if(#ks<2,print("unable disc ",ch,",",t0,",",v0);return([ch,t0,v0,-1,0]));
 der=vector(3,i, lift(Mod(ls[2][i]-ls[1][i],p)/Mod(ks[2]-ks[1],p)));
 a=vector(3,i,(ls[1][i]-ks[1]*der[i])%p);
 for(k=0,p-1,if(in_line(a+k*der),listput(sol,k)));
 nq=!in_line(der);
 print("disc ",ch,",",t0,",",v0," lifts=",Vec(ks)," scaled logs=",Vec(ls)," intercept=",a," deriv=",der," residues=",Vec(sol)," transverse=",nq);
 return([ch,t0,v0,#sol,nq,Vec(sol)]);
};
records=List();
scan()={
 for(t0=0,p-1,aa=modp(subst(f1,x,t0));for(v0=0,p-1,if((v0*v0-aa)%p==0,listput(records,do_disc(1,t0,v0)))));
 aa=modp(subst(f2,x,0));for(v0=0,p-1,if((v0*v0-aa)%p==0,listput(records,do_disc(2,0,v0))));
};
scan();poss=select(r->r[4]!=0,Vec(records)); print("records ",#records," possible ",poss);

known_u=modp(2/3+O(p^prec)); known_v=modp(b0^2*vr);known_offset=modp((2/3-known_u)/p+O(p^prec)); print("known u=",known_u," v=",known_v," offset=",known_offset);

if(#records!=48||#poss!=2,error("failure of complete enumeration"));for(i=1,2,if(poss[i][1]!=1||poss[i][2]!=known_u||((poss[i][3]-known_v)%p!=0&&(poss[i][3]+known_v)%p!=0)||poss[i][4]!=1||poss[i][5]!=1||poss[i][6]!=[known_offset],error("unclosed disc")));print("EXACT TWO DISCS, each at most one K-point; explicit known points present.");
