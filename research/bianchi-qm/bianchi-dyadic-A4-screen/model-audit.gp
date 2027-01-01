{
read("bianchi-dyadic-A4-screen/scope-models.gp");
for(j=1,2,D=[31,59][j];K=bnfinit(y^2-y+(D+1)/4);bb=Mod(y,K.pol);S=if(j==1,S31,S59);
 for(k=1,#S,lab=S[k][1];E=ellinit(subst(S[k][2],a,bb),K);
  nn=0;for(i=1,#lab,c=Vecsmall(lab)[i];if(c==46,break);nn=10*nn+c-48);
  N=ellglobalred(E)[1];if(idealnorm(K,N)!=nn,error("label/model conductor norm mismatch",[lab,N]));
  print(D,"\t",lab,"\t",N,"\t",lift(E.j));
 );
 print("PASS ",D," model conductor norms ",#S);
);
}
