read("sel-full.gp");
exp3(P)=if(P.p==3,1+3*P.e\2,1);
md=matid(8);for(j=1,#Sf,md=idealmul(F,md,idealpow(F,Sf[j],exp3(Sf[j]))));BR=bnrinit(F,md,1);ix=select(j->BR.cyc[j]%3==0,[1..#BR.cyc]);print(["ray",BR.cyc,ix]);
locrec(d,j)={my(P=Sf[j],v=idealval(F,d,P),u=nfbasistoalg(F,P[2]));d/=u^(3*floor(v/3));v=idealval(F,d,P);my(A=matrix(#Sf,2,k,i,if(i==1,Sf[k],exp3(Sf[k])+if(k==j,v,0))),V=vector(#Sf,k,if(k==j,d,1)),crt=nfbasistoalg(F,idealchinese(F,A,V)),J=idealhnf(F,crt));for(k=1,#Sf,if(crt!=V[k]&&idealval(F,crt-V[k],Sf[k])<A[k,2],error("bad CRT"));my(ex=idealval(F,crt,Sf[k]));if(ex,J=idealdiv(F,J,idealpow(F,Sf[k],ex))));my(pr=bnrisprincipal(BR,J,0));Mod(Col(vector(#ix,i,pr[ix[i]])),3)};

RRR=Mat(vector(#EW,i,locrec(EW[i][2],select(j->Sf[j]==EW[i][1],[1..#Sf])[1])))~;NX=matker(RRR);if(matsize(NX)[2]!=sdual,error("dual mismatch",NX));print(["dual basis",lift(NX)]);
