x;y;
SB(K,S)={my(U=bnfsunit(K,S),G=concat(U[1],concat(K.fu,[K.tu[2]])),C=U[5],M,e,J,R);
 if(#C[2],M=matconcat(vector(#S,i,bnfisprincipal(K,S[i],0)));
 for(i=1,#C[2],n=C[2][i];if(n%2,next);J=idealpow(K,C[3][i],n);e=matsolvemod(M,K.cyc~,-bnfisprincipal(K,J,0));if(type(e)=="t_INT",error("no solution"));for(j=1,#S,J=idealmul(K,J,idealpow(K,S[j],e[j])));R=bnfisprincipal(K,J,1);if(R[1]!=0,error("not principal"));v=nfbasistoalg(K,R[2]);if(idealhnf(K,v)!=idealhnf(K,J),error("principal mismatch"));G=concat(G,[v])));G};
AUD(B,S)={my(G=SB(B,S),C=bnfsunit(B,S)[5],m=#S+#B.fu+1,M=matconcat(vector(#S,i,bnfisprincipal(B,S[i],0))),D=List(),F,P,e,J,v,d,X,r);
 if(B.tu[1]%2!=0,error("no -1"));r=sum(i=1,#C[2],C[2][i]%2==0);if(#G!=m+r,error("dimension"));
 if(matrank(matrix(#S,#S,i,j,idealval(B,G[j],S[i])))!=#S,error("S valuations rank"));
 for(i=1,#G,F=idealfactor(B,G[i]);J=idealhnf(B,1);for(j=1,matsize(F)[1],P=F[j,1];e=F[j,2];if(setsearch(Set(S),P),next);if(i<=m||e%2,error("S support/even"));J=idealmul(B,J,idealpow(B,P,e\2)));if(i>m,listput(D,bnfisprincipal(B,J,0))));
 D=Vec(D);for(i=1,#D,if(type(matsolvemod(M,B.cyc~,2*D[i]))=="t_INT",error("half class not S-torsion")));
 for(i=1,2^#D-1,X=sum(j=1,#D,bittest(i,j-1)*D[j]);if(type(matsolvemod(M,B.cyc~,-X))!="t_INT",error("half classes dependent")));
 print("class ",B.cyc," Sclass ",C[2]," #S ",#S," unit rank ",#B.fu," torsion ",B.tu[1]," K(S,2) exact dim ",#G," nonzero half-class masks ",2^#D-1);
};
{
K=bnfinit(y^2-y+226,1);a=Mod(y,K.pol);if(!bnfcertify(K),error("K cert"));
AUD(K,concat(idealprimedec(K,2),idealprimedec(K,3)));
for(gg=1,2,P=rnfequation(K,if(gg==1,x^3-6*x-2,x^3-6*x-12),1);Q=polredabs(P[1],1);C=bnfinit(Q[1],1);if(!bnfcertify(C),error("C cert"));AUD(C,concat(idealprimedec(C,2),idealprimedec(C,3))));
}
