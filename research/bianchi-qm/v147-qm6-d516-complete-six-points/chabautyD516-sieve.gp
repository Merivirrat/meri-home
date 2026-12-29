\\ Restriction-of-scalars Chabauty, two degree-one K places simultaneously.
p=23;prec=60;Delta=-129;j=256/729+O(p^prec);w=sqrt(Delta+O(p^prec));vr=16/27+O(p^prec);
Pg=y^3+9*y-8;nfg=nfinit(Pg);bg(v)=nfbasistoalg(nfg,Col(v));
zg=32*Mod(y,Pg)/81; m0g=nfroots(nfg,x^2-(-3*zg^2-16*256/729)/Delta)[1];
if(m0g^2!=(-3*zg^2-16*256/729)/Delta,error("m0"));
ee=polrootspadic(Pg,p,prec);if(#ee!=3,error("not split cubic"));
ev(a,b)=subst(lift(a),y,b);
zs=vector(3,i,ev(zg,ee[i]));m0s=vector(3,i,ev(m0g,ee[i]));
gs0=vector(3,i,ev(bg([-1,1,0])*4/9,ee[i]));gs1=vector(3,i,ev(bg([13,3,8])*4/9,ee[i]));
d1=bg([-25,0,8]);if(d1*(bg([13,3,8])*4/9)^2!=Delta*zg||(bg([-1,1,0])*4/9)^2!=zg,error("scaling"));
pts=[[bg([-3,4,-2]),bg([24,-8,-2])],[bg([-33,-6,15]),bg([288,-126,0])],[bg([-9/2,1/2,5/4]),bg([393/4,13/4,-271/8])]];
for(i=1,3,dd=if(i==1,1,d1);if(pts[i][2]^2!=pts[i][1]*(pts[i][1]-dd)*(pts[i][1]+3*dd),error("basis point")));
Es=vector(3,i,ellinit([0,2*zs[i],0,-3*zs[i]^2,0]));Ms=vector(3,i,ellcard(Es[i],p));if(prod(i=1,3,Ms[i])%p==0,error("anomalous"));
modp(a)=lift(Mod(lift(a),p));
normneg(b,c,d)= j*(16*b^4+48*b^3*d*j-32*b^2*d^2*j-32*b*c^3*j+64*b*c^2*d*j+72*b*c*d^2*j^2-32*b*d^3*j^2-16*c^4*j-96*c^3*d*j^2+120*c^2*d^2*j^2-64*c*d^3*j^2+3*d^4*j^3+16*d^4*j^2)/16;
conic(u,t)=[4*u^2+3*j*t^2,4*u*(3*u-2*t),4*t*(3*u-2*t)];
Fh(u,t)={my(bcd=conic(u,t));return(normneg(bcd[1],bcd[2],bcd[3]))};
f1=Fh(x,1);f2=Fh(1,x);df1=deriv(f1);df2=deriv(f2);
fp=Mod(1,p)*lift(f1);if(poldegree(fp)!=8||poldegree(gcd(fp,deriv(fp)))!=0,error("bad smooth hyperelliptic reduction"));
phi(i,bcd,v,sign)={
 my(z=zs[i],m=sign*w*m0s[i],A=bcd[1]+bcd[3]*z/2,B=bcd[2]-bcd[3]*j/z,den,U,V,X,Y,Q);
 den=-2*z*(A^2+z*B^2)-16*j*A*B-2*m*(A^2-z*B^2);
 U=(-4*z^2*A*B-8*j*(A^2+z*B^2))/den;V=8*z*v/den;
 if(valuation(V^2+U^4+z*U^2+z^2,p)<8,error("quartic map precision"));
 X=-U^2;Y=-U*V;Q=[X-z+z^2/X,Y*(1-z^2/X^2)];
 if(padicprec(Q[1],p)<8||padicprec(Q[2],p)<8,error("map precision"));Q;
};
elog(i,Q)={my(T=ellmul(Es[i],Q,Ms[i]),l);if(#T==1,error("formal infinity"));l=-T[1]/T[2]/Ms[i];if(valuation(l,p)<1||padicprec(l,p)<3,error("formal precision"));l};
logs(uu,tt,vv,sign)={my(bcd=conic(uu,tt));vector(3,i,elog(i,phi(i,bcd,vv,sign)))};
qlog1(k,sg)=vector(3,i,my(g=if(k==1,gs0[i],gs1[i]/(sg*w)),Q=[g^2*ev(pts[k][1],ee[i]),g^3*ev(pts[k][2],ee[i])]);elog(i,Q));
qlogs=vector(3,k,concat(qlog1(k,1),qlog1(k,-1)));
qvs=vector(3,k,my(mv=vecmin(vector(6,i,valuation(qlogs[k][i],p))));if(mv!=1,error("need higher accuracy or different prime"));vector(6,i,modp(qlogs[k][i]/p)));
B=Mod(1,p)*Mat(vector(3,i,Col(qvs[i])));if(matrank(B)!=3,error("not rank3 modp"));
H=mattranspose(matker(mattranspose(B)));if(matsize(H)!=[3,6]||H*B!=matrix(3,3),error("annihilator"));
print("p=",p," w=",modp(w)," z=",vector(3,i,modp(zs[i]))," M=",Ms," octic=",vector(9,i,lift(polcoef(fp,i-1))));
print("global normalized log columns ",qvs," H=",lift(H));
liftlogs(chart,t0,v0,k,sg)={
 my(f=if(chart==1,f1,f2),df=if(chart==1,df1,df2),t,vv);
 if(v0,t=t0+k*p+O(p^prec);vv=sqrt(subst(f,x,t));if(modp(vv)!=v0,vv=-vv);if(modp(vv)!=v0,error("sqrt sign")),
 vv=k*p+O(p^prec);t=t0+O(p^prec);for(i=1,7,t=t-(subst(f,x,t)-vv^2)/subst(df,x,t));if(valuation(subst(f,x,t)-vv^2,p)<prec-3,error("branch lift")));
 return(if(chart==1,logs(t,1,vv,sg),logs(1,t,vv,sg)));
};
disc(ch,t0,v0,sg)={
 my(ks=List(),ls=List(),ll,der,a);
 for(k=3,12,iferr(ll=liftlogs(ch,t0,v0,k,sg),er,next);if(vecmin(vector(3,i,padicprec(ll[i],p)))<2||vecmin(vector(3,i,valuation(ll[i],p)))<1,next);listput(ks,k);listput(ls,vector(3,i,modp(ll[i]/p)));if(#ks==2,break));
 if(#ks!=2,error("unable disc"));
 der=vector(3,i,lift(Mod(ls[2][i]-ls[1][i],p)/Mod(ks[2]-ks[1],p)));
 a=vector(3,i,(ls[1][i]-ks[1]*der[i])%p);
 print("disc ",sg," ",[ch,t0,v0]," lifts=",Vec(ks)," scaled logs=",Vec(ls)," intercept=",a," deriv=",der);
 return([ch,t0,v0,a,der]);
};
Dpts=List();for(t0=0,p-1,aa=modp(subst(f1,x,t0));for(v0=0,p-1,if((v0*v0-aa)%p==0,listput(Dpts,[1,t0,v0]))));aa=modp(subst(f2,x,0));for(v0=0,p-1,if((v0*v0-aa)%p==0,listput(Dpts,[2,0,v0])));
DA=vector(#Dpts,i,disc(Dpts[i][1],Dpts[i][2],Dpts[i][3],1));
DB=vector(#Dpts,i,disc(Dpts[i][1],Dpts[i][2],Dpts[i][3],-1));
solvepair(a,b)={
 my(T=H*Mat([Col(concat(a[5],[0,0,0])),Col(concat([0,0,0],b[5]))]),r=-H*Col(concat(a[4],b[4])),rk=matrank(T),s);
 if(matrank(matconcat([T,r]))!=rk,return([]));
 if(rk==2,s=matinverseimage(T,r);return([a[1..3],b[1..3],lift(s),rk]));
 return([a[1..3],b[1..3],"rank deficient",rk]);
};
surv=List();for(i=1,#DA,for(k=1,#DB,ans=solvepair(DA[i],DB[k]);if(#ans,listput(surv,ans))));
print("Discs per place=",#Dpts," pair survivors count=",#surv);
\\ At both degree-one K places, use the trace and anti-trace conditions
\\ in the rank-one and rank-two F subgroups, both of odd index.
Ef=vector(3,i,ellinit([0,2*Mod(modp(zs[i]),p),0,-3*Mod(modp(zs[i]),p)^2,0]));
redp(Q)={if(#Q==1,return([0]));if(valuation(Q[1],p)<0,return([0]));if(valuation(Q[2],p)<0,error("Y nonintegral"));return([Mod(modp(Q[1]),p),Mod(modp(Q[2]),p)])};
tripadd(A,B)=vector(3,i,elladd(Ef[i],A[i],B[i]));
tripmul(A,n)=vector(3,i,ellmul(Ef[i],A[i],n));
oddpart=lcm(vector(3,i,Ms[i]/2^valuation(Ms[i],2)));
tripkey(A)=vector(3,i,if(#A[i]==1,[0],lift(A[i])));
genbase=vector(3,k,vector(3,i,my(g=gs0[i],Q=if(k==1,pts[1],if(k==2,[0,0],[3,6])),Q1=[g^2*ev(Q[1],ee[i]),g^3*ev(Q[2],ee[i])]);redp(Q1)));
d1tors=[[0,0],[d1,0]];
gennonbase=vector(4,k,vector(3,i,my(g=gs1[i]/w,Q=if(k<=2,pts[k+1],d1tors[k-2]),Q1=[g^2*ev(Q[1],ee[i]),g^3*ev(Q[2],ee[i])]);redp(Q1)));
subgrp(gens)={
 my(G=List(),T=List(),zero=[[0],[0],[0]],A,B,gen,n);
 listput(G,zero);
 for(k=1,#gens,gen=tripmul(gens[k],oddpart);A=gen;n=1;
  while(tripkey(A)!=tripkey(zero),A=tripadd(A,gen);n++;if(n>lcm(Ms),error("large order")));
  T=List();A=zero;for(i=1,n,for(j=1,#G,listput(T,tripkey(tripadd(G[j],A))));A=tripadd(A,gen));G=Vec(Set(Vec(T)));
 );
 return(Set(Vec(G)));
};
GB=subgrp(genbase);GN=subgrp(gennonbase);
print("2-primary projection subgroup sizes ",[#GB,#GN]," odd multiplier ",oddpart);
\\ Compute reductions on residue discs from one of the valid lifts.
liftred(disc,sg)={
 my(ch=disc[1],t0=disc[2],v0=disc[3],f=if(ch==1,f1,f2),df=if(ch==1,df1,df2),t,vv,bcd,ret);
 for(k=3,12,
  iferr(
   if(v0,t=t0+k*p+O(p^prec);vv=sqrt(subst(f,x,t));if(modp(vv)!=v0,vv=-vv);if(modp(vv)!=v0,error("sqrt sign")),vv=k*p+O(p^prec);t=t0+O(p^prec);for(i=1,7,t=t-(subst(f,x,t)-vv^2)/subst(df,x,t));if(valuation(subst(f,x,t)-vv^2,p)<prec-3,error("branch lift")));
   bcd=if(ch==1,conic(t,1),conic(1,t));ret=vector(3,i,redp(phi(i,bcd,vv,sg)));,er,next);
  return(ret);
 );error("no reduction lift");
};
RA=vector(#DA,i,liftred(DA[i],1));RB=vector(#DB,i,liftred(DB[i],-1));
keys=Vec(Dpts);
sv2=List();
for(i=1,#surv,my(aa=surv[i],ia=vecsearch(keys,aa[1]),ib=vecsearch(keys,aa[2]),P=RA[ia],Q=RB[ib],sum=tripkey(tripmul(tripadd(P,Q),oddpart)),dif=tripkey(tripmul(tripadd(P,tripmul(Q,-1)),oddpart)));if(setsearch(GB,sum)&&setsearch(GN,dif),listput(sv2,aa)));
print("2-SAT sieve survives ",#sv2," pairs");
print("GENBASE ",vector(#genbase,i,tripkey(genbase[i])));
print("GENNONBASE ",vector(#gennonbase,i,tripkey(gennonbase[i])));
for(i=1,#sv2,my(aa=sv2[i],ia=vecsearch(keys,aa[1]),ib=vecsearch(keys,aa[2]),P=RA[ia],Q=RB[ib],sum=tripkey(tripmul(tripadd(P,Q),oddpart)),dif=tripkey(tripmul(tripadd(P,tripmul(Q,-1)),oddpart)));print("SIEVEROW ",[aa[1],aa[2],Vec(aa[3]),sum,dif]));
\\ Export independently reusable complete finite reductions of quotient maps.
for(i=1,#keys,print("REDROW ",[keys[i],tripkey(RA[i]),tripkey(RB[i])]));
