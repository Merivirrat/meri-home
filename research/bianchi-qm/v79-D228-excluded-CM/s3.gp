read("rays-lib.gp");read("source-data.gp");allmodels=vector(2,i,[228,Str("2.0.228.1-81.1-",if(i==1,"c","d")),"rational CM",[0,0,0,0,if(i==1,16,-16)],"1","[9]",targets[i]]);
Cbasis(C,S)={my(su=bnfsunit(C,S),G=concat(C.fu,concat([C.tu[2]],su[1])),CC=su[5],M,B,v,J,pr);
 if(#CC.cyc,M=Mat(vector(#S,j,bnfisprincipal(C,S[j],0)));for(i=1,#CC.cyc,if(CC.cyc[i]%2==0,J=idealpow(C,CC.gen[i],CC.cyc[i]);v=bnfisprincipal(C,J,0);B=matsolvemod(M,C.cyc~,-v);ck(type(B)=="t_COL","C S class relation");for(j=1,#S,J=idealmul(C,J,idealpow(C,S[j],B[j])));pr=bnfisprincipal(C,J);ck(pr[1]==0*pr[1],"C principal relation");G=concat(G,[nfbasistoalg(C,pr[2])]))));
 ck(#G==#C.fu+1+#S+sum(i=1,#CC.cyc,CC.cyc[i]%2==0),"C dim");G};
normker(K,C,ac,fg,k0,GK,GC)={
 my(n=#GK,m=#GC,M=matrix(n,m),nr,s,hit,h,d,k,z=varhigher("z",x));
 for(i=1,m,
   nr=polresultant(fg,subst(lift(GC[i]),x,x+k0*Mod(y,K.pol)),x);
   nr=Mod(lift(nr),K.pol);hit=0;
   for(h=0,2^n-1,d=prod(j=1,n,Mod(GK[j],K.pol)^bittest(h,j-1));if(#nfroots(K,z^2-nr/d),for(j=1,n,M[j,i]=Mod(bittest(h,j-1),2));hit=1;break));ck(hit,"norm class"));
 Q=matker(M);[M,Q,vector(matsize(Q)[2],i,prod(j=1,m,Mod(GC[j],C.pol)^lift(Q[j,i])))]};
s3compare(r)={
 my(K=Kof(r[1]),N=nK(K,r[6]),nf=idealfactor(K,N),S=Set(concat(idealprimedec(K,2),if(matsize(nf)[1],nf[,1]~,[]))),GK=Kbasis(K,S),pv=primevec(K,#r[7]),aps=r[7],sg=sgn(K,GK,N,pv,aps),Ec,fg,eq,C,ac,SC,GC,M,Q,H,rk=0,rr=List(),rs,pr,p,DD,ds,F,b,r0,root0);
 if(sg[1]==0,return());
 ck(bnfcertify(K),"K certified");ck(sg[3]==1,"unique sign char");Ec=ellinit(r[4]);fg=polredabs(x^3+Ec.b2*x^2+8*Ec.b4*x+16*Ec.b6);ck(poldegree(fg)==3&&polisirreducible(fg),"cubic");eq=rnfequation(K,fg,1);C=bnfinit(eq[1],1);ac=eq[2];ck(bnfcertify(C)&&ac^2+polcoeff(K.pol,1,y)*ac+polcoeff(K.pol,0,y)==0,"C certified & embedding");
 SC=Set(concat(vector(#S,j,over(K,S[j],C,ac))));GC=Cbasis(C,SC);
 rs=normker(K,C,ac,fg,eq[3],GK,GC);M=rs[1];Q=rs[2];H=rs[3];print("CUBIC ",r[2]," f=",fg," C=",C.pol," Cdisc=",C.disc," class=",C.cyc," Sdim=",#GC," norm=",matrank(M)," kernel=",#H);
 for(i=1,#pv,pr=pv[i][5];p=pr.p;if(p==2||idealval(K,N,pr)||type(aps[i])!="t_INT",next);
 DD=over(K,pr,C,ac);ds=vector(#DD,j,DD[j].f/pr.f);ck((#ds==1&&ds[1]==3)==aps[i]%2,"S3 good parity");
 for(j=1,#DD,if(DD[j].f==2*pr.f,b=vector(#H,k,Mod(lsq(C,H[k],DD[j]),2));listput(rr,b);r0=matrank(rowmat(Vec(rr),#H));if(r0>rk,print("S4 ",[p,pv[i][2],lift(b),r0]);rk=r0))));
 print("S3RESULT ",r[2]," ",rk,"/",#H);};
for(i=1,#allmodels,s3compare(allmodels[i]));
