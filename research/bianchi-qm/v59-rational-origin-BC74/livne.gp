read("basic.gp");read("models-data.gp");
mon(v)=my(w=List(),n=#v);for(m=1,2^n-1,if(hammingweight(m)<=3,listput(w,prod(k=1,n,if(bittest(m,k-1),v[k],1)))));Vec(w);
livne(r)={my(K=Kof(r[1]),N=nK(K,r[6]),nf=idealfactor(K,N),S=Set(concat(idealprimedec(K,2),if(matsize(nf)[1],nf[,1]~,[]))),G=Kbasis(K,S),n=#G,d=n+binomial(n,2)+binomial(n,3),pv=primevec(K,#r[7]),p,aps=r[7],rr=List(),q2=0,v,r0=0,rank,delta);
 if(sum(i=1,#pv,pv[i][5].p!=2&&idealval(K,N,pv[i][5])==0&&aps[i]%2),return());
 ck(bnfcertify(K),"class certificate");print("LIVNE BASIS ",r[2]," ",G);
 for(i=1,#pv,p=pv[i][5];if(idealval(K,N,p)||p.p==2,next);v=vector(n,j,Mod(lsq(K,Mod(G[j],K.pol),p),2));listput(rr,mon(v));delta=aps[i]^2-4*pv[i][1];if(!q2&&delta&&issquare(delta+O(2^40)),q2=[p.p,pv[i][2],aps[i],delta]);rank=matrank(rowmat(Vec(rr),d));if(rank>r0,print("LIVNE ROW ",[p.p,pv[i][2],lift(v),rank]);r0=rank));
 ck(q2!=0,"Q2 split witness");print("LIVNERESULT ",r[2]," ",r0,"/",d," Q2=",q2);};
for(i=1,#allmodels,livne(allmodels[i]));
