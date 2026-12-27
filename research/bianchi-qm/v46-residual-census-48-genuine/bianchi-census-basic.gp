/* Census of publicly fetched missing_curves status -1 genuine weight two rows.
 Prime ordering matches bianchi-progs: Norm then HNF upper-right entry. */
read("bianchi-census-data.gp");
ck(a,s)=if(!a,error(s));
Kof(D)=bnfinit(if(D%4==0,y^2+D/4,y^2-y+(D+1)/4),1);
nK(K,s)=my(a=Mod(y,K.pol),v=eval(s));if(#v==1,idealhnf(K,v[1]),idealadd(K,idealhnf(K,v[1]),idealhnf(K,v[2])));
primevec(K,L)={my(a=Mod(y,K.pol),pv=List(),dd,bb,F,ar);forprime(p=2,1000,dd=idealprimedec(K,p);for(j=1,#dd,bb=0;if(#dd==2,F=nfmodprinit(K,dd[j],'t);ar=nfmodpr(K,a,F);for(k=0,p-1,if(ar==-k,bb=k;break)));listput(pv,[p^dd[j].f,bb,p,j,dd[j]])));vecsort(Vec(pv))[1..L]};
Kbasis(K,S)={my(su=bnfsunit(K,S),G=concat([-1],su[1]),C=su[5],M,B,v,J,pr);
 if(#C.cyc,M=Mat(vector(#S,j,bnfisprincipal(K,S[j],0)));for(i=1,#C.cyc,if(C.cyc[i]%2==0,J=idealpow(K,C.gen[i],C.cyc[i]);v=bnfisprincipal(K,J,0);B=matsolvemod(M,K.cyc~,-v);ck(type(B)=="t_COL","S class relation");for(j=1,#S,J=idealmul(K,J,idealpow(K,S[j],B[j])));pr=bnfisprincipal(K,J);ck(pr[1]==0*pr[1],"principal relation");G=concat(G,[nfbasistoalg(K,pr[2])]))));
 ck(#G==1+#S+sum(i=1,#C.cyc,C.cyc[i]%2==0),"K(S,2) dimension");G};
lsq(K,d,P)={my(p=P.p,r=idealval(K,d,P),F=nfmodprinit(K,P,'t),u);
 ck(r%2==0,"odd valuation outside S");
 if(r!=0,u=nfbasistoalg(K,P[2]);ck(idealval(K,u,P)==1,"uniformizer");d=d/u^r);
 !issquare(nfmodpr(K,d,F))};
rowmat(V,n)={if(#V,Mat(vector(#V,i,V[i]~))~,matrix(0,n))};
sgn(K,G,N,pv,aps)={my(R=List(),pr,d,rank,ker,candidates=List(),b,odds=0);
 for(i=1,#pv,pr=pv[i][5];if(pr.p!=2&&idealval(K,N,pr)==0&&type(aps[i])=="t_INT"&&aps[i]%2,odds++;listput(R,vector(#G,j,Mod(lsq(K,Mod(lift(G[j]),K.pol),pr),2)))));
 if(#R,ker=matker(rowmat(Vec(R),#G)),ker=matid(#G)); 
 for(m=1,2^matsize(ker)[2]-1,b=lift(ker*Col(vector(matsize(ker)[2],j,Mod(bittest(m,j-1),2))));d=prod(j=1,#G,Mod(lift(G[j]),K.pol)^b[j]);listput(candidates,lift(d)));
 [odds,#G,matsize(ker)[2],Vec(candidates)]};
metrics(r)={my(D=r[1],K=Kof(D),a=Mod(y,K.pol),N=nK(K,r[4]),pv=primevec(K,#r[5]),ap=r[5],nf=idealfactor(K,N),dy=List(),G,S,cg,signature,ct);
 ck(bnfcertify(K),"class certificate");ck(idealnorm(K,N)==eval(strsplit(r[3],".")[1]),"level norm");
 S=Set(concat(idealprimedec(K,2),if(matsize(nf)[1],nf[,1]~,[])));G=Kbasis(K,S);
 for(i=1,#pv,if(pv[i][3]==2,listput(dy,[pv[i][1],pv[i][2],pv[i][5].e,idealval(K,N,pv[i][5]),ap[i],if(idealval(K,N,pv[i][5])==0,if(ap[i]%2,"ord","ss"),if(idealval(K,N,pv[i][5])==1,"mult","add"))])));
 cg=sgn(K,G,N,pv,ap);ct=vector(matsize(nf)[1],i,[nf[i,1].p,nf[i,1].e,nf[i,1].f,nf[i,2],idealhnf(K,nf[i,1])]); 
 [D,r[2],K.no,ct,Vec(dy),cg[1],cg[2],cg[3],cg[4],G]};
\\ for(i=1,#data,print(metrics(data[i])));

