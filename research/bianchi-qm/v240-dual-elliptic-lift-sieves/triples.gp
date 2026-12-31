default(parisizemax,1000000000);
read("data-dual.gp"); D=-3131; AA=pollead(D*P); k=AA/2^0; F=k^9/AA*subst(D*P,x,x/k); if(pollead(F)!=1,error("monicity"));
RP=polredabs(P,1);R=subst(RP[1],x,y);th=Mod(subst(lift(RP[2]),x,y),R);T=k*th;NF=nfinit(R);PP=idealprimedec(NF,2);
zz=Mod(-1694213/462505*y^8+8013/92501*y^7+9092583/462505*y^6+4450599/92501*y^5-35022602/462505*y^4-25337339/92501*y^3+181939902/462505*y^2-5201344/92501*y-6868861/92501,R);
issq2(a)={if(a==0,return(1));my(v=valuation(a,2));(v%2==0)&&(lift(Mod(a/2^v,8))==1)};
lsq(a)=prod(j=1,#PP,nfislocalpower(NF,PP[j],a,2));
tag(a)={if(lsq(a),return(0));if(lsq(a/zz),return(1));2};
print("v(T) at each prime",vector(#PP,i,idealval(NF,T,PP[i])));

trips(r)={my(N=poldegree(r),M=binomial(N,3),S=polsym(r,M),pw=vector(M+1),cs=vector(M+1));pw[1]=binomial(N,3);cs[1]=1;for(m=1,M,my(all=sum(a=0,m,binomial(m,a)*S[a+1]*sum(b=0,m-a,binomial(m-a,b)*S[b+1]*S[m-a-b+1])),pairs=sum(a=0,m,binomial(m,a)*2^a*S[a+1]*S[m-a+1]));pw[m+1]=(all-3*pairs+2*3^m*S[m+1])/6;cs[m+1]=-sum(a=1,m,pw[a+1]*cs[m-a+1])/m);sum(j=0,M,cs[j+1]*x^(M-j))};
ftrip=trips(subst(R,y,x));cf=factor(ftrip);print(vector(matsize(cf)[1],j,[poldegree(cf[j,1]),cf[j,2]]));for(j=1,matsize(cf)[1],if(poldegree(cf[j,1])<=12,print(cf[j,1])));

for(j=1,2,my(Sf=subst(cf[j,1],x,y),NT=nfinit(Sf),fb=Vec(nffactor(NT,F)[,1]));print("SF ",j," signature ",NT.sign," factors ",vector(#fb,l,poldegree(fb[l])));for(l=1,#fb,if(poldegree(fb[l])==3,my(h=fb[l],ec=ellinit([0,polcoef(h,2),0,polcoef(h,1),polcoef(h,0)],NT),mj=minpoly(ec.j));print("j degree ",poldegree(mj)," norm ",factor(norm(ec.j)));if(poldegree(mj)<=2,print(mj)))));

for(j=1,2,my(Sf=subst(cf[j,1],x,y),NT=nfinit(Sf),rb=Vec(nffactor(NT,subst(R,y,x))[,1]),q=select(h->poldegree(h)==3,rb)[1],ff=rnfequation(NT,q,1)[1],rr=polredbest(ff));print("j=",j," R18 ",rr," disc factors ",factor(nfdisc(rr)));print("base6 red ",polredbest(Sf)," subfields ",nfsubfields(Sf,,1)));

