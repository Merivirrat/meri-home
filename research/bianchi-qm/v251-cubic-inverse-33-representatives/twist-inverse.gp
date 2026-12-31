default(parisizemax,4000000000);
K=bnfinit(y^2-y+8,1);a=Mod(y,K.pol);if(!bnfcertify(K)||K.cyc!=[3],error("class group"));
read("candidates.gp");
P=vector(#PALL,j,my(r=PALL[j],L=idealprimedec(K,r[3]));if(r[4]==2,L[1],select(PP->nfmodpr(K,a,PP)==(-r[2])%r[3],Vec(L))[1]));
pk(poly,t)={my(h=polresultant(poly,x-(z-t)^2,z),cc=polcoef(h,2));[polcoef(h,1)-cc^2/3,polcoef(h,0)-polcoef(h,1)*cc/3+2*cc^3/27]};
solveone(rec,tt)={
 my(t=(tt[1]+tt[2]*a)/tt[3],f=sum(j=1,4,(rec[2][j][1]+rec[2][j][2]*a)*z^(j-1)),ab=pk(f,t),E=ellinit(ab,K),N=eval(strsplit(rec[1],".")[1]),D=norm(E.disc),Supp=Set(concat([2,31],concat(Vec(factor(abs(numerator(D)))[,1]),concat(Vec(factor(denominator(D))[,1]),Vec(factor(N)[,1]))))),S=concat(vector(#Supp,i,Vec(idealprimedec(K,Supp[i])))),U=concat([-1],bnfsunit(K,S)[1]),M=List(),B=List(),tr=rec[4]);
 if(#U!=#S+1,error("basis support"));
 for(j=1,#P,my(q=P[j],p=q[1]);if(setsearch(Supp,p)||tr[j]==0,next);my(ap=ellap(E,q));if(ap^2!=tr[j]^2,print(["REJECT squared",rec[1],tt,j,ap,tr[j]]);return(0));listput(M,vector(#U,i,!issquare(nfmodpr(K,U[i],q))));listput(B,ap!=tr[j]));
 my(MM=Mod(1,2)*matrix(#M,#U,i,j,M[i][j]),bb=Mod(1,2)*Vec(B)~,w=matinverseimage(MM,bb),H=matker(MM),k=matsize(H)[2]);if(#w==0,print(["REJECT signs",rec[1],tt]);return(0));if(k>8,print(["UNRESOLVED kernel",rec[1],tt,k]);return(0));
 for(msk=0,2^k-1,my(v=lift(w+sum(i=1,k,bittest(msk,i-1)*H[,i])),tw=prod(i=1,#U,U[i]^v[i]),Et=ellinit([ab[1]*tw^2,ab[2]*tw^3],K),cond=ellglobalred(Et)[1]);if(idealnorm(K,cond)!=N,next);my(got=vector(#P,j,ellap(Et,P[j])));if(got!=tr,next);print(["PASS",rec[1],tt,tw,Et.a4,Et.a6,cond,matsize(MM)[1],matrank(MM)]));};
{for(i=1,#DC,for(j=1,#DC[i][3],iferr(solveone(DC[i],DC[i][3][j]),E,print(["ERROR",DC[i][1],DC[i][3][j],E]))));}
