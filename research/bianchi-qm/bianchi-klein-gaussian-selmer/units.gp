{
read("bianchi-klein-gaussian-selmer/field-data.gp");read("bianchi-mod7-septic/reduced-septics.gp");
K=nfinit(base2);BK=bnfinit(base2,1);if(!bnfcertify(BK),error("base cert"));R=rnfequation(K,f2,1);pr=R[1];rn=rnfinit(K,f2);if(rn.polabs!=pr,error("abs rnf map"));
old=Mod(rr+R[3]*ww,P);new=modreverse(old);if(subst(lift(new),x,old)!=Mod(x,P),error("inverse"));
B=bnfinit(P,1);S=concat(vector(3,k,idealprimedec(B,[2,7,41][k])));Sk=concat(vector(3,k,idealprimedec(BK,[2,7,41][k])));US=bnfsunit(B,S);UU=concat(concat(B.fu,[B.tu[2]]),US[1]);if(#UU!=23,error("unit rank"));
for(k=1,#UU,ff=idealfactor(B,UU[k]);for(j=1,matsize(ff)[1],if(!setsearch(Set(S),ff[j,1]),error("outside S support"))));
\\ Actual integral generators, modulo-square independence is independently checked separately.
UK=bnfunits(BK,Sk);NM=matrix(#UK[1],#UU,i,j,0);U=vector(#UU,k,lift(nfbasistoalg(B,UU[k])));
for(k=1,#UU,
 aa=Mod(subst(U[k],x,new),pr);if(subst(lift(aa),x,old)!=Mod(U[k],P),error("abs conversion"));
 ab=rnfeltabstorel(rn,aa);if(rnfeltreltoabs(rn,ab)!=aa,error("rel conversion"));
 n=norm(ab);c=bnfisunit(BK,n,UK);if(#c!=#UK[1],error("relative norm Sunit"));NM[,k]=c;
 print("norm unit ",k," PASS");
);
KN=lift(matker(Mod(NM,2)));print("norm kernel dim ",matsize(KN)[2]);
write("bianchi-klein-gaussian-selmer/units-data.gp","U=",U,";\nKN=",KN,";\n");
print("candidate unit basis exact support, exact relative norm map; global completeness conditional until S-class cert");
}
