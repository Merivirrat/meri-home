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


Hset(jj)={SF=subst(cf[jj,1],x,y);BF=nfinit(SF);EF3=select(h->poldegree(h)==3,Vec(nffactor(BF,F)[,1]))[1];cub=select(h->poldegree(h)==3,Vec(nffactor(BF,subst(R,y,x))[,1]))[1];RN=rnfinit(BF,cub);HA=RN.polabs;rp18=polredbest(HA,1);HB=bnfinit(rp18[1],1);Hfrom=rp18[2];Hto=modreverse(Hfrom);Htop=subst(lift(rnfeltup(RN,Mod(y,SF))),x,Hfrom);my(rr=rnfeltreltoabs(RN,Mod(x,cub)));Hroot=subst(lift(rr),x,Hfrom);HT=subst(lift(T),y,Hroot);if(sum(i=0,3,subst(lift(polcoef(EF3,i)),y,Htop)*HT^i)!=0,error("root embedding"));print("setup ",[jj,BF.sign,HB.sign,HB.no,HB.cyc]);};
Hnorm(z)={my(u=subst(lift(z),x,Hto));rnfeltnorm(RN,rnfeltabstorel(RN,u))};
HS()={my(Spr=List(),v=List());for(i=1,6,my(p=[2,3,5,7,31,101][i],ps=idealprimedec(HB,p));for(j=1,#ps,listput(Spr,ps[j])));Spr=Vec(Spr);my(g=bnfsunit(HB,Spr));print([#Spr,#g[1],g[5].cyc,type(g[1][1]),type(HB.fu[1]),HB.sign]);GLOB=concat(concat([-1],HB.fu),g[1]);HSpr=Spr;print("norm sample",Hnorm(GLOB[2]));};
hmap(z)=subst(lift(z),y,Htop);
shrank()={my(n=#GLOB,HH=Mod(matid(n),2),norms=vector(n,h,Hnorm(GLOB[h])),Id=Mod(matid(n),2));forprime(p=11,211,if(p==31||p==101,next);if(matsize(Id)[2],my(prs=idealprimedec(HB,p));for(q=1,#prs,my(v=Mod(Mat(vector(n,k,if(issquare(nfmodpr(HB,GLOB[k],prs[q])),0,1))),2)*Id);if(v!=0*v,Id=Id*matker(v);if(matsize(Id)[2]==0,break))));my(fps=idealprimedec(BF,p));for(q=1,#fps,my(v=Mod(Mat(vector(n,k,if(issquare(nfmodpr(BF,norms[k],fps[q])),0,1))),2)*HH);if(v!=0*v,HH=HH*matker(v))));if(matsize(Id)[2]!=0||#GLOB!=HB.sign[1]+HB.sign[2]+#HSpr,error("incomplete S-squareclass certificate"));print("G independence deficiency ",matsize(Id)[2]," norm upper ",matsize(HH)[2]);CUR=HH;};
shloc(p)={my(fps=idealprimedec(BF,p),hps=idealprimedec(HB,p));for(q=1,#fps,my(u=nfbasistoalg(BF,fps[q][2]),uw=hmap(u),vv=select(P->idealval(HB,uw,P)>0,Vec(hps)));print([p,q,fps[q][3],fps[q][4],vector(#vv,j,[vv[j][3]/fps[q][3],vv[j][4]/fps[q][4]])]))};
placescert(j)={Hset(j);my(ps=[2,3,5,7,31,101]);for(i=1,#ps,my(p=ps[i],bp=idealprimedec(BF,p),hp=idealprimedec(HB,p),membership=vector(#hp));for(k=1,#bp,my(u=nfbasistoalg(BF,bp[k][2]),w=hmap(u));if(idealval(BF,u,bp[k])!=1,error("base uniformizer",j,p,k));for(l=1,#hp,my(v=idealval(HB,w,hp[l]));if(v>0,membership[l]++;if(v!=hp[l][3]/bp[k][3],error("relative valuation",j,p,k,l)));););if(membership!=vector(#hp,l,1),error("nonpartition",j,p,membership));for(l=1,#hp,my(u=nfbasistoalg(HB,hp[l][2]));if(idealval(HB,u,hp[l])!=1,error("H uniformizer",j,p,l)));print(["place partition PASS",j,p,#bp,#hp]));print(["relative discriminant support",j,factor(abs(nfdisc(HB.pol))/abs(nfdisc(R))^2)]);};
placescert(1);
placescert(2);
