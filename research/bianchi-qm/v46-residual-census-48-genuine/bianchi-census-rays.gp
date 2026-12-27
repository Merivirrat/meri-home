/* Cubic ray class census: exhaustive candidate Gal image C3 or S3,
 unramified outside 2*N, with ordinary odd-prime level exponent1 Steinberg
 constraint eliminating cubic ramification. */
read("bianchi-census-basic.gp");
reps=vector(#data,i,data[i][2]);
Mof(K,d)={my(c0=polcoeff(d,0,y),c1=polcoeff(d,1,y),Q,red,M,a0,am,ts,sigma=0,C);
 if(c1,Q=subst(polresultant(K.pol,z^2-d,y),z,y);red=polredabs(Q,1);M=bnfinit(red[1],1);ts=red[2];am=(ts^2-c0)/c1,
 C=polcompositum(K.pol,y^2-c0,1)[1];red=polredabs(C[1],1);M=bnfinit(red[1],1);ts=subst(lift(C[3]),y,red[2]);am=subst(lift(C[2]),y,red[2]));
 ck(am^2+polcoeff(K.pol,1,y)*am+polcoeff(K.pol,0,y)==0,"M embedding");
 ck(ts^2==subst(d,y,am),"sqrt delta");ck(bnfcertify(M),"M class cert");
 C=nfgaloisconj(M);for(j=1,#C,if(nfgaloisapply(M,C[j],am)==am&&nfgaloisapply(M,C[j],ts)!=ts,sigma=C[j];break));ck(sigma!=0,"relative involution");
 [M,am,sigma]};
rootmod(K,a,P)={my(F=nfmodprinit(K,P,'t),r=nfmodpr(K,a,F));for(k=0,P.p-1,if(r==k,return(k)));-1};
over(K,P,M,am)={my(a=Mod(y,K.pol),k0=rootmod(K,a,P),DD=idealprimedec(M,P.p),rr=List());for(j=1,#DD,if(P.f==2||k0==rootmod(M,am,DD[j]),listput(rr,DD[j])));Vec(rr)};
raymod(K,M,am,N)={my(I=idealhnf(M,1),ps=Set(concat(idealprimedec(K,2),if(matsize(idealfactor(K,N))[1],idealfactor(K,N)[,1]~,[]))),dd,P,ex,t);
 for(i=1,#ps,P=ps[i];dd=if(M.pol==K.pol,[P],over(K,P,M,am));for(j=1,#dd,ex=0;t=dd[j];if(P.p==2 || idealval(K,N,P)>=2,if(P.p==3,ex=1+floor(3*t.e/2),if(t.e==P.e&&(t.p^t.f-1)%3==0,ex=1)));if(ex,I=idealmul(M,I,idealpow(M,t,ex)))));I};
raycandidates(K,M,am,sigma,N,pv,ap)={my(I=raymod(K,M,am,N),R=bnrinit(M,I,1,3),r=#R.cyc,eq=List(),neq=List(),P,ds,t,b,cols,c,h,proj=List(),F);
 ck(R.cyc==vector(r,i,3),"ray 3-part");if(!r,return([I,r,[]]));
 if(sigma,for(i=1,r,b=bnrisprincipal(R,nfgaloisapply(M,sigma,R.gen[i]),0);b[i]++;listput(eq,Mod(b,3))));
 for(i=1,#pv,P=pv[i][5];if(P.p!=2&&idealval(K,N,P)==0&&type(ap[i])=="t_INT",
 ds=if(sigma,over(K,P,M,am),[P]);for(j=1,#ds,t=ds[j];b=Mod(bnrisprincipal(R,t,0),3);if(ap[i]%2,if(t.f!=P.f,return([I,r,[]]));listput(neq,b),listput(eq,b)))));
 cols=if(#eq,matker(Mat(Vec(eq))~),matid(r));h=matsize(cols)[2];
 for(m=1,3^h-1,c=lift(cols*Col(vector(h,i,Mod((m\3^(i-1))%3,3))));
   if(c==vector(r,i,0)~,next);for(j=1,r,if(c[j],if(c[j]==2,c=lift(Mod(2*c,3)));break));if(sum(j=1,#neq,Mod(c~,3)*neq[j]==0),next);
   if(!setsearch(Set(Vec(proj)),c),listput(proj,c)));
 [I,r,Vec(proj)]};
kernelH(c)=mathnf(concat(lift(matker(Mod(matrix(1,#c,i,j,c[j]),3))),3*matid(#c)));
localfilter(K,M,am,sigma,N,pv,ap,R,c)={my(v=List(),P,dd,t,cpart,ram,kind,ok=1,F=bnrconductor(R,kernelH(c),,2),R0=F[2],H=F[3],modulus=F[1][1],b);
 for(i=1,#pv,P=pv[i][5];if(P.p==2,
 dd=if(sigma,over(K,P,M,am),[P]);kind=if(idealval(K,N,P)==0,if(ap[i]%2,"ord","ss"),if(idealval(K,N,P)==1,"mult","add"));
 cpart=0;ram=0;for(j=1,#dd,t=dd[j];if(idealval(M,modulus,t)>0,cpart=1;ram=1,b=bnrisprincipal(R0,t,0);if(denominator(H^(-1)*b)>1,cpart=1)));
 if((kind=="ord"||kind=="mult")&&cpart,ok=0);
 if(kind=="ss"&&P.e==1&&!ram,ok=0);
 listput(v,[P.f,P.e,pv[i][2],kind,cpart,ram])));
 [ok,Vec(v),modulus]};
doone(r)={my(K=Kof(r[1]),N=nK(K,r[4]),pv=primevec(K,#r[5]),nf=idealfactor(K,N),S,G,sg,cy,R,rc,d,md,M,lf);
 ck(bnfcertify(K),"K class cert");S=Set(concat(idealprimedec(K,2),if(matsize(nf)[1],nf[,1]~,[])));G=Kbasis(K,S);sg=sgn(K,G,N,pv,r[5]);print("TARGET ",r[2]," odd=",sg[1]," signDim=",sg[3]);
 cy=raycandidates(K,K,Mod(y,K.pol),0,N,pv,r[5]);print("C3 ",[cy[1],cy[2],cy[3]]);
 if(#cy[3],R=bnrinit(K,cy[1],1,3);for(k=1,#cy[3],lf=localfilter(K,K,Mod(y,K.pol),0,N,pv,r[5],R,cy[3][k]);print("C3 local ",lf)));
 for(j=1,#sg[4],d=sg[4][j];iferr(md=Mof(K,d);M=md[1];rc=raycandidates(K,M,md[2],md[3],N,pv,r[5]);print("S3 ",[d,M.pol,M.disc,rc[2],#rc[3]]);if(#rc[3],print("S3chars ",rc[3]);R=bnrinit(M,rc[1],1,3);for(k=1,#rc[3],lf=localfilter(K,M,md[2],md[3],N,pv,r[5],R,rc[3][k]);print("S3 local ",lf))),E,print("ERROR ",d," ",errname(E))));
 print("END ",r[2])};
for(ri=1,#data,if(setsearch(Set(reps),data[ri][2]),doone(data[ri])));
