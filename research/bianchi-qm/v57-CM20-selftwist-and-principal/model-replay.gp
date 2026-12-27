read("basic.gp");read("models-data.gp");
simplifydelta(K,d)={
 my(f=idealfactor(K,d),J=idealhnf(K,1),J0,P,t);for(j=1,matsize(f)[1],J=idealmul(K,J,idealpow(K,f[j,1],f[j,2]\2)));J0=idealred(K,J);P=bnfisprincipal(K,idealdiv(K,J,J0));ck(P[1]==0*P[1],"idealred relation");t=nfbasistoalg(K,P[2]);d/t^2};
for(i=1,#allmodels,r=allmodels[i];K=Kof(r[1]);a=Mod(y,K.pol);N=nK(K,r[6]);d=Mod(eval(r[5]),K.pol);d=simplifydelta(K,d);E0=ellinit(r[4]);cN=ellglobalred(E0)[1];E=elltwist(ellinit(r[4],K),x^2-d);ck(ellglobalred(E)[1]==N,"target conductor");pv=primevec(K,#r[7]);m=0;for(j=1,#pv,if(idealval(K,N,pv[j][5])==0&&type(r[7][j])=="t_INT",ck(ellap(E,pv[j][5])==r[7][j],"good trace exact");m++));print("MODEL ",r[1]," ",r[2]," ",r[3]," ",r[4]," cN=",cN," j=",E.j," delta=",lift(d)," checked=",m));
