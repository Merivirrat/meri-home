read("models.gp");read("local.gp");
SF=y^6-2*y^5+y^4+7*y^3+24*y^2+31*y+20;BF=nfinit(SF);

redlocal(z,pr,N)={my(b=nfalgtobasis(BF,z),d=denominator(b));if(d==1,return(z));my(c=idealval(BF,d,pr),I=idealpow(BF,pr,N+c),A=concat(d*matid(6),I),s=matsolvemod(A,Col([0,0,0,0,0,0]),d*b));if(type(s)!="t_COL",error("non-integral local representative"));nfbasistoalg(BF,vecextract(s,"1..6"))};
dconic(a,b,pr)={my(e=pr[3],f=pr[4],p=pr[1],q=p^f,N=2*e+3,pi=nfbasistoalg(BF,pr[2]),mp=nfmodprinit(BF,pr),gen=ffgen(nfmodpr(BF,1,mp)),r=vector(q,j,nfbasistoalg(BF,nfmodprlift(BF,sum(i=0,f-1,bittest(j-1,i)*gen^i),mp))),iv=idealpow(BF,pr,N)^(-1),s=vector(q^N,j,sum(k=0,N-1,r[((j-1)\q^k)%q+1]*pi^k)^2),co=[1,-redlocal(a/pi^(2*floor(idealval(BF,a,pr)/2)),pr,N),-redlocal(b/pi^(2*floor(idealval(BF,b,pr)/2)),pr,N)],tag=z->apply(t->frac(t),iv*nfalgtobasis(BF,z)));for(piv=1,3,my(i=piv%3+1,j=(piv+1)%3+1,V=Set(vector(#s,k,tag(co[i]*s[k]))));for(k=1,#s,if(setsearch(V,tag(-co[piv]-co[j]*s[k])),return(1))));-1};
ohilb(a,b,pr)={my(q=pr[1]^pr[4],v=idealval(BF,a,pr),w=idealval(BF,b,pr),pi=nfbasistoalg(BF,pr[2]),A=a/pi^v,B=b/pi^w,k=(-1)^(v*w*((q-1)/2)));k*if(issquare(nfmodpr(BF,A^(w%2)*B^(v%2),pr)),1,-1)};
replay2()={my(tot=1);for(i=1,#SUPPORT,my(p=SUPPORT[i],pp=idealprimedec(BF,p));for(j=1,#pp,my(pr=pp[j],pt=locfind(QT1,pr,GAMMA,1));if(!#pt,error("independent local point missing"));my(b=if(pt[2],subst(GAMMA,x,pt[1]),polcoef(GAMMA,2)),s=if(p==2,dconic(AA,b,pr),ohilb(AA,b,pr)));print(["independent",p,j,s]);tot*=s));if(tot!=-1,error("independent Hilbert product"));print("INDEPENDENT HILBERT PRODUCT -1");};

setrand(13);replay2();
