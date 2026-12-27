read("basic.gp"); read("twist-data.gp");
tmat(K,G,N,pv,aps,E,cN)={
 my(R=List(),v=List(),p,b,a0,a1);
 for(i=1,#pv,p=pv[i][5];if(p.p==2||idealval(K,N,p)||cN%p.p==0||type(aps[i])!="t_INT",next);
 a0=ellap(E,p); a1=aps[i];
 if(a0^2!=a1^2,return(0));
 if(a0,listput(R,vector(#G,j,Mod(lsq(K,G[j],p),2)));listput(v,Mod(a0!=a1,2))));
 if(!#R,return([0,matid(#G)]));
 my(M=rowmat(Vec(R),#G),sol=matinverseimage(M,Col(Vec(v))));if(type(sol)!="t_COL"||#sol!=#G,return(0));[lift(sol),lift(matker(M))]};
twmatch(K,G,sol,N,pv,aps,E)={
 my(ker=sol[2],m,delta,b,Et,ok,ap,er,ls=List());
 for(m=0,2^matsize(ker)[2]-1,b=vector(#G,j,sol[1][j]); if(matsize(ker)[2],b=lift((Col(b)+ker*Col(vector(matsize(ker)[2],j,bittest(m,j-1))))%2)~);
 delta=prod(j=1,#G,G[j]^b[j]);
 Et=elltwist(E,x^2-delta);er=ellglobalred(Et);if(er[1]!=N,next);
 ok=1; for(i=1,#pv,if(type(aps[i])!="t_INT"||idealval(K,N,pv[i][5]),next);ap=ellap(Et,pv[i][5]);if(ap!=aps[i],ok=0;break));
 if(ok,listput(ls,[lift(delta),Et[1..5]])));
 Vec(ls)};
runGroup(r)={
 my(K=Kof(r[1]),a=Mod(y,K.pol),rows=r[2],cands=r[3],pv,N,aps,cN,cA,cL,G,S,E,sol,ls,ga,rs=List(),maxap=vecmax(vector(#rows,i,#rows[i][3])));
 ck(bnfcertify(K),"K cert");pv=primevec(K,maxap);
 for(k=1,#rows,N=nK(K,rows[k][2]);aps=rows[k][3];my(pv1=pv[1..#aps],su=Set(),found=0);
 for(i=1,#cands,cN=cands[i][1];cA=cands[i][3];cL=cands[i][2];
 S=Set(concat(concat(vector(matsize(factor(cN))[1],j,idealprimedec(K,factor(cN)[j,1]))),if(matsize(idealfactor(K,N))[1],idealfactor(K,N)[,1]~,[])));
 if(su!=S,G=Kbasis(K,S);su=S);
 E=ellinit(cA,K);sol=tmat(K,G,N,pv1,aps,E,cN);if(sol==0,next);
 ls=twmatch(K,G,sol,N,pv1,aps,E);if(#ls,cm=if(cL=="CM(-8)",-2,if(cL=="CM(-7)",-7,-11));ck(#ls==2,"exact two CM twists");ck(#nfroots(K,x^2-Mod(ls[2][1],K.pol)/(cm*Mod(ls[1][1],K.pol))),"same modulo CM selftwist");print("CM TWIST PAIR ",r[1]," ",rows[k][1]," ",cm," ",[ls[1][1],ls[2][1]]," exact two differ by CM");found=1;break));if(!found,print("NO TWIST ",r[1]," ",rows[k][1])));
};
for(i=1,#data,runGroup(data[i]));
