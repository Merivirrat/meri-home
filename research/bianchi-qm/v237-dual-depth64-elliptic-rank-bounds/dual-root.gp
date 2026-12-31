default(parisizemax,1000000000);
read("data-dual.gp"); D=-3131; AA=pollead(D*P); k=AA/2^0; F=k^9/AA*subst(D*P,x,x/k); if(pollead(F)!=1,error("monicity"));
RP=polredabs(P,1);R=subst(RP[1],x,y);th=Mod(subst(lift(RP[2]),x,y),R);T=k*th;NF=nfinit(R);PP=idealprimedec(NF,2);
zz=Mod(-1694213/462505*y^8+8013/92501*y^7+9092583/462505*y^6+4450599/92501*y^5-35022602/462505*y^4-25337339/92501*y^3+181939902/462505*y^2-5201344/92501*y-6868861/92501,R);
issq2(a)={if(a==0,return(1));my(v=valuation(a,2));(v%2==0)&&(lift(Mod(a/2^v,8))==1)};
lsq(a)=prod(j=1,#PP,nfislocalpower(NF,PP[j],a,2));
tag(a)={if(lsq(a),return(0));if(lsq(a/zz),return(1));2};
print("v(T) at each prime",vector(#PP,i,idealval(NF,T,PP[i])));

halfpoint(t,N)={my(g=t^18*subst(F,x,(1-x^2)/t^2), fac=Vec(factorpadic(g,2,N)[,1]), aa=select(h->poldegree(h)==3,fac),bb=select(h->poldegree(h)==6,fac));if(#aa!=2||#bb!=2,error("bad factors",vector(#fac,i,poldegree(fac[i]))));my(wstore=List(),answer=vector(2,j,my(H=aa[1]*bb[j],s=sum(i=0,4,polcoef(H,2*i+1)*(1-t^2*x)^i),w=subst(lift(s),x,T),vv=vector(#PP,l,idealval(NF,w,PP[l])));my(pp=vecmin(vector(5,i,padicprec(polcoef(s,i-1),2))));if(3*pp<=vecmax(vv)+6,error("half Kummer precision"));print("half precision ",pp," local vals ",vv);listput(wstore,w);[tag(w),vv]));if(lsq(wstore[1]/wstore[2]),error("duplicate halves"));answer};
getH(t,N)={my(g=t^18*subst(F,x,(1-x^2)/t^2),fs=Vec(factorpadic(g,2,N)[,1]),aa=select(h->poldegree(h)==3,fs),bb=select(h->poldegree(h)==6,fs));for(j=1,2,my(H=aa[1]*bb[j],S=sum(i=0,4,polcoef(H,2*i+1)*(1-t^2*x)^i),w=subst(lift(S),x,T));if(tag(w)==0,return(H)));error("no H")};
uv(t,N)={my(H=getH(t,N));[sum(i=0,4,polcoef(H,2*i+1)*(1-t^2*x)^i)/t^8,sum(i=0,4,polcoef(H,2*i)*(1-t^2*x)^i)/t^9]};
sumdisc(t)={my(z=uv(t,200),c=(t/2)^8,a=z[1],w=subst(lift(a),x,T),v=vector(#PP,j,idealval(NF,c*w-1,PP[j])));print("v(standardized U-1) ",v,"  v(a(x) coefficients) ", vector(5,j,valuation(polcoef(a,j-1),2)));};

rootcheck(A,s)={my(sb=lift(s),ab=lift(A),ds=lift(Mod(sb^2-ab,F)),di=lift(1/Mod(2*sb,F)),h=max(0,-valuation(di,2)),err=min(valuation(ds,2),vecmin(vector(5,j,padicprec(polcoef(A,j-1),2)))));if(err<=2*h+50,error("sqrt precision loss ",[err,h]));print("S certificate ",[err,h]);min(120,err-h)};
qs(t,N,A,B)={my(C=(t/2)^8, aa=Mod(A*C,F),s=Mod(1+O(2^N),F),u=aa-1);for(i=1,N,s+=binomial(1/2,i)*u^i);s=s/(t/2)^4;my(fs=Vec(factorpadic(F,2,N)[,1]),c3=select(h->poldegree(h)==3,fs)[1],c6=select(h->poldegree(h)==6,fs)[1],e=Mod(lift(chinese(Mod(1,lift(c3)),Mod(-1,lift(c6)))),F));if(B,my(t0=lift(s));s*=e;my(s0=lift(s),plus=subst(lift(s0+t0),x,T),minus=subst(lift(s0-t0),x,T));print("sign split local v(s+original),v(s-original) ",vector(#PP,j,idealval(NF,plus,PP[j]))," ",vector(#PP,j,idealval(NF,minus,PP[j]))));my(sc=lift(s),z=lift(s^2-Mod(A,F)));print("rootprec ",valuation(z,2));sc};
quarter(t,N,B)={my(z=uv(t,N),A=z[1],b=z[2],s=qs(t,N,A,B),bb=rootcheck(A,s),M=matrix(6,7));if(padicprec(poldisc(A),2)<=valuation(poldisc(A),2)||padicprec(polresultant(A,F),2)<=valuation(polresultant(A,F),2),error("nonseparability or shared root"));s=lift(s)+O(2^bb)*sum(h=0,8,x^h);for(j=1,5,my(v=lift(Mod(x^(j-1)*s,F)),vv=lift(Mod(v,A)));M[1,j]=polcoef(v,7);M[2,j]=polcoef(v,8);for(i=1,4,M[2+i,j]=polcoef(vv,i-1)));for(j=1,2,my(v=lift(Mod(-x^(j-1)*b,A)));for(i=1,4,M[2+i,5+j]=polcoef(v,i-1)));my(UM=matrix(6,6,i,j,M[i,if(j<5,j,j+1)]),rhs=-M[,5],IC=lift(UM)^-1,hh=max(0,-valuation(IC,2)), mp=vecmin(concat(vector(6,i,vector(7,j,padicprec(M[i,j],2))))), W0=IC*lift(rhs),bound=mp-hh+min(0,vecmin(vector(#W0,k,valuation(W0[k],2)))));if(mp<=hh||bound<50,error("matrix perturbation precision",[mp,hh,bound]));my(w=sum(j=1,4,W0[j]*x^(j-1))+x^4,ww=subst(w,x,T),vals=vector(#PP,j,idealval(NF,ww,PP[j])));if(3*bound<=vecmax(vals)+6,error("quarter Kummer perturbation"));if(tag(ww)!=2,error("surviving quarter"));print("certified rational solve precision", [mp,hh,bound], " vals ",vals," CLASS ",tag(ww));w};
if(!polisirreducible(F)||!lsq(zz),error("bad field or unexpected injectivity"));
if(vecmin(vector(9,j,valuation(polcoef(F,j-1),2)))<2,error("no integral sqrt parameter"));
for(t=0,6,forstep(b=1,7,2,if(tag(2^t*b-T)!=2,error("admissible integral disk",t,b))));if(tag(-T)!=2,error("admissible x=0"));
bytag(row)=vecsort(vector(#row,j,row[j][1]));
forstep(t=2,14,4,my(row=halfpoint(t,200));if(bytag(row)!=[2,2],error("unexpected"));print("m=1 t=",t," classes ",bytag(row)));
forstep(t=4,28,8,my(row=halfpoint(t,200));if(bytag(row)!=[0,2],error("unexpected"));print("m=2 t=",t," classes ",bytag(row));for(j=0,1,qq=quarter(t,200,j)));
print("PASS dual local: finite layer 2-adic nu=m; z is locally zero, so this is NOT full exclusion");

redD(A,B)={if(poldegree(A)==0,return([1,0]));A=A/pollead(A);B=B%A;if((F19-B^2)%A,error("invalid divisor before reduce"));while(poldegree(A)>4,A=(F19-B^2)/A;A=A/pollead(A);B=(-B)%A);if(poldegree(A)==0,return([1,0]));if((F19-B^2)%A,error("invalid reduced divisor"));[A,B]};
addD(A,D)={if(A==[1,0],return(D));if(D==[1,0],return(A));my(u=A[1],v=A[2],w=D[1],z=D[2],zz1=gcdext(u,w),dd=zz1[3],zz2=gcdext(dd,v+z),d=zz2[3],ss=zz2[1]*zz1[1],tt=zz2[1]*zz1[2],ww=zz2[2],a=u*w/d^2,b=(ss*u*z+tt*w*v+ww*(v*z+F19))/d);redD(a,b)};
scD(A,m)={my(R=[1,0]);while(m,if(m%2,R=addD(R,A));A=addD(A,A);m=m\2);R};
adjoin(V,Q)={my(base=#V,m=Map());for(j=1,#V,mapput(m,Str(lift(V[j])),1));for(k=1,base,my(q=addD(V[k],Q));while(!mapisdefined(m,Str(lift(q))),listput(V,q);mapput(m,Str(lift(q)),1);q=addD(q,Q)));V};
orb19()={my(n=subst(hyperellcharpoly(F19),x,1),o=n>>valuation(n,2),V=List([[1,0]]));for(i=0,18,for(j=0,18,if(subst(F19,x,i)!=Mod(j^2,19),next);my(P19=scD([Mod(1,19)*(x-i),Mod(j,19)],o));V=adjoin(V,P19)));print("syldeg ",#V);if(#V!=128,for(b=0,18,for(c=0,18,my(U=Mod(1,19)*(x^2+b*x+c));if(!polisirreducible(U),next);my(r=Mod(F19,U),rt);if(issquare(r,&rt),V=adjoin(V,scD([U,lift(rt)],o)));if(#V==128,break(2)))));print("total ",#V);Vec(V)};

sgnfp(a,h,p)={if(!Mod(a,h),error("zero"));if(Mod(a,h)^((p^poldegree(h)-1)/2)==1,0,1)};
test19(Vs)={my(hs=Vec(factor(F19)[,1]),zphi=subst(subst(lift(zz),y,x),x,Mod(subst(lift(modreverse(T)),y,x),F)));if(subst(lift(zphi),x,T)!=zz,error("wrong generator"));my(zp=Mod(1,19)*lift(zphi),target=vector(#hs,j,sgnfp(zp,hs[j],19)),n=0,L=List());for(i=1,#Vs,my(u=Vs[i][1],d=gcd(u,F19),q=(-1)^poldegree(u)*(u-(u/d)*(F19/d)),v=vector(#hs,j,sgnfp(q,hs[j],19)));if(v==target,n++;my(ord=1);while(scD(Vs[i],ord)!=[1,0],ord*=2);listput(L,ord)));if(#Vs!=128||#L!=8||Set(Vec(L))!=[4],error("odd-prime predicted data do not match"));print("binary z ",target," #reps and orders ",n," ",vecsort(Vec(L)));};
F19=Mod(1,19)*F;Vs=orb19();test19(Vs);



abgen(p,hs)={my(n=subst(hyperellcharpoly(F19),x,1),e=valuation(n,2),o=n>>e,V=List([[1,0]]),W=List(),fval,root);for(i=0,p-1,fval=subst(F19,x,i);if(!issquare(fval,&root),next);my(P19=scD([Mod(1,p)*(x-i),root],o));listput(W,P19);listput(W,addD([1,0],[P19[1],-P19[2]]));if(#V<2^e,V=adjoin(V,P19)));if(#V<2^e,for(j=1,#hs,V=adjoin(V,redD(hs[j],0))));if(#V<2^e,for(b=0,p-1,for(c=0,p-1,my(U=Mod(1,p)*(x^2+b*x+c));if(!polisirreducible(U),next);my(r=Mod(F19,U),rt);if(issquare(r,&rt),V=adjoin(V,scD([U,lift(rt)],o)));if(#V==2^e,break(2)))));if(#V!=2^e,error("sylow undergeneration",p,#V,2^e));[Vec(V),Set(concat([[1,0]],Vec(W)))]};
scan(p,maxD)={F19=Mod(1,p)*F;my(hs=Vec(factor(F19)[,1]),nb=1+#hs-2,zp=Mod(1,p)*lift(ZPHI),zt=vector(#hs,j,sgnfp(zp,hs[j],p)),ee=valuation(subst(hyperellcharpoly(F19),x,1),2));if(zt==0*zt||ee<=nb+1||ee>13,return());my(data=abgen(p,hs),V=data[1],W=data[2],Wmap=Map(),good=vector(maxD),tot=0);for(j=1,#W,mapput(Wmap,Str(lift(W[j])),1));for(i=1,#V,my(u=V[i][1],d=gcd(u,F19),q=(-1)^poldegree(u)*(u-(u/d)*(F19/d)),v=vector(#hs,j,sgnfp(q,hs[j],p)));if(v!=zt,next);tot++;my(Q=V[i]);for(j=1,maxD,Q=addD(Q,Q);if(mapisdefined(Wmap,Str(lift(Q))),good[j]=1)));if(tot!=2^(ee-nb),error("coset size",p));print([p,ee,nb,good]);};
ZPHI=subst(subst(lift(zz),y,x),x,Mod(subst(lift(modreverse(T)),y,x),F));if(subst(lift(ZPHI),x,T)!=zz,error("wrong generator"));

scan(11,8);scan(13,8);scan(19,8);print("PASS dual independently checked")

