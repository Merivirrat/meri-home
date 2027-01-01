x;y;a;t;
read("bianchi-dyadic-A4-screen/scope-models.gp");read("bianchi-local-orientation-expanded/data.gp");
{
for(kk=1,2,DD=[31,59][kk];K=nfinit(t^2-t+(DD+1)/4);b=Mod(t,K.pol);S=if(DD==31,S31,S59);H=if(DD==31,EX31,EX59);OUT=List();NO=List();
for(j=1,#S,if(H[j][2]<=4,next);E=ellinit(subst(S[j][2],a,b),K);hit=0;
 forprime(p=3,43,if(kronecker(p,7)!=-1,next);M=ellisomat(E,p,1);if(#M[1]>1,hit=p;break));
 if(hit,listput(OUT,[S[j][1],hit]);print("ANTI actual rational degree ",hit," isogeny D",DD," ",S[j][1]),listput(NO,S[j][1]);print("unresolved D",DD," ",S[j][1]));
);
print("D",DD," anti witnesses ",#OUT," unresolved ",#NO);write("bianchi-local-orientation-isogeny/data.gp","ISO",DD,"=",Vec(OUT),";\nNO",DD,"=",Vec(NO),";");
);
}
