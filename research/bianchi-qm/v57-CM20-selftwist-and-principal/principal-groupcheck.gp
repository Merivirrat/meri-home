read("basic.gp");read("models-data.gp");
K=Kof(616);a=Mod(y,K.pol);ck(bnfcertify(K)&&K.no==8,"class K");
Mpol=polcompositum(K.pol,y^2+2)[1];L=bnfinit(Mpol,1);ck(bnfcertify(L)&&L.disc==K.disc^2,"CM quadratic unramified");
r2=sum(j=1,#K.cyc,K.cyc[j]%2==0);ind=select(i->K.cyc[i]%2==0,vector(#K.cyc,i,i));sg0=0;
for(i=1,#allmodels,r=allmodels[i];if(r[1]!=616,next);N=nK(K,r[6]);pv=primevec(K,#r[7]);sg=List();vs=List();for(j=1,#pv,P=pv[j][5];if(idealval(K,N,P),next);v=bnfisprincipal(K,P,0);v=vector(#ind,h,Mod(v[ind[h]],2));listput(sg,if(v==0*v,r[7][j],r[7][j]^2-pv[j][1]));if(r[7][j],ck(lsq(K,Mod(-2,K.pol),P)==0,"CM vanishes at nonzero traces");listput(vs,v)));if(sg0,ck(Vec(sg)==sg0,"same principal signature"),sg0=Vec(sg));ck(matrank(rowmat(Vec(vs),r2))==r2-1,"span codim1");print("CM PRINCIPAL ",r[2]," r2 ",r2," span ",r2-1," chi_M unram and trivial on all nonzero trace primes"));
