read("rays-lib.gp");read("source-data.gp");
for(j=1,#data,if(data[j][3]=="9.1",doone(data[j])));r=select(r->r[2]=="2.0.680.1-9.1-a",data)[1];
mon(v)=my(w=List(),n=#v);for(m=1,2^n-1,if(hammingweight(m)<=3,listput(w,prod(k=1,n,if(bittest(m,k-1),v[k],1)))));Vec(w);
K=Kof(680);N=nK(K,r[4]);nf=idealfactor(K,N);S=Set(concat(idealprimedec(K,2),nf[,1]~));G=Kbasis(K,S);n=#G;d=n+binomial(n,2)+binomial(n,3);pv=primevec(K,#r[5]);rows=List();rk=0;
print("BASIS ",G," dim ",n," class ",K.clgp);
for(i=1,#pv,P=pv[i][5];if(P.p==2||idealval(K,N,P),next);v=vector(n,k,Mod(lsq(K,Mod(lift(G[k]),K.pol),P),2));listput(rows,mon(v));rk1=matrank(rowmat(Vec(rows),d));if(rk1>rk,print("ROW ",[P.p,idealhnf(K,P)[1,2],lift(v),rk1]);rk=rk1));print("stored rank ",rk,"/",d);
ck(rk==d&&d==7,"full ordinary Livne rank");print("FULL rank ",rk,"/",d);
