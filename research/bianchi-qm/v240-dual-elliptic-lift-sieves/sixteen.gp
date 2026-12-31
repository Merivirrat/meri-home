default(parisizemax,1000000000);
read("data-dual.gp"); D=-3131; AA=pollead(D*P); k=AA/2^0; F=k^9/AA*subst(D*P,x,x/k); if(pollead(F)!=1,error("monicity"));
RP=polredabs(P,1);R=subst(RP[1],x,y);th=Mod(subst(lift(RP[2]),x,y),R);T=k*th;NF=nfinit(R);PP=idealprimedec(NF,2);
zz=Mod(-1694213/462505*y^8+8013/92501*y^7+9092583/462505*y^6+4450599/92501*y^5-35022602/462505*y^4-25337339/92501*y^3+181939902/462505*y^2-5201344/92501*y-6868861/92501,R);
issq2(a)={if(a==0,return(1));my(v=valuation(a,2));(v%2==0)&&(lift(Mod(a/2^v,8))==1)};
lsq(a)=prod(j=1,#PP,nfislocalpower(NF,PP[j],a,2));
tag(a)={if(lsq(a),return(0));if(lsq(a/zz),return(1));2};
print("v(T) at each prime",vector(#PP,i,idealval(NF,T,PP[i])));

fac9=nffactor(NF,P)[,1];qs=select(h->poldegree(h)==4,Vec(fac9));
einv(h)={my(a=polcoef(h,4),b=polcoef(h,3),cc=polcoef(h,2),d=polcoef(h,1),e=polcoef(h,0),I=12*a*e-3*b*d+cc^2,J=72*a*cc*e+9*b*cc*d-27*a*d^2-27*b^2*e-2*cc^3);[I,J,6912*I^3/(4*I^3-J^2)]};

BB=bnfinit(R,1);if(BB.no!=1,error("class group"));print("sig ",NF.sign," units ",#BB.fu);
locab(a,b,pr)={my(va=idealval(NF,a,pr),vb=idealval(NF,b,pr),vv=min(floor(va/2),floor(vb/4)));[va-2*vv,vb-4*vv]};
models(i)={my(h=qs[i],V=einv(h),c=x^3-27*V[1]*x-27*V[2],fac=Vec(nffactor(NF,c)[,1]),rt=-polcoef(select(q->poldegree(q)==1,fac)[1],0),a=3*rt,b=3*rt^2-27*V[1]);[[a,b],[-2*a,a^2-4*b]]};
Slist(a,b)={my(bp=factor(abs(norm(b))*denominator(norm(a))),v=List());for(j=1,matsize(bp)[1],my(p=bp[j,1],pr=idealprimedec(NF,p));for(k=1,#pr,my(ab=locab(a,b,pr[k]));if(ab[2]>0,listput(v,[p,k,ab]))));Vec(v)};

Slist(a,b)={my(Fa=idealfactor(NF,a),Fb=idealfactor(NF,b),S=Set(concat(vector(matsize(Fa)[1],j,Fa[j,1][1]),vector(matsize(Fb)[1],j,Fb[j,1][1]))),v=List());for(j=1,#S,my(p=S[j],pr=idealprimedec(NF,p));for(k=1,#pr,my(ab=locab(a,b,pr[k]));if(ab[2]>0,listput(v,[p,k,ab]))));Vec(v)};

read("bases.gp");
emapq(q)={my(B0=polcoef(q,3),C0=polcoef(q,2),d=polcoef(q,1),e=polcoef(q,0),h0=C0/2-B0^2/8,k0=d-B0*h0,l=e-h0^2,A2=(B0^2-16*h0)/4,V=einv(q),c=x^3-27*V[1]*x-27*V[2],fac=Vec(nffactor(NF,c)[,1]),r=-polcoef(select(q->poldegree(q)==1,fac)[1],0));[B0,h0,3*A2-r]};
kkbits(z,b)={if(z==0,z=b);if(z==0,error("bad torsion fiber"));if(issquare(z),0,1)};
masklist(v)={my(l=List([0]));for(i=1,#v,if(v[i]==0,return([]));my(h=2^(i-1));if(v[i]==2,for(k=1,#l,l[k]+=h));if(v[i]==3,my(n=#l);for(k=1,n,listput(l,l[k]+h))));Vec(l)};
prtest(i,p,masks)={my(G=SBASES[i][1],PPs=idealprimedec(NF,p),n=#PPs,zs=vector(#G,j,sum(h=1,n,if(issquare(nfmodpr(NF,G[j],PPs[h])),0,2^(h-1)))),q=qs[i],e=emapq(q),m=models(i)[1],he=vector(n,h,vector(3,j,nfmodpr(NF,e[j],PPs[h]))),bb=vector(n,h,nfmodpr(NF,m[2],PPs[h])),theta=vector(n,h,nfmodpr(NF,th,PPs[h])),lc=vector(n,h,nfmodpr(NF,k,PPs[h])),qfs=vector(n,h,vector(5,j,nfmodpr(NF,polcoef(q,j-1),PPs[h]))),tt=List());for(u=0,p,my(v=vector(n));for(h=1,n,if(u==p,v[h]=bitor(1,2^kkbits(he[h][3],bb[h]));next);my(vv=lc[h]*(u-theta[h]));if(vv!=0&&!issquare(vv),break);my(zz= sum(j=1,5,qfs[h][j]*u^(j-1)),root);if(!issquare(zz,&root),break);my(eh=u^2+he[h][1]/2*u+he[h][2]);v[h]=bitor(2^kkbits(18*(root+eh)+he[h][3],bb[h]),2^kkbits(18*(-root+eh)+he[h][3],bb[h])));if(vecmin(v),my(a=masklist(v));for(j=1,#a,listput(tt,a[j]))));my(valid=Set(Vec(tt)),res=List());for(j=1,#masks,my(mask=masks[j],nm=0);for(jj=1,#G,if(bittest(mask,jj-1),nm=bitxor(nm,zs[jj])));if(setsearch(valid,nm),listput(res,mask)));Vec(res)};
qsieve(i,pmax)={my(G=SBASES[i][1],c=vector(2^#G,m,m-1));forprime(p=11,pmax,if(p==31||p==101,next);my(n=#c);c=prtest(i,p,c);if(#c!=n,print([i,p,n,#c,c]));if(#c<=2,break));print("Survive ",i," ",c)};

redD(A,B)={if(poldegree(A)==0,return([1,0]));A=A/pollead(A);B=B%A;while(poldegree(A)>4,A=(F19-B^2)/A;A=A/pollead(A);B=(-B)%A);if(poldegree(A)==0,return([1,0]));[A,B]};
addD(A,D)={if(A==[1,0],return(D));if(D==[1,0],return(A));my(u=A[1],v=A[2],w=D[1],z=D[2],zz1=gcdext(u,w),dd=zz1[3],zz2=gcdext(dd,v+z),d=zz2[3],ss=zz2[1]*zz1[1],tt=zz2[1]*zz1[2],ww=zz2[2],a=u*w/d^2,b=(ss*u*z+tt*w*v+ww*(v*z+F19))/d);redD(a,b)};
scD(A,m)={my(R=[1,0]);while(m,if(m%2,R=addD(R,A));A=addD(A,A);m=m\2);R};

redallow(p)={F19=Mod(1,p)*F;my(G=hyperellcharpoly(F19),n=subst(G,x,1),e=valuation(n,2),r=matsize(factor(F19))[1]-1,hi=e-r+1,odd=n>>e,M=vector(p+1));M[p+1]=1;if(hi>6,return(vector(p+1,j,1)));for(u=0,p-1,my(xt=Mod(k*u,p),fy=subst(F19,x,xt),yy);if(issquare(fy,&yy),my(D=scD([Mod(1,p)*x-xt,yy],odd));if(D==[1,0],M[u+1]=1)));M};
clz(Z,b)=if(type(Z)=="t_STR",0,kkbits(Z,b));
nextfib(Z,aa,bb,aap,bbp,parity)={my(Xs=List());for(hh=1,#Z,my(v=Z[hh]);if(type(v)=="t_STR",listput(Xs,"O");listput(Xs,0*aa);next);if(clz(v,bb),next);my(mult=if(parity,4,1),rt,s=mult*v-aap);if(issquare(s^2-4*bbp,&rt),listput(Xs,(s+rt)/2);listput(Xs,(s-rt)/2)));Set(Vec(Xs))};
iterprime(i,p,masks,dep)={my(side=1+(dep%2),G=SBASES[i][side],PPs=idealprimedec(NF,p),n=#PPs,zs=vector(#G,j,sum(h=1,n,if(issquare(nfmodpr(NF,G[j],PPs[h])),0,2^(h-1)))),q=qs[i],e=emapq(q),m=models(i),he=vector(n,h,vector(3,j,nfmodpr(NF,e[j],PPs[h]))),AA=vector(n,h,vector(2,j,nfmodpr(NF,m[j][1],PPs[h]))),BBv=vector(n,h,vector(2,j,nfmodpr(NF,m[j][2],PPs[h]))),theta=vector(n,h,nfmodpr(NF,th,PPs[h])),lc=vector(n,h,nfmodpr(NF,k,PPs[h])),qfs=vector(n,h,vector(5,j,nfmodpr(NF,polcoef(q,j-1),PPs[h]))),tt=List(),pairs=redallow(p));for(u=0,p,if(!pairs[u+1],next);my(v=vector(n));for(h=1,n,my(Xs);if(u==p,Xs=["O",he[h][3]],my(vv=lc[h]*(u-theta[h]));if(vv!=0&&!issquare(vv),break);my(zz=sum(j=1,5,qfs[h][j]*u^(j-1)),root);if(!issquare(zz,&root),break);my(eh=u^2+he[h][1]/2*u+he[h][2]);Xs=[18*(root+eh)+he[h][3],18*(-root+eh)+he[h][3]]);for(layer=1,dep,my(cur=1+((layer-1)%2));Xs=nextfib(Xs,AA[h][cur],BBv[h][cur],AA[h][3-cur],BBv[h][3-cur],layer%2);if(!#Xs,break));for(jj=1,#Xs,v[h]=bitor(v[h],2^clz(Xs[jj],BBv[h][side])));if(!v[h],break));if(vecmin(v),my(a=masklist(v));for(j=1,#a,listput(tt,a[j]))));my(valid=Set(Vec(tt)),res=List());for(j=1,#masks,my(mask=masks[j],nm=0);for(jj=1,#G,if(bittest(mask,jj-1),nm=bitxor(nm,zs[jj])));if(setsearch(valid,nm),listput(res,mask)));Vec(res)};
iterscan(i,dep,pmax)={my(G=SBASES[i][1+dep%2],c=vector(2^#G,m,m-1));forprime(p=11,pmax,if(p==31||p==101,next);my(n=#c);c=iterprime(i,p,c,dep);if(#c!=n,print([i,dep,p,#c]));if(#c<=2,break));print("final ",[i,dep,#c,c]);c};
forprime(p=11,157,if(p==31||p==101,next);my(PPs=idealprimedec(NF,p));if(valuation(poldisc(F),p)!=0,error("bad original p",p));for(h=1,#PPs,my(pr=PPs[h]);if(idealval(NF,k,pr)!=0||idealval(NF,th,pr)<0,error("nonunit bad k/TH",p,h));for(i=1,2,my(mm=models(i),e=emapq(qs[i]));for(j=1,2,my(a=mm[j][1],b=mm[j][2],G=SBASES[i][j]);if(idealval(NF,a,pr)<0||idealval(NF,b,pr)!=0||idealval(NF,a^2-4*b,pr)!=0,error("bad auxiliary p",p,h,i,j));for(z=1,#G,if(idealval(NF,G[z],pr)!=0,error("nonunit candidate",p,h,i,j,z))));for(j=1,3,if(idealval(NF,e[j],pr)<0,error("nonintegral quartic map",p,h,i,j)));for(j=0,4,if(idealval(NF,polcoef(qs[i],j),pr)<0,error("nonintegral quartic",p,h,i,j))))));print("PASS all residue good/unit conditions");
for(i=1,2,my(e=emapq(qs[i]),vv=models(i));for(d=0,7,my(side=1+d%2,G=SBASES[i][side],cls=if(d==0,e[3],vv[side][2]),cs=iterscan(i,d,157));if(#cs!=2||cs[1]!=0||!nfeltispower(NF,cls/prod(j=1,#G,if(bittest(cs[2],j-1),G[j],1)),2),error("unrecognized survivor",i,d,cs))));print("PASS both auxiliary lifts admit signs and are divisible by 16 over L");

