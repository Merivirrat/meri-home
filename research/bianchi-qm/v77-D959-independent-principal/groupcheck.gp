read("source-data.gp");
read("basic.gp");
groups=[[959,"32.2","32.5",["c","d"],["c","d"]],[959,"64.1","64.7",["a","c"],["a","c"]]];
functionpass(D,lev,co,labels,Lco)={
 my(K=Kof(D),L=List(),M=List(),r2=sum(j=1,#K.cyc,K.cyc[j]%2==0),ind=select(i->K.cyc[i]%2==0,vector(#K.cyc,i,i)),N,N0,pv,p,sg0=0,sg1=0,sg,vs,v,r,su,ix,perm,ok,m);
 for(i=1,#data,r=data[i];if(r[1]!=D,next);su=strsplit(r[2],"-")[3];if(r[3]==lev&&setsearch(Set(labels),su),listput(L,r));if(r[3]==co&&setsearch(Set(Lco),su),listput(M,r)));
 ck(#L==2^r2&&#M==2^r2,"orbit size");N=nK(K,L[1][4]);N0=nK(K,M[1][4]);ck(nfgaloisapply(K,1-y,N)==N0,"conjugate level");
 pv=primevec(K,#L[1][5]);perm=vector(#pv,j,p=nfgaloisapply(K,1-y,idealhnf(K,pv[j][5]));sum(k=1,#pv,if(idealhnf(K,pv[k][5])==p,k,0)));ck(Set(perm)==[1..#pv],"complete conjugate prime list");
 for(i=1,#L,r=L[i];sg=List();vs=List();for(j=1,#pv,p=pv[j][5];if(idealval(K,N,p),next);v=bnfisprincipal(K,p,0);v=vector(#ind,h,Mod(v[ind[h]],2));listput(sg,if(v==0*v,r[5][j],r[5][j]^2-pv[j][1]));if(r[5][j],listput(vs,v)));if(sg0,ck(Vec(sg)==sg0,"same principal signature"),sg0=Vec(sg));ck(matrank(rowmat(Vec(vs),r2))==r2,"full genus span");
  ix=0;for(k=1,#M,m=M[k];if(sum(j=1,#pv,idealval(K,N,pv[j][5])==0&&r[5][j]!=m[5][perm[j]])==0,ix=k;break));ck(ix>0,"exact conjugate trace source");print("PREVIOUS GROUP ",r[2]," -> ",M[ix][2]," rank ",r2,"/",r2));
};
for(i=1,#groups,functionpass(groups[i][1],groups[i][2],groups[i][3],groups[i][4],groups[i][5]));
